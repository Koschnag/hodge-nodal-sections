# R36: unabhängige Prüfung der Voraussetzungen, Randfälle und Literaturabgrenzung

## Prüfgegenstand und minimale Voraussetzungen

Es seien über einem algebraisch abgeschlossenen Körper der Charakteristik null

\[
f_0=xy,\quad f_1=x^2+bxy+y^2,\quad f_2=x^2-bxy+y^2,\quad
f_3=x^2+cxy+dy^2,\quad f_4=x^2+exy+hy^2.
\]

Für die Ausschlussargumentation reichen folgende Voraussetzungen:

1. Die fünf Formen sind paarweise nicht proportional.
2. Es existiert eine Relation \(\sum_{i=0}^4 r_i f_i^5=0\) mit jedem \(r_i\ne0\).
3. \(P=\prod_{i=0}^4f_i\) gehört zum linearen Spann der fünf fünften Potenzen.

Die Rangbedingung vier, die Eindeutigkeit der Relation, zehn verschiedene Nullstellen und die Nichtverschwindung sämtlicher Diskriminanten oder Resultanten werden für den Ausschluss nicht benötigt. Insbesondere dürfen die Zwischenrechnungen nicht unbegründet durch \(d,h\), Diskriminanten oder den Pivot \(\Delta\) dividieren.

## 1. Endkoeffizienten: der Zweig \(c+e\ne0\) liegt automatisch im Pivotchart

Wegen \(r_4\ne0\) kann jede Produktdarstellung entlang der reinen Relation verschoben werden, sodass

\[
P=\lambda_0 f_0^5+\lambda_1 f_1^5+\lambda_2 f_2^5+\lambda_3 f_3^5.
\]

Die Koeffizienten von \(x^{10},x^8y^2,y^{10}\) liefern ohne Division:

\[
\lambda_1+\lambda_2+\lambda_3=0,
\quad c+e=5T\lambda_3,
\quad (d^5-1)\lambda_3=0,
\qquad T=d-1+2c^2-2b^2.
\]

Paarweise Nichtproportionalität gibt \(b\ne0\). Somit erzwingt \(c+e\ne0\) zugleich \(\lambda_3\ne0\), \(T\ne0\) und \(\Delta=-50bT\ne0\). Der Zweig ist daher tatsächlich durch die vorbereiteten Schur-Gleichungen erfasst; eine Behauptung über deren Hinlänglichkeit am singulären Pivot ist hier unnötig.

Aus der reinen Relation folgt zusätzlich

\[
(d^5-1)r_3+(h^5-1)r_4=0.
\]

Also sind \(d^5=h^5=1\). Ist \(d\ne1\), so ist \(d\) eine primitive fünfte Einheitswurzel und \(h=d^k\) für genau eines der \(k=0,1,2,3,4\). Ist \(d=1\ne h\), werden \(f_3,f_4\) vertauscht; danach gilt dieselbe Argumentation mit einer primitiven Wurzel an der dritten Stelle. **Aus \(d=1\) folgt allein nicht \(h=1\); dieser Vertauschungsfall ist notwendig.**

Die verbleibende rechnerische Abhängigkeit ist die gesondert zertifizierte Folgerung \(c+e=0\) aus den sieben Produkt-Schur-Gleichungen in allen fünf cyclotomischen Fällen. Sie wird hier nicht durch die Literatur ersetzt.

## 2. Der Rand \(d=h=1\)

Setze \(S=x^2+y^2\), \(w=xy\). Die vier nichtzentralen Formen sind \(S+a_iw\) mit \(a_i=b,-b,c,e\). Paarweise Nichtproportionalität impliziert, dass diese vier Zahlen verschieden sind. Die Koeffizienten von \(S^5,S^4w,S^3w^2,S^2w^3\) in einer reinen Relation bilden nach Division durch die nichtnulligen Binomialkoeffizienten eine Vandermonde-Matrix. Deren Determinante ist

\[
\prod_{i<j}(a_j-a_i)\ne0.
\]

Damit müssen bereits die vier nichtzentralen Relationskoeffizienten null sein. Eine Relation mit vollem Träger ist ausgeschlossen. Die Ersetzung \((S,w)\mapsto(x^2+y^2,xy)\) ist injektiv auf dem Polynomring; die Koeffizienten dürfen daher in diesen beiden Größen verglichen werden.

## 3. Unabhängige Kontrolle des gepaarten Endfalls

Im Zweig \(e=-c\) führt die separate Paritätsrechnung zu \(h=d\). Diese Folgerung benötigt keine Nullstellenannahme: \(c=0\) ergibt aus dem Koeffizienten \(x^9y\) zunächst \(r_1=r_2\), dann aus dem ungeraden Mittelkoeffizienten \(r_0=0\), ein Widerspruch. Für \(c\ne0\) erzwingt entweder der nichtsinguläre Produktvergleich oder bei \(T=0\) der reine Vergleich \(h=d\).

Mit \(U=x^2,V=y^2\) schreibe

\[
E_d(C)=(U+dV)^5+10C(U+dV)^3UV+5C^2(U+dV)U^2V^2,
\]
\[
O_d(C)=5(U+dV)^4+10C(U+dV)^2UV+C^2U^2V^2.
\]

Die geraden Vektoren \(E_1(b^2)\) und \(E_d(c^2)\) sind unabhängig. Bei Gleichheit gäben die Endkoeffizienten \(d^5=1\) und der nächstäußere Vergleich
\((d^3-1)q=0\), \(q=1+2b^2=d+2c^2\). Für \(q\ne0\) folgt \(d=1\). Für \(q=0\) ist der mittlere Koeffizient von \(E_1\) gleich \(-15/4\ne0\), und seine beiden benachbarten Positionen erzwingen ebenfalls \(d=1\). Dann folgt \(c^2=b^2\), also eine verbotene Proportionalität. Dies nutzt insbesondere keine Division durch \(d\).

Die reine Relation ist folglich ungerade und hat paarweise entgegengesetzte Koeffizienten. Aus ihren äußeren ungeraden Koeffizienten folgen

\[
d^4=1,\qquad S:=b^2+2=c^2+2d.
\]

Der Produktvergleich in denselben beiden äußersten Positionen gibt \(d^2=1\). Der nächste Koeffizient des Produkts ist
\(2+2d-b^2-c^2=4+4d-2S\), während der Potenzspann dort \(2S\) erzwingt. Daher \(S=1+d\).

Für \(d=1\) ergibt sich \(b^2=0\), entgegen \(b\ne0\). Für \(d=-1\) folgt \(b^2=-2,c^2=2\); dann stimmen auch die zentralen Koeffizienten der beiden normierten ungeraden Potenzvektoren überein, sodass der reine Relationskoeffizient von \(f_0^5\) null werden muss. Wieder widerspricht dies dem vollen Träger.

## 4. Reichweite

Der Ausschluss der gesamten normalisierten Fünfparameterfamilie ist stärker als der ursprünglich vorbereitete Patch \(\Delta(d-1)\ne0\). Er ist **kein Ausschluss der allgemeinen Siebenparameterfamilie**.

Unter der ursprünglichen Voraussetzung von zehn verschiedenen Nullstellen hat er folgende koordinatenfreie Folgerung: Wählt man eine der fünf quadratischen Formen \(f_0\), so darf die eindeutige nichttriviale projektive Involution, deren zwei Fixpunkte die Nullstellen von \(f_0\) sind, keine zwei der übrigen projektiven Formen vertauschen. Nach Überführung dieser Fixpunkte nach \(0,\infty\) ist die Involution \((x:y)\mapsto(x:-y)\); die vertauschten Formen lassen sich wegen der disjunkten Nullstellen zu \(x^2\pm bxy+y^2\) normieren. Dies erklärt die geometrische Bedeutung der untersuchten Spezialfamilie, ohne eine Normalform für alle Koniken zu behaupten.

## 5. Literaturvergleich (keine Beweisabhängigkeit)

Maciej Ulas, *Construction of diagonal quintic threefolds with infinitely many rational points*, arXiv:2401.17369v1, Abschnitt 3, S. 3–4, untersucht dieselbe Formgestalt für rationale reine Potenzrelationen. Er nennt als Eliminationsfaktor \((A_3+1)(h-1)^6(h^2+h+1)(3h^2+2h+3)\) und verwirft die beiden quadratischen Faktoren aufgrund der Rationalitätsvoraussetzung. Für geometrische Punkte über \(\overline{\mathbb Q}\) wäre dieser Schritt unzulässig. R36 verwendet stattdessen die zusätzliche Produktbedingung, die zur fünften Einheitswurzelbedingung führt, und prüft diese Fälle exakt. Der literarische Faktor wird weder als unabhängig reproduziertes Gröbner-Zertifikat ausgegeben noch für den Ausschluss vorausgesetzt. Quelle: https://arxiv.org/pdf/2401.17369 .

## 6. Reproduktion dieses Audits

`independent_audit.py` baut die fünf Formen unmittelbar auf und prüft die Endkoeffizientenidentitäten, den Fall \(c=e=0\), die entscheidenden gepaarten Koeffizienten, die Vandermonde-Determinante sowie die Teilerfremdheit der beiden Ulas-Quadratfaktoren zu \(\Phi_5\). Es importiert keine vorbereiteten Schur-Gleichungen und verwendet keine Gröbner-Basis. Ergebnis: `independent_audit_certificate.json`; vollständiger kurzer Lauf: `independent_audit.log`.

Die beiden Dateien `even_cyclotomic_probe.py` und `cyclotomic_linear_audit.py` sind abgebrochene Erkundungen ohne abgeschlossenes Resultat; sie gehören nicht zur Beweiskette und sind im maßgeblichen Reproduktionspaket nicht enthalten.
