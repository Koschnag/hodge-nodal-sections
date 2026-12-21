#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#ifndef PRIME
#define PRIME 7
#endif
#define SIZE 13

typedef struct { int a[SIZE]; int degree; } Poly;

static int mod(int a) {
    int r=a%PRIME;
    return r<0 ? r+PRIME : r;
}
static Poly poly(int a, int b, int c, int d) {
    Poly r={{a,b,c,d}, d ? 3 : c ? 2 : b ? 1 : 0};
    return r;
}
static Poly product(Poly a, Poly b) {
    Poly r={.degree=a.degree+b.degree};
    for(int i=0;i<=a.degree;i++)
        for(int j=0;j<=b.degree;j++)
            r.a[i+j]+=a.a[i]*b.a[j];
    for(int i=0;i<=r.degree;i++) r.a[i]=mod(r.a[i]);
    return r;
}
static void add(Poly* a, Poly b, int scale) {
    for(int i=0;i<=b.degree;i++) a->a[i]=mod(a->a[i]+scale*b.a[i]);
    if(a->degree<b.degree) a->degree=b.degree;
}
static int det3(Poly a, Poly b, Poly c) {
    return mod(a.a[0]*(b.a[1]*c.a[2]-b.a[2]*c.a[1])
              -a.a[1]*(b.a[0]*c.a[2]-b.a[2]*c.a[0])
              +a.a[2]*(b.a[0]*c.a[1]-b.a[1]*c.a[0]));
}
static int discr(Poly f) {
    int a=f.a[3],b=f.a[2],c=f.a[1],d=f.a[0];
    return mod(b*b*c*c-4*a*c*c*c-4*b*b*b*d-27*a*a*d*d+18*a*b*c*d);
}
int main(int argc, char **argv) {
    if(argc!=2) return 2;
    int lambda=atoi(argv[1]);
    if(lambda<=0 || lambda>=PRIME) return 2;
    int inv[PRIME]={0};
    for(int a=1;a<PRIME;a++)
        for(int b=1;b<PRIME;b++) if(mod(a*b)==1) inv[a]=b;
    Poly x2=poly(0,0,1,0),x4=product(x2,x2);
    uint64_t count=0, passing=0;
    for(int n=1;n<PRIME;n++){
        Poly N=poly(1,n,0,0), N2=product(N,N), N4=product(N2,N2);
        Poly M2N2=product(x2,N2);
        for(int p0=0;p0<PRIME;p0++) for(int p1=0;p1<PRIME;p1++){
            Poly P=poly(p0,p1,1,0), P2=product(P,P), P3=product(P2,P), P5=product(P2,P3);
            Poly Ap=product(P,x4), Bp=product(P3,x2), PN2=product(P2,N2);
            for(int r0=0;r0<PRIME;r0++) for(int r1=0;r1<PRIME;r1++) for(int r2=0;r2<PRIME;r2++){
                Poly R=poly(r0,r1,r2,0),R2=product(R,R),R3=product(R2,R),R5=product(R2,R3);
                Poly A=poly(0,0,0,0), B=poly(0,0,0,0), C=poly(0,0,0,0);
                add(&A,Ap,10);add(&A,product(R,N4),10);
                add(&B,Bp,20);add(&B,product(R3,N2),20);
                add(&C,P5,2);add(&C,R5,2);
                Poly Bmul=PN2;
                add(&Bmul,product(R2,x2),1);
                Poly Cmul=product(P2,R2);
                int u2=mod(10*(1+r2*N4.a[4])*inv[mod(lambda*N2.a[2])]);
                for(int u1=0;u1<PRIME;u1++){
                    int a5=mod(A.a[5]-lambda*(u1*M2N2.a[4]+u2*M2N2.a[3]));
                    int b8=mod(B.a[8]+lambda*u2*Bmul.a[6]);
                    if(!a5||!b8) continue;
                    int h3=mod(-b8*inv[a5]);
                    for(int u0=0;u0<PRIME;u0++){
                        Poly U=poly(u0,u1,u2,0);
                        if(!det3(P,R,U)) continue;
                        count++;
                        Poly ap=A,bp=B,cp=C;
                        add(&ap,product(U,M2N2),-lambda);
                        add(&bp,product(U,Bmul),lambda);
                        Poly U2=product(U,U);
                        add(&cp,product(product(U2,U2),U),1);
                        add(&cp,product(U,Cmul),-lambda);
                        int h2=mod((ap.a[4]*h3*h3+bp.a[7]*h3+cp.a[10])*inv[b8]);
                        int h1=mod((ap.a[3]*h3*h3+2*ap.a[4]*h3*h2+ap.a[5]*h2*h2
                                   +bp.a[6]*h3+bp.a[7]*h2+cp.a[9])*inv[b8]);
                        int h0=mod((ap.a[2]*h3*h3+2*ap.a[3]*h3*h2+ap.a[4]*(h2*h2+2*h3*h1)
                                   +2*ap.a[5]*h2*h1+bp.a[5]*h3+bp.a[6]*h2+bp.a[7]*h1+cp.a[8])*inv[b8]);
                        if(mod(ap.a[0]*h0*h0+bp.a[0]*h0+cp.a[0])) continue;
                        int d=discr(poly(h0,h1,h2,h3));
                        if(!d) continue;
                        Poly f=poly(h0,h1,h2,h3);
                        add(&cp,product(ap,product(f,f)),1);
                        add(&cp,product(bp,f),1);
                        int bad=0;
                        for(int i=0;i<SIZE;i++) bad|=cp.a[i];
                        if(bad) continue;
                        int c4=mod(h2*h2-3*h3*h1);
                        int j=mod(256*c4*c4*c4*inv[mod(d*h3*h3)]);
                        passing++;
                        printf("point %d %d %d %d %d %d %d %d j=%d\n",p0,p1,r0,r1,r2,u0,u1,n,j);
                    }
                }
            }
        }
    }
    printf("p=%d lambda=%d checked=%llu solutions=%llu\n",PRIME,lambda,(unsigned long long)count,(unsigned long long)passing);
}
