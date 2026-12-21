\\ The driver supplies two coefficient vectors, a monic polynomial modulo p
\\ and three polynomials representing the quadratic coefficients.
verifyPair(a,b,f,q,p) = {
  my(F=Mod(1,p)*f, Q=Mod(1,p)*q, fac, hit=0, c, u, s, t, M, E, B, W, H, J);
  if(poldegree(F,x)!=106 || pollead(F,x)!=1 || poldegree(gcd(F,deriv(F,x)),x)!=0,
     error("side polynomial"));
  if(poldegree(gcd(F,x^2-100),x)!=0, error("singular scale"));
  fac=factormod(F,p);
  for(j=1,matsize(fac)[1],
    if(fac[j,2]!=1,error("multiplicity"));
    c=ffgen(fac[j,1],'c);
    if(subst(fac[j,1],x,c)!=0,error("factor root"));
    hit+=poldegree(fac[j,1],x);
    u=vector(3,k,subst(Q[k],x,c));
    s=100-c^2;
    t=100-x^2;
    \\ Unknowns are the two scalar coefficients, the two coefficients of
    \\ the shared linear form, and the scaled pure cubic coefficient.
    M=matconcat([[a[1],a[2],a[3],a[4],0,0]~,
                 [b[1],b[2],b[3],b[4],0,0]~,
                 [Q[1],Q[2],Q[3],0,30,-10]~,
                 [0,Q[1],Q[2],Q[3],0,30]~,
                 [0,0,0,0,u[1],u[2]]~]);
    E=matdet(matconcat([M,[300,-50,0,0,-s*Q[1],-s*Q[2]]~]))%F;
    B=matdet(matconcat([M,[0,0,0,0,300,50]~]))%F;
    W=matdet(matconcat([M,[30*u[1],30*u[2]-10*u[1],30*u[3]-10*u[2],-10*u[3],0,0]~]))%F;
    H=(t*(E^2+s*B^2)-W^2)%F;
    J=(H^2-4*s*t^2*E^2*B^2)%F;
    if(poldegree(gcd(F,J),x)!=0,error("compatible pair needs further work"));
  );
  if(hit!=106,error("incomplete factorization"));
  print("PAIR_OK ",p," ",hit^2);
}
