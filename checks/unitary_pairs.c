/* Supplement Q. Orthogonal column pairs over F_25, u^2=2.
   Compile with cc -std=c17 -O3 -Wall -Wextra -Werror.
   Each field element x+y*u is stored as x+5*y, with digits 0 through 4.
   A,M,N,I,C are addition, multiplication, negation, inverse, conjugation. */
#ifdef NDEBUG
#error Run the check with assertions enabled
#endif
#include <assert.h>
#include <stdio.h>
typedef unsigned char F;
static F A[25][25], M[25][25], N[25], I[25], C[25], norm[25], repr[5];
#define add(a,b) A[a][b]
#define mul(a,b) M[a][b]
#define sub(a,b) A[a][N[b]]
#define sq(a) M[a][a]
static void init(void){
    for(int x=0;x<25;x++){
        int a=x%5,b=x/5;
        C[x]=a+5*((5-b)%5);
        for(int y=0;y<25;y++){
            int c=y%5,d=y/5;
            A[x][y]=(a+c)%5+5*((b+d)%5);
            M[x][y]=(a*c+2*b*d)%5+5*((a*d+b*c)%5);
            if(A[x][y]==0)N[x]=y;
            if(M[x][y]==1)I[x]=y;
        }
    }
    for(int x=0;x<25;x++){
        norm[x]=mul(x,C[x]);
        if(!repr[norm[x]])repr[norm[x]]=x;
        assert(mul(sq(sq(x)),x)==C[x] && norm[x]<5);
        assert(!x || mul(I[x],x)==1);
    }
}
static F a[6],b[6];
static long long counts[7][7][7],total[7],valid[7];
/* Test the form D-lambda H on the Hermitian orthogonal complement.
   Solve for z_p,z_q by Cramer's rule. P[i],Q[i] are the pivot
   coordinates for the free coordinate vector e_i. 25 means any phase. */
static int good(void){
    int p=5,q=0;
    while(q<5 && mul(a[p],b[q])==mul(a[q],b[p]))q++;
    assert(q<5);
    F deti=I[sub(mul(C[a[p]],C[b[q]]),mul(C[a[q]],C[b[p]]))];
    F P[6]={0},Q[6]={0},D[6],H[6][6]={0};
    for(int i=0;i<6;i++){
        P[i]=mul(deti,sub(mul(C[b[i]],C[a[q]]),mul(C[a[i]],C[b[q]])));
        Q[i]=mul(deti,sub(mul(C[a[i]],C[b[p]]),mul(C[b[i]],C[a[p]])));
        D[i]=mul(3,sq(mul(a[i],b[i])));
    }
    /* H_ij is the s^2 t^2 coefficient from the other four rows. */
    for(int i=0;i<6;i++)for(int j=0;j<i;j++){
        F v[5]={1};
        int k=0;
        for(int l=0;l<6;l++)if(l!=i && l!=j){
            k++;
            for(int t=k;t>0;t--)v[t]=add(mul(a[l],v[t]),mul(b[l],v[t-1]));
            v[0]=mul(a[l],v[0]);
        }
        H[i][j]=H[j][i]=v[2];
    }
    /* Diagonal and cross entries in the four-dimensional restriction. */
    F lambda=0;
    for(int i=0;i<5;i++)if(i!=q){
        for(int j=0;j<=i;j++)if(j!=q){
            F d=add(i==j?D[i]:0,add(mul(D[p],mul(P[i],P[j])),mul(D[q],mul(Q[i],Q[j]))));
            F e=add(H[i][j],add(
                    add(mul(P[i],H[p][j]),mul(Q[i],H[q][j])),
                    add(mul(P[j],H[p][i]),mul(Q[j],H[q][i]))));
            e=add(e,mul(H[p][q],add(mul(P[i],Q[j]),mul(P[j],Q[i]))));
            if(e){
                F r=mul(d,I[e]);
                if(norm[r]!=1 || (lambda && lambda!=r))return 0;
                lambda=r;
            }else if(d)return 0;
        }
    }
    return lambda?lambda:25;
}
/* Normalize b only in rows where a vanishes. Within equal a entries
   sort the b entries by digit encoding. Orthogonality fixes b[5]. */
static void enum_b(int pos,F dot,int n,int sa,int sb,int joint){
    if(sb>sa)return;
    if(pos==5){
        b[5]=mul(N[dot],I[C[a[5]]]);
        if(a[4]==a[5] && b[4]>b[5])return;
        if((n+norm[b[5]])%5!=1)return;
        if(b[5]){sb++;joint++;}
        if(sb>sa)return;
        total[sa]++;
        int ok=good();
        if(ok){
            assert(ok==25);
            assert((sa<=3 && (joint==0 || (joint==sa && sb==sa))) ||
                   (sa>=4 && sa<=5 && sb==1 && joint==0));
            counts[sa][sb][joint]++;valid[sa]++;
        }
        return;
    }
    int start=(pos>0 && a[pos-1]==a[pos])?b[pos-1]:0;
    for(int j=start;j<25;j++){
        if(!a[pos] && repr[norm[j]]!=j)continue;
        b[pos]=j;
        enum_b(pos+1,add(dot,mul(j,C[a[pos]])),n+norm[j],sa,sb+(j!=0),joint+(j&&a[pos]));
    }
}
/* Sort the first column by norm. Each nonzero entry is reduced
   to one chosen representative of its norm by a row phase. */
static void enum_a(int pos,int n,int last,int sa){
    if(pos==6){
        if(n%5==1)enum_b(0,0,0,sa,0,0);
        return;
    }
    for(int i=last;i<=4;i++){
        a[pos]=repr[i];enum_a(pos+1,n+i,i,sa+(i!=0));
    }
}
int main(void){
    const long long totals[]={0,1,15,426,12051,253977,2574972};
    const long long survivors[]={0,1,11,55,7,11,0};
    init();
    enum_a(0,0,0,0);
    for(int i=1;i<=6;i++){
        assert(total[i]==totals[i] && valid[i]==survivors[i]);
        printf("%d %lld %lld\n",i,total[i],valid[i]);
        for(int j=1;j<=6;j++)for(int k=0;k<=6;k++)if(counts[i][j][k])
            printf("   %d %d %d: %lld\n",i,j,k,counts[i][j][k]);
    }
    puts("Unitary column-pair obstruction verified.");
    return 0;
}
