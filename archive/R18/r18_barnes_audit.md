# R18: unabhängiger Audit der Barnes-Brücke und der bedingten AG-Implikation

Geprüft wurden `r18_perioden_entscheidungen.md`, §§5–6, der tatsächliche Inhalt von `r18_barnes_bruecke.py` und die verwendete geometrische Periodenmarkierung aus `r10_periods_viererausschluss.md`. Die dort vorausgesetzte äußere-Quadrat-Identität des YY-Operators ist eine getrennt geprüfte R18-Grundlage. **Ergebnis: Die funktionale Barnes-Brücke und die bedingte Implikation sind korrekt. Es wurde keine mathematische Lücke gefunden, die durch numerisches Anpassen eines Basiswechsels verdeckt wäre. Der Wert der stärkeren AG-Identität am speziellen Parameter bleibt unbewiesen.**

## 1. Kontur und Randwert

Für \(a=(m+1)/6\) kann die vertikale Barneskontur beispielsweise \(\operatorname{Re}s=-1/12\) gewählt werden. Sie trennt für sämtliche \(m=0,\ldots,4\) die linken Pole \(-a-n\) von den rechten Polen der Funktion \(\Gamma(-s)\). Die übrigen Nennerargumente an einem linken Pol sind \(k/6-n\), \(1\le k\le5\), und keine ganzen Zahlen. Die linken Pole haben daher wirklich Ordnung fünf.

Die Integralvoraussetzungen wurden mit [DLMF 16.5.1](https://dlmf.nist.gov/16.5.E1) abgeglichen. Die Rechnung erfolgt zunächst im offenen oberen Sektor und bei \(|\psi|>1\). Dort ist

\[
\log(-\psi^6)=6\log\psi-i\pi.
\]

Die Fortsetzung um \(\psi=1\) im oberen Halbkreis führt genau zu diesem Randwert. Das Integral wird nicht unzulässig direkt auf einem Rand seiner absoluten Konvergenz benutzt: Erst wird die Residuenreihe im offenen Sektor erhalten, dann ihr regulärer Randwert für \(\psi>1\) genommen. Die Reihe in \(z=\psi^{-6}\) konvergiert dort. Zusätzliche Umläufe um Singularitäten würden eine andere Markierung ergeben und sind nicht Bestandteil der Aussage.

## 2. Unabhängige Residuen- und Faktorenkontrolle

Bei \(s=-a-n+\epsilon\) gilt

\[
\Gamma(-n+\epsilon)=
\frac{(-1)^n\Gamma(\epsilon)}{(1-\epsilon)_n}.
\]

Die Vorzeichen der fünf Zählerfaktoren, der vier Nennerfaktoren und von \((-\psi^6)^{-n}\) ergeben zusammen \(+1\). Wegen \(\Gamma(\epsilon)^5=\epsilon^{-5}\Gamma(1+\epsilon)^5\) ist das Residuum der gewöhnliche Koeffizient \([\epsilon^4]\), nicht eine ungeteilte vierte Ableitung.

Nach Ergänzung des fehlenden Nennerfaktors erhält man aus der Reflexionsformel den Faktor

\[
\frac{e^{i\pi(a-\epsilon)}}{\sin\pi(a-\epsilon)}
=\cot\pi(a-\epsilon)+i.
\]

Vor der Multiplikationsformel lautet der gemeinsame Ausdruck daher

\[
f_m=\frac{\kappa_m\pi}{\psi}[\epsilon^4]
\left\{
\frac{\Gamma(1+\epsilon)^5}
{\prod_{j=1}^5\Gamma(j/6+\epsilon)}
\psi^{6\epsilon}H(\epsilon,z)
\bigl(\cot\pi(a-\epsilon)+i\bigr)
\right\}.
\]

Aus der Gamma-Multiplikationsformel folgt exakt

\[
H(\epsilon,z)=\lambda^\epsilon G(-\epsilon,\lambda)/A(-\epsilon),
\qquad \lambda=(6\psi)^{-6}.
\]

Die Potenzen von 6 heben sich auf; der verbleibende Vorfaktor ist

\[
\frac{\sqrt3\,\kappa_m}{4\pi^{3/2}\psi}.
\]

Die verbleibende Gammafunktion ist gerade \(B(\epsilon)\) aus Gleichung (11). Beispielsweise liefert \(\log B=-5\pi^2\epsilon^2-(43/6)\pi^4\epsilon^4+O(\epsilon^6)\) den angegebenen Koeffizienten \(16\pi^4/3\) in \(B\). Damit stimmen auch die Faktoren \(i\), \(\pi\) und \(\psi^{-1}\) in der ausgeschriebenen Brücke. Verwendet wurden [DLMF 5.5.3 und 5.5.6](https://dlmf.nist.gov/5.5).

Die Reihe für \(G\) ist für \(x\) in einer hinreichend kleinen komplexen Umgebung von null lokal gleichmäßig konvergent. Auf kompakten Teilmengen eines fest gewählten Logarithmuszweigs mit \(0<|6^6\lambda|<1\) dominiert der geometrische Faktor die bei den benötigten Ableitungen auftretenden Polynomfaktoren. Koeffizientenbildung in \(x\) und die benötigten \(\lambda\)-Ableitungen dürfen deshalb vertauscht werden.

## 3. Die rationale Markierung wurde nicht angepasst

Die Koeffizienten \(q_m\) folgen aus den bereits geometrisch definierten Klassen \(\alpha,\beta_j\), ihren Rotationsphasen und den exakten Gammawerten der Konifoldtransporte. Insbesondere entsteht \(208=157+28+20-7+10\) unmittelbar aus der gegebenen Klasse. Es gibt an dieser Stelle keinen durch PSLQ oder durch Periodenwerte bei \(5/3\) geschätzten Basisfaktor.

Die im Programm eingesetzten Werte für \(\Gamma(1/6),\Gamma(2/3),\Gamma(5/6)\) folgen aus Reflexion und Duplikation. Die fünf Kotangens-Taylorwerte verwenden ausdrücklich die Division durch \(k!\). Der Faktor \(G(-\epsilon,\lambda)\) liefert \((-1)^jG_j\); nach der Gewichtung verschwinden die ungeraden Koeffizienten, sodass kein zusätzliches Vorzeichen übersehen wird. Die Kombination ist damit exakt

\[
W_v(\psi)=-\frac{i}{3\pi^2\psi}
\bigl(3G_4-19\pi^2G_2+56\pi^4G_0\bigr).
\]

Die gewöhnliche Ableitung ergibt

\[
W'_v(\psi)=\frac{i}{3\pi^2\psi^2}(R+6\theta R).
\]

Somit ist \(W_v=W'_v=0\) für \(\psi>1\) genau äquivalent zu \(R=\theta R=0\). Die Nullbedingungen selbst werden durch diesen Basiswechsel noch nicht bewiesen.

## 4. Frobeniusnormalisierung und Polarisationsmatrix

Für \(F(x,\lambda)=G(x,\lambda)/A(x)\) ergibt die Koeffizientenrekursion direkt

\[
L_5F=x^5\lambda^x.
\]

Deshalb sind \(w_j=[x^j]F\), \(j\le4\), tatsächliche Lösungen mit vollständigem führendem Logarithmuspolynom \((\log\lambda)^j/j!\). Die entsprechend normalisierten vier Lösungen des YY-Operators liefern für

\[
g(W_{01},W_{02},W_{03},W_{13}/2,W_{23}/2)
\]

genau diese fünf führenden Polynome. Am MUM-Punkt bestimmt das vollständige führende Polynom eine Lösung eindeutig: Die Rekursion ist in jedem positiven Grad invertierbar. Dies rechtfertigt sowohl die Identifizierung als auch \(W_{03}=W_{12}\), ohne numerischen Vergleich.

Die Plückeridentität gibt die antidiagonale quadratische Form. Auch der abgeleitete Bivektor ist zerlegbar, denn

\[
\theta(gY\wedge\theta Y)
=Y\wedge((\theta g)\theta Y+g\theta^2Y).
\]

Der konstante Dreiecksbasiswechsel mit den Koeffizienten von \(A^{-1}\) überführt daher beide Nullidentitäten in die Matrix \(J\) aus Gleichung (13). Die Gammaentwicklung bestätigt dabei unabhängig die im Programm deklarierten Koeffizienten von \(A^{-1}\). Die \(\zeta(3)\)-Beiträge heben sich exakt auf. Weil der Basiswechsel nicht von \(\lambda\) abhängt, gilt dieselbe Matrix auch für die abgeleiteten Vektoren.

## 5. Die AG-Implikation verwendet keine unzulässige Ableitung

Aus

\[
\mathbf G^tJ\mathbf G=0,
\qquad(\theta\mathbf G)^tJ(\theta\mathbf G)=0
\]

und ihren Ableitungen folgen alle benötigten Paarungen von \(\mathbf G,\theta\mathbf G\) mit \(\mathbf G,\theta\mathbf G,\theta^2\mathbf G\). Deshalb sind beide orthogonal zu \(P\mathbf G\) für den angegebenen Operator zweiten Grades.

Die stärkere AG-Vermutung setzt **nur am einzelnen Punkt** \(P\mathbf G=\eta\). Die Multiplikation mit \(J\) liefert dann die zwei Bedingungen \(R=\theta R=0\). Insbesondere wird die punktweise vermutete AG-Gleichung nicht nach \(\lambda\) differenziert; die zweite Nullbedingung folgt aus der bereits unabhängig bewiesenen Bilinearidentität. Die Implikationsrichtung ist korrekt.

Die einzelne \(1/\pi^2\)-Auswertung bestimmt lediglich die erste Komponente von \(P\mathbf G\) und genügt weiterhin nicht. Auch die exakte Norm \(\eta^tJ\eta=304/9\) liefert keinen Ersatz für die vier fehlenden Komponentenidentitäten.

## Prüfgrenze

Der Quellcode wurde gegen die ausgeschriebenen Formeln geprüft. Seine exakten Symbolrechnungen bestätigen endliche Gamma-, Kotangens- und Matrixidentitäten; die Konturargumentation und Frobenius-Eindeutigkeit bleiben ausgeschriebene analytische Mathematik. Die numerischen Auswertungen im Programm sind ausdrücklich nur Gegenkontrollen. Weder sie noch dieser Audit beweisen \(R(10^{-6})=(\theta R)(10^{-6})=0\), die stärkere AG-Identität oder einen algebraischen Zyklus.
