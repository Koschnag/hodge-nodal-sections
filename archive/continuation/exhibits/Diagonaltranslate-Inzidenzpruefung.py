"""Elimination for a torus intersection of two conics after changing signs 0 and 2."""
import sympy as sp
s,t,L,d,dp,c,cp,f,fp,h,hp,a,ap,gp,ip=sp.symbols('s t L d dp c cp f fp h hp a ap gp ip')
# In the incidence chart choose ap so s=-L(ap+t^2), and choose a so a+s^2=-L*t.
ap=-s/L-t**2
a=-L*t-s**2
e=dp*(a+s**2)-c*s**2
ep=d*(ap+t**2)-cp*t**2
g=L*(gp+fp*t**2)-f*s**2
i=L*(ip+hp*t**2)-h*s**2
q=[a+s+s**2,a-s+s**2,e+d*s+c*s**2,e-d*s+c*s**2,g+f*s**2,i+h*s**2]
qp=[ap+t+t**2,ap-t+t**2,ep+dp*t+cp*t**2,ep-dp*t+cp*t**2,gp+fp*t**2,ip+hp*t**2]
assert all(sp.cancel(x-k*L*y)==0 for x,k,y in zip(q,(-1,1,-1,1,1,1),qp))
u=sp.cancel((e-dp*a)/(dp-c));v=sp.cancel((ep-d*ap)/(d-cp))
assert sp.cancel(u-s**2)==sp.cancel(v-t**2)==0
B=g+f*u;Bp=gp+fp*v;C=i+h*u;Cp=ip+hp*v
assert sp.cancel(B*Cp-C*Bp)==0
assert sp.cancel(u*Bp**2-B**2*(ap+v)**2)==0
assert sp.cancel((a+u)**2*Bp**2-B**2*v)==0
assert sp.cancel(-B/Bp*(ap+v)-s)==sp.cancel(-(a+u)/(B/Bp)-t)==0
print("INCIDENCE_CHART_OK")
