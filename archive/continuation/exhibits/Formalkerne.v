From Coq Require Import Reals Psatz Ring.
Open Scope R_scope.

Definition det3 (a b c d e f g h i : R) : R :=
  a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g).

Theorem hessian_characteristic : forall h t : R,
  det3 (30*h-t) (-6*h) (-6*h) (-6*h) (30*h-t) (-6*h)
       (-6*h) (-6*h) (30*h-t) = (36*h-t)^2 * (18*h-t).
Proof. intros. unfold det3. ring. Qed.

Theorem hessian_has_trivial_kernel : forall h x y z : R,
  h <> 0 ->
  30*h*x - 6*h*y - 6*h*z = 0 ->
  -6*h*x + 30*h*y - 6*h*z = 0 ->
  -6*h*x - 6*h*y + 30*h*z = 0 ->
  x = 0 /\ y = 0 /\ z = 0.
Proof.
  intros h x y z Hh Hx Hy Hz.
  assert (Hx0 : h*x=0) by nra.
  assert (Hy0 : h*y=0) by nra.
  assert (Hz0 : h*z=0) by nra.
  apply Rmult_integral in Hx0, Hy0, Hz0. tauto.
Qed.

Theorem trace_factor : forall A B s c t : R,
  B = s^2+(A+s)^2-2*c -> B = s^2+(A-s)^2 ->
  (1+s*t)*(1-(A+s)*t+c*t^2-(A+s)*s^2*t^3+s^4*t^4) =
  (1-s*t)^2*(1+s*t)*(1-(A-s)*t+s^2*t^2).
Proof. intros. assert (c=2*s*A) by nra. subst c. ring. Qed.

Print Assumptions hessian_characteristic.
Print Assumptions hessian_has_trivial_kernel.
Print Assumptions trace_factor.
