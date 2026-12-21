\\ gp -q -f. Fourfold intersection and full Jacobian in F_(17^2).
bb=ffgen(Mod(1,17)*('v^2-3),'b); unitb=bb^0; if(bb^2!=3*unitb,error("extension"));
rz=9+2*bb; if(rz^3!=-unitb || rz^6!=unitb,error("sixth root"));
dg=[unitb,rz,1/rz,rz,1/rz,unitb]; if(prod(j=1,6,dg[j])!=unitb,error("group"));
seed=unitb*[9,2,2,1,12,3,15,6]; ss=5+7*bb; tt=5-7*bb;
base=concat(concat(seed,[ss]),concat(seed,[tt]));
quad(u,s)=[u[1]+s+s^2,u[1]-s+s^2,u[2]+u[3]*s+u[4]*s^2,u[2]-u[3]*s+u[4]*s^2,u[5]+u[6]*s^2,u[7]+u[8]*s^2];
eqfour(Q)=sum(j=1,6,Q[j]^6)-10*prod(j=1,6,Q[j]);
idxs=[2,3,4,6];
syseq(W)={my(U=vector(8,j,W[j]),V=vector(8,j,W[9+j]),P=quad(U,W[9]),Q=quad(V,W[18]));return(concat(concat(vector(7,j,eqfour(quad(U,j-1))),vector(7,j,eqfour(quad(V,j-1)))),vector(4,j,P[idxs[j]]*Q[1]-dg[idxs[j]]*Q[idxs[j]]*P[1])));};
if(syseq(base)!=vector(18),error("equations"));
pts=quad(seed,ss); ptt=quad(seed,tt); xn=pts/pts[1]; yn=ptt/ptt[1];
if(xn!=vector(6,j,yn[j]*dg[j]) || prod(j=1,6,xn[j])==0,error("intersection"));
fx=6*xn[5]^5-10*prod(j=1,4,xn[j])*xn[6]; if(fx!=12+16*bb,error("etale X chart"));
jcol=vector(18,j,syseq(base+vector(18,n,if(n==j,'E,0))));
full=matrix(18,18,i,j,polcoef(jcol[j][i],1,'E));
dj=matdet(full);if(dj!=12*bb+9,error("full Jacobian value"));print("INTERSECTION_18_OK det=",dj," missing_partial=",fx," point=",xn);

\\ Check every projective equality and both conic polynomials a second digit higher.
bt=Mod(Mod(1,289)*'v,'v^2-3); un=bt^0; zz=145+19*bt;
if(zz^3!=-un || zz^6!=un,error("lifted root"));
liftvec(w)=[264+68*w,53+68*w,70+153*w,239+51*w,63+255*w,190+204*w,202+136*w,142+255*w];
onepar=liftvec(bt); twopar=liftvec(-bt); dg2=[un,zz,1/zz,zz,1/zz,un];
if(sum(j=1,7,eqfour(quad(onepar,j-1))!=0 || eqfour(quad(twopar,j-1))!=0),error("conic mod 289"));
p289=quad(onepar,73+24*bt);q289=quad(twopar,73-24*bt);
if(sum(j=1,6,p289[j]*q289[1]!=dg2[j]*q289[j]*p289[1]),error("six coordinates mod 289"));
if(onepar[3]-twopar[3]!=17*bt || onepar[3]-twopar[3]==0,error("conics distinct"));
print("INTERSECTION_289_OK");
