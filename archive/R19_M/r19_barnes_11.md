# R19 — Markierte Barnesbrücke für Kandidat 11 und Abschluss durch die Polarisation

Stand: 5. Dezember 2026. Dieser Text ist ein ausgeschriebener mathematischer Beweis mit getrennten Symbolkontrollen; er ist nicht in einem Beweisassistenten formalisiert. Die ersten vier Koeffizienten der verschobenen WZ-Reihe werden separat in `r19_analytischer_versuch.md` hergeleitet.

## 1. Faser, Markierung und reelle Reihenvariable

Sei

\[
\psi=\rho e^{i\pi/6},\quad\rho>1,\qquad
t=(6\rho)^{-6}>0,\qquad z=\psi^{-6}=-6^6t.
\]

Die bei \(\psi=0\) festgelegte R10/R11-Markierung wird radial fortgesetzt. Für \(\rho=4/3\) ist \(t_0=8^{-6}\). Der zu prüfende rationale Vektor lautet

\[
v=23\alpha+5\beta_0+7\beta_1-2\beta_2+2\beta_3.
\tag{1}
\]

Definiere, mit dem reellen Logarithmus von \(t\),

\[
H(x,t)=\sum_{n\ge0}(-1)^n
\frac{\Gamma(6(n+x)+1)}{\Gamma(n+x+1)^6}t^{n+x},
\quad H_j(t)=[x^j]H(x,t),\quad\theta=t\partial_t.
\tag{2}
\]

Für \(|6^6t|<1\) konvergieren diese Reihe und ihre benötigten Ableitungen lokal gleichmäßig in \(x\). Setze

\[
R_{11}(t)=24H_4(t)-140\pi^2H_2(t)+313\pi^4H_0(t).
\tag{3}
\]

## 2. Die exakte Barnesbrücke auf dem angegebenen Strahl

Es gilt

\[
\boxed{W_v(\psi)=-\frac{i}{48\pi^2\psi}R_{11}(t).}
\tag{4}
\]

Die linke Seite ist die in R11 normierte Periode \(Q(v,\omega)/c\). Die komplexe Ableitung längs des gewählten Zweiges erfüllt

\[
W'_v(\psi)=\frac{i}{48\pi^2\psi^2}(R_{11}+6\theta R_{11}).
\tag{5}
\]

Somit ist (1) bei \(\psi_0=(4/3)e^{i\pi/6}\) genau dann vom Typ \((2,2)\), wenn

\[
R_{11}(t_0)=(\theta R_{11})(t_0)=0.
\tag{6}
\]

### Vollständige Kontrolle der zusätzlich nötigen Phase

Die R18-Barnesrechnung gilt zunächst im Sektor \(0<\arg\psi<\pi/6\). Für \(a_m=(m+1)/6\), die dort definierten Gammaquotienten \(\kappa_m\), die markierten Lösungen \(f_m\) und \(\lambda=(6\psi)^{-6}\) lautet sie

\[
f_m=\frac{\sqrt3\kappa_m}{4\pi^{3/2}\psi}
[\epsilon^4]\{B(\epsilon)(\cot\pi(a_m-\epsilon)+i)G(-\epsilon,\lambda)\}.
\]

Am Strahl \(\arg\psi=\pi/6\) gilt \(\arg\lambda=-\pi\); die hypergeometrischen Ausgangsfunktionen werden bei \(\psi^6=-\rho^6\) auf keiner Schnittlinie getroffen. Mit der Definition (2) ist

\[
G(x,-t)=e^{-i\pi x}H(x,t),\qquad
G(-\epsilon,-t)=e^{i\pi\epsilon}H(-\epsilon,t).
\tag{7}
\]

Der Faktor in (7) ist wesentlich; ein bloßer Ersatz von \(\lambda\) durch \(|\lambda|\) wäre falsch. Für (1) ist der Delta-Koeffizient der markierten Lösung \(f_2\) gleich \(23+5+7-2+2=35\). Die exakt reduzierten fünf Gewichte \(q_m\kappa_m/\kappa_2\) sind

\[
\left(-\frac34-\frac{3i\sqrt3}4,
\frac{135}4+\frac{45i\sqrt3}4,-93,
\frac{135}4-\frac{45i\sqrt3}4,
-\frac34+\frac{3i\sqrt3}4\right).
\]

Ihre Kotangens-Taylorkoeffizienten lauten

\[
(-9i,-9\pi,12i\pi^2,9\pi^3,-36i\pi^4).
\]

Nach Multiplikation mit

\[
B(\epsilon)=1-5\pi^2\epsilon^2+\frac{16}{3}\pi^4\epsilon^4+O(\epsilon^6)
\]

und dem zusätzlichen Faktor \(e^{i\pi\epsilon}\) aus (7) ergeben sich

\[
(-9i,0,(105/2)i\pi^2,0,-(939/8)i\pi^4).
\]

Der gemeinsame Vorfaktor bleibt \(1/(18\pi^2\psi)\). Koeffizientenbildung mit \(H(-\epsilon,t)\) ergibt jetzt exakt (4). `r19_barnes_11.py` prüft diese gesamte endliche Rechnung. Ein zusätzlicher numerischer Vergleich an \(\rho=2\), wo die Periode nicht null ist, prüft die Phase; er ist nicht die Grundlage der Identität.

## 3. Die Normidentität der zweiten Ableitung

Schreibe \(\mathbf H=(H_0,\ldots,H_4)^t\). Die in R18 durch den vollständig geprüften YY-Operator und Plückerrelationen hergeleitete konstante Form ist

\[
J=\begin{pmatrix}
\frac{16}3\pi^4&0&-5\pi^2&0&1\\
0&5\pi^2&0&-1&0\\
-5\pi^2&0&1&0&0\\
0&-1&0&0&0\\
1&0&0&0&0
\end{pmatrix}.
\]

Die Phase in (7) verändert die Form nicht: Für den unteren Shift \(N\), also \(N_{j+1,j}=1\), gilt exakt \(N^tJ+JN=0\). Die Taylorvektoren sind durch \(\mathbf H=\exp(i\pi N)\mathbf G\) verbunden, und deshalb ist \(\exp(i\pi N)^tJ\exp(i\pi N)=J\). Dies wird im Symbolprogramm zusätzlich geprüft. Somit gelten dieselben Identitäten

\[
\mathbf H^tJ\mathbf H=0,
\qquad(\theta\mathbf H)^tJ(\theta\mathbf H)=0.
\tag{8}
\]

Wir beweisen jetzt die zusätzliche exakte Formel

\[
\boxed{(\theta^2\mathbf H)^tJ(\theta^2\mathbf H)=\frac1{1-z}.}
\tag{9}
\]

Setze \(B_{ij}=(\theta^i\mathbf H)^tJ(\theta^j\mathbf H)\), \(K=B_{22}\), und verwende Striche für \(\theta\). Aus (8) und der Produktregel folgen

\[
B_{01}=B_{02}=B_{12}=B_{03}=0,
\quad B_{13}=-K,\quad B_{04}=K,
\quad B_{23}=K'/2.
\]

Weiter ist

\[
B_{14}=-3K'/2,\qquad B_{05}=5K'/2.
\]

Die hypergeometrische Gleichung

\[
\theta^5\mathbf H-z\prod_{j=1}^5(\theta+j/6)\mathbf H=0
\]

hat, nach Auflösen nach \(\theta^5\), den Koeffizienten
\(a_4=(5/2)z/(1-z)\). Paarung mit \(\mathbf H\) liefert \(B_{05}=a_4K\), denn die Paarungen mit den Ableitungen der Ordnungen 0 bis 3 verschwinden. Daher

\[
\theta K=\frac z{1-z}K,\qquad K=\frac{C}{1-z}.
\]

Die normierten Frobeniuslösungen \(w_j=[x^j](H/A(x))\), \(A(x)=\Gamma(6x+1)/\Gamma(x+1)^6\), haben führende Logarithmen \((\log t)^j/j!\). Der konstante Basiswechsel transformiert \(J\) in \(\operatorname{antidiag}(1,-1,1,-1,1)\). Deren Auswertung auf \(\theta^2\mathbf w\), mit führenden Einträgen \((0,0,1,\log t,(\log t)^2/2)\), ergibt den Grenzwert 1. Also \(C=1\), und (9) folgt.

Zusätzlich kontrolliert `r19_polarisation.py` die vollständige rationale Jet-Gram-Matrix: Sie löst exakt ihr horizontales Matrixsystem und hat bei \(z=0\) die angegebene antidiagonale Grenzform. Das ist eine unabhängige endliche Kontrolle der rationalen Normfunktion.

## 4. Der vierte Koeffizient wird durch die Norm erzwungen

Setze

\[
P=\frac{1930\theta^2+549\theta+45}{384},\qquad
\mathbf u=\left.P\mathbf H\right|_{t=t_0}.
\]

Die Paarungen zwischen \(\mathbf H,\theta\mathbf H,\theta^2\mathbf H\) verschwinden sämtlich außer der letzten Selbstpaarung. Daher folgt aus (9)

\[
\mathbf u^tJ\mathbf u
=\frac{(1930/384)^2}{1+729/4096}=\frac{193}{9}.
\tag{10}
\]

Aus der separat bewiesenen verschobenen WZ-Rechnung werden zunächst nur

\[
u_0=\pi^{-2},\qquad u_1=0,\qquad u_2=-5/6
\tag{11}
\]

benötigt. Einsetzen in die linke Seite von (10) liefert

\[
\mathbf u^tJ\mathbf u=\frac{517}{36}+\frac{2u_4}{\pi^2}.
\]

Der Koeffizient \(u_3\) fällt wegen \(u_1=0\) heraus. Somit wird ohne weitere Spezialwertauswertung zwingend

\[
\boxed{u_4=\frac{85}{24}\pi^2.}
\tag{12}
\]

Auch diese vollständige rationale Rechnung prüft `r19_polarisation.py`. Zusammen mit dem separat hergeleiteten \(u_3=0\) folgt die gesamte Entwicklung

\[
\left.PH(x,t)\right|_{t=t_0}
=\pi^{-2}-\frac56x^2+\frac{85}{24}\pi^2x^4+O(x^5).
\tag{13}
\]

## 5. Schluss auf die konkrete Hodgeklasse

Setze \(\eta=(\pi^{-2},0,-5/6,0,(85/24)\pi^2)^t\). Aus (8) und ihren Ableitungen folgen

\[
\mathbf H^tJ(P\mathbf H)=0,
\quad (\theta\mathbf H)^tJ(P\mathbf H)=0.
\]

Die in (13) angegebene **punktweise** Identität \(P\mathbf H=\eta\) liefert wegen

\[
J\eta=((313/24)\pi^2,0,-35/6,0,\pi^{-2})^t
\]

genau (6). Es wird keine nur punktweise Identität unzulässig differenziert. Durch (4)–(5) ist der rationale Vektor (1) damit bei \(\psi_0=(4/3)e^{i\pi/6}\) vom Typ \((2,2)\). Er ist nicht null und hat die exakt nachgerechnete Norm

\[
Q(v,v)=579/2,\qquad486Q(v,v)=27^2\cdot193.
\]

Dieser Schluss setzt den vollständigen separat geprüften WZ-Beweis von (11) und \(u_3=0\) voraus. Er liefert eine bestimmte primitive invariante rationale Hodgeklasse auf einer glatten Nicht-Fermat-Faser. Er konstruiert keinen algebraischen Zyklus, widerlegt die Hodgevermutung nicht und beweist sie nicht allgemein. Eine wissenschaftliche Erstentdeckung dieses speziellen Hodgepunktnachweises wird nicht behauptet.
