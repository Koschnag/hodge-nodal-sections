# R34-M — Der verbleibende Rangabfall erzwingt Symmetriefreiheit

**Stand: 5. Dezember 2026.** Fortsetzung nach R32-M mit vollständiger Integration des inzwischen entstandenen R33-A-Berichts. Die neue Aussage ist ein notwendiges Merkmal jedes noch möglichen Fünfformenfalls, kein Existenzbeweis. Die allgemeine rationale Hodge-Vermutung und die algebraische Darstellung von v11 werden nicht gelöst. Keine externe Begutachtung, keine formale Beweisassistentenprüfung, keine wissenschaftliche Priorität behauptet.

## 1. Abgeschlossene Ergebnisse und verbleibende Frage

Der zuletzt benannte Bereich rank B≤3 wurde weiter eingegrenzt. R33-A hatte bereits rank B≤2 ausgeschlossen und den Fall einer Potenzrelation mit genau vier nichtnull Koeffizienten vollständig behandelt. R34 wiederholt diese Klassifikation nicht, sondern prüft und integriert sie und bearbeitet den übrigen Fall mit fünf nichtnull Koeffizienten.

**Neuer Satz.** Seien f1,...,f5 binäre Quadriken über einem algebraisch abgeschlossenen Körper der Charakteristik null. Ihre zehn projektiven Nullstellen seien verschieden, ihr Formspann habe Dimension drei, ihr Potenzspann V=span(f1^5,...,f5^5) Dimension vier, und die eindeutige Potenzrelation habe fünf nichtnull Koeffizienten. Liegt zusätzlich P=f1...f5 in V, dann ist die Gruppe aller PGL2-Transformationen, welche die fünf Formgeraden permutieren, trivial.

Gemeint ist die Symmetrie der **Partition in fünf Nullstellenpaare**. Eine Transformation, die nur die unpartitionierte Zehnermenge erhält, muss nicht dazugehören.

Für jede zulässige Skalierung zu tatsächlichen Dwork-Koordinaten folgt daraus ein trivialer projektiver monomialer Stabilisator. Der Satz zeigt weder, dass ein solcher Formpunkt existiert, noch dass alle ausgeschlossen sind. Er benötigt keine früheren Hodge-, Perioden-, Chow- oder Galois-Sätze.

Zusätzlich sind abgeschlossen:

- Ein vollständiger exakter Produkttest für die veröffentlichte Familie von Ulas: kein Mitglied mit fünf nichtnull Relationskoeffizienten erfüllt unsere zusätzliche Produktbedingung.
- Vier vollständige endliche Formtests über F7, F11, F13, F17, einschließlich unabhängiger Kontrolle aller 300 gefundenen Potenzrelationen. Alle 52 Vertreter mit fünf nichtnull Koeffizienten scheitern am Produkttest. Daraus wird keine Nichtexistenz über C abgeleitet.
- Eine exakte Darstellung der noch offenen Aufgabe durch **14 Minorengleichungen in sieben Formparametern**, auf insgesamt 120 möglichen Zeilenpatches, mit vollständiger Gewichtsrekonstruktion.
- Der Nachweis: Ein einziger zulässiger Formpunkt in Charakteristik null würde über endlichen fünften-Wurzel-Erweiterungen bereits eine über den Quintikparameter dominante Konikfamilie liefern. Ihre Existenz ist weiterhin offen; ein Chow-Nachweis wäre ein weiterer eigenständiger Schritt.

## 2. Ausgangsdaten, Integration und genaue Voraussetzungen

Eine Suche vor Beginn zeigte zusätzlich den noch nicht integrierten R33-A-Zweig.

Die R33-A-Rechnung wurde erneut erfolgreich ausgeführt; die Wronskianargumente und die Reichweite wurden getrennt geprüft. Die ältere Zweigkopie ersetzt nicht den kanonischen Verlauf. Ihre neuen Inhalte sind vollständig durch den unveränderten Bericht und das Originalarchiv erhalten.

Wir betrachten weiterhin die Dwork-Quintik

\[
Y_\eta:\quad \sum_{i=1}^{5}z_i^5-5\eta\prod_{i=1}^{5}z_i=0.
\]

Auf dem offenen Zehn-Wurzel-Chart aus R32 sind

\[
f_1=XY,\qquad f_2=(X-Y)(X-\ell Y),\qquad
f_i=X^2+b_iXY+d_iY^2\quad(i=3,4,5).
\]

Die sieben Variablen sind (ell,b3,d3,b4,d4,b5,d5). Alle fünf Diskriminanten und zehn homogenen Resultanten müssen nichtnull bleiben; die Formen spannen den dreidimensionalen Raum der Quadriken. Die Matrix M enthält die Koeffizientenspalten f1^5,...,f5^5,-P. Entfernen der Spalte f1^5=X^5Y^5 und ihrer Pivotzeile ergibt die 10×5-Matrix B. Es gilt rank M=1+rank B.

Eine tatsächliche Lösung mit nichtnull Produktgewicht bedeutet

\[
\sum_i\lambda_i f_i^5=\mu P,\qquad \lambda_i\ne0,\ \mu\ne0.
\]

Deshalb liegt P im Potenzspann V, und rank M=dim V. Bei rank B≤3 schließt der folgende bereits in R33-A ausgeschriebene Wronskianvergleich dim V≤3 aus: Für r=dim V hat der Wronskian einer Basis Grad höchstens r(11-r), aber an jeder der zehn Nullstellen mindestens Ordnung 6-r. Für r=1,2,3 widersprechen die Paare 50>10, 40>18, 30>24 einander. Dieselbe Rechnung schließt Relationen mit höchstens drei nichtnull Koeffizienten aus. Somit bleibt genau dim V=4 mit eindeutiger Relation, deren Träger vier oder fünf Formen umfasst.

R33-A benutzt Reznicks Theorem 1.7 zur vollständigen Vierformen-Normalisierung und prüft anschließend alle zulässigen fünften Formen und Gewichte. Alle tatsächlichen Lösungen dieses Asts besitzen eine monomiale Doppeltranspositionsinvolution. Der Satz aus der Literatur klassifiziert vier Formen; er wird nicht auf fünf Formen übertragen. Primärquelle: [Reznick, arXiv:1903.11569](https://arxiv.org/pdf/1903.11569), Theorem 1.7 und Identität (1.8).

Die neue Runde betrifft daher ausschließlich die eindeutige Relation

\[
r_1f_1^5+\cdots+r_5f_5^5=0,\qquad r_i\ne0\text{ für alle }i.
\]

## 3. Vollständiger Ausschluss der Forminvolutionen

Eine Forminvolution ist ein nichttriviales Element der Ordnung zwei in PGL2, das die fünf projektiven Formgeraden permutiert. Konjugiere sie zu (x,y)↦(-x,y). Auf quadratischen Formen ist der gerade Eigenraum span(x²,y²) zweidimensional, der ungerade Eigenraum span(xy) eindimensional. Die induzierte Permutation hat einen der drei Typen Identität, einzelne Transposition oder Doppeltransposition.

### 3.1 Triviale Permutation

Wenn jede Formgerade einzeln festliegt, können höchstens eine der fünf verschiedenen Formen ungerade und alle übrigen gerade sein. Der dreidimensionale Formspann erzwingt genau eine ungerade Form. In einer Relation mit fünf nichtnull Koeffizienten wäre ihre fünfte Potenz dann der einzige ungerade Summand. Das ist unmöglich.

Dieser Fall ist nötig: Die Wirkung auf fünf Formgeraden darf nicht von Anfang an als treu vorausgesetzt werden.

### 3.2 Eine Transposition

Nach zulässigen Formskalierungen lautet das vertauschte Paar S+D,S-D, wobei S gerade, D ein nichtnull Vielfaches von xy und S≠0 ist. Höchstens eine der drei festen Formen kann ungerade sein.

Ist eine feste Form ungerade, erzwingt der ungerade Anteil der vollen Relation

\[
5S^4+10S^2D^2+D^4=\text{Konstante}\cdot x^4y^4.
\]

Für S=ax²+by² liefern x=0 und y=0 zunächst b=0 und a=0, im Widerspruch zu S≠0.

Sind alle drei festen Formen gerade, wähle eine Basis U,V des geraden Formraums und skaliere die Formen zu U,V,U+V. **Dies ist nur eine Basiswahl im Invariantenraum.** Ein beliebiger GL2-Wechsel dort wird nicht als PGL2-Wechsel des ursprünglichen Parameters ausgegeben. Insbesondere bleibt D² eine allgemeine quadratische Form in U,V.

Die drei fünften Potenzen U^5,V^5,(U+V)^5 sind unabhängig; der gerade Teil von V ist wegen der vollen Relation genau ihr Spann. Setze Q=S²-D². Weil P=Q UV(U+V) im selben Spann liegt, folgt aus der vollständigen Teilbarkeitsrechnung

\[
Q=\kappa(U^2+UV+V^2),\qquad \kappa\ne0.
\]

Die Paarsumme ist

\[
(S+D)^5+(S-D)^5=32S^5-40S^3Q+10SQ^2.
\]

Im Chart S=U+cV erzeugen die drei nötigen mittleren Koeffizientenbedingungen exakt das Ideal

\[
(c^2-c,\ \kappa^2-4\kappa)\subset\mathbf Q[c,\kappa].
\]

Das Zertifikat enthält ausdrückliche Bézout-Koeffizienten; direkte Multiplikation prüft die Idealmitgliedschaften. Der komplementäre Chart S=V liefert ebenfalls kappa=4. Übrig bleiben S=U,U+V,V, und die Koeffizienten der jeweiligen Paarsumme in U^5,V^5,(U+V)^5 sind

\[
(0,-32,32),\qquad (32,32,0),\qquad (-32,0,32).
\]

Jede Möglichkeit ergibt bereits eine Relation auf vier Formen. Das widerspricht dem eindeutigen vollen Träger. Beide Charts und sämtliche Ausnahmen sind berücksichtigt.

### 3.3 Zwei Transpositionen, ungerade feste Form

Die vollständige Normierung ist

\[
xy,\quad x^2\pm axy+y^2,\quad x^2\pm bxy+cy^2,
\qquad abc\ne0.
\]

Die volle Relation ist ungerade. Nach Division der beiden Potenzdifferenzen durch 10a beziehungsweise 10b und Vergleich der äußeren Koeffizienten folgt mit S=a²+2

\[
c^4=1,\qquad b^2+2c=S,\qquad(c^2-1)S=0.
\]

Die Produktbedingung liefert zusätzlich c²=1 und S=1+c. Bei c=1 wäre a=0 und das erste Paar proportional. Bei c=-1 ist S=0; dann verschwindet auch die zentrale Differenz der Potenzen, und eine Vierformenrelation entsteht. Beides widerspricht den Voraussetzungen. Der ausführliche Koeffizientenvergleich und alle Formskalierungen stehen in der zugehörigen Beweisnotiz.

### 3.4 Zwei Transpositionen, gerade feste Form

Dies ist der verbliebene Involutionsfall. Die vollständige Normierung lautet

\[
U,\quad V+D,\quad V-D,\quad T+D,\quad T-D,
\quad T=dU+eV,\quad D^2=aU^2+bUV+cV^2.
\]

Die Paarmittelwerte können nicht beide proportional zur festen Form U sein, da sonst der Formspann höchstens zwei wäre. Deshalb ist die Wahl von U,V als Basis des geraden Raums zulässig. Die ungeraden Paaranteile wurden durch gemeinsame Skalierung eines Paars gleichgesetzt; der allgemeine Ausdruck für D² bleibt erhalten.

Setze

\[
A=V^5+10V^3D^2+5V(D^2)^2,\quad
P=U(V^2-D^2)(T^2-D^2).
\]

Die volle gerade Relation macht den geraden Potenzspann zweidimensional. Deshalb muss P=kU^5+delta A gelten. Hier ist delta≠0, denn P kann bei zehn verschiedenen Wurzeln kein Vielfaches von U^5 sein.

Die Koeffizienten bei U=0 liefern

\[
5c^2+10c+1=0,\qquad e(e^2-1)(e^2-5c^2)=0.
\]

Der Koeffizient von UV^4 im Produkt ist (1-c)(e²-c)≠0, sonst hätte U eine gemeinsame Wurzel mit einem Paar. Der Vergleichskoeffizient in A ist 10b(1+c). Daher b≠0, und b=1 darf normiert werden.

Mit r²=5, c=-1+2r/5 bleiben bis auf Vorzeichen und Galoiskonjugation e=0,1,2-r. Zwei weitere Koeffizienten bestimmen delta und a. Die letzten zwei Gleichungen E3(d)=E4(d)=0 haben folgende exakt berechneten Resultanten:

| e | Resultante | Norm nach Q |
|---|---:|---:|
| 0 | (1175+525r)/8 | 625/16 |
| 1 | 225+100r | 625 |
| 2-r | 150+50r | 10000 |

Alle Normen sind nichtnull. Daher existiert in keinem der Fälle eine gemeinsame Nullstelle. Eine getrennte Gegenrechnung hat zusätzlich alle zehn Vorzeichen- und Konjugationsfälle unmittelbar aus der expandierten Produktgleichung geprüft. Damit ist auch dieser letzte Involutionsfall ausgeschlossen.

## 4. Von Involutionen zur gesamten Formgruppe

Sei Gamma die Gruppe der PGL2-Transformationen, welche die fünf Formgeraden permutieren. Sie wirkt treu auf den zehn verschiedenen Wurzeln und erhält die Partition in fünf Paare. Somit ist sie eine Untergruppe von C2 wr S5, dessen Ordnung 2^5·120=3840 ist. Ihre möglichen Primteiler sind nur 2,3,5. Eine vorzeitige Annahme der Treue auf den fünf Paaren wird vermieden.

Ordnung zwei wurde vollständig ausgeschlossen. Für Ordnung drei diagonalisiert sich die Parameterwirkung; ihre quadratischen Eigenlinien sind x²,xy,y², von denen nur xy quadratfrei ist. Eine Permutation der Ordnung drei auf fünf Formen müsste mindestens zwei Formgeraden festlassen. Zwei verschiedene zulässige Eigenlinien gibt es jedoch nicht.

Bei Ordnung fünf müssen die Formen einen Fünferorbit bilden. Bis auf Skalierung ist dieser

\[
q_j=a\zeta^{2j}x^2+b\zeta^jxy+cy^2,\qquad j=0,\ldots,4,
\]

mit primitiver fünfter Einheitswurzel zeta und ac≠0. Die Fouriertransformation gruppiert die Koeffizienten von q0^5 nach dem x-Exponenten modulo fünf. Die Restklassen 0,1,4 sind sofort nichtnull. Eine verschwindende Klasse 2 oder 3 würde gleichzeitig ac+2b²=0 und 2ac+b²=0 erzwingen, unmöglich bei b≠0. Auch b=0 hat fünf nichtnull Klassen, wie das Zertifikat ausdrücklich prüft. Folglich wären die fünf Potenzen unabhängig, entgegen dim V=4.

Nach Cauchy hätte jede nichttriviale endliche Gamma ein Element einer der ausgeschlossenen Primordnungen. Also ist Gamma trivial.

Die tatsächliche monomiale Stabilisatorgruppe einer Konik mit Koordinaten Qi=Ai fi injiziert in Gamma: Ein Element, das den Parameter punktweise festlässt, wirkt auf der von der glatten Konik aufgespannten Ebene skalar. Dann müsste f_sigma(i) proportional zu fi sein. Die verschiedenen Formgeraden erzwingen sigma=id und anschließend eine gemeinsame, projektiv triviale Phase.

Damit ist der Satz aus §1 bewiesen. Seine Folgerung auf dem erklärten Rangbereich ist genau:

| Eindeutige Potenzrelation | Ergebnis |
|---|---|
| Vier nichtnull Koeffizienten | R33-A: vollständig bekannte Formen und Gewichte mit tatsächlicher monomialer Involution |
| Fünf nichtnull Koeffizienten und P∈V | R34: falls solche Formen existieren, ist ihre Formgruppe und jeder tatsächliche monomiale Stabilisator trivial |

Für den zweiten Bereich ist eine weitere Saturation gegen die 425 Involutionsfixorte nicht nötig, um Symmetriefreiheit zu beweisen. Sein Existenzproblem ist dadurch nicht gelöst. Der Rang-vier-Bereich von B und die Wurzelrandcharts bleiben getrennte Aufgaben.

## 5. Literaturprüfung: die zusätzliche Produktbedingung ist entscheidend

[Maciej Ulas, arXiv:2401.17369](https://arxiv.org/pdf/2401.17369), §3, Gleichung (1), gibt eine konkrete Familie fünf quadratischer Formen mit einer vollen Potenzrelation. Der Artikel behandelt ausdrücklich einen eingeschränkten Ansatz und liefert keine allgemeine Klassifikation aller komplexen Fünfformenrelationen.

Für diese Familie wurde ein eigenes kurzes Produkthindernis berechnet. Ist Hj der Koeffizient von x^(10-j)y^j und t der Familienparameter, dann annihiliert

\[
L(H)=t^2H_3-2(t^4+1)H_1
\]

alle fünf Potenzen, während

\[
L(P)=-4t^4(t^4+1).
\]

Die Produktbedingung erzwingt deshalb t=0 oder t^4=-1. Ersteres degeneriert die Formen; im zweiten Fall verschwindet der erste Relationskoeffizient. Es bleibt der bereits behandelte Vierformenfall. Bei t=2 sind die volle Relation, Rang vier, Formenrang drei und zehn verschiedene Wurzeln exakt geprüft; die ursprüngliche Testfamilie ist also tatsächlich nichtleer. Ihre Anwendung auf unsere zusätzliche Produktbedingung scheitert aus einem konkreten algebraischen Grund.

Mustaţǎs [arXiv:2111.01588](https://arxiv.org/pdf/2111.01588), Proposition 1.1 und Beweis, bleibt der Literaturausgangspunkt für die lineare Gewichtsrekonstruktion. Deren geeignete offene Rangbedingungen dürfen nicht fallengelassen werden. Die hier erhaltenen positiven Gewichtsdimensionen im Rangabfall werden nicht durch eine pauschale endliche-Überdeckungsannahme ersetzt.

Es wurde kein allgemeiner Vollständigkeitssatz für den verbliebenen symmetriefreien komplexen Formort verwendet oder gefunden. Das ist der Umfang dieser Recherche, keine Aussage über jede vorhandene Veröffentlichung.

## 6. Vier vollständige endliche Tests und ihre Grenzen

Der erklärte rationale Chart wurde für vier Primzahlen vollständig durchlaufen. Alle fünf Diskriminanten, zehn Resultanten und Formenrang drei wurden verlangt; die letzten drei Formen wurden ungeordnet behandelt. Zuerst wird der Potenzrang geprüft, anschließend für jede Abhängigkeit P∈V entschieden.

| Körper | Offene Formkonfigurationen | Potenzrelationen | Davon fünf nichtnull Koeffizienten | P∈V | Davon fünf nichtnull Koeffizienten |
|---|---:|---:|---:|---:|---:|
| F7 | 13 197 | 44 | 2 | 6 | 0 |
| F11 | 717 241 | 14 | 14 | 0 | 0 |
| F13 | 2 896 591 | 214 | 8 | 10 | 0 |
| F17 | 25 476 067 | 28 | 28 | 0 | 0 |

Das sind insgesamt 29 103 096 offene Formrepräsentanten. Sämtliche 52 gefundenen vollen Fünfformenrelationen scheitern an der Produktbedingung. Die 16 Produkttreffer liegen im Vierformenfall. Alle 300 gespeicherten Potenzrelationen wurden mit einem getrennten SymPy-Programm geprüft, einschließlich Originalrelation, Rängen, Trägerzahl und Produkttest. Die sechs Produkttreffer über F7 stimmen mit R32 überein.

Diese Zahlen zählen normalisierte Parameterrepräsentanten, nicht geometrische Koniken. Es werden hier keine tatsächlichen Gewichte für festes eta gezählt. Insbesondere ist die fünfte Potenzabbildung auf F11* nicht bijektiv. Die ersten zwei Formen haben im Chart bereits rationale Wurzeln; höhere Restkörper und andere Charts sind nicht erfasst. **Keine Nichtexistenz über C folgt aus dieser endlichen Enumeration.**

Eine zusätzliche lokale Prüfung an den sechs F7-Rangabfällen verwendet die 14 Schurkomplementgleichungen an einem invertierbaren 3×3-Block. Ihre 14×7-Jacobi-Matrix hat jeweils Rang sieben. Jeder dieser Formpunkte ist daher im F7-Rangabfallschema lokal reduziert und isoliert; das relative Schema ist dort unramifiziert. Der erste Hebungstest modulo 49 ist konsistent und eindeutig. Ohne weitere Flachheits- oder Hebungsinformation folgt daraus kein étaler Zweig in Charakteristik null und keine Hebung in allen Ordnungen.

## 7. Exakter Ansatz für die nächste Iteration

Für die volle Potenzrelation sind beliebige vier der fünf Potenzspalten unabhängig: Andernfalls gäbe es eine zweite Relation mit einem verschwindenden Koeffizienten. Daher haben in B schon die ersten drei Spalten C — zu f2^5,f3^5,f4^5 modulo f1^5 — Rang drei.

Sei q die vierte Spalte von B, h das Negative der fünften, also die Produktspalte. Wähle drei Zeilen R mit Delta=det(C_R)≠0. Es reichen genau die 120 möglichen Zeilenwahlen; zusätzliche Pivotspaltenwahlen sind im vollen Trägerfall unnötig.

Auf jedem solchen Patch lauten die Bedingungen für die sieben übrigen Zeilen j:

\[
\det\begin{pmatrix}C_R&q_R\\ C_j&q_j\end{pmatrix}=0,
\qquad
\det\begin{pmatrix}C_R&h_R\\ C_j&h_j\end{pmatrix}=0.
\]

Das sind **14 exakt äquivalente Gleichungen**, nicht 14 als unabhängig behauptete Bedingungen. Nach Invertierung von Delta entsprechen sie genau q,h∈im C. Zusammen mit den offenen Wurzelbedingungen und den fünf nichtnull Relationskoeffizienten ist dies das verbleibende Existenzproblem in sieben Formvariablen.

Die vollständige Rekonstruktion lautet:

\[
r_5=1,\qquad (r_2,r_3,r_4)^t=-C_R^{-1}q_R,
\]

wobei r1 aus der entfernten mittleren Koeffizientenzeile bestimmt wird. Für eine besondere Produktrelation mit mu=1 darf lambda5^0=0 gewählt werden und

\[
(\lambda_2^0,\lambda_3^0,\lambda_4^0)^t=C_R^{-1}h_R.
\]

Auch lambda1^0 wird aus der entfernten Zeile rekonstruiert. Diese besondere Lösung muss noch nicht alle Nichtnullbedingungen erfüllen. Alle Lösungen sind vollständig

\[
\lambda_i(u)=\lambda_i^0+u r_i.
\]

Weil alle ri nichtnull sind, bleiben nach Ausschluss endlich vieler u alle fünf Gewichte nichtnull. Dann

\[
\eta^5(u)=\frac{1}{5^5\prod_i(\lambda_i^0+u r_i)}
\]

ist eine rationale Abbildung von Grad fünf, da der Nenner den nichtnull Leitkoeffizienten Produkt ri hat und der Zähler konstant ist. Wiederholte Pole ändern diesen Grad nicht. Nach endlichen fünften-Wurzel-Erweiterungen entstehen tatsächliche Koordinaten Ai mit Ai^5=lambda_i(u) und eta=1/(5 Produkt Ai). Der Zweig dominiert die eta-Basis; die endlich vielen unzulässigen Gewichte und eta^5=1 können entfernt werden.

**Konkrete nächste Aufgabe:** Die Nichtleere oder Leere dieses offenen Systems in Charakteristik null entscheiden. Die vorbereitete Datei next_fullsupport_rank3_system.json enthält die ganze Matrix, die 120-Patch-Regel, alle 14 Gleichungen in Determinantenform und die Rekonstruktion. Ein Vierformenpunkt über F7 sowie ein voller Fünfformenpunkt ohne Produktmitgliedschaft über F11 prüfen getrennt die beiden Ausschlussbedingungen des Programms. Es wurde kein zulässiger voller Charakteristik-null Formpunkt gefunden.

Die Symmetriefreiheit eines möglichen Treffers ist jetzt bereits bewiesen. Seine Quotienten-Chowklasse und ihr Galoisabstieg müssten anschließend unabhängig untersucht werden; ein algebraischer Vertreter von v11 folgt nicht allein aus einer solchen Konikfamilie.

## 8. Tatsächliche Prüfungen und Fortführung

Ausgeführt und erfolgreich sind die vier C++-Enumerationen, der unabhängige Python-Nachweis aller 300 Treffer, der lokale Rang-/Hebungstest, die vier exakten algebraischen Prüfprogramme für Involutionsfälle, ungerade Primordnungen und Literaturfamilie sowie der neue vollständige Rangpatch-Test. Zusätzlich wurde die originale R33-A-Symbolrechnung erneut ausgeführt. Die endgültigen Programme, Zertifikate und echten Laufprotokolle sind im Paket enthalten. Python 3.12.16 und SymPy 1.14.0 wurden verwendet; der endliche Scanner benötigt C++17.

Drei parallele Agenten lieferten Rechnungen, Literaturprüfung und getrennte Gegenprüfungen. Zwei anfängliche Assertions verglichen lediglich unterschiedlich expandierte Darstellungen strukturell; die endgültigen Programme prüfen die exakt expandierte Differenz und bestehen. Es wird keine Lean-/Coq-Verifikation oder externe Begutachtung behauptet. Nicht abgeschlossene Experimente und doppelte Prüfprogramme sind nicht im Paket.

Der bisherige kanonische Byteinhalt bleibt vollständig erhalten. Die Resultate von R33-A und R34 werden mit ihren jeweiligen Voraussetzungen davor zusammengefasst und vollständig angefügt.
