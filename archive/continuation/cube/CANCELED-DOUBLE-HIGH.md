# Both remaining canceled-double M=3 cube charts are empty

Adopt the exact reduction in checkpoint 78. In the canceled-double row
S=1, U=(u-v)(u-z)^2 and (u-w)K must be a square. Let b=w-v be nonzero.
Normalize x=(u-v)/b, C=(z-v)/b, V=v/b, B=1/b and Q=q/b^(2+h).
Then u/b=x+V, U/b³=x(x-C)^2. Write H0=H/b^h, J0=J/b^(3-h)
with J=(u³-1)/H, and write U0=x(x-C)^2. The normalized target is

    (x-1) [U0 p² - 4 Q³ J0],   p=U0 H0-3Q(x+V).

For W=(x-C)p its leading part is x(x-1) W². The first 2h
negative Laurent coefficients of x W sqrt(1-1/x) must vanish.
Indeed if the exact target is a square the polynomial square root is
its polynomial part, and the low-degree correction can first affect
degree -1-2h in the Laurent square root. These linear coefficient
constraints replace the large square-polynomial ideals of checkpoint 78.

## h=3, H=u³-1

Use T=B³; then H0=(x+V)³-T, J0=1. The reusable linear condition for
monic W of degree seven expresses its six coefficients of degrees
0–5 in terms of its degree-six coefficient. Substitution of
W=(x-C)[x(x-C)^2((x+V)³-T)-3Q(x+V)] makes the degree-four necessary
condition solve T and the degree-two condition solve Q. Both pivots
are constant. The remaining four conditions have a two-polynomial
Gröbner basis over Q in C,V. Reduction of the forced T yields zero.
But T=B³ cannot be zero since b is nonzero and finite.

## h=2, H=u²+u+1

Now H0=x²+Lx+K, L=2V+B and K=V²+BV+B². Put J=QV.
The four linear negative-coefficient conditions express the lower
coefficients of the monic degree-six W in terms of A=[x^5]W and
D=[x^4]W. At x=1 the target vanishes, so its unique candidate square
root must also vanish there. This yields D=-11A/4-39/8.

Let S0 be the polynomial part of x W sqrt(1-1/x) after imposing
these linear conditions. The x² and constant coefficients of
S0²-x(x-1)W² give, respectively,

    Q³=(4A+13)/16777216,   Q³(3V-L)=(A+3)²/4194304.

The degree-five, four, two and one coefficients of
W=(x-C)[x(x-C)^2(x²+Lx+K)-3Qx-3J] solve L,K,Q,J, with constant
pivots. Enforce the remaining degree-three and zero equations,
the two displayed coefficients (clearing J/Q), and
(K-L²)Q²+3LJQ-3J²=0. The resulting Gröbner basis in C,A forces
(A+7/2)³=0 and then C=1/2. Substitution gives
L=-2, K=1, Q=-1/256 and J=1/256, so V=J/Q=-1 and B=L-2V=0.
Again this contradicts B=1/b.

Both exact obstructions hold before imposing descent to a canonical
field. Thus all four canceled-double charts and all four triple
charts of checkpoint 78 are now excluded. Only the retained-double
row can remain in the M=3 cube-norm case. The results do not treat
other total pole orders or noncube sectors.
