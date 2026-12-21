From Coq Require Import setoid_ring.Ring.
Section UniversalChow.
  Context {K : Type}.
  Variables zero one : K.
  Variables add mul sub : K -> K -> K.
  Variable neg : K -> K.
  Hypothesis laws : ring_theory zero one add mul sub neg (@eq K).
  Add Ring coefficient_ring : laws.

  Local Infix "+" := add.
  Local Infix "*" := mul.
  Local Infix "-" := sub.

  Definition minor2 (a b c d : K) := a * d - b * c.

  Definition det3 (a b c d e f g h i : K) :=
    a * minor2 e f h i - b * minor2 d f g i + c * minor2 d e g h.

  Definition det4 (a b c d e f g h i j k l m n o p : K) :=
    a * det3 f g h j k l n o p - b * det3 e g h i k l m o p
      + c * det3 e f h i j l m n p - d * det3 e f g i j k m n o.

  Theorem quadratic_sylvester_chow (a b c d e f : K) :
    det4 a b c zero zero a b c d e f zero zero d e f =
      (a * f - c * d) * (a * f - c * d)
        - (a * e - b * d) * (b * f - c * e).
  Proof. unfold det4, det3, minor2. ring. Qed.

  Theorem reverse_ends_preserves_resultant (a b c d e f : K) :
    det4 c b a zero zero c b a f e d zero zero f e d =
    det4 a b c zero zero a b c d e f zero zero d e f.
  Proof. unfold det4, det3, minor2. ring. Qed.
End UniversalChow.

Print Assumptions quadratic_sylvester_chow.
Print Assumptions reverse_ends_preserves_resultant.
