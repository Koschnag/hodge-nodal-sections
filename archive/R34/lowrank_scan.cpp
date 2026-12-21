#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <chrono>
using namespace std;
int p;
int md(long long x){int a=x%p;return a<0?a+p:a;}
int inv(int a){for(int i=1;i<p;i++)if(md(a*i)==1)return i;abort();}
struct Form{int b,d;array<int,11> pow;};
array<int,11> power5(int b,int d){array<int,11>a{};a[0]=1;int degree=0;for(int k=0;k<5;k++){array<int,11>n{};for(int j=0;j<=degree;j++){n[j]=md(n[j]+a[j]);n[j+1]=md(n[j+1]+a[j]*b);n[j+2]=md(n[j+2]+a[j]*d);}a=n;degree+=2;}return a;}
int res(const Form&a,const Form&b){int A=md(b.b-a.b),B=md(b.d-a.d);return md(B*B-a.b*A*B+a.d*A*A);}
int rref(int a[10][5],int nc,vector<int>&piv){int rr=0;for(int j=0;j<nc;j++){int k=rr;while(k<10&&!a[k][j])k++;if(k==10)continue;for(int l=0;l<nc;l++)swap(a[k][l],a[rr][l]);int v=inv(a[rr][j]);for(int l=j;l<nc;l++)a[rr][l]=md(a[rr][l]*v);for(int i=0;i<10;i++)if(i!=rr&&a[i][j]){int t=a[i][j];for(int l=j;l<nc;l++)a[i][l]=md(a[i][l]-t*a[rr][l]);}piv.push_back(j);rr++;}return rr;}
int main(int argc,char**argv){p=argc>1?atoi(argv[1]):11;auto st=chrono::steady_clock::now();vector<Form> all;for(int b=0;b<p;b++)for(int d=1;d<p;d++)if(md(b*b-4*d))all.push_back({b,d,power5(b,d)});long long raw=0,open=0,puredependent=0,rank3=0,full5=0,supp4=0,others=0,purefull5=0,puresupp4=0;cout<<"{\"prime\":"<<p<<",\"points\":[";bool first=true;
for(int ell=2;ell<p;ell++){Form f2{md(-1-ell),ell,power5(md(-1-ell),ell)};vector<Form>pool;for(auto f:all)if(res(f2,f))pool.push_back(f);for(int i=0;i<(int)pool.size();i++)for(int j=i+1;j<(int)pool.size();j++)for(int k=j+1;k<(int)pool.size();k++){raw++;auto f3=pool[i],f4=pool[j],f5=pool[k];if(!res(f3,f4)||!res(f3,f5)||!res(f4,f5))continue;if(f3.d==ell&&f4.d==ell&&f5.d==ell)continue;open++;array<Form,4>fs{f2,f3,f4,f5};int a[10][5]{};for(int row=0,r=0;row<11;row++)if(row!=5){for(int col=0;col<4;col++)a[r][col]=fs[col].pow[row];r++;}vector<int>piv;int rank=rref(a,4,piv);if(rank==4)continue;puredependent++;if(rank!=3){others++;continue;}int free=0;while(find(piv.begin(),piv.end(),free)!=piv.end())free++;array<int,5>rel{};rel[free+1]=1;for(int r=0;r<3;r++)rel[piv[r]+1]=md(-a[r][free]);for(int c=0;c<4;c++)rel[0]=md(rel[0]-fs[c].pow[5]*rel[c+1]);int support=0;for(auto z:rel)if(z)support++;if(support==5)purefull5++;if(support==4)puresupp4++;
array<int,11>prod{};prod[1]=1;int deg=2;for(auto f:fs){array<int,11>n{};for(int t=0;t<=deg;t++){n[t]=md(n[t]+prod[t]);n[t+1]=md(n[t+1]+prod[t]*f.b);n[t+2]=md(n[t+2]+prod[t]*f.d);}prod=n;deg+=2;}
int bb[10][5]{};for(int row=0,r=0;row<11;row++)if(row!=5){for(int c=0;c<4;c++)bb[r][c]=fs[c].pow[row];bb[r][4]=md(-prod[row]);r++;}piv.clear();bool product=rref(bb,5,piv)==3;if(product){rank3++;if(support==5)full5++;else if(support==4)supp4++;else others++;}
if(!first)cout<<",";first=false;cout<<"{\"ell\":"<<ell<<",\"tail\":[[1,"<<f3.b<<","<<f3.d<<"],[1,"<<f4.b<<","<<f4.d<<"],[1,"<<f5.b<<","<<f5.d<<"]],\"pure_relation\":[";for(int c=0;c<5;c++){if(c)cout<<",";cout<<rel[c];}cout<<"],\"support\":"<<support<<",\"product_in_span\":"<<(product?"true":"false")<<"}";
}cerr<<"p="<<p<<" ell="<<ell<<" open="<<open<<" rank3="<<rank3<<" full5="<<full5<<endl;}
cout<<"],\"counts\":{\"raw_triples\":"<<raw<<",\"open_shapes\":"<<open<<",\"pure_power_dependent\":"<<puredependent<<",\"pure_fullsupport5\":"<<purefull5<<",\"pure_support4\":"<<puresupp4<<",\"rank3_product_shapes\":"<<rank3<<",\"support4\":"<<supp4<<",\"support5\":"<<full5<<",\"other\":"<<others<<"},\"seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-st).count()<<"}"<<endl;
}
