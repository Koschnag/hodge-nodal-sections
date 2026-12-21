\\ Generic ordered Fano chart of the Dwork sextic at k=10. PARI/GP 2.17.2.
check() = {
  my(n='n, a=varhigher("a",n), b, z, d, m, eq, ci, num, pr, f, L, H, J);
  my(at3, mod71, split71, abar, ebar, kbar, lc, special, i);
  b=varhigher("b",a); z=varhigher("z",b);
  d=z*(z-1)*(z-n)*(z-a)*(z-b);
  m=vector(6,j,(-1)^(j-1)*polcoef(d,7-j,z)/binomial(6,j-1));
  eq=m[6]+sum(i=0,4,polcoef(d,i,z)*m[i+1]);
  ci=polcoef(d,0,z)+sum(i=0,4,polcoef(d,i,z)*m[i+2]);
  num=sum(i=0,4,m[i+1]*sum(l=i+1,5,polcoef(d,l,z)*z^(l-i-1)));
  pr=10^6*ci*subst(num,z,0)*subst(num,z,1)*subst(num,z,n)*subst(num,z,a)*subst(num,z,b)-polresultant(d,deriv(d,z),z);
  f=polresultant(eq,pr,b);
  L=3*a^2-(2*n+2)*a+3*n^2-2*n+3;
  if(poldegree(content(f),n)>0 || poldegree(pollead(eq,b)/L,a)>0,error("content or leading term"));
  if(poldegree(f%L,a)>=0,error("extraneous factor missing"));
  H=f/L; H=H/content(H); H=H/content(Vec(H));
  if(poldegree(H,a)!=40 || poldegree(H,n)!=40,error("bidegree"));
  if(poldegree(gcd(H,L),a)!=0,error("extra factor repeated"));
  abar=Mod(a,L); ebar=subst(eq,a,abar); kbar=subst(pr,a,abar);
  if(poldegree(ebar,b)!=1 || poldegree(kbar,b)!=10 || poldegree(gcd(ebar,kbar),b)!=0,error("generic finite extraneous solution"));
  lc=pollead(H,a); J=n^2-n+1;
  if(lc%J!=0 || (lc/J)%J==0,error("point at infinity not simple"));
  at3=subst(H,n,3); at3=at3/content(at3);
  if(poldegree(at3,a)!=40 || !polisirreducible(at3),error("Q irreducibility at n=3"));
  mod71=Mod(1,71)*at3;
  if(poldegree(mod71,a)!=40 || poldegree(gcd(mod71,deriv(mod71,a)),a)!=0,error("bad reduction"));
  split71=factormod(at3,71);
  if(matsize(split71)[1]!=8,error("degree pattern count"));
  for(i=1,8,if(poldegree(split71[i,1],a)!=5 || split71[i,2]!=1,error("degree pattern")));
  if(kronecker(-3,71)!=-1,error("quadratic prime"));
  print("RESULT: ordered main eliminant bidegree (40,40); extraneous generic gcd 1;");
  print("simple quadratic point at infinity; H(3,a) irreducible degree 40;");
  print("prime 71 inert in Q(sqrt(-3)); squarefree factors ",vector(8,i,poldegree(split71[i,1],a)));
  print("FANO_GLOBAL_OK");
}
iferr(check(),err,print("CHECK_FAILED ",err);quit(1));
