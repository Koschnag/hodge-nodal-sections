# R19 — Unabhängiger Audit von Barnesphase und Polarisationsschluss

**Geprüft:** `r19_barnes_11.md`, `r19_barnes_11.py`, `r19_polarisation.py` und ihre Zertifikate; zum Basisvergleich außerdem die bereits geprüften R18-Barnes- und YY-Grundlagen.

**Ergebnis:** Im geprüften Barnes-, Basiswechsel- und Normargument wurde kein mathematischer Fehler gefunden. Die vier speziellen Koeffizientenwerte \(u_0,u_1,u_2,u_3\) bleiben in diesem Audit ausdrücklich ein separat zu beweisender analytischer Eingang. Der nachstehende positive Audit ersetzt deren WZ-/Integralbeweis nicht.

## 1. Die negative Parameterphase ist korrekt

Die Markierung verwendet \(\psi=\rho e^{i\pi/6}\) als Grenzwert aus \(0<\arg\psi<\pi/6\). Deshalb hat

\[
\lambda=(6\psi)^{-6}=-t,\qquad t=(6\rho)^{-6}>0,
\]

den fortgesetzten Logarithmus \(\log\lambda=\log t-i\pi\). Termweise folgt exakt

\[
\lambda^{n+x}=(-1)^ne^{-i\pi x}t^{n+x},
\qquad
G(x,-t)=e^{-i\pi x}H(x,t).
\]

Für \(x=-\epsilon\) ist der zusätzliche Faktor folglich \(e^{i\pi\epsilon}\). Der ursprüngliche Barneszweig erfüllt gleichzeitig \(\log(-\psi^6)=6\log\psi-i\pi\), der auf dem Zielstrahl reell wird. Die ursprünglichen hypergeometrischen Funktionen liegen dort bei negativem Argument und treffen keine ihrer Schnitte entlang \([1,\infty)\). Es wird somit keine zusätzliche Konifold-Monodromie unbemerkt eingeführt.

## 2. Markierte Gewichte und gemeinsamer Vorfaktor

Für \(v=23\alpha+5\beta_0+7\beta_1-2\beta_2+2\beta_3\) ist der Delta-Koeffizient \(23+5+7-2+2=35\). Zusammen mit den bereits festgelegten Gammaquotienten ergeben sich die im Programm angegebenen fünf Gewichte

\[
\left(-\frac34-\frac{3i\sqrt3}4,
\frac{135}4+\frac{45i\sqrt3}4,-93,
\frac{135}4-\frac{45i\sqrt3}4,
-\frac34+\frac{3i\sqrt3}4\right).
\]

Die Taylorrechnung wurde unabhängig über

\[
\cot \pi(a-\epsilon)+i
=\frac{2i e^{2\pi ia}}{e^{2\pi ia}-e^{2\pi i\epsilon}}
\]

kontrolliert. Dafür wurde eine rationale Funktion in \(r=e^{i\pi\epsilon}\) differenziert; die Kotangens-Ableitungsrekursion des geprüften Programms wurde nicht wiederverwendet. Nach Multiplikation mit dem Gammafaktor \(B(\epsilon)\) und der zusätzlichen Phase waren die fünf Koeffizienten exakt

\[
\left(-9i,\ 0,\ \frac{105}2i\pi^2,\ 0,
-\frac{939}8i\pi^4\right).
\]

Die gemeinsame Barnesnormierung ist

\[
\frac{\sqrt3\kappa_2}{4\pi^{3/2}\psi}
=\frac1{18\pi^2\psi},
\qquad \kappa_2=\frac2{9\sqrt{3\pi}}.
\]

Unter Berücksichtigung von \(H(-\epsilon,t)\) folgt daher exakt

\[
W_v(\psi)=-\frac{i}{48\pi^2\psi}
\left(24H_4-140\pi^2H_2+313\pi^4H_0\right).
\tag{2.1}
\]

Lokal ist \(t=-\lambda\) eine holomorphe Variable mit \(dt/d\psi=-6t/\psi\). Die gewöhnliche komplexe Ableitung von (2.1) ist deshalb die im Bericht angegebene Formel mit \(R_{11}+6\theta R_{11}\). Beide speziellen Nullbedingungen werden durch den Basiswechsel allein noch nicht bewiesen.

## 3. Warum die negative Phase die Matrix J tatsächlich unverändert lässt

Die Formulierung „Vorzeichenwechsel der Reihenvariable“ lässt sich durch einen expliziten Basisvergleich absichern. Sei \(N\) die untere Verschiebungsmatrix, also \(N_{j+1,j}=1\). Multiplikation einer erzeugenden Reihe mit \(e^{cx}\) wirkt auf ihre ersten fünf Koeffizienten durch

\[
T(c)=e^{cN}=\sum_{k=0}^4\frac{c^kN^k}{k!}.
\]

Für die tatsächlich verwendete Matrix \(J\) gilt exakt

\[
N^{\mathsf T}J+JN=0,
\qquad T(c)^{\mathsf T}JT(c)=J.
\tag{3.1}
\]

Beide Identitäten wurden mit symbolischem \(c\) kontrolliert. Aus \(\mathbf H=T(i\pi)\mathbf G\) am unteren Rand der negativen \(\lambda\)-Achse folgt daher die unveränderte \(J\)-Form. Da \(T(i\pi)\) konstant ist, gilt dies auch für sämtliche \(\theta\)-Ableitungen. Dieser Basiswechsel erklärt ausdrücklich, warum der in §1 nötige Phasenfaktor keine zusätzliche Änderung der Normform erfordert.

Auch der Gamma-Basiswechsel wurde unabhängig geprüft. Aus

\[
\log A(x)=\frac52\pi^2x^2-70\zeta(3)x^3
+\frac{43}{12}\pi^4x^4+O(x^5)
\]

folgt

\[
A(x)^{-1}=1-\frac52\pi^2x^2+70\zeta(3)x^3
-\frac{11}{24}\pi^4x^4+O(x^5).
\]

Die hieraus gebildete untere Dreiecksmatrix \(D\) erfüllt exakt

\[
D^{\mathsf T}J_0D=J,
\qquad J_0=\operatorname{antidiag}(1,-1,1,-1,1).
\]

Insbesondere verschwinden die \(\zeta(3)\)-Beiträge wie behauptet. Für \(\Phi=H/A\) gilt direkt aus der Koeffizientenrekursion

\[
L_5\Phi=x^5t^x,\qquad z=-6^6t.
\]

Somit sind die fünf Koeffizienten \(w_j=[x^j]\Phi\) tatsächliche Lösungen mit vollständigen führenden Logarithmuspolynomen \((\log t)^j/j!\). Der Frobeniusvergleich bei negativem \(z\) ist damit ebenso präzise normalisiert wie bei positivem \(z\).

## 4. Die Normfunktion und ihre Anfangskonstante

Setze \(B_{ij}=(\theta^i\mathbf H)^{\mathsf T}J(\theta^j\mathbf H)\), \(K=B_{22}\). Die Ableitungsfolge aus \(B_{00}=B_{11}=0\) wurde geprüft. Insbesondere ergeben sich

\[
B_{13}=-K,\quad B_{04}=K,\quad
B_{23}=\tfrac12\theta K,\quad
B_{14}=-\tfrac32\theta K,\quad
B_{05}=\tfrac52\theta K.
\]

Das Vorzeichen des führenden Koeffizienten nach Auflösen von \(L_5\) ist korrekt:

\[
a_4=\frac52\frac z{1-z}.
\]

Die Paarung mit \(\mathbf H\) liefert \(B_{05}=a_4K\), also

\[
\theta K=\frac z{1-z}K,\qquad K=\frac C{1-z}.
\]

Die Konstante ist tatsächlich \(C=1\). Im normalisierten Frobeniusrahmen hat \(\theta^2\mathbf w\) das führende Polynom

\[
(0,0,1,\log t,(\log t)^2/2)^{\mathsf T},
\]

dessen \(J_0\)-Norm genau eins ist. Alle ausgelassenen Terme sind von der Form \(O(t\log^M t)\) und tragen zum Grenzwert nichts bei. Dies rechtfertigt den Anfangswert analytisch; der im Programm zusätzlich geprüfte horizontale rationale Gram-Matrixansatz ist eine passende endliche Gegenkontrolle.

## 5. Der Schluss auf u₄ ist exakt und benötigt u₃ noch nicht

Mit \(P=(1930\theta^2+549\theta+45)/384\) verschwinden sämtliche Kreuzpaarungen bis zur zweiten Ableitung. Folglich

\[
\left.(P\mathbf H)^{\mathsf T}J(P\mathbf H)\right|_{t=8^{-6}}
=\frac{(1930/384)^2}{1+729/4096}=\frac{193}{9}.
\]

Unter den drei vorausgesetzten Spezialwerten

\[
u_0=\pi^{-2},\qquad u_1=0,\qquad u_2=-5/6
\]

lautet die Norm unabhängig von \(u_3\)

\[
\frac{517}{36}+\frac{2u_4}{\pi^2}.
\]

Der Vergleich erzwingt somit \(u_4=85\pi^2/24\). Diese Rechnung wurde unabhängig symbolisch reproduziert. Sie ist kein Beweis von \(u_3=0\); diese zusätzliche Gleichung wird beim anschließenden Hodge-Schluss weiterhin gebraucht.

## 6. Der bedingte Hodge-Schluss und die geometrische Norm

Wenn auch \(u_3=0\) unabhängig bewiesen ist, steht am einzelnen Punkt der vollständige Vektor

\[
P\mathbf H=\eta=(\pi^{-2},0,-5/6,0,85\pi^2/24)^{\mathsf T}
\]

fest. Die bereits funktional gültigen Orthogonalitäten von \(\mathbf H\) und \(\theta\mathbf H\) zu \(P\mathbf H\) liefern über

\[
J\eta=((313/24)\pi^2,0,-35/6,0,\pi^{-2})^{\mathsf T}
\]

genau \(R_{11}=\theta R_{11}=0\). Die punktweise Spezialwertidentität wird hierbei nicht differenziert. Das ist die richtige Implikationsrichtung.

Der rationale Betti-Vektor wurde zusätzlich direkt mit der bereits geometrisch bestimmten Gram-Matrix der Basis \((\alpha,\beta_0,\beta_1,\beta_2,\beta_3)\) geprüft. Das Ergebnis ist

\[
Q(v,v)=579/2,\qquad486Q(v,v)=27^2\cdot193.
\]

Es handelt sich also tatsächlich um einen nichtnull rationalen Vektor, nicht um eine nur komplex oder numerisch definierte Richtung.

Die verwendete Hodgebedingung ist im Rang-fünf-System korrekt: Ein reeller Vektor orthogonal zu \(F^3\), und damit auch zu dessen Konjugierter, liegt im mittleren \((2,2)\)-Teil. Hier spannen die holomorphe Form und ihre erste Gauß–Manin-Ableitung \(F^3\). Die erste Higgsabbildung verschwindet bei der betrachteten glatten Dworkfaser nicht: Im Grad sechs des Jacobirings kann \(x_0\cdots x_5\) nicht als lineare Kombination der partiellen Ableitungen mit linearen Koeffizienten verschwinden. Deren Monome \(x_i^5x_j\) beziehungsweise \(x_i^6\) erzwingen bereits das Verschwinden aller solchen Koeffizienten.

**Abschließende Prüfgrenze:** Barnesphase, rationale Markierung, Normidentität, vierter Koeffizient und der daraus folgende bedingte Hodge-Schluss bestehen diesen Audit. Die besonderen Werte \(u_0,u_1,u_2,u_3\) müssen durch den getrennten analytischen Beweis und dessen Audit gedeckt sein. Eine algebraische Zykluskonstruktion oder ein Neuheitsnachweis ist mit keiner der hier geprüften Identitäten verbunden.
