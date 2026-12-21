\\ Independent exact test for the Chow resultant and the two affine basepoint branches.
ch(A,B,C,D,E,F)=(A*F-C*D)^2-(A*E-B*D)*(B*F-C*E);
s='s; R=polresultant('aa+'bb*s+'cc*s^2,'dd+'ee*s+'ff*s^2,s);
if(R!=ch(aa,bb,cc,dd,ee,ff),error("resultant identity"));
if(R!=ch('k*cc,bb,aa/k,k*ff,ee,dd/k),error("endpoint exchange"));
if(ch(0,bb,0,dd,0,ff)!=bb^2*dd*ff || ch(aa,0,cc,dd,0,ff)!=(aa*ff-cc*dd)^2,error("test hyperplanes"));
G=(1+s)^6+(1-s)^6+(c+d*s)^6+(c-d*s)^6+f^6+h^6-10*(1-s^2)*(c^2-d^2*s^2)*f*h;
if(polcoef(G,6,s)!=2*(1+d^6) || polcoef(G,4,s)!=30*(1+c^2*d^4)-10*d^2*f*h || polcoef(G,2,s)!=30*(1+c^4*d^2)+10*(c^2+d^2)*f*h,error("coefficients"));
if(polcoef(G,0,s)!=2+2*c^6+f^6+h^6-10*c^2*f*h,error("constant"));
elim=polresultant(3*(1-x)-d^2*w,3*(1-x^2)+(x+1)*d^2*w,w);
if(elim!=-6*d^2*(1-x^2),error("branch elimination",elim));
if(poldisc('y^2+64*y+6^6,y)!=-182528,error("distinct nonzero roots"));
print("CHOW_BOUNDARY_PASS 12+144 affine candidates; no component-membership claim");quit
