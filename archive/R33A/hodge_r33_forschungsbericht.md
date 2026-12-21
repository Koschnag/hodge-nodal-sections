# R33-A — Rangabfall im offenen Konikchart: exakte Vierträgerklassifikation

Datum: 5. Dezember 2026. Keine externe Begutachtung oder formale Beweisassistentenprüfung; keine wissenschaftliche Priorität behauptet. Keine separaten KI-Agenten verfügbar (Werkzeugverzeichnis geprüft); algebraische Herleitung und exakte Symbolrechnung sind zwei interne Prüfwege. Die allgemeine rationale Hodge-Vermutung bleibt offen.

## 1. Satz und Reichweite

Über einem algebraisch abgeschlossenen Körper F der Charakteristik null seien f_1,...,f_5 fünf binäre Quadriken mit zehn verschiedenen projektiven Nullstellen, deren linearer Spann Dimension drei hat. Setze P=Produkt f_i. Angenommen, es existieren nichtnull Gewichte lambda_i und mu mit Summe lambda_i f_i^5=mu P. M und B seien die in R32-M definierten Matrizen (M enthält die fünf Potenzen und -P, B wird nach der Normierung f_1=XY durch Entfernen der Pivotzeile und -spalte gebildet). Dann gilt:

1. rank B >= 3. Bei rank B=3 haben die fünf Potenzen Rang 4; ihre eindeutige projektive lineare Relation hat mindestens vier nichtnull Koeffizienten.
2. Hat diese Relation genau vier nichtnull Koeffizienten, dann gibt es bis auf Umordnung, PGL2 und unabhängige Formskalierung genau die unten angegebenen drei Normalformen für die fünfte Quadrik. (Nicht behauptet: drei verschiedene Äquivalenzklassen.) Alle zulässigen projektiven Kernelgewichte sind in den drei angegebenen affinen Geraden mu=1 explizit enthalten.
3. Jede so erhaltene tatsächliche Konik besitzt eine projektive monomiale Involution mit Doppeltranspositions-Permutation und Phasenprodukt eins, für jedes zulässige Gewicht. Damit fällt der gesamte Vierträgerast unter den Symmetriesatz R32-M. Die Chow-Spurfolgerung W_4^Gal=0 über K=C(s), eta=(k s^5-1)/(5s^6), k!=0, gilt unter Übernahme der ausdrücklich benannten R31-/R32-Chow-Sätze; hier werden sie nicht neu bewiesen. Keine Aussage über W_4 selbst.

Der volle Fünfträgerast (alle Koeffizienten der Potenzrelation nichtnull) bleibt offen. Ebenso Rang vier von B und Wurzelrandcharts. Keine Algebraizität oder Nichtalgebraizität von v11.

## 2. Ausschluss rank B<=2 und kurzer Relationen

Weil mu!=0, liegt P im Spann V der fünf Potenzen. Also rank M=dim V=r und nach R32 rank B=r-1. Wähle eine affine Koordinate, in der alle zehn Nullstellen endlich sind. Der gewöhnliche Wronskian einer Basis von V ist nicht identisch null in Charakteristik null und hat Grad höchstens r(11-r). Für die Gradschranke wähle per konstanten Basisoperationen verschiedene Polynomgrade, deren Summe höchstens 10+9+...+(11-r) ist; Ableitungen der Ordnungen 0,...,r-1 senken den Gesamtgrad um mindestens r(r-1)/2. An einer Nullstelle von f_i kann die Basis f_i^5 enthalten. Ihre Spalte ist in den Ableitungen bis Ordnung r-1 durch (x-root)^(6-r) teilbar, sofern r<=6. Andere Basiswahl multipliziert den Wronskian nur mit einer nichtnull Konstante. Für r<=3 müsste daher der Wronskian an allen zehn verschiedenen Wurzeln die Gesamtordnung mindestens 10(6-r) haben. Für r=1,2,3 sind die Paare Untergrenze/Obergrenze 50/10, 40/18, 30/24, jeweils unmöglich. Somit r>=4; auf rank B<=3 genau r=4.

Eine Relation mit k<=3 nichtnull Koeffizienten ist ebenso unmöglich: Wähle eine minimale abhängige Teilmenge, deren Rang r'=k-1 ist. Für k=2,3 ergibt die gleiche Rechnung mit 2k Wurzeln 2k(6-r')>r'(11-r'); k=1 ist trivial unmöglich. Die fünf Potenzen bei r=4 besitzen also eine einzige Relation bis auf Faktor, mit vier oder fünf nichtnull Koeffizienten.

## 3. Vierträgerast, Reduktion auf Desboves–Elkies

Bekannter Primärsatz: Bruce Reznick, Linearly dependent powers of binary quadratic forms, Theorem 1.7 und Identität (1.8), arXiv:1903.11569 (https://arxiv.org/pdf/1903.11569), S. 4–5 des Preprints. Jeder minimale Vierersatz paarweise nichtproportionaler Quadriken mit abhängigen fünften Potenzen ist bis auf linearen Variablenwechsel, Permutation und nichtnull Skalierung äquivalent zur dortigen Identität. Die Voraussetzungen sind wegen disjunkter Wurzeln und §2 erfüllt. Der Satz über C gilt auch über F: Existenz der Transformation/Skalen und die offenen Bedingungen sind algebraisch über Qbar; die gegenteilige konstruktible Menge wäre bei Existenz über F auch über C nichtleer (alternativ Einbettung des endlich erzeugten Koeffizientenkörpers in C und Nullstellensatz). Das ist ein Gebrauch eines bekannten Satzes, kein Gebrauch der Hodge-Vermutung.

Nach Umkehrung des Indexes und Substitution x -> sqrt(-2)x in Reznicks Formen dürfen wir die vier Quadriken so wählen:

    f_j = -2(-i)^j x^2 - 2xy + i^j y^2, j=0,1,2,3.
    P4 = f_0 f_1 f_2 f_3 = -16x^8+56x^4y^4-y^8.
    Sum_j (-1)^j f_j^5 = 0.

V0=span(f_j^5) hat Rang drei. Sei die fünfte Form g=a x²+bxy+c y². Alle offenen Bedingungen bleiben erhalten; insbesondere b²-4ac!=0. Da mu und lambda_g nichtnull sind, ist notwendig und hinreichend für die Existenz einer linearen Relation mit diesen beiden Gewichten, dass H=gP4-t g^5 in V0 für t=lambda_g/mu!=0. Noch keine Nichtnullbedingung auf den übrigen vier Gewichten wegdividieren; sie wird anschließend explizit erfasst.

Schreibe H_k für den Koeffizienten von x^(10-k)y^k. Durch direkte Expansion aller vier f_j^5 verschwinden auf V0 die folgenden linearen Funktionale:

    H_3, H_7, H_4+15 H_0/2, H_5+3 H_1/10, H_6-H_2/2.

Die ersten beiden angewendet auf H ergeben -10a²bt(2ac+b²) und -10c²bt(2ac+b²). Daraus folgt erschöpfend: b=0, oder a=c=0, oder b!=0 und 2ac+b²=0.

* b=0: Glattheits-/Wurzelbedingung ac!=0. Normiere a=1; die zwei Funktionale H_4+15H_0/2 und H_6-H_2/2 geben (20c²+15)t=-128 und (20c²-5)t=128. Addition erzwingt c²=-1/4, dann t=-64/5. Also g=x²± i y²/2.
* a=c=0: Normiere b=1, g=xy. H_5+3H_1/10=256/5-t, also t=256/5.
* b!=0 und 2ac+b²=0: a,c!=0. Normiere b=1, c=-1/(2a). H_4+15H_0/2 = -a(15a^4 t-15t+128)/2 und H_5+3H_1/10=-(15a^4 t-15t-512)/10. Ihre gemeinsame Nullstelle wäre 640=0. Unmöglich in Charakteristik null.

Die Normierung von g skaliert t entsprechend (g -> d g ergibt t -> d^-4 t), also wird kein Ast verloren. Die notwendigen Gleichungen genügen zum Ausschluss; für die verbliebenen Formen folgt Suffizienz durch die folgenden vollständigen Polynomidentitäten.

## 4. Sämtliche Gewichte und tatsächliche Symmetrie

Setze mu=1. In der Reihenfolge (f0,f1,f2,f3,g) lauten die Gewichte, jeweils mit freiem u und unter Ausschluss aller Nullgewichte:

    g=xy: (1/20-u,u,1/20-u,u,256/5).
    g=x²+i y²/2: ((1-i)/20-u,u-(1-i)/20,-u,u,-64/5).
    g=x²-i y²/2: (-u,u+(1+i)/20,-u-(1+i)/20,u,-64/5).

Jede Zeile erfüllt exakt Sum lambda_j f_j^5 = P4*g. Der Rang der fünf Potenzen ist vier, daher ist jede Lösungsmenge für mu=1 eine affine Gerade. Die obigen Geraden haben genau diese Dimension und enthalten deshalb sämtliche Gewichte, nicht bloß eine Wahl. Alle fünf Diskriminanten, zehn homogenen Resultanten und der Rang der fünf Formen wurden exakt nachgerechnet. Das Parameterbild eta^5=1/(5^5 Produkt lambda_i) ist jeweils nichtkonstant; ggf. eta^5=1 zusätzlich ausschließen. Für g=xy ist eta^5=1/[400 u²(20u-1)²]. Die Rückgewinnung der tatsächlichen Koordinaten Q_j=A_j f_j mit A_j^5=lambda_j geschieht über F. Das ist eine allgemeine Form-/Gewichtsnormierung, keine Identifizierung aller u bei vorgegebenem eta.

Symmetrie: Für g=xy gilt unter T:(x,y)->(-x,y), f_j(T)=-f_(j+2), g(T)=-g und lambda_(j+2)=lambda_j (Indizes modulo 4). Damit Q_j(T)=(-1) zeta_j Q_(j+2), mit zeta_j=A_j/A_(j+2) in mu_5; die fünfte Koordinate bleibt nach Herausnahme des gemeinsamen Skalars fest. Produkt aller zeta_j ist eins, Paarprodukte sind eins. Die entsprechende monomiale Matrix ist eine Involution und fixiert die tatsächliche Konik.

Für g=x²+c y², c=±i/2, setze T:(x,y)->(-c y,x). Setze m=1 für c=i/2 und m=3 für c=-i/2. Dann f_j(T)=-c f_(m-j), g(T)=c g. In den angegebenen Gewichten gilt lambda_(m-j)=-lambda_j. Daher Q_j(T)=c zeta_j Q_(m-j), zeta_j=-A_j/A_(m-j) in mu_5. Wieder sind das Phasenprodukt und jedes Paarprodukt eins; die fünfte Phase ist eins. Somit entsteht eine tatsächliche Doppeltranspositionsinvolution in G, auch wenn die ursprünglichen Formskalierungen nicht symmetrisch gewählt waren. Es ist nicht ausreichend, nur die ungewichteten Wurzelmengen zu permutieren; genau deshalb wurde die Phasenbedingung hier vollständig geprüft.

Nach R32 ist dies ein bereits behandelter Symmetriefall. Die neue Geometrie benötigt weder den Periodennachweis zu v11 noch die alten Chow-Sätze; nur der nachgelagerte bedingte Chow-Schluss verwendet letztere.

## 5. Literaturabgleich und Reichweitengrenze

Mustaţă, Singular plane sections and the conics in the Fermat quintic threefold, arXiv:2111.01588 v2, Proposition 1.1 und Beweis (https://arxiv.org/pdf/2111.01588), verwendet dieselbe Rekonstruktion aus Koordinatennullstellen. Der Beweis sagt ausdrücklich, dass das lineare System unter geeigneten Bedingungen die Gewichte rekonstruiert. Die oben vollständig konstruierte Rangabfallfamilie zeigt, warum diese Bedingung nicht entbehrlich ist: über denselben zehn markierten Wurzeln gibt es über der gesamten Quintikpencil positive-dimensional viele Gewichte; die endliche PGL2-Gruppe, die die Wurzelkonfiguration erhält, ändert diese Dimension nicht. Das ist kein Widerspruch zu einer auf geeignete offene Rangbedingungen eingeschränkten 625-zu-1-Aussage. Nicht als generelle endliche Überdeckung auf dem gesamten Zehn-Wurzel-Chart anwenden. Keine Behauptung, dass dies in der Literatur bislang unbekannt wäre.

Reznicks Satz gilt für vier Formen, nicht für den noch offenen minimalen Fünfersatz. Sein Beweis wird nicht ohne Prüfung übertragen. Bei der Primärquellenkontrolle wurden der Satz, die Normalform und die Definition der Äquivalenz im Originaltext geprüft; Screenshots von Reznick S.4–5 und Mustaţă S.4 waren verfügbar, der Screenshot von Mustaţă S.3 schlug fehl (Text vorhanden). Weitere Literaturrecherche ergab keinen für diesen Lauf verwendeten vollständigen Fünfträgersatz.

## 6. Tatsächlich ausgeführte Prüfungen

hodge_r33_pruefung.py (Python/SymPy) enthält die exakte Expansion, direkte Nullfunktionalprüfungen, Fallwiderspruch 640, alle drei vollständigen Polynomidentitäten, Rang 3/4, die 15 Diskriminanten und 30 homogenen Resultanten, Spannrang 3, symbolisch parametrisierte Symmetrieidentitäten und Nichtkonstanz von eta^5. hodge_r33_prueflauf.txt enthält die echte erfolgreiche Ausgabe. Ein erster Durchlauf scheiterte bei einem strukturellen Matrixvergleich über Q(i) (nicht expandierte komplexe Terme); korrigiert durch exakte Expansion der Differenz, dann alle Assertions bestanden. Die Wronskian-Gradschranke und der Literaturtransfer sind ausgeschriebene Beweise, keine endlichen Stichproben. Kein separater KI-Audit oder Lean-/Coq-Nachweis.

## 7. Genau nächster Test

Auf rank B=3 bleibt nur die eindeutige Relation mit vollem Fünfträger. Normiere ihre fünf Koeffizienten durch fünfte Wurzeln in die Formen: Sum f_i^5=0. Erhalte sämtliche zehn disjunkten Wurzeln, Spannrang drei und dim V=4. Prüfe nun die zusätzliche, davon unabhängige Bedingung P=Produkt f_i in V, also den identisch verschwindenden Wronskian W(f_1^5,f_2^5,f_3^5,f_4^5,P) (jede Viererteilmenge ist unabhängig). In einem affinen Chart muss W(f_1^5,...,f_4^5) durch Produkt f_i² teilbar sein, da an jeder Nullstelle eine passende Basis f_i^5 enthält; als homogener Wronskian hat der Rest Grad acht (Gesamtgrad 28 minus 20). Nutze diese Faktorisierung zur Elimination bzw. Klassifikation der minimalen Fünfträgerrelationen mit Produktbedingung. Bei einem tatsächlichen Treffer sind alle lambda_i mit mu=1 in der affinen Geraden lambda^0+t(1,1,1,1,1) zu testen; keine Annahme der Symmetrie allein wegen dieser Relation. Eine neue dominante unsymmetrische Familie erfordert danach den gesonderten Chow-Spurtest über K=C(s). Rang B=4 und Wurzelrandcharts bleiben getrennt offen.

Kein Beweis oder Gegenbeweis der allgemeinen Hodge-Vermutung.
