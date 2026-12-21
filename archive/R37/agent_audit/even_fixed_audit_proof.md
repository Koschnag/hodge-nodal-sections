# R37-Audit: der Ast e = −c der even-fixed Familie ist ausgeschlossen

**Datum:** 5. Dezember 2026. **Status:** überprüftes algebraisches Teilergebnis, kein Kandidat für eine allgemeine Lösung der Hodge-Vermutung.

## 1. Neue Aussage ohne Rangminor-Bedingung

Über einem Körper der Charakteristik null seien

\[
\begin{aligned}
g_0&=x^2+ay^2,&g_1&=x^2+bxy+y^2,&g_2&=x^2-bxy+y^2,\\
g_3&=x^2+cxy+dy^2,&g_4&=x^2-cxy+hy^2.
\end{aligned}
\]

Es gelte abc(h−d)≠0. Angenommen, es existiert eine Relation

\[
\sum_{i=0}^4r_i g_i^5=0,\qquad r_3r_4\ne0,
\]

und P=∏g_i liegt im Spann der fünf fünften Potenzen. Dann fällt mindestens eine der Formen g_3,g_4 mit g_1 oder g_2 zusammen.

Insbesondere gibt es unter diesen Voraussetzungen keine zehn verschiedenen projektiven Nullstellen. Der neue Beweis benötigt weder die Eindeutigkeit der Potenzrelation noch einen bestimmten Rang des Potenzspanns und insbesondere **nicht** Δ₆≠0. Die stärkeren ursprünglichen Voraussetzungen implizieren die hier benutzten Voraussetzungen.

Für die vollständige Teilfamilie e=−c unter den ursprünglichen Rang- und Wurzelvoraussetzungen bleiben lediglich c=0 oder h=d. Diese Fälle sind bereits durch den explizit herangezogenen R34/R35-Involutionsausschluss erledigt: Die Involution (x,y)↦(−x,y) vertauscht g_1,g_2; bei h=d vertauscht sie zusätzlich g_3,g_4, und bei c=0 fixiert sie deren Formlinien. Der frühere Satz wird hier verwendet, nicht erneut bewiesen. Seine Voraussetzungen sind die zehn verschiedenen Wurzeln, Formenrang drei, Potenzrang vier, volle eindeutige Relation und Produktzugehörigkeit. Somit ist **der gesamte Ast e=−c auch auf Δ₆=0 ausgeschlossen**, soweit diese ursprünglichen Voraussetzungen gelten.

## 2. Unabhängige Herleitung aus den ungeraden Koeffizienten

Betrachte die fünf Koeffizienten von x⁹y,x⁷y³,x⁵y⁵,x³y⁷,xy⁹. Der entsprechende Vektor von (x²+uxy+ty²)⁵ ist 5u·U(t,u²), wobei

\[
U(t,Z)=\left(1,4t+2Z,6t^2+4tZ+Z^2/5,4t^3+2t^2Z,t^4\right).
\]

Setze B=b²,C=c²,s=d+h,p=dh. Die ungerade Potenzrelation ergibt

\[
b(r_1-r_2)U(1,B)+cr_3U(d,C)-cr_4U(h,C)=0.
\]

Die Vektoren U(d,C) und U(h,C) sind unabhängig, weil der Minor ihrer ersten beiden Koordinaten 4(h−d) ist. Daher ist r_1−r_2≠0: Andernfalls würden wegen c≠0 beide Koeffizienten r_3,r_4 verschwinden. Somit liegt U(1,B) im Spann der beiden anderen Vektoren.

Ihr dividierter Differenzenvektor lautet

\[
V=\frac{U(h,C)-U(d,C)}{h-d}
=\left(0,4,4C+6s,2Cs+4(s^2-p),s(s^2-2p)\right).
\]

Die ungerade Komponente des Produkts ist dagegen exakt

\[
P_{\rm odd}=c(h-d)xy^3(x^2+ay^2)
\bigl((x^2+y^2)^2-Bx^2y^2\bigr).
\]

Ihr durch c(h−d) dividierter Koeffizientenvektor ist

\[
W=(0,1,a+2-B,1+a(2-B),a).
\]

Die Produktzugehörigkeit impliziert W∈span(U(d,C),U(h,C)). Die erste Koordinate erzwingt ein Vielfaches von V, und die zweite bestimmt dieses Vielfache als 1/4. Folglich

\[
\begin{aligned}
a+2-B&=C+3s/2,\\
1+a(2-B)&=s^2-p+Cs/2,\\
4a&=s(s^2-2p). \tag{1}
\end{aligned}
\]

Bis hier wurden ausschließlich b,c,h−d und rationale Konstanten dividiert; ihre Nichtverschwindung gehört zu den Voraussetzungen. Insbesondere wurde kein Rangminor verwendet. Aus a≠0 und der letzten Gleichung folgt s≠0.

Mit τ=(B+2−C)/2 liegt U(1,B) auf der affinen Sekante durch U(d,C),U(h,C). Die ersten beiden Koordinaten bestimmen den Sekantenparameter τ eindeutig. Zur Berechnung der übrigen Koordinaten genügt, t² durch st−p zu ersetzen. So erhält man

\[
\begin{aligned}
0&=B^2+20B+30-C^2-20C\tau-30(s\tau-p),\\
0&=B+2-C(s\tau-p)-2((s^2-p)\tau-sp),\\
0&=1-(s^3-2sp)\tau+(s^2-p)p. \tag{2}
\end{aligned}
\]

Auch diese drei notwendigen Bedingungen wurden im Prüfskript direkt aus den ursprünglichen Potenzen hergeleitet.

## 3. Kleines Ideal mit expliziten Mitgliedschaftszertifikaten

Eliminiere a,B mittels zweier Produktgleichungen ohne weitere Nichtnullannahmen:

\[
\alpha=\frac{s(s^2-2p)}4,\qquad
\beta=\alpha+2-C-\frac32s,\qquad
\tau=\frac{\beta+2-C}2.
\]

Definiere in Q[C,p,s]

\[
\begin{aligned}
E_1&=2+2\alpha(2-\beta)-Cs-2s^2+2p,\\
E_2&=\beta^2+20\beta+30-C^2-20C\tau-30(s\tau-p),\\
E_3&=\beta+2-C(s\tau-p)-2((s^2-p)\tau-sp),\\
E_4&=1-(s^3-2sp)\tau+(s^2-p)p.
\end{aligned}
\]

Alle vier müssen verschwinden. Die tatsächlichen ganzzahligen Generatoren des beigefügten Zertifikats sind genau

\[
(G_1,G_2,G_3,G_4)=(8E_1,16E_2,8E_3,8E_4).
\]

Die nichtnull Skalierungsfaktoren ändern das Ideal über Q nicht. Vier konkrete Konsequenzen lauten

\[
\begin{aligned}
K_1&=(p-s+1)(p+s-3),\\
K_2&=(s-2)(p-s+1),\\
K_3&=s(s-2)^3(s^2+2s+4),\\
K_4&=8Cs+32p-s^4+2s^3+4s^2-40s+32.
\end{aligned} \tag{3}
\]

**Vollständiges algebraisches Zertifikat:** `compact_membership.json` enthält alle sechzehn rationalen Multiplikatorpolynome U_ji mit

\[
K_j=\sum_{i=1}^4U_{ji}G_i\qquad(j=1,2,3,4).
\]

Jede dieser vier Identitäten wurde durch exaktes Ausmultiplizieren über Q geprüft. Jeder Summand hat Gesamtgrad höchstens zehn. Die Multiplikatoren sind sowohl als rationale Polynomausdrücke als auch als vollständige Monom-Koeffizienten-Listen gespeichert; der unabhängige Endverifier vergleicht auch diese beiden Darstellungen.

Die Identitäten wurden zunächst mit nachgeführten Buchberger-Darstellungen unabhängig gefunden. Ein rationales lineares Gleichungssystem mit Gradgrenze zehn lieferte anschließend kleinere vollständige Zertifikate. **Der Endverifier benutzt keine Gröbnerbasisberechnung.** Er leitet die Ausgangsgleichungen aus den fünf Formen her und prüft die gespeicherten Polynomidentitäten unmittelbar. Zusätzlich wurden die fünf Idealmitgliedschaften des parallelen Eliminationsagenten in dessen anderen drei Koordinaten unabhängig überprüft. Dieser zweite Satz von Identitäten ist ein zusätzlicher Gegencheck und für den vorstehenden Beweis nicht erforderlich.

## 4. Abschluss ohne weitere Elimination

Es gilt s≠0. Wäre s=2, so ergäbe K_1=0 die Gleichung (p−1)²=0, also p=1. Dann wäre

\[
(d-h)^2=s^2-4p=0,
\]

im Widerspruch zu h≠d. Also ist s≠2. Aus K_3=0 folgt deshalb

\[
s^2+2s+4=0.
\]

Aus K_2=0 folgt p=s−1. Nach dieser Ersetzung und Reduktion modulo s²+2s+4 wird K_4 gleich 8s(C−3). Da s≠0, folgt C=3. Die Rekonstruktionsformeln reduzieren sich zu

\[
a=4+3s/2,\qquad B=C=3,\qquad p=s-1.
\]

Damit gilt

\[
(z-d)(z-h)=z^2-sz+p=(z-1)(z-s+1).
\]

Also ist d=1 oder h=1. Wegen b²=c²=3 gilt c=b oder c=−b. Bei d=1 ist g_3 daher gleich g_1 oder g_2; bei h=1 ist g_4 gleich einer dieser beiden Formen. Das beweist das neue Teillemma und widerspricht insbesondere zehn verschiedenen Wurzeln. □

## 5. Tatsächlich ausgeführte Prüfungen und Dateien

`audit_even_fixed.py` liest die bytegetreue Kopie `next_even_fixed_system_input.json` des aktuellen even-fixed-Systems. Es kontrolliert die fünf Ausgangsformen, berechnet ihre ungeraden Potenzkoeffizienten sowie die ungerade Produktkomponente neu, prüft den Unabhängigkeitsminor, die dividierte Differenz, sämtliche notwendigen Gleichungen, die genauen Generator-Skalen und alle vier expliziten Mitgliedschaftsidentitäten. Es prüft außerdem die algebraischen Schlussidentitäten und sämtliche vier möglichen Formkollisionen. Als unabhängige Gegenprüfung werden die fünf weiteren Mitgliedschaftszertifikate aus `other_odd_membership_input.json` verifiziert. Die tatsächlich bestandenen Assertions werden in `audit_even_fixed.json` und `audit_even_fixed.log` protokolliert.

`compact_membership.py` erzeugt das kompakte Zertifikat eigenständig durch rationale lineare Algebra; es benötigt weder eine vorgegebene Gröbnerbasis noch die große Zwischenzertifikatdatei. `track_odd_groebner.py` und die zugehörigen Protokolle dokumentieren lediglich die alternative Entdeckung. Die endgültige Beweiskontrolle ist von deren Berechnung unabhängig.

Die neue unsymmetrische Aussage benutzt keine externe Literaturbehauptung. Für die symmetrischen Randfälle wird ausschließlich der ausdrücklich bezeichnete und bereits überprüfte R34/R35-Projektsatz verwendet. Es wird keine offene Aussage zur Hodge-Vermutung, zu algebraischen Zykeln oder zur Existenz weiterer Konfigurationen als Lemma eingeschleust.

## 6. Genau nächster Test und Grenzen

Im vorbereiteten monischen even-fixed-Sechsparameterchart verbleibt der Ast **c+e≠0** mit den ursprünglichen Rang-, Wurzel- und Trägerbedingungen. Genau dieser Rest ist als nächster Test zu untersuchen. Die Sekantenrechnung dieses Dokuments setzt e=−c voraus und darf dort nicht unverändert weiterverwendet werden. Weitere Koeffizienten- und Rangcharts sowie die allgemeine rationale Hodge-Vermutung bleiben von diesem Teilergebnis unentschieden.
