# Vier aktive Koordinaten · Die erste notwendige Gleichung

Der neue Forschungszweig untersucht Hyperebenen, deren Gleichung vier Koordinaten \(a,b,c,d\) verwendet. Auf der Dwork-Sextik setze \(S=a^6+b^6+c^6+d^6,\ B=abcd,\ w=ef\), wobei \(e,f\) die freien Koordinaten sind. Bei einem singulären Punkt im Torus \(Bef\ne0\) erzwingen die zwei freien Ableitungen \(e^6=f^6=(5/3)Bw\). Mit der Gleichung der Sextik folgt \(S=(20/3)Bw\).

Aus \(w^6=e^6f^6=(25/9)B^2w^2\) ergibt sich durch Kürzen \(9w^4=25B^2\). Über \(\mathbf C\) muss \(w^2=(5/3)B\) oder \(w^2=-(5/3)B\) gelten. Damit liegt die Basis des kritischen Punkts in der Vereinigung der zwei Flächen
\[
                        27S^2=+2000B^3
               \qquad\text{oder}\qquad
                        27S^2=-2000B^3 .
\]
Die Vorrechnung lieferte diese beiden Vorzeichen und Konstanten. Die Herleitung wurde nachgerechnet. Das folgende Zertifikat für das Produkt der beiden Faktoren hat Lean 4.31.0 im Kern über einem beliebigen kommutativen Ring geprüft. Die geometrische Herleitung nimmt komplexe Koeffizienten und nichtverschwindende Torkoordinaten an. Original der Forschungsrunde

~~~lean
import Lean

/-- Certificate in a ring. The assumptions come from the two torus critical equations. -/
theorem four_coordinate_certificate {R : Type} [Lean.Grind.CommRing R] (S B w : R) :
    (27*S^2-2000*B^3)*(27*S^2+2000*B^3) =
       9*(3*S-20*B*w)*(3*S+20*B*w)*(9*S^2+400*B^2*w^2)
         + 160000*B^4*(9*w^4-25*B^2) := by
  grind

#print axioms four_coordinate_certificate
~~~

Die fest gewählte Hyperebene muss weitere Tangentialbedingungen erfüllen. Die Gleichung allein entscheidet weder die Realisierbarkeit beider Vorzeichen auf dieser Hyperebene noch die Existenz einer Fläche mit nichtverschwindender invarianter primitiver Klasse.
