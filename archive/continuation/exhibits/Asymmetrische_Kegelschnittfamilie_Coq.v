From Coq Require Import ZArith List Bool.
Import ListNotations.
Open Scope Z_scope.
Definition poly := list Z.
Fixpoint plus (v w:poly):poly :=
 match v,w with | [],_ => w | _,[] => v | x::xs,y::ys => (x+y)::plus xs ys end.
Definition times_scalar (c:Z) (v:poly):poly:=map (Z.mul c) v.
Fixpoint times (v w:poly):poly :=
 match v with | []=> [] | x::xs=>plus (times_scalar x w) (0::times xs w) end.
Definition power6 (v:poly) :poly:=fold_right times [1] [v;v;v;v;v;v].
Definition power5 (v:poly) :poly:=fold_right times [1] [v;v;v;v;v].
Definition forms (a e d c g f i h:Z):list poly:=
 [[a;1;1];[a;-1;1];[e;d;c];[e;-d;c];[g;0;f];[i;0;h]].
Definition seed:=forms 9 2 2 1 12 3 15 6.
Definition lift:=forms 9 28698 11273 31910 66227 20522 18188 23823.
Definition residual (q:list poly):poly:=
 plus (fold_right plus [] (map power6 q)) (times_scalar (-10) (fold_right times [1] q)).
Definition zero_mod (m:Z)(v:poly):bool:=forallb (fun x=>Z.eqb (x mod m) 0) v.
Example seed_identity : zero_mod 17 (residual seed)=true.
Proof. vm_compute. reflexivity. Qed.
Example lifted_identity : zero_mod 83521 (residual lift)=true.
Proof. vm_compute. reflexivity. Qed.
Definition di (n:nat):poly:=
 plus (times_scalar 6 (power5 (nth n seed [])))
      (times_scalar (-10) (fold_right times [1] (firstn n seed++skipn (S n) seed))).
Definition D:=map di (seq 0 6).
Definition Jcols:=flat_map (fun v:poly=>[v;0::v;0::0::v]) D.
Definition derivative (c r:nat):Z:=nth r (nth c Jcols []) 0.
Definition col_restricted:list poly :=
 [plus (di 2) (di 3); 0::plus (di 2) (times_scalar (-1) (di 3));
  0::0::plus (di 2) (di 3);di 4;0::0::di 4;di 5;0::0::di 5].
Definition small_derivative (c r:nat):Z := nth (2*r)%nat (nth c col_restricted []) 0.
Definition inv13:list (list Z):=[[3;16;11;15;1;7;8;11;1;1;10;8;10];
[13;6;10;11;8;2;10;8;0;9;5;4;7];
[6;8;16;10;0;12;14;10;15;15;8;15;0];
[3;1;11;2;1;10;8;6;1;16;10;9;10];
[4;6;7;11;9;2;7;8;0;9;12;4;10];
[6;9;16;7;0;5;14;7;15;2;8;2;0];
[4;13;15;2;9;14;1;6;2;14;7;2;11];
[6;13;13;3;11;5;9;16;11;14;8;8;8];
[11;8;1;11;0;2;3;3;2;3;9;10;2];
[4;4;15;15;9;3;1;11;2;3;7;15;11];
[11;13;4;3;6;5;8;16;6;14;9;8;9];
[11;9;1;6;0;15;3;14;2;14;9;7;2];
[8;0;9;0;15;0;10;0;2;0;8;0;13]].
Definition inv7:list (list Z):=[[5;15;1;1;15;11;14];
[0;11;15;16;11;16;0];
[6;8;1;15;4;7;4];
[11;8;15;0;12;14;8];
[3;10;4;11;6;0;8];
[3;7;12;2;4;3;5];
[3;2;5;12;12;16;10]].
Definition check_right_inverse (n:nat)(jac:nat->nat->Z)(inv:list(list Z)):bool:=
 forallb (fun r=>forallb (fun c=>
  Z.eqb ((fold_left Z.add (map (fun j=>jac j r * nth c (nth j inv []) 0) (seq 0 n)) 0) mod 17)
        (if Nat.eqb r c then 1 else 0)) (seq 0 n)) (seq 0 n).
Example full_right_inverse : check_right_inverse 13 derivative inv13=true.
Proof. vm_compute. reflexivity. Qed.
Example fixed_parameter_right_inverse : check_right_inverse 7 small_derivative inv7=true.
Proof. vm_compute. reflexivity. Qed.
Print Assumptions seed_identity.
Print Assumptions lifted_identity.
Print Assumptions full_right_inverse.
Print Assumptions fixed_parameter_right_inverse.
