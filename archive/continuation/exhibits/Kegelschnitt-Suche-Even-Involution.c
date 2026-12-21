#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXP 64
static int p,sixth[MAXP],pair6[MAXP][MAXP][MAXP],prod2[MAXP][MAXP][MAXP];
static int mod(int a){a%=p;return a<0?a+p:a;}
static int pw(int x,int n){int a=1;for(;n;n>>=1,x=x*x%p)if(n&1)a=a*x%p;return a;}
static int checkrank(int v[6][3]){
 int J[13][18]={0},basis[13],work[13],mat[13][18];
 for(int i=0;i<6;i++){
  int derivative[11]={0};
  for(int choice=0;choice<2;choice++){
   memset(basis,0,sizeof basis);basis[0]=1;
   int t=0;
   for(int j=0;j<6;j++){
    if(i==j)continue;
    int k=choice?j:i;
    memset(work,0,sizeof work);
    for(int h=0;h<=2*t;h++)for(int l=0;l<=2;l++)work[h+l]=mod(work[h+l]+basis[h]*v[k][l]);
    memcpy(basis,work,sizeof basis);t++;
   }
   for(int h=0;h<=10;h++)derivative[h]=mod(derivative[h]+(choice?-10:6)*basis[h]);
  }
  for(int h=0;h<=10;h++)for(int l=0;l<3;l++)J[h+l][3*i+l]=derivative[h];
 }
 memcpy(mat,J,sizeof mat);
 int rank=0;
 for(int col=0;col<18&&rank<13;col++){
  int r=rank;while(r<13&&!mat[r][col])r++;if(r==13)continue;
  for(int j=col;j<18;j++){int b=mat[rank][j];mat[rank][j]=mat[r][j];mat[r][j]=b;}
  int inv=pw(mat[rank][col],p-2);
  for(int i=rank+1;i<13;i++){int b=mat[i][col]*inv%p;for(int j=col;j<18;j++)mat[i][j]=mod(mat[i][j]-b*mat[rank][j]);}
  rank++;
 }
 return rank;
}
static int distinct(int q[6][3]){
 for(int i=0;i<6;i++){
  if(!q[i][0]&&!q[i][1]&&!q[i][2])return 0;
  for(int j=0;j<i;j++){
   int same=1;for(int a=0;a<3;a++)for(int b=0;b<a;b++)if(mod(q[i][a]*q[j][b]-q[i][b]*q[j][a]))same=0;
   if(same)return 0;
  }
 }
 return 1;
}
int main(int argc,char**argv){
 if(argc!=2)return 2;p=atoi(argv[1]);if(p<7||p>=MAXP)return 2;
 for(int x=0;x<p;x++)sixth[x]=pw(x,6);
 for(int y=0;y<p;y++)for(int l=0;l<p;l++)for(int d=0;d<p;d++){
  int x=l*l%p,v=d*d%p*y%p;
  pair6[y][l][d]=mod(2*(pw(x,3)+15*(x*x%p)*v+15*x*(v*v%p)+pw(v,3)));
  prod2[y][l][d]=mod(x-v);
 }
 int hits[14]={0};
 for(int c=0;c<p;c++)for(int f=0;f<p;f++)for(int h=0;h<p;h++){
  if(mod(2+2*sixth[c]+sixth[f]+sixth[h]-10*(c*c%p)*f*h))continue;
  for(int a=0;a<p;a++)for(int e=0;e<p;e++)for(int g=0;g<p;g++)for(int i=0;i<p;i++){
   if(mod(2*sixth[a]+2*sixth[e]+sixth[g]+sixth[i]-10*(a*a%p)*(e*e%p)*g*i))continue;
   for(int d=1;d<=(p-1)/2;d++){
    int y=1;
    for(;y<=6;y++){
     int l1=(y+a)%p,l2=(c*y+e)%p,u=(f*y+g)%p,v=(h*y+i)%p;
     if(mod(pair6[y][l1][1]+pair6[y][l2][d]+sixth[u]+sixth[v]-10*(prod2[y][l1][1]*prod2[y][l2][d]%p)*u*v))break;
    }
    if(y==7){
     int q[6][3]={{a,1,1},{a,p-1,1},{e,d,c},{e,p-d,c},{g,0,f},{i,0,h}};
     if(!distinct(q))continue;
     int rank=checkrank(q);hits[rank]++;
     if(hits[rank]==1)printf("p %d rank %d q %d 1 1 ; %d -1 1 ; %d %d %d ; %d %d %d ; %d 0 %d ; %d 0 %d\n",p,rank,a,a,e,d,c,e,p-d,c,g,f,i,h);
     if(rank==13){fflush(stdout);return 0;}
    }
   }
  }
 }
 printf("p %d finished\n",p);return 0;
}
