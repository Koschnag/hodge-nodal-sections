/* Polynomial kernel verification for the three-parameter family.
 * Python generates sparse integer matrices and a normalization polynomial.
 * Coefficients in s=h-1, b and w are solved and checked over the integers.
 */
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

enum { N=246, R=307, DEG=115, EXTRA=6, SIDE=DEG+1, KEEP=EXTRA+1 };

typedef struct { int row, col, a; } Term;
typedef struct { int i, j, k, n; Term *t; } Block;
typedef struct { int row, col; mpz_t a; } Entry;

static Entry *inv;
static int ninv, nb, index_j;
static Block *blocks, *constant;
static mpz_t denominator;
static mpz_t *layers, *anchor;

static void require(int ok, const char *why) {
    if (!ok) {
        fprintf(stderr, "%s\n", why);
        exit(EXIT_FAILURE);
    }
}

static mpz_t *slot(int n, int j, int k) {
    return layers+(((n%KEEP)*SIDE+j)*SIDE+k)*N;
}

static void read_matrices(void) {
    mpz_init(denominator);
    require(gmp_scanf("%Zd %d %d",denominator,&index_j,&ninv)==3,"header");
    require(mpz_sgn(denominator)>0 && index_j>=0 && index_j<N && ninv>0,"header bounds");
    inv=calloc(ninv,sizeof(*inv));
    require(inv!=NULL,"inverse allocation");
    for(int i=0;i<ninv;i++) {
        Entry *e=inv+i;
        mpz_init(e->a);
        require(gmp_scanf("%d %d %Zd",&e->row,&e->col,e->a)==3,"inverse");
        require(e->row>=0 && e->row<N && e->col>=0 && e->col<=R,"inverse bounds");
    }
    require(scanf("%d",&nb)==1 && nb>0,"block count");
    blocks=calloc(nb,sizeof(*blocks));
    require(blocks!=NULL,"blocks allocation");
    for(int h=0;h<nb;h++) {
        Block *b=blocks+h;
        require(scanf("%d %d %d %d",&b->i,&b->j,&b->k,&b->n)==4,"block");
        require(b->i>=0 && b->j>=0 && b->k>=0 && b->n>0 &&
                b->i+b->j<=EXTRA && b->k<=EXTRA,"block bounds");
        if(b->i+b->j+b->k==0) {
            require(!constant,"duplicate constant block");
            constant=b;
        }
        b->t=calloc(b->n,sizeof(Term));
        require(b->t!=NULL,"terms allocation");
        for(int i=0;i<b->n;i++) {
            Term *t=b->t+i;
            require(scanf("%d %d %d",&t->row,&t->col,&t->a)==3,"term");
            require(t->row>=0 && t->row<R && t->col>=0 && t->col<N &&
                    t->a>=-100000 && t->a<=100000,"term bounds");
        }
    }
    require(constant!=NULL,"constant block");
    int count;
    require(scanf("%d",&count)==1 && count>0,"anchor count");
    anchor=calloc(SIDE*SIDE*SIDE,sizeof(*anchor));
    require(anchor!=NULL,"anchor allocation");
    for(int j=0;j<SIDE*SIDE*SIDE;j++)mpz_init(anchor[j]);
    for(int t=0;t<count;t++) {
        int i,j,k;
        require(scanf("%d %d %d",&i,&j,&k)==3 && i>=0 && j>=0 && k>=0 &&
                i+j<=DEG && k<=DEG,"anchor bounds");
        mpz_ptr a=anchor[(i*SIDE+j)*SIDE+k];
        require(mpz_sgn(a)==0 && gmp_scanf("%Zd",a)==1,"anchor coefficient");
    }
    char end;
    require(scanf(" %c",&end)==EOF && mpz_sgn(anchor[0])!=0,"anchor and end");
    layers=calloc((size_t)KEEP*SIDE*SIDE*N,sizeof(*layers));
    require(layers!=NULL,"layer allocation");
    for(int i=0;i<KEEP*SIDE*SIDE*N;i++)mpz_init(layers[i]);
}

static void accumulate(mpz_t *out, const Block *b, mpz_t *vec) {
    for(int h=0;h<b->n;h++) {
        Term t=b->t[h];
        if(!mpz_sgn(vec[t.col]))continue;
        if(t.a>0)mpz_addmul_ui(out[t.row+1],vec[t.col],t.a);
        else mpz_submul_ui(out[t.row+1],vec[t.col],-t.a);
    }
}

static void check_column(int n,int j) {
    mpz_t r[R+1];
    for(int i=0;i<=R;i++)mpz_init(r[i]);
    int s=n-j;
    for(int k=0;k<=DEG+EXTRA;k++) {
        for(int i=0;i<=R;i++)mpz_set_ui(r[i],0);
        for(int i=0;i<nb;i++) {
            const Block *b=blocks+i;
            if(b==constant || b->i>s || b->j>j || b->k>k)continue;
            int m=n-b->i-b->j, l=k-b->k;
            if(m<=DEG && l<=DEG)accumulate(r,b,slot(m,j-b->j,l));
        }
        if(n<=DEG && k<=DEG) {
            mpz_t *x=slot(n,j,k);
            mpz_srcptr q=anchor[(s*SIDE+j)*SIDE+k];
            mpz_neg(r[0],q);
            for(int i=0;i<N;i++)mpz_set_ui(x[i],0);
            for(int i=0;i<ninv;i++) {
                Entry *e=inv+i;
                if(mpz_sgn(r[e->col]))mpz_submul(x[e->row],r[e->col],e->a);
            }
            for(int i=0;i<N;i++)if(mpz_sgn(x[i])) {
                require(mpz_divisible_p(x[i],denominator),"nonintegral reconstruction");
                mpz_divexact(x[i],x[i],denominator);
            }
            require(mpz_cmp(x[index_j],q)==0,"normalization");
            accumulate(r,constant,x);
        }
        for(int i=1;i<=R;i++)if(mpz_sgn(r[i])) {
            fprintf(stderr,"nonzero residual (%d,%d,%d), row %d\n",s,j,k,i-1);
            exit(EXIT_FAILURE);
        }
    }
    for(int i=0;i<=R;i++)mpz_clear(r[i]);
}

int main(void) {
    read_matrices();
    for(int n=0;n<=DEG+EXTRA;n++) {
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic)
#endif
        for(int j=0;j<=n;j++)check_column(n,j);
        if(n%20==0) {
            printf("Verified all coefficients through total (s,b) degree %d.\n",n);
            fflush(stdout);
        }
    }
    printf("307 polynomial identities for 246 slots verified over Z at %d coefficient positions.\n",
            (DEG+EXTRA+1)*(DEG+EXTRA+2)/2*(DEG+EXTRA+1));
    return 0;
}
