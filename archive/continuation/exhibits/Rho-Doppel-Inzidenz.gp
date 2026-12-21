\\ gp -q -f. Four functions in the rank-one chart of the marked translate.
b=ffgen(Mod(1,17)*('v^2-3),'b); zz=9+2*b; if(zz^3!=-b^0,error("root"));
base=b^0*[9,2,2,1,12,3,15,6]; vel=b^0*[8,8,1,6,13,7,16,13];
uvw(P,R,H)={my(disc=P[5]*P[8]-P[6]*P[7],aa=(P[8]*R-P[6]*H)/disc,cc=(P[5]*H-P[7]*R)/disc);return([aa,cc,P[1]*aa+cc,P[2]*aa+P[4]*cc]);};
lk(P,V,R,H)={my(A=uvw(P,R,H),B=uvw(V,zz*R,H),y=((1+zz)*A[3]-2*zz*B[3])/(1-zz),t=(2*A[3]-(1+zz)*B[3])/(1-zz));return([A[4]+P[3]*y-(B[4]+V[3]*t)/zz,A[4]-P[3]*y-zz*(B[4]-V[3]*t),y^2-A[1]*A[2],t^2-B[1]*B[2]]);};
conds(P,V)={my(ab=lk(P,V,1,0),cd=lk(P,V,0,1),r=-cd[1]/ab[1],f=lk(P,V,r,1));return([ab[1]*cd[2]-ab[2]*cd[1],f[3],f[4],r]);};
p0=conds(base,base);if(p0[1]!=0||p0[2]!=0||p0[3]!=0||p0[4]!=4+6*b,error("mark"));
var='s+O('s^2); lcol=conds(base+var*vel,base);rcol=conds(base,base+var*vel);
J=matrix(3,2,i,j,polcoef(if(j==1,lcol[i],rcol[i]),1,'s));
dt12=matdet(matrix(2,2,i,j,J[i,j]));dt13=matdet(matrix(2,2,i,j,J[2*i-1,j]));dt23=matdet(matrix(2,2,i,j,J[i+1,j]));
if(dt12!=15+5*b||dt13!=14+15*b||dt23!=8,error("minors"));
print("RANK_ONE_INCIDENCE_OK ",p0[4]," minors ",[dt12,dt13,dt23]);
