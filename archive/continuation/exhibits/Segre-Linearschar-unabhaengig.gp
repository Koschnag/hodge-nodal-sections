\\ Independent PARI/GP check for the 36 finite affine Segre parameters of Notiz 8265.
\\ Operates in plane coordinates equal to the FIRST row, via the inverse full 6x6 matrix.
default(parisizemax,256000000);
mons(d)={my(v=List());for(i=0,d,for(j=0,d-i,listput(v,[i,j])));Vec(v)};
jacentry(i,j,m13,m8,g)={
  my(n=#m8, a=m13[i], b=m8[(j-1)%n+1], di=a[1]-b[1], dj=a[2]-b[2]);
  if(di<0 || dj<0 || di+dj>5, return(0));
  g[1+(j-1)\n][1+di,1+dj]
};
rankplane(a,b,h)={
  my(L=Mod(1,109)*[1,0,0,0,a,0;0,1,0,0,0,2;0,0,1,3,0,0;0,2,0,1,0,0;0,0,3,0,1,0;b,0,0,0,0,1]);
  my(x=L^(-1)*[u,v,w,h*u,h*v,h*w]~, f=sum(i=1,6,x[i]^6)-10*prod(i=1,6,x[i]));
  my(var=[u,v,w], der=vector(3,l,subst(deriv(f,var[l]),w,1)));
  my(g=vector(3,l,matrix(6,6,i,j,polcoef(polcoef(der[l],i-1,u),j-1,v))));
  my(m13=mons(13),m8=mons(8));
  matrank(matrix(#m13,3*#m8,i,j,jacentry(i,j,m13,m8,g)))
};
{
  my(rs=select(t->(949*(t^6+1)+160*t^3)%109==0,vector(109,i,i-1)),n=0,r,s);
  if(#rs!=6,error("root count"));
  for(i=1,#rs,for(j=1,#rs,
    r=rankplane(rs[i],rs[j],1);
    s=if(r==105,1,2);
    if(s==2 && rankplane(rs[i],rs[j],2)!=105,error("no smoothness certificate"));
    if(s!=1,print("second plane: ",[rs[i],rs[j]]," first rank ",r));
    n++;
  ));
  print("roots=",rs," certified_pairs=",n);
}
