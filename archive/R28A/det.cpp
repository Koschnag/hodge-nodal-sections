#include <gmpxx.h>
#include <fstream>
#include <iostream>
int main(){mpz_class a[10][10],prev=1; std::ifstream in("matrix.hex"); std::string t; for(int i=0;i<10;i++)for(int j=0;j<10;j++){in>>t;a[i][j].set_str(t,16);} int sign=1; for(int k=0;k<9;k++){int i=k;while(i<10&&a[i][k]==0)i++;if(i==10){std::ofstream("det.hex")<<0;return 0;}if(i!=k){for(int j=0;j<10;j++)std::swap(a[i][j],a[k][j]);sign=-sign;}for(int i=k+1;i<10;i++){for(int j=k+1;j<10;j++){mpz_class n=a[k][k]*a[i][j]-a[i][k]*a[k][j];if(!mpz_divisible_p(n.get_mpz_t(),prev.get_mpz_t()))return 2;mpz_divexact(a[i][j].get_mpz_t(),n.get_mpz_t(),prev.get_mpz_t());}a[i][k]=0;}prev=a[k][k];}mpz_class z=sign*a[9][9];std::ofstream("det.hex")<<z.get_str(16);}
