\\ Exact calculation on the open Fano chart; k=10 and fourth mark nu=3.
verify() = {
  t='t; s=varhigher("s",t); z=varhigher("z",s);
  d=z*(z-1)*(z-3)*(z^2-s*z+t);
  mom=vector(6,j,(-1)^(j-1)*polcoef(d,7-j,z)/binomial(6,j-1));
  eq=mom[6]+sum(i=0,4,polcoef(d,i,z)*mom[i+1]);
  wi=polcoef(d,0,z)+sum(i=0,4,polcoef(d,i,z)*mom[i+2]);
  num=sum(i=0,4,mom[i+1]*sum(l=i+1,5,polcoef(d,l,z)*z^(l-i-1)));
  pr=10^6*wi*polresultant(d,num,z)-polresultant(d,deriv(d,z),z);
  f=polresultant(eq,pr,s); f=f/content(f);
  if(pollead(f,t)<0,f=-f);
  if(poldegree(f,t)!=20 || !polisirreducible(f),error("expected irreducible degree twenty"));
  r=pr%eq; if(poldegree(r,s)!=1,error("remainder is not linear"));
  ts=Mod(t,f); ss=Mod(-polcoef(r,0,s),f)/Mod(polcoef(r,1,s),f);
  aa=Mod(z,z^2-ss*z+ts); mark=[0,1,3,aa,ss-aa];
  uu=varhigher("U",z); binform=prod(j=1,5,uu-mark[j]);
  weights=matsolve(matrix(5,5,i,j,mark[j]^(i-1)),vector(5,i,(-1)^(i-1)*polcoef(binform,7-i,uu)/binomial(6,i-1))~);
  wlast=polcoef(binform,0,uu)-sum(j=1,5,weights[j]*mark[j]^6);
  if(binform!=sum(j=1,5,weights[j]*(uu-mark[j])^6)+wlast,error("binform sextic failed"));
  if(10^6*wlast*prod(j=1,5,weights[j])!=1,error("weights failed"));
  if(subst(subst(eq,s,ss),t,ts)!=0,error("apolar equation failed"));
  normdisc=norm(ss^2-4*ts);
  print("degree=",poldegree(f,t)," irreducible=",polisirreducible(f)," norm_discriminant_square=",issquare(normdisc));
  ordpol=polresultant(f,z^2-lift(ss)*z+t,t);
  if(poldegree(ordpol,z)!=40 || !polisirreducible(ordpol),error("ordered roots do not have degree forty"));
  print("ordered_degree=40; weights6_ok=1; binary_coefficients_ok=1");
  print("positive_leading_coefficients_descending=",Vec(f));
  print("FANO_QQBAR_OK");
}
iferr(verify(),err,print("CHECK_FAILED ",err);quit(1));
