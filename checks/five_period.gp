\\ Independent finite check for Supplement K. Run from the repository root
\\ with gp -q -f checks/five_period.gp. The proof uses 60 digits.
workingdigits=68;
frob(j) = sum(r=0,120, prod(t=0,r-1, (j+1+6*t)/6)*sum(l=0,r, 5^(r-l)/((5*r+j-5*l)!*l!)))^6;
al=vector(5,i,frob(i-1)+O(5^workingdigits));
if(al[3]+1!=0 || vecmin(vector(5,i,valuation(al[i]*al[6-i]-1,5)))<60,error("Frobenius units"));
W(j,h) = sum(r=0,21, if(6*r+j>=h, 10^(6*r+j-h)/(6*r+j-h)!*prod(t=0,r-1, (j+1+6*t)/6)^6,0));
J=matrix(2,5,h,j,W(j-1,h-1)+O(5^workingdigits));
T=[1,0,0,0,25/al[1];0,1,0,-5/al[2],0;0,0,1,0,0];
system5=matconcat([T;J]);
if(valuation(matdet(system5),5)!=3,error("singular scaled system"));
vec=matinverseimage(system5, [0,0,1,0,0]~);
residues=[valuation(16*vec[1]*vec[5]-25,5),valuation(-16*vec[2]*vec[4]-5,5)];
if(vecmin(residues)<60,error("ratio check"),print("FIVE_PERIOD_5X5_OK ",residues));
quit()
