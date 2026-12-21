# R19 (automatischer unabhängiger Zweig) — Exakte volle infinitesimale und quadratische Hodge-Bedingung der Dwork-Sextik

Datum: 5. Dezember 2026. Der laufende manuelle R18-Zweig blieb reserviert; R19 setzt dessen unbewiesene Kandidaten nicht als bewiesen voraus.

## 1. Ziel und Ergebnis

Die bisherige geometrische Suche nach einer algebraischen Klasse mit nichtverschwindender invarianten primitiven Projektion soll durch exakte Hindernisse und durch eine neue Deformationsrechnung ersetzt bzw. gezielt eingeengt werden. Keine weitere endliche Periodennormsuche. Die Fermat-Faser wird nicht erneut als Fall der Hodge-Vermutung reproduziert.

**Überprüftes Resultat dieser Runde:** Sei

\[
F=\sum_{i=0}^5 x_i^6-6\psi M,\quad M=\prod_{i=0}^5x_i,\quad \psi\ne0,\ \psi^6\ne1,
\]

und X=V(F) in P^5_C. Sei G={ (ζ_i) in μ_6^6 : product ζ_i=1 }/Δμ_6. Sei α eine beliebige nichtnull G-invariante komplexe primitive (2,2)-Klasse. Dann:

1. Die volle infinitesimale Variationsmatrix (nicht nur ihre Einschränkung auf die Dwork-Kurve) hat exakt Rang **306**. Auf dem 426-dimensionalen lokalen Sextik-Modulischnitt hat ihr Kern Dimension **120**, mit expliziter Monombasis aller Permutationen von (3,2,1,0,0,0).
2. Keine solche Klasse ist eine Linearkombination der primitiven Klassen von höchstens zwei vollständigen Durchschnittsflächen in P^5 innerhalb X; sogar komplexe Koeffizienten sind ausgeschlossen. Dies schließt nicht G-Mittelungen mit vielen Summanden oder beliebige nicht-CI-Flächen aus.
3. Es gibt eine explizite Richtung in diesem 120-dimensionalen Tangentialraum, die **nicht einmal bis Ordnung zwei** in der Hodge-Gleichung fortgesetzt werden kann. Falls α rational ist, ist folglich der natürliche analytische Hodge-Lokus als analytischer Raum am betrachteten Punkt nicht glatt (möglicherweise nichtreduziert); über den reduzierten Keim allein wird das nicht behauptet. Keine Existenz einer nichtnull rationalen α außerhalb Fermat wird bewiesen.
4. Die vollständige quadratische Fortsetzungsbedingung auf dem Modulischnitt ist der Gradient einer Linearkombination zweier expliziter kubischer Formen mit 240 bzw. 40 Monomtermen. Die Koeffizienten erfüllen eine exakte Relation, sodass sie nicht gleichzeitig null sein können.

Die verwendeten Griffiths-/Macaulay-/Villaflor-Grundsätze sind bekannte Resultate. Die konkrete Rangrechnung und Obstruktionsformel sind eigene Anwendungen dieses Laufs, intern mathematisch geprüft und symbolisch kontrolliert; eine Neuheits- oder Prioritätsbehauptung wird nicht erhoben. Eine allgemeine Lösung wird nicht behauptet.

## 2. Residuenfunktional und Rang 306

Schreibe S=C[x0,...,x5], J=(∂F), R=S/J. Wegen Glattheit ist J eine reguläre Folge von sechs Formen fünften Grades. Daher Hilbertreihe (1+t+t²+t³+t⁴)^6, Sokelgrad 24. Insbesondere dim R6=426. In Grad 6 bilden die Monome x^a mit 0≤a_i≤4 und sum a_i=6 eine Basis: Aus x_i^5=ψ product_{j≠i} x_j reduziert x_i^6 auf ψM und x_i^5 x_j (i≠j) auf ein Monom mit allen Exponenten ≤4. Das gibt eine erzeugende Menge mit genau 426 Elementen.

Nach Griffiths identifiziert R12 den primitiven (2,2)-Anteil. Die Wirkung von G auf Ω ist trivial (product ζ_i=1). Ein Monom von Grad 6k hat trivialen Charakter genau dann, wenn sämtliche Exponenten modulo 6 gleich sind. Der Charakter eines Monoms kann durch (a_i−a_5 mod 6)_{i=0..4} dargestellt werden. Das gilt, weil die Annihilatoren von ker(sum:(Z/6)^6→Z/6) genau die konstanten Charaktervektoren sind und der diagonale Quotient bei Grad 6k bereits trivial wirkt. In R gilt x_i^6=ψM. Daher wird der invariante Grad 12 von M² erzeugt. Er ist nichtnull: R05 hat die Hessian-Identität det(∂(F_i/6)/∂x_j)=5^6(1−ψ^6)M^4 im Sokel nachgewiesen. Alternativ folgt die Dimension 1 aus der Konstanz der G-Charaktermultiplizitäten in der glatten zusammenhängenden Dwork-Familie und ihrer Fermat-Faser. Also M²≠0.

Setze L(P)=⟨α,Res(PΩ/F³)⟩ für P vom Grad 12. L faktorisiert durch R12, da α den höheren Filtrationsanteil F³ annihiliert. L ist invariant. A=L(M²)≠0: Die perfekte Paarung des primitiven (2,2)-Anteils bleibt auf dem invarianten Teil nichtentartet (durch Mittelung über G). Dieser Teil ist eindimensional. Folglich gilt für alle Monome x^c vom Grad 12:

- L(x^c)/A=0, falls die Exponenten c_i nicht alle dieselbe Restklasse modulo 6 haben.
- Sonst L(x^c)/A=ψ^{2-r}, wobei r=c_i mod 6∈{0,1,2}. Denn x^c=M^r product_i (x_i^6)^{(c_i-r)/6}=ψ^{2-r}M² in R.

Die infinitesimale Matrix ist (L(x^a x^b))_{a,b∈B6}, wobei B6 die oben beschriebene Basis ist (Villaflor Loyola, Prop. 7.1). Eine globale Normierung oder ein Vorfaktor ändert den Rang nicht. Alle 426 Monome in B6 haben paarweise verschiedene G-Charaktere. Beweis: Wenn b_i≡a_i+k mod6 mit k∈{1,...,5}, muss die Anzahl umgebrochener Koordinaten wegen sum b=sum a genau k sein. Für k=1 ist kein Umbruch möglich, da a_i≤4. Für k=2,3,4 müsste sum a≥k(6−k)>6 sein. Für k=5 wendet man den schon ausgeschlossenen Fall k=1 umgekehrt an. Somit gibt es für jedes a höchstens einen b mit Gegencharakter. Die Matrix ist eine partielle Permutationsmatrix mit von null verschiedenen Monomeinträgen in ψ (für ψ≠0).

Explizit prüft man für jedes der neun Exponentenmuster von Grad 6 den Kandidaten b_i=(r−a_i) mod 6, r∈{0,1,2}. Er muss in B6 liegen. Die vollständige Tabelle, einschließlich aller Permutationen:

| Sortiertes Exponentenmuster | Anzahl | r des Gegenmonoms | normalisierter Eintrag |
|---|---:|---:|---:|
| 4,2,0,0,0,0 | 30 | 0 | ψ² |
| 3,3,0,0,0,0 | 15 | 0 | ψ² |
| 4,1,1,0,0,0 | 60 | 1 | ψ |
| 3,1,1,1,0,0 | 60 | 1 | ψ |
| 3,2,1,0,0,0 | 120 | keiner | 0 |
| 2,2,2,0,0,0 | 20 | 2 | 1 |
| 2,2,1,1,0,0 | 90 | 2 | 1 |
| 2,1,1,1,1,0 | 30 | 2 | 1 |
| 1,1,1,1,1,1 | 1 | 2 | 1 |

Die Anzahlen folgen aus dem Multinomialkoeffizienten 6! / product der Multiplizitäten!. Somit Rang 45+120+141=306, Kern K genau die 120 Monome vom Muster 321000. Die Rechnung ist für jeden endlichen glatten ψ≠0 gültig, nicht bloß für generisches ψ. Keine Annahme der Rationalität oder Algebraizität von α. Bei ψ=0 wäre der Rang 141; diese zusätzliche Kontrollzahl dient nur der Prüfung des Übergangs.

**Unabhängige exakte Rechenkontrolle:** Das beigefügte Skript nutzt zusätzlich alle Monome in S_d und S_{12−d}, ohne Annahme einer stabilen Basis, blockt nach Charakter und prüft polynomiell sämtliche 2x2-Minoren mit einem von null verschiedenen monomialen Pivot. Es ergibt für das Apolarquotient S/Ann(L) (Definition: in Grad d der Kern der Paarung L(PQ) mit Q vom Grad 12−d) die symmetrische Hilbertfunktion

(1,6,21,56,126,246,306,246,126,56,21,6,1).

Der Rang 306 stimmt mit dem direkten Beweis überein. Insbesondere hat der Apolarideal bis Grad 4 keine nichtnull Elemente und in Grad 5 genau J5. Dies ist ein überprüftes zusätzliches Rechenergebnis; das vollständige Apolarideal in höheren Graden ist noch nicht klassifiziert.

## 3. Ausschluss von ein- und zweigliedrigen CI-Darstellungen

Sei Z in X eine vollständige Durchschnittsfläche in P^5, I(Z)=(f1,f2,f3), F=∑ f_i g_i. Bezeichne d_i=deg f_i. Villaflor Loyola, Theorem 1.1/1.2, identifiziert die primitive Klasse bis auf einen nichtnull universellen Faktor mit dem Residuenpolynom P_Z=det Jac(f1,g1,f2,g2,f3,g3) vom Grad 12. Fälle mit konstantem Partner oder Nullpartner haben Determinante null und damit primitive Klasse null (alternativ ist ein konstanter Partner ein vollständiger Schnitt in X). Für eine nichtnull primitive Klasse sind also 1≤d_i≤5 und die g_i nichtnull vom Grad 6−d_i.

Die sechs Formen H=(f_i,g_i) haben keinen gemeinsamen projektiven Nullpunkt: andernfalls F=0 und alle partiellen Ableitungen von F=0, im Widerspruch zur Glattheit von X. Sie sind daher eine reguläre Folge in S. Die Kettenregel schreibt ∇F = Jac(H)^T·PH mit P der Permutationsmatrix, welche f_i und g_i paarweise vertauscht. Multiplikation mit der Adjunkten von Jac(H)^T zeigt H_j·det Jac(H)∈J für alle j. Somit ist der Kern des Funktionals L_Z in jeder Paarungsgraduierung mindestens das Ideal (H), und sein Rang in Grad 6 höchstens dim(S/(H))_6. Diese Begründung benötigt nicht einmal die stärkere bekannte Gleichheit des Kolonideals.

Die Hilbertreihe ist product_i (1+t+...+t^{d_i−1})(1+t+...+t^{5−d_i}); durch Vertauschen der Partner und Sortieren sind nur zehn Fälle nötig:

| sortierte min(d_i,6−d_i) | Rangschranke in Grad 6 |
|---|---:|
| (1,1,1) | 19 |
| (1,1,2) | 32 |
| (1,1,3) | 37 |
| (1,2,2) | 54 |
| (1,2,3) | 62 |
| (1,3,3) | 71 |
| (2,2,2) | 92 |
| (2,2,3) | 106 |
| (2,3,3) | 122 |
| (3,3,3) | 141 |

Die Koeffizienten wurden exakt symbolisch berechnet. Für jede Summe von zwei CI-Klassen ist der Rang höchstens 282 (Subadditivität des Matrixrangs), weniger als 306. Damit ist eine solche Darstellung einer nichtnull invarianten primitiven Klasse unmöglich. Wenn nur CI-Typen mit Schranke ≤92 benutzt werden, wären sogar mindestens vier Summanden erforderlich. Dies schließt weder die Existenz einer CI-Fläche mit nichtnull G-Mittelung noch beliebige Linearkombinationen vieler CI-Klassen aus. Eine geometrische Suche nach einer einzelnen Fläche, deren primitive Klasse selbst invariant ist, kann sich aber nicht auf CI-Flächen beschränken. Kein Schluss auf einen Gegenbeweis der rationalen Hodge-Vermutung.

## 4. Zweite Ordnung: ein konkretes, universelles Hindernis

Wähle einen lokalen 426-dimensionalen Schnitt der Polynomparameter durch F, der in Grad 6 durch die Basis B6 gegeben ist (transversal zu J6, also zu den infinitesimalen Koordinaten- und Skalierungsrichtungen). Der lokale Familienparameter ändert F um eine Linearkombination dieser Monome. Für die Bedingung, dass der flach transportierte α die Filtration F³ annihiliert, reichen die Residuen Ω/F_t und x^b Ω/F_t² (b∈B6), denn sie sind am Ausgangspunkt eine Basis von F³ im primitiven Teil und bleiben es lokal. Wenn α rational ist, ist das genau seine Hodge-Bedingung; für komplexe α betrachten wir lediglich die analytischen Gleichungen der Annihilation von F³.

Sei v∈K und eine mögliche Fortsetzung F_t=F+t v+t²w/2+O(t³). Für q∈K ist die zweite Ableitung der Periode

\[
I_q''(0)=6\langle\alpha,\mathrm{Res}(qv^2\Omega/F^4)\rangle-2L(qw).
\]

Das folgt durch zweimaliges Differenzieren von qΩ/F_t² unter flacher Zyklusmarkierung (Griffiths–Dwork). Der zweite Term ist für q∈K identisch null, sogar für beliebiges w∈S6. Es reicht somit ein einziges nichtverschwindendes erstes Paarungsglied, um die Liftbarkeit nach C[t]/(t³) zu widerlegen. Die Gleichung für Ω/F_t hat in zweiter Ordnung automatisch Wert 0: der Term mit w ist in F³ und derjenige mit v² ist L(v²)=0. Für die übrigen Grad-6-Gleichungen ist die Lösbarkeit nach w genau die Orthogonalität gegen den Kern K der symmetrischen Matrix L. Daher ist das folgende System nicht nur notwendig, sondern genau die Fortsetzungsbedingung **bis zur zweiten Ordnung auf diesem Schnitt**:

\[
\langle\alpha,\mathrm{Res}(qv^2\Omega/F^4)\rangle=0\quad(q\in K).
\]

Es ist ausdrücklich keine hinreichende Bedingung für beliebig hohe Ordnung oder einen analytischen Hodgepfad.

Schreibe B=⟨α,Res(M³ Ω/F⁴)⟩, eine zunächst unbekannte komplexe Zahl. Für die zweite relevante Periode wird ein exakter Ausdruck hergeleitet:

\[
\langle\alpha,\mathrm{Res}(x_0^6x_1^6x_2^6\Omega/F^4)\rangle
=\psi^3 B+\frac{\psi^2}{3}A. \tag{*}
\]

Beweis: Setze S0=x1^6x2^6, S1=ψ M x2^6, S2=ψ²M². Teleskopisch gilt die Polynomidentität

\[
x_0^6x_1^6x_2^6-\psi^3M^3=\sum_{i=0}^2(x_i^6-\psi M)S_i=\frac16\sum_{i=0}^2 x_i F_i S_i.
\]

Die Griffiths–Dwork-Polreduktion (Nenner F⁴) liefert nach Residuum für den rechten Ausdruck die Form mit Nenner F³ und Zähler (1/18)∑∂_i(x_i S_i). In R12 ist dieser Zähler gleich

\[
\frac1{18}(\psi^2 M^2+2\psi^2 M^2+3\psi^2 M^2)=\frac{\psi^2}{3}M^2.
\]

Damit folgt (*) ohne numerische Periodenrechnung oder Rationalitätsannahme. Insbesondere können B und D=ψ³B+ψ²A/3 nicht gleichzeitig null sein (ψ≠0, A≠0).

**Explizite obstructed direction:** Bezeichne Monome durch ihre Exponententupel. Setze

- g=(3,2,1,0,0,0), h=(0,0,2,0,1,3), k=(1,3,2,0,0,0),
- q1=(0,1,0,3,2,0), q2=(2,1,3,0,0,0),
- v=x^g+x^h+x^k.

Alle fünf Tupel gehören zu K. In q1·v² ist der einzige G-invariante Summand 2M³ (Produkt aus g und h). In q2·v² ist es 2x0^6x1^6x2^6 (Produkt aus g und k). Die übrigen Summanden haben nichttrivialen Charakter und ihre Paarung mit α verschwindet, auch bei Polordnung 4, weil am Ausgangspunkt G die Form Ω und F invariant lässt. Also sind die beiden Fortsetzungsbedingungen 2B=0 und 2D=0 unvereinbar. Das beweist, dass v zwar ein Zariski-Tangentialvektor ist, aber keinen zweiten Jet besitzt. Allgemeiner ist jede Kombination a x^g+b x^h+c x^k mit abc≠0 auf gleiche Weise ausgeschlossen.

Falls α rational ist, besitzt der natürliche analytische Hodge-Lokus im lokalen Modulischnitt Tangentialdimension 120, aber ist nicht glatt, da in einem glatten analytischen Raum jeder Tangentialvektor einen zweiten Jet besitzt. Nach Elimination der 306 unabhängigen linearen Gleichungen folgt außerdem lokale Dimension höchstens 119, denn mindestens eine verbleibende Gleichung hat einen nichtnull quadratischen Term. Dies schließt eine nichtreduzierte Verdickung eines glatten reduzierten Keims nicht aus.

## 5. Vollständiges quadratisches System und nächster Test

Für jedes a∈K bezeichne y_a die Koordinate des Tangentialvektors v=∑ y_a x^a. Es gibt nur zwei Möglichkeiten für ein G-invariantes Produkt aus drei K-Monomen: Die Exponentensumme ist (3,3,3,3,3,3) oder eine Permutation von (6,6,6,0,0,0). Die drei Faktoren sind in beiden Fällen verschieden. Die exakte vollständige Aufzählung wird durch Koordinatenpermutationssymmetrie auf einen ersten Faktor g=(3,2,1,0,0,0) und 120² geordnete Paare der übrigen Faktoren reduziert. Der Prüfcode findet 12 bzw. 2 geordnete Paare; nach Multiplikation mit 120 und Division durch 6 ergeben sich 240 bzw. 40 ungeordnete Tripel. Keine Näherung. Die zweite Tripelfamilie ist eine Partition von K in 40 disjunkte Dreiergruppen, weil jedes a genau einem solchen ungeordneten Tripel angehört.

Definiere C3(y) als Summe der quadratfreien kubischen Monome y_a y_b y_c über die 240 Tripel vom ersten Typ und C6(y) entsprechend über die 40 Tripel vom zweiten Typ. Die vorherige Rechnung ergibt für jedes q∈K genau

\[
\langle\alpha,\mathrm{Res}(x^q v^2\Omega/F^4)\rangle
=2\,\partial_{y_q}(B C_3+D C_6),\qquad D=\psi^3B+\psi^2A/3.
\]

Also ist die Menge der Tangentialvektoren, die bis zur Ordnung zwei fortsetzbar sind, der gemeinsame Nullstellenort sämtlicher 120 partieller Ableitungen dieser expliziten kubischen Form. Sie hängt nur von einem projektiven Koeffizientenverhältnis [B:D] ab, das niemals [0:0] ist. Dies liefert einen exakten, kleinen algebraischen Ansatz für die bislang nicht analysierte volle lokale Geometrie, unabhängig von Normscans. Speziell **konditional** für B=0 ist D≠0 und die Nullstellenmenge die Vereinigung der Koordinatenräume, die pro disjunktem Dreiertripel höchstens eine nichtnull Koordinate zulassen, mithin von Dimension 40. Für andere Verhältnisse ist die Dimension noch nicht berechnet. Der tatsächliche reduzierte Tangentialkegel ist im Nullstellenort enthalten, aber Gleichheit in höheren Ordnungen ist nicht bewiesen.

**Nächster konkreter Test (R20 oder nächste freie Runde):** Bestimme eine uniforme obere Dimensionsschranke für die Gradienten-Nullstellenmenge von C3+u C6 für alle u∈C (und für C6 separat), beispielsweise durch eine exakt zertifizierte Gröbner-/Eliminationsrechnung oder eine kombinatorische Teilmenge unabhängiger Gleichungen. Besonders zu behandeln sind die diskreten Ausnahmeverhältnisse und der Fall u=0. Das grenzt die möglichen Hodge-Familien und damit die Suche nach Zyklusfamilien ein. Parallel bleibt der aus R18 bekannte exakte Periodenidentitätsbeweis bei ψ=5/3 prioritär, denn ohne rationalen Hodgepunkt ist der geometrische Befund für die rationale Vermutung konditional. Die Rang-/Obstruktionsrechnung nicht als neue numerische Rationalitätsbestätigung behandeln. Auch eine vollständige lokale Dwork-Antwort wäre noch kein allgemeiner Beweis.

## 6. Literatur, Gegenprüfung, Grenzen

- Roberto Villaflor Loyola, *Periods of complete intersection algebraic cycles*, arXiv:1812.03964v5 (2021), https://arxiv.org/abs/1812.03964 bzw. https://arxiv.org/pdf/1812.03964 ; Theoreme 1.1, 1.2, Proposition 7.1. Die Originalseiten 1, 2, 16, 17 wurden direkt gelesen und als Seitenbilder geprüft. Bekannte Grundlagen: CI-Klassenformel und Jacobiringform der infinitesimalen Hodge-Lokus-Gleichung.
- A. Clingher, C. F. Doran, J. Lewis, U. Whitcher, *Normal Forms, K3 Surface Moduli, and Modular Parametrizations*, §2.2.1, Gleichungen (2.2), (2.4), https://public.websites.umich.edu/uaw/research/cdlw_normalforms.pdf ; Originalseite 5 einschließlich Seitenbild kontrolliert. Bekannte Grundlagen: exakte Polreduktion und Periodenableitung.
- Braun–Fortin–Lopez Garcia–Villaflor Loyola (2024), *More on G4 flux and General Hodge Cycles on the Fermat Sextic* (siehe vorheriger Forschungsstand und https://github.com/danfelmath01/Sixtic-Fourfold). Abgleich: dort bekannte Fermat-Zyklusberechnungen und IVHS-Rangmethode; keine Wiederholung der bekannten Fermat-Hodge-Algebraizität in dieser Runde.

Ausgeführte Kontrollen: `hodge_r19_pruefung.py` mit SymPy; beide Methoden zur Rangberechnung (direkte Basis und vollständige polynomiale Charakterblöcke), alle zehn CI-Hilbertkoeffizienten, Charakterprodukte der expliziten Hindernisrichtung, vollständige Tripelaufzählung, die Teleskop-Polynomidentität und der reduzierte Residuenkoeffizient ψ²/3. Sämtliche Assertions bestanden; Ergebnis `hodge_r19_zertifikat.json`. Zwei rechnerisch unterschiedliche Rangmethoden dienen der Gegenkontrolle. Die logischen Annahmen der zweiten Ableitung wurden separat anhand der exakten Residuenformel und der Filtrationsbasis geprüft. Separate parallel arbeitende KI-Agenten waren nicht als aufrufbares Werkzeug verfügbar; daher keine unabhängige KI-Begutachtung behauptet. Keine Formalisierung in Lean/Coq, keine externe fachliche Prüfung oder bestätigte Originalität. Keine numerischen Muster als Beweise verwendet.

Dieser R19-Bericht, Prüfskript, Zertifikat und eine separat zusammengeführte Momentaufnahme des Hauptstands werden archiviert. Der ursprüngliche Hauptstand bleibt unverändert, sofern nicht ein späterer geprüfter Merge erfolgt.
