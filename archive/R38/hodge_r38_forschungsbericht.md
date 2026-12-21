# Mathe Forschung — R38: eine Standardkarte für den allgemeinen Formenansatz

**Forschungsdatum:** 6. Dezember 2026.
**Status:** vollständiger Beweis einer Kartenabdeckung; das anschließende Existenzideal bleibt offen. Kein Beweis oder Gegenbeispiel zur allgemeinen rationalen Hodge-Vermutung.

## 1. Konkretes abgeschlossenes Ergebnis

Die in der aktuellen Vorgängerversion 24 ausdrücklich offene Frage, ob nach Ausschluss einer Rangkarte noch 119 weitere Karten behandelt werden müssen, ist entschieden:

> Unter den ursprünglichen Voraussetzungen besitzt jede mögliche Konfiguration nach Umbenennung der fünf Formen, einem projektiven Koordinatenwechsel und individuellen Skalierungen einen Repräsentanten in der bereits gespeicherten Standardkarte. Ihre Pivotzeilen sind **0, 1, 2**, ihre Pivotspalten **1, 2, 3**.

Die vierzehn Gleichungen und fünfzig offenen Listeneinträge des vorbereiteten Siebenparametersystems bleiben vollständig unverändert. Neu ist der Beweis, dass diese eine Karte für die **gesamte Existenzfrage dieses Formenansatzes** genügt. Die Standardkarte wird nicht als bereits leer oder nichtleer ausgegeben.

Die entscheidende Zwischenbehauptung ist stärker als für die ursprüngliche Aufgabe nötig: Bei zehn verschiedenen Wurzelpunkten und einem vierdimensionalen Spann der fünften Potenzen haben **mindestens zwei** dieser Wurzelpunkte Rang drei für die Auswertung von Wert, erster und zweiter Ableitung. Die Produktzugehörigkeit, Formenrang drei und die dreißig R37-Invarianten werden für diese Behauptung nicht verwendet.

Dies ist neuer Inhalt gegenüber dem tatsächlich gelesenen konsolidierten Abschluss in Version 24. Der bekannte Wronskianbaustein aus R33 wird hier mit einem konkreten neuen Zweck verwendet: Er beweist eine vollständige Normalisierungs- und Kartenabdeckung. Es wird keine Priorität gegenüber der mathematischen Literatur beansprucht.

## 3. Genaue Aussage und Voraussetzungen

Sei $K$ ein algebraisch abgeschlossener Körper der Charakteristik null. Seien

\[
f_0,\ldots,f_4\in K[x,y]_2\setminus\{0\},\qquad
P=\prod_{i=0}^4f_i,
\]

und gelte:

1. $P$ hat zehn verschiedene Nullstellen in $\mathbb P^1(K)$.
2. Der Vektorraum $V=\operatorname{span}_K(f_0^5,\ldots,f_4^5)\subset H^0(\mathbb P^1,\mathcal O(10))$ hat Dimension vier.

Für einen Punkt $p$ bezeichnet $j_p^2$ die Auswertung der Taylorentwicklung bis einschließlich Ordnung zwei. Nach Wahl eines lokalen Parameters und einer Trivialisierung ist dies die lineare Abbildung

\[
j_p^2:V\longrightarrow K[t]/(t^3).
\]

Gemeint ist also **Jetordnung zwei mit drei Koeffizienten**, nicht die Auswertung bis zur dritten Ableitung. Der Rang ist von Parameter und Trivialisierung unabhängig.

**Satz A — gute Wurzelpunkte.** Mindestens zwei der zehn Wurzeln von $P$ erfüllen $\operatorname{rank}j_p^2=3$. Die beiden Punkte dürfen Wurzeln derselben quadratischen Form sein.

Nehme zusätzlich an, dass die eindeutige Potenzrelation volle Unterstützung hat:

\[
\sum_{i=0}^4r_i f_i^5=0,\qquad r_i\ne0\quad\text{für alle }i.
\]

**Satz B — vollständige Standardkartenabdeckung.** Dann gibt es nach den genannten Transformationen eine Normalform

\[
g_0=xy,\qquad g_1=(x-y)(x-\ell y),\qquad
g_i=x^2+b_i xy+d_i y^2\quad(i=2,3,4),
\]

für die der Minor mit Zeilen $0,1,2$, Spalten $1,2,3$ der Potenzkoeffizientenmatrix nicht null ist. Zeile $j$ bezeichnet den Koeffizienten von $x^{10-j}y^j$.

Beide Sätze gelten nach Erweiterung jedes Grundkörpers der Charakteristik null auf einen algebraischen Abschluss. Eine Normalisierung schon über $\mathbb Q$ wird nicht behauptet. Für die geometrische Existenzfrage des gespeicherten Ideals über $\overline{\mathbb Q}$ beziehungsweise $\mathbb C$ ist diese Reichweite ausreichend.

## 4. Vollständiger Beweis von Satz A

### 4.1 Ein nichtnulliger Wronskian mit Grad höchstens 28

Wähle zunächst eine affine Koordinate $t$, deren unendlicher Punkt nicht zu den zehn Wurzeln gehört. Die Elemente von $V$ sind dann Polynome vom Grad höchstens zehn.

Durch konstante Basisoperationen erhält man eine Basis $s_0,s_1,s_2,s_3$ mit verschiedenen Graden

\[
n_0<n_1<n_2<n_3\le10.
\]

Setze

\[
W(t)=\det\bigl(s_j^{(i)}(t)\bigr)_{0\le i,j\le3}.
\]

Schreibt man die Leitkoeffizienten der $s_j$ als $c_j\ne0$, ist der oberste mögliche Koeffizient von $W$

\[
\left(\prod_{j=0}^3c_j\right)
\det\bigl((n_j)_i\bigr)_{0\le i,j\le3}
=\left(\prod_{j=0}^3c_j\right)
\prod_{i<j}(n_j-n_i),
\]

wobei $(n)_i=n(n-1)\cdots(n-i+1)$. Dieser Koeffizient ist in Charakteristik null nicht null. Daher ist $W\ne0$, und

\[
\deg W=n_0+n_1+n_2+n_3-6
\le7+8+9+10-6=28.
\tag{1}
\]

Die Vandermondeformel und die Reduktion auf verschiedene Ordnungen sind klassische Wronskianbausteine; siehe Bostan–Dumas, Theorem 2 und Lemmas 1–3. Hier sind sie für den benötigten Polynomfall vollständig ausgeschrieben. Die Gradkonvention in Purbhoo §1.1 ist $V\subset\mathbb C_{n-1}[t]$, $\dim V=d$, also $d(n-d)=4(11-4)=28$.

### 4.2 Lokale Verschwindungsordnungen

An einem Punkt $p$ wähle eine durch konstante Basisoperationen angepasste Basis mit verschiedenen lokalen Ordnungen

\[
0\le a_0<a_1<a_2<a_3.
\]

Dasselbe Vandermondeargument, diesmal für die niedrigsten Taylorpotenzen, ergibt exakt

\[
\operatorname{ord}_pW=a_0+a_1+a_2+a_3-6.
\tag{2}
\]

Basiswechsel multiplizieren $W$ lediglich mit einer nichtnulligen Konstante. Formel (2) entspricht auch Laksov, Theorem 15(ii), im Fall der Charakteristik null.

Ist $p$ eine Wurzel von $f_i$, hat $f_i^5\in V$ dort **genau** Ordnung fünf, weil die Wurzel einfach ist. Also ist $a_3\ge5$. Wegen der verschiedenen nichtnegativen Ordnungen sind außerdem $a_0\ge0,a_1\ge1,a_2\ge2$. Folglich

\[
\operatorname{ord}_pW\ge0+1+2+5-6=2.
\tag{3}
\]

Hat $j_p^2$ Rang höchstens zwei, sind höchstens zwei der $a_i$ kleiner als drei; deshalb ist $a_2\ge3$, und

\[
\operatorname{ord}_pW\ge0+1+3+5-6=3.
\tag{4}
\]

### 4.3 Die vollständige Zählung

Sei $b$ die Anzahl der zehn Wurzeln mit Rang höchstens zwei. Alle zehn Punkte liegen in der gewählten affinen Karte und sind verschieden. Aus (1), (3) und (4) folgt

\[
28\ge\deg W\ge2(10-b)+3b=20+b.
\]

Daher ist $b\le8$. Mindestens zwei Wurzelpunkte haben den benötigten Rang drei. Damit ist Satz A bewiesen.

Diese Abschätzung ist ein Argument über beliebige Körper der Charakteristik null. Es ist kein Schluss aus numerischen Beispielen oder aus einer endlichen Suche nach Formkonfigurationen.

## 5. Vollständiger Beweis von Satz B

### 5.1 Zulässige Normalisierung

Wähle eine gute Wurzel $p$ aus Satz A und benenne ihre quadratische Form als $f_0$. Sei $q\ne p$ deren andere Wurzel. Wähle eine beliebige andere Form als $f_1$ und eine ihrer Wurzeln $r$. Die zehn verschiedenen Wurzeln sichern insbesondere, dass $p,q,r$ verschieden sind.

Ein projektiver Koordinatenwechsel bringt

\[
p\mapsto(1:0),\quad q\mapsto(0:1),\quad r\mapsto(1:1).
\]

Nach individuellen Skalierungen ist $g_0=xy$. Die vier anderen Formen haben bei $(1:0)$ keinen Nullpunkt, also einen nichtnulligen $x^2$-Koeffizienten; sie lassen sich sämtlich monisch normieren. Es folgt

\[
g_1=(x-y)(x-\ell y),\quad \ell\ne0,1,
\qquad g_i=x^2+b_i xy+d_i y^2\ (i=2,3,4).
\]

Die zweite Wurzel von $g_1$ ist endlich und weder null noch eins, weil sie von den drei bereits festgelegten Wurzeln verschieden ist.

Bei einem lokalen Parameterwechsel $t=\varphi(u)$ mit $\varphi'(0)\ne0$ und einer Trivialisierungsänderung durch eine Einheit $m(u)$ verändert sich die Auswertung bis Ordnung zwei durch eine invertierbare Dreiecksmatrix. Ihre Determinante ist

\[
m(0)^3\varphi'(0)^3\ne0.
\]

Der gute Rang am ausgewählten Punkt bleibt deshalb erhalten. Individuelle Formskalierungen multiplizieren Potenzspalten nur mit nichtnulligen Skalaren.

### 5.2 Warum gerade der gespeicherte Minor nicht null ist

Verwende am Punkt $(1:0)$ den Parameter $t=y/x$. Die Spalte von $g_0^5=t^5$ verschwindet in den ersten drei Koeffizienten. Setze $b_1=-(1+\ell)$, $d_1=\ell$. Die Kopfmatrix der vier anderen Potenzen lautet

\[
J=\begin{pmatrix}
1&1&1&1\\
5b_1&5b_2&5b_3&5b_4\\
10b_1^2+5d_1&10b_2^2+5d_2&10b_3^2+5d_3&10b_4^2+5d_4
\end{pmatrix}.
\tag{5}
\]

Da $p$ gut ist, hat $J$ Rang drei. Die volle Potenzrelation liefert

\[
J(r_1,r_2,r_3,r_4)^{\mathsf T}=0,
\qquad r_1r_2r_3r_4\ne0.
\]

Der Kern von $J$ ist eindimensional. Der Vektor ihrer vorzeichenbehafteten maximalen Minoren liegt ebenfalls im Kern und ist wegen Rang drei nicht null. Er ist daher ein nichtnulliges Vielfaches des vollen Relationsvektors. **Alle vier** maximalen Minoren sind folglich nicht null.

Insbesondere ist der Minor der Spalten $1,2,3$ invertierbar. In kompakter Form ist er

\[
\delta=25\det\begin{pmatrix}
1&1&1\\
b_1&b_2&b_3\\
2b_1^2+d_1&2b_2^2+d_2&2b_3^2+d_3
\end{pmatrix}\ne0.
\tag{6}
\]

Nach $b_1=-(1+\ell),d_1=\ell$ ist (6) exakt das bereits gespeicherte `delta` in `inputs/r37_general_system.json`. Dies wurde aus den Formen unabhängig rekonstruiert und nicht nur anhand der Variablennamen angenommen. Satz B ist bewiesen.

### 5.3 Erhaltung der übrigen Voraussetzungen

Für $g_i=s_i(f_i\circ T)$ mit $s_i\ne0$ und $T\in\mathrm{GL}_2(K)$ werden die Relationskoeffizienten zu $r_i/s_i^5$; volle Unterstützung bleibt erhalten. Ist $P=\sum\lambda_i f_i^5$, so gilt

\[
\prod g_i=\sum_i\frac{(\prod_j s_j)\lambda_i}{s_i^5}\,g_i^5.
\]

Auch Produktzugehörigkeit, Wurzelverschiedenheit und beide Ränge bleiben damit erhalten. Die dreißig R37-Bedingungen sind nach dem dort bewiesenen kovarianten Transformationsgesetz ebenfalls invariant als Nichtnullbedingungen.

Die Abdeckung behauptet **nicht**, dass ein beliebig vorab festgelegter Repräsentant einen nichtnulligen Standardminor besitzt. Die bewiesene Wahl der Wurzel, Umbenennung und Koordinatenänderung sind Bestandteil des Satzes.

## 6. Genaue Verbindung zur bekannten Residualoktik

Als homogene Sektion hat der Wronskian Grad 28. Wegen (3) ist er durch $P^2$ teilbar:

\[
W=P^2Q,\qquad 0\ne Q\in H^0(\mathbb P^1,\mathcal O(8)).
\]

Diese Teilbarkeit und der Restgrad acht stehen bereits im R33-Protokoll. Neu verwendet und geprüft wird die genaue Deutung seiner Werte an den zehn Wurzeln:

\[
\operatorname{rank}j_p^2=3
\iff\operatorname{ord}_pW=2
\iff Q(p)\ne0.
\tag{7}
\]

Für den ersten Schritt: Hat die Jetabbildung Rang drei, ist ihr Kern eindimensional und enthält $f_i^5$. Also ist der Kern genau $K f_i^5$, und die Verschwindungsfolge lautet zwingend $(0,1,2,5)$. Umgekehrt lässt Gewicht zwei unter den bereits bewiesenen Mindestordnungen nur diese Folge zu.

Eine lokale Identität macht die Brücke explizit. Für die geordnete Basis $(f_i^5,s_1,s_2,s_3)$, einen lokalen Parameter mit $p=0$ und eine einfache Nullstelle von $f_i$ gilt

\[
[t^2]W=-120\,f_i'(0)^5
\det\bigl([t^j]s_k\bigr)_{j=0,1,2;\,k=1,2,3}.
\tag{8}
\]

Der Faktor $-120$ stammt aus der dritten Ableitung des führenden Terms von $f_i^5$, dem Zeilenwechsel und der zweiten Ableitung der übrigen Spalten. Die Identität wurde symbolisch überprüft. Die schlechte Wurzelmenge ist somit genau der gemeinsame Nullstellenort von $P$ und $Q$; eine nichtnullige Oktik kann höchstens acht der zehn verschiedenen Wurzeln enthalten.

Dies liefert auch eine konkrete Auswahlvorschrift: Ein gegebener zulässiger Punkt wird anhand einer Wurzel von $P$, an der $Q\ne0$ gilt, in die Standardkarte gebracht. Ein solcher zulässiger Punkt wurde hier nicht konstruiert.

## 7. Prüfumfang, tatsächlich ausgeführte Programme und Quellen

Drei parallele Agenten prüften die Herleitung unabhängig: elementare Grad- und Ordnungsargumente, die Normalisierungs- und Kernschritte sowie die geometrische Wronskianinterpretation. Entscheidend sind die ausgeschriebenen Beweise und Identitäten; übereinstimmende Modellaussagen ersetzen keinen Beweis.

Die endgültigen Hauptprogramme sind:

| Programm | Tatsächliche exakte Prüfungen | Zweck |
|---|---:|---|
| `general_pivot/verify_general_pivot.py` | 20 | Vandermonde, Jettransformation, voller Kofaktorkern und Abgleich des Standardminors. |
| `general_audit/verify_wronskian_cover.py` | 28 | Unabhängige Kettenregel-, Grad-, Kofaktor- und Koeffizientenprüfung. |
| `general_geometry/verify_wronskian_geometry.py` | 36 | Unendlichübergang, lokale Wronskianidentität, exakte Verschwindungsfolge und Pivotabgleich. |
| `prepare_general_test.py` | 150 | Rekonstruktion des gesamten gespeicherten Gleichungssystems und unveränderte Übernahme aller offenen Faktoren. |

`run_checks.py` führt diese vier Programme aus. Der tatsächliche zusammengeführte Lauf steht in `verification_summary.json`, die unveränderten Ausgaben unter `final_checks/`. Umgebung: Python 3.12.16, SymPy 1.14.0. Alle algebraischen Rechnungen verwenden exakte Ganzzahlen beziehungsweise rationale Zahlen. Keine Gröbnerbasis oder Sättigung des allgemeinen Siebenparameterideals wurde in dieser Runde berechnet.

Die Prüfer kontrollieren unter anderem endlich viele mögliche ganzzahlige Gradfolgen innerhalb der feststehenden Schranke zehn. Das bestätigt nur die im Beweis bereits allgemein hergeleiteten Ungleichungen; es ist keine endliche Suche nach zulässigen Formen und kein Ersatz für den Wronskianbeweis. Die vier Programme sind nicht vier formal unabhängige Beweisassistentenzertifikate. Lean-/Coq-Verifikation oder externe Begutachtung wird nicht behauptet.

**Gelesene Primärquellen:**

- Alin Bostan und Philippe Dumas, *Wronskians and linear independence*, Theorem 2 und Lemmas 1–3: Charakteristik-null-Nichtverschwindung, Vandermondedeterminante und angepasste lokale Basis. [arXiv:1301.6598](https://arxiv.org/abs/1301.6598), [PDF](https://arxiv.org/pdf/1301.6598).
- Dan Laksov, *Wronskians and Plücker formulas for linear systems on curves*, Ann. Sci. ENS 17 (1984), 45–66, §6, Theorem 15(ii), Seiten 61–63: lokale Wronskianordnung aus der Verschwindungsfolge. [Originalpublikation](https://www.numdam.org/article/ASENS_1984_4_17_1_45_0.pdf), DOI [10.24033/asens.1465](https://doi.org/10.24033/asens.1465).
- Kevin Purbhoo, *Jeu de taquin and a monodromy problem for Wronskians of polynomials*, §1.1: Gradkonvention und Wronskiabbildung. [arXiv:0902.1321](https://arxiv.org/abs/0902.1321), [PDF](https://arxiv.org/pdf/0902.1321). Für die Schranke wird die explizite Haupttextkonvention $\mathbb C_{n-1}[z]$ verwendet.
- Für die archivierten Zwischenprüfungen wurden zusätzlich Reznick, [arXiv:1903.11569](https://arxiv.org/abs/1903.11569), Theorem 1.1, und der Nullstellensatz in [Stacks, Tag 00FV](https://stacks.math.columbia.edu/tag/00FV), geprüft. Diese sind keine zusätzlichen offenen Hodgeannahmen.

Die allgemeinen Wronskianfakten sind bekannte Resultate. Die konkrete Folgerung auf die Standardkarte ist ein in dieser Runde vollständig hergeleitetes und gegengeprüftes Protokollergebnis. Eine Verbindung der Kartenabdeckung mit einer äquivalenten Form der allgemeinen Hodge-Vermutung wird nicht vorausgesetzt.

## 8. Verfolgter Beweisversuch und bewusst offene Nebenfrage

Vor dem Wronskianargument wurde ein Endpunktansatz geprüft. Sind in der Normalform $g_0=xy$ die vier Werte $d_i^5$ nicht alle gleich, liefert die Produktzugehörigkeit unmittelbar einen nichtnulligen Pivot aus Zeilen $0,1,10$: Die Zeilen 0 und 10 sind unabhängig, während die Produktkoeffizienten dort null und in Zeile 1 gleich eins sind. Die volle Relation macht dann sämtliche Dreispaltenminoren dieses Zeilentripels nichtnullig.

Ohne diese Zusatzannahme folgt aus derselben Idee nur eine Abdeckung durch acht feste Zeilentripel $(0,1,j)$, $j\in\{2,3,4,6,7,8,9,10\}$. Ob die Endpunktausnahme $d_1^5=\cdots=d_4^5$ allein durch Umbenennung immer vermeidbar wäre, wurde nicht bewiesen und wird nicht verwendet. Ihre geometrische Interpretation als identifizierte Wurzelpaare liefert für sich keinen Widerspruch.

Der vollständige Wronskianbeweis löst die benötigte Abdeckungsfrage ohne diese Nebenbehauptung. Es wurde somit eine präzise Lücke im zunächst stärkeren Endpunktansatz erkannt und durch einen abgeschlossenen anderen Beweisweg umgangen; sie wird nicht als erledigt ausgegeben.

## 9. Genau nächster Test und unveränderte Grenzen

Sei $I_7\subset\mathbb Q[\ell,b_2,d_2,b_3,d_3,b_4,d_4]$ das Ideal der **unveränderten** sieben reinen und sieben Produktgleichungen in `next_general_system.json`. Sei $S_{50}$ das Produkt der dort **unverändert** aufgeführten fünfzig offenen Listeneinträge: fünf rekonstruierte Relationskoeffizienten einschließlich des Pivots, fünf Diskriminanten, zehn homogene Resultanten und dreißig R37-Invarianten. Die Zahl fünfzig bezeichnet Listeneinträge, nicht fünfzig algebraisch unabhängige oder irreduzible Faktoren.

**Offene Frage.** Entscheide über $\mathbb Q$, ob

\[
I_7:S_{50}^{\infty}=(1).
\]

Gefordert ist entweder ein vollständiges exaktes Leerezertifikat, gegebenenfalls als rigoros vollständige Fallzerlegung mit gespeicherten rationalen Identitäten, oder ein exakt geprüfter zulässiger Charakteristik-null-Punkt beziehungsweise eine Komponente einschließlich aller ursprünglichen Voraussetzungen.

Anders als in Version 24 wären nach einem vollständigen Ausschluss dieser Standardkarte **keine weiteren 119 Rangkarten** für denselben allgemeinen Fünfträgeransatz zu lösen: Satz B liefert jetzt die fehlende Abdeckung. Eine Nichtnullheit oder Leere dieses Ideals ist in R38 aber noch nicht nachgewiesen.

Die historische Liste von 120 Zeilenwahlen bleibt zur Herkunftskontrolle erhalten und ist ausdrücklich keine verbleibende Fallpflicht.

Die allgemeine Konikexistenz, die nachgelagerten Quotienten-Chow- und Galoisabstiegsfragen, die Algebraizität von $v_{11}$ und die allgemeine rationale Hodge-Vermutung sind durch diesen Satz nicht entschieden. Insbesondere wäre auch ein vollständiger Ausschluss dieses Formenansatzes kein Gegenbeweis zur Hodge-Vermutung. Es wird kein allgemeiner Lösungskandidat bezeichnet.

Die Runde enthält neuen mathematischen Inhalt gegenüber Version 24; sie ist kein weiterer inhaltsleerer Lauf. Fermat-Reproduktionen, bereits ausgeschlossene Symmetrieansätze, numerische Muster oder erfolglose endliche Zyklensuchen wurden nicht als Beweis verwendet.
