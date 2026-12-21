# R38: Eine einzige Standardkarte nach Umbenennung und Koordinatenwechsel

Datum: 6. Dezember 2026. Status: **elementar vollständig hergeleitete Teilbehauptung**, unabhängig gegengeprüft; zusätzliche exakte Identitätsprüfungen in `verify_general_pivot.py`. Die Aussage betrifft die Kartendeckung des allgemeinen Siebenparameteransatzes, nicht dessen Existenz oder Leerheit und nicht die allgemeine Hodge-Vermutung.

## 1. Präzise Aussage

Sei (K) ein algebraisch abgeschlossener Körper der Charakteristik null. Seien (f_0,\ldots,f_4\in K[x,y]_2) fünf binäre quadratische Formen, deren insgesamt zehn projektive Nullstellen einfach und paarweise verschieden sind. Setze

\[
V=\operatorname{span}_K(f_0^5,\ldots,f_4^5)\subset H^0(\mathbf P^1,\mathcal O(10)).
\]

Es gelte \(\dim V=4\), und die dann eindeutige lineare Relation bis auf einen Faktor habe vollen Träger:

\[
\sum_{i=0}^4 r_i f_i^5=0,\qquad r_i\ne0\quad(0\le i\le4).
\]

Dann besitzen **mindestens zwei der zehn Nullstellen** einen Jet-Auswertungsrang drei:

\[
\operatorname{rank}\bigl(V\longrightarrow\mathcal O(10)_p/\mathfrak m_p^3\mathcal O(10)_p\bigr)=3.
\]

Hier sind Jets der Ordnung zwei gemeint: Wert, erste und zweite Ableitung, also Länge drei. Die Formulierung ist unabhängig von lokaler Koordinate und lokaler Trivialisierung.

Nach einer Permutation der fünf Formen, einem projektiven Koordinatenwechsel und individueller Skalierung der Formen kann man daher

\[
f_0=xy,\qquad f_1=(x-y)(x-\ell y),\qquad
f_i=x^2+b_i xy+d_i y^2\quad(2\le i\le4)
\]

erreichen, so dass der Koeffizientenminor der Potenzen \(f_1^5,f_2^5,f_3^5\) in den Zeilen \((0,1,2)\), bezogen auf \(x^{10-j}y^j\), **ungleich null** ist. Tatsächlich sind dann alle vier Dreispaltenminoren dieser drei Zeilen ungleich null.

Die zusätzliche Bedingung \(P=\prod_{i=0}^4f_i\in V\), die zum Forschungsansatz gehört, wird für diesen Satz nicht benötigt. Sie bleibt unter sämtlichen verwendeten Transformationen erhalten.

## 2. Wronskianabschätzung ohne vorausgesetzten globalen Satz

Wähle zunächst eine affine Koordinate \(t\), deren Punkt im Unendlichen keine der zehn Nullstellen ist. Die Elemente von \(V\) werden dadurch zu Polynomen vom Grad höchstens zehn. Durch Gaußelimination nach Graden besitzt \(V\) eine Basis \(q_0,\ldots,q_3\) mit verschiedenen Graden

\[
0\le n_0<n_1<n_2<n_3\le10.
\]

Definiere den Wronskian

\[
W(t)=\det\bigl(q_j^{(i)}(t)\bigr)_{0\le i,j\le3}.
\]

Sein führender Koeffizient ist das Produkt der führenden Koeffizienten der \(q_j\) mit

\[
\det\bigl((n_j)_i\bigr)_{i,j=0}^3
=\prod_{0\le i<j\le3}(n_j-n_i),
\]

wobei \((n)_i=n(n-1)\cdots(n-i+1)\). Die Determinantenidentität folgt daraus, dass die fallenden Fakultäten monische Polynome der Grade \(0,1,2,3\) sind; elementare Zeilenoperationen führen zur Vandermondedeterminante. Der Faktor ist in Charakteristik null ungleich null. Somit

\[
W\ne0,\qquad \deg W=\sum_{j=0}^3n_j-6\le7+8+9+10-6=28.
\]

An einem endlichen Punkt \(p\) wähle mittels konstanter Basiswechsel eine an die Verschwindungsfiltration angepasste Basis mit Ordnungen

\[
0\le a_0<a_1<a_2<a_3.
\]

Die gleiche Vandermonderechnung mit den führenden lokalen Termen ergibt exakt

\[
\operatorname{ord}_p W=\sum_{j=0}^3a_j-6.
\]

Konstante Basiswechsel multiplizieren \(W\) nur mit einer von null verschiedenen Konstanten. Daher ist diese lokale Rechnung mit dem zuvor gewählten \(W\) vereinbar. Insbesondere sind sämtliche lokalen Ordnungen nichtnegativ.

## 3. Mindestens zwei gute Nullstellen

An jeder der zehn Nullstellen \(p\) besitzt die zugehörige fünfte Potenz wegen der Einfachheit der quadratischen Nullstelle Verschwindungsordnung genau fünf. Also enthält die Verschwindungsfiltration von \(V\) ein nichttriviales Element der Ordnung fünf und es gilt \(a_3\ge5\). Zusammen mit \(a_j\ge j\) folgt

\[
\operatorname{ord}_pW\ge0+1+2+5-6=2.
\]

Der Rang der Jet-Auswertung modulo \((t-p)^3\) ist genau die Anzahl der \(a_j\), die höchstens zwei sind. Ist dieser Rang höchstens zwei, dann gilt \(a_2\ge3\), und daher

\[
\operatorname{ord}_pW\ge0+1+3+5-6=3.
\]

Sind \(k\) der zehn Nullstellen von diesem schlechten Typ, so liefern diese zehn verschiedenen endlichen Punkte mindestens

\[
3k+2(10-k)=20+k
\]

Nullstellen des nichttrivialen Polynoms \(W\), mit Vielfachheiten gezählt. Wegen \(\deg W\le28\) gilt \(k\le8\). **Mindestens zwei Nullstellen sind also gut.**

Diese Folgerung benutzt nur die zehn verschiedenen einfachen Nullstellen und \(\dim V=4\). Die volle Relation wird erst im nächsten Schritt benötigt.

## 4. Von einer guten Nullstelle zum vorbereiteten Standardminor

Wähle eine gute Nullstelle \(p\). Benenne die zugehörige quadratische Form in \(f_0\) um; sei \(q\) ihre zweite Nullstelle. Sende \(p\) auf \((1:0)\) und \(q\) auf \((0:1)\). Nach Skalierung ist \(f_0=xy\).

Keine andere quadratische Form verschwindet an \(p\) oder \(q\). Deshalb sind ihre Koeffizienten von \(x^2\) und \(y^2\) ungleich null; insbesondere kann jede Form bezüglich \(x^2\) monisch normiert werden. Im lokalen Parameter \(t=y/x\) um \(p\) lauten die Formen also \(1+b_i t+d_i t^2\), mit \(d_i\ne0\).

Koordinatenwechsel und Trivialisierungswechsel erhalten den Jet-Rang. Explizit führt \(t=\alpha u+\beta u^2+O(u^3)\), \(\alpha\ne0\), und Multiplikation mit einer Einheit \(m_0+m_1u+m_2u^2+O(u^3)\), \(m_0\ne0\), auf den Jetkoeffizienten zu der Matrix

\[
\begin{pmatrix}
m_0&0&0\\
m_1&m_0\alpha&0\\
m_2&m_1\alpha+m_0\beta&m_0\alpha^2
\end{pmatrix},
\]

deren Determinante \(m_0^3\alpha^3\ne0\) ist.

Die Potenz \(f_0^5=x^5y^5\) verschwindet an \(p\) in Ordnung fünf. Ihre Koeffizienten in den Zeilen \(0,1,2\) sind daher null. Somit hat die \(3\times4\)-Matrix \(J\) dieser Zeilen der übrigen Potenzen Rang drei:

\[
J=\begin{pmatrix}
1&1&1&1\\
5b_1&5b_2&5b_3&5b_4\\
5d_1+10b_1^2&5d_2+10b_2^2&5d_3+10b_3^2&5d_4+10b_4^2
\end{pmatrix}.
\]

Die volle fünfte-Potenzen-Relation beschränkt sich auf

\[
J(r_1,r_2,r_3,r_4)^{\mathsf T}=0,
\]

mit sämtlichen \(r_i\ne0\). Da \(\ker J\) eindimensional ist, kann kein Dreispaltenminor verschwinden: Andernfalls wäre ein nichttrivialer Kernvektor mit einer Nullkoordinate vorhanden, im Widerspruch dazu, dass jeder Kernvektor ein Vielfaches des voll unterstützten Vektors \((r_1,r_2,r_3,r_4)\) ist. Äquivalent sind die vier signierten maximalen Minoren proportional zu diesem Vektor.

Wähle nun eine beliebige der vier übrigen Formen als \(f_1\). Ein verbleibender diagonaler Koordinatenwechsel, der \(p,q\) festhält, kann eine ihrer beiden Nullstellen auf \((1:1)\) senden. Nach monischer Normierung hat sie die Form

\[
f_1=(x-y)(x-\ell y),\qquad \ell\ne0,1.
\]

Die Nichtverschwindung aller betrachteten Minoren bleibt erhalten, denn die Jettransformation ist invertierbar und die individuellen Spaltenskalierungen sind ungleich null. Damit ist der vorbereitete Minor mit Zeilen \((0,1,2)\) und Spalten \((1,2,3)\) überall nach den erlaubten Umbenennungen und Koordinatenwechseln verfügbar.

**Die Aussage behauptet nicht, dass derselbe Minor in jeder schon vorab festgelegten Beschriftung und Koordinate ungleich null ist.** Sie deckt die Konfigurationen modulo den gerade explizit ausgeführten Transformationen.

## 5. Exakter Abgleich mit dem Eingabesystem

Für die drei Spalten \(1,2,3\) lautet der Minor

\[
\Delta=25\bigl[(b_2-b_1)(d_3-d_1+2b_3^2-2b_1^2)
-(b_3-b_1)(d_2-d_1+2b_2^2-2b_1^2)\bigr].
\]

Nach \(b_1=-(1+\ell),d_1=\ell\) stimmt diese Formel exakt mit `delta` in `../../R37_Final/next_general_system.json` überein. Das Skript prüft dies durch vollständiges symbolisches Ausmultiplizieren über den rationalen Zahlen. Es überprüft ferner die Wronskian-Vandermondeidentität, die lokale Jettransformation, die vier Kofaktoridentitäten und die benötigten Kopfkoeffizienten.

Die Vergleichsdatei bereitet 120 verschiedene Zeilentripel vor. Der vorliegende Satz beseitigt die Pflicht, diese 120 Karten getrennt auf Leerheit zu prüfen, **sofern** eine Leerheitsprüfung der Standardkarte tatsächlich alle ursprünglichen Nichtverschwindungsbedingungen und übrigen Gleichungen berücksichtigt. Eine solche Leerheitsprüfung wurde in diesem Teilbeitrag nicht durchgeführt.

## 6. Zusätzlich überprüfte Aussagen bei festgehaltener Koordinate

Diese beiden schwächeren Aussagen benötigen \(P\in V\), erklären aber die ursprüngliche Pivotfrage ohne Wronskian.

### 6.1 Acht Karten reichen bei festem \(f_0=xy\)

Lösche aus der vollständigen \(11\times5\)-Potenzmatrix die Zeile fünf und die Spalte \(f_0^5\). Die entstehende \(10\times4\)-Matrix \(A\) hat Rang drei: Das Löschen der Zeile fünf realisiert den Quotienten nach der von \(f_0^5\) erzeugten Geraden in \(V\). Der Produktvektor besitzt Koeffizienten \(P_0=0,P_1=1\). Weil \(P\in V\), sind deshalb die Zeilen null und eins von \(A\) linear unabhängig. Sie können mit mindestens einer weiteren Zeile

\[
j\in\{2,3,4,6,7,8,9,10\}
\]

zu Rang drei ergänzt werden. Die volle Relation erzwingt wiederum alle Dreispaltenminoren dieses Zeilentripels ungleich null. Somit reichen bei festgehaltenen Koordinaten acht Karten mit festen Spalten \((1,2,3)\).

### 6.2 Endpunktkarte außerhalb einer genauen Ausnahme

Sind \(d_1^5,\ldots,d_4^5\) nicht alle gleich, sind die Zeilen null und zehn unabhängig. Weil \(P_0=P_{10}=0\), aber \(P_1=1\), liegt Zeile eins nicht in ihrem Spann. Daher hat das Zeilentripel \((0,1,10)\) Rang drei und jeder seiner Dreispaltenminoren ist ungleich null. Für die ersten drei Spalten lautet der Minor

\[
\Delta_{0,1,10}=5\bigl[(b_2-b_1)(d_3^5-d_1^5)
-(b_3-b_1)(d_2^5-d_1^5)\bigr].
\]

Es wird kein \(b_i\ne0\) vorausgesetzt. Die Ausnahme \(d_1^5=\cdots=d_4^5\) bedeutet intrinsisch, dass die beiden Auswertungsfunktionale von \(V\) an den zwei Nullstellen von \(f_0\) proportional sind. Da die Potenzen keinen gemeinsamen Nullpunkt haben, ist der durch \(V\) definierte Morphismus nach \(\mathbf P(V^*)\) überall definiert; er identifiziert dann diese beiden Punkte. Diese Ausnahme wurde hier weder ausgeschlossen noch als stets durch eine andere Wahl von \(f_0\) vermeidbar bewiesen. Der Hauptsatz benötigt ihre Klärung nicht.

## 7. Status, Quellen und nächster Test

**Bekannte algebraische Grundlagen:** Vandermondedeterminante, Gaußelimination, lokale Verschwindungsfiltration, maximaler Minorenvektor einer Matrix. Die benötigte Wronskianschätzung wird hier vollständig aus diesen Grundlagen bewiesen; kein externer Ramifikationssatz und keine offene Hodge-Aussage wird als Lemma eingesetzt.

**Eigener überprüfter Befund dieses Laufs:** Die mindestens zwei guten Nullstellen und die dadurch bewiesene globale Abdeckung durch die vorbereitete Standardkarte nach Permutation und projektivem Koordinatenwechsel. Die Datei enthält keine Behauptung über historische Neuheit in der mathematischen Literatur.

Die bytegleiche Eingabekopie wird paketrelativ als `inputs/r37_general_system.json` gelesen. Es wurde weder eine numerische Suche noch eine Gröbnerbasisrechnung ausgeführt.

**Offene Lücke des Gesamtansatzes:** Das Siebenparameterideal auf der jetzt global ausreichenden Standardkarte ist noch nicht entschieden. Aus der Kartendeckung folgt weder ein geeignetes Konfigurationsbeispiel noch dessen Ausschluss. Der Zusammenhang dieses begrenzten geometrischen Ansatzes mit einer allgemeinen Hodge-Lösung bleibt unverändert offen.

**Genau der nächste Test:** Das vorbereitete System auf der Standardkarte \(\Delta\ne0\) algebraisch entscheiden, wobei sämtliche fünf Relationskoeffizienten sowie Diskriminanten und paarweisen Resultanten als Nichtverschwindungsbedingungen berücksichtigt werden. Ein Leerheitszertifikat müsste ein überprüfbares saturiertes Ideal- oder äquivalentes algebraisches Zertifikat liefern; ein aufgefundener Punkt müsste alle Gleichungen und Nichtverschwindungsbedingungen exakt erfüllen. Ein weiterer Kartenwechsel ist dazu nicht mehr als unabhängige Restpflicht nötig.
