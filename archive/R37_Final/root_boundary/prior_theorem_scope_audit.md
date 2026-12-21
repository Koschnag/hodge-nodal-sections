# R37: Geltungsbereich-Audit der Verwendungen von R34 und R36

## Ergebnis

**Die vier geprüften Verwendungen sind unter den ausdrücklich angegebenen
Hypothesen des R37-Zieltheorems zulässig. Eine Einschränkung dieses Zieltheorems
ist aus diesen Abhängigkeiten nicht erforderlich.** Die Rangannahmen dürfen
in der Schlussformulierung jedoch nicht unbemerkt entfallen, soweit R34
herangezogen wird.

Geprüfte Quellen sind der exakte kanonische Input

`inputs/hodge_r36_forschungsbericht.md`. Der ursprüngliche vollständige
Der R36-Input ist

Dieser Audit prüft die Hypothesen und die Anwendbarkeit der früheren Sätze,
nicht erneut deren gesamte interne Beweisführung und nicht die übrigen
R37-Eliminationsrechnungen.

## 1. Tatsächlicher Satz R34

R34 setzt voraus:

- fünf binäre Quadriken über einem algebraisch abgeschlossenen Körper der
  Charakteristik null;
- zehn verschiedene projektive Nullstellen;
- Dimension drei des Formspanns;
- Dimension vier des Spanns der fünften Potenzen;
- die dadurch eindeutige reine Relation mit fünf von null verschiedenen
  Koeffizienten;
- Zugehörigkeit des Produkts zum Potenzspann.

Seine Folgerung lautet: **Die gesamte Gruppe der PGL₂-Transformationen, welche
die fünf Formlinien permutieren, ist trivial.** Er verbietet nicht ohne
Weiteres eine Transformation, die nur einen Teil der fünf Formlinien erhält.

Das jetzige Zieltheorem behält sämtliche dieser Annahmen ausdrücklich bei.
Falls der Ausgangskörper nicht algebraisch abgeschlossen ist, darf zum
algebraischen Abschluss übergegangen werden. Matrixränge, Dimension und voller
Träger des Relationsraums sowie Produktmitgliedschaft bleiben bei dieser
Körpererweiterung erhalten. Die Wurzelannahme ist geometrisch zu verstehen.

## 2. Tatsächlicher Satz R36

R36 behandelt die gesamte normalisierte Familie

\[
 xy,\quad x^2\pm bxy+y^2,\quad x^2+cxy+dy^2,\quad x^2+exy+hy^2.
\]

Seine Voraussetzungen sind lediglich Charakteristik null, paarweise
verschiedene projektive Formlinien, eine reine Relation mit allen fünf
Koeffizienten ungleich null und Produktmitgliedschaft. Diese Bedingungen
können nach R36 nicht gleichzeitig erfüllt sein.

Insbesondere verlangt R36 **keinen** nicht verschwindenden Pivot, keine
Bedingung d≠1, keine Diskriminanten- oder Resultantenoffenheit, keinen
Formenrang drei und keinen Potenzrang vier. Der Satz umfasst die Fälle Δ=0
und d=1 ausdrücklich. Die Wurzelbedingungen werden in R37 nur für die
Reduktion auf seine monische Normalform gebraucht.

Invertierbare Koordinatenwechsel, Relabeln und unabhängige Skalierungen der
fünf Formen erhalten die Nichtproportionalität, die Existenz einer vollen
Relation und die Produktmitgliedschaft. Bei Skalierungen wird der Potenzspann
nur durch invertierbare Spaltenskalierungen beschrieben und das Produkt mit
einem von null verschiedenen Gesamtskalar multipliziert.

## 3. Prüfung der vier Verwendungen

| R37-Zweig | Angewandter Satz | Warum dessen Hypothesen tatsächlich erfüllt sind |
|---|---|---|
| e=−c und h=d | R34 | Die Involution (x:y)↦(−x:y) fixiert g₀ und vertauscht beide Paare g₁,g₂ sowie g₃,g₄. Sie permutiert also die **gesamte** Fünfermenge. Sämtliche Rang-, Wurzel-, Träger- und Produktannahmen sind im Zieltheorem enthalten. Bei c=0 wären g₃,g₄ identisch und schon durch die Wurzelannahme ausgeschlossen. |
| c=e=0 | R34 | Dieselbe nichttriviale Involution fixiert g₀,g₃,g₄ einzeln und vertauscht g₁,g₂. Auch hier liegt eine Symmetrie der gesamten Fünfermenge vor. Es wird keine bloße Teilsymmetrie mittels R34 ausgeschlossen. |
| a=1 | R36 | Der unten ausgeführte Wechsel bringt g₀ nach st und g₁,g₂ in die R36-Paarform. Die Zehnnullstellenbedingung sichert die notwendigen nicht verschwindenden Endkoeffizienten der beiden übrigen Formen. R36 erlaubt sämtliche Werte der anschließend entstehenden Parameter. |
| Nichtmonischer Rand mit einer Form xy | R36 | Nach Relabeln wird xy zur ersten Form. Alle übrigen Formen haben wegen Disjunktheit zu den beiden Nullstellen von xy nicht verschwindende Anfangs- und Endkoeffizienten; sie sind daher monisch normierbar. Das vertauschte Paar bleibt in der Form x²±bxy+y². |

### Einzelheiten zum Zweig a=1

Der bereits verifizierte Wechsel

\[
 s=x+iy,\quad t=ix+y,\qquad
 x=(s-it)/2,\quad y=(t-is)/2
\]

hat von null verschiedene Determinante. Er gibt

\[
 g_0=-ist,\qquad
 g_1=-\frac{ib}{4}\left(s^2+\frac4b st+t^2\right),\qquad
 g_2=\frac{ib}{4}\left(s^2-\frac4b st+t^2\right).
\]

Hier ist b≠0, da die Formlinien verschieden sind. Die transformierten g₃,g₄
können keinen verschwindenden s²- oder t²-Koeffizienten haben: Sonst hätten
sie eine der beiden Nullstellen von g₀ gemeinsam. Nichtnullige
Einzelskalierungen liefern deshalb genau die R36-Normalform.

Geometrisch wird hier die **andere** projektive Involution
(x:y)↦(−y:x) benutzt. Sie fixiert die beiden Nullstellen von x²+y² einzeln
und vertauscht das Paar g₁,g₂. Es wird nicht behauptet, die ursprünglich
verwendete Spiegelung x↦−x fixiere diese beiden Nullstellen einzeln; ebenso
wird keine Erhaltung aller fünf Formen in diesem Zweig behauptet.

### Einzelheiten zum nichtmonischen xy-Rand

Wird g₄=xy und ist die andere verbliebene Form zunächst monisch,
so erzwingt die Wurzeldisjunktheit auch ihren nicht verschwindenden
Endkoeffizienten. Eine zweite Form mit verschwindendem Anfangskoeffizienten
hätte bereits die Nullstelle y=0 mit xy gemeinsam. Die gerade feste Form
x²+ay² hat a≠0. Nach Relabeln und Skalieren sind somit alle Voraussetzungen
der normalisierten Aussage R36 erfüllt. Weder ein ursprünglicher R35-Pivot
noch der R37-Pivot muss dabei von null verschieden sein.

## 4. Grenze der zulässigen Schlussformulierung

Auf dem ursprünglichen offenen R37-Pivot kann Potenzrang vier zusätzlich aus
der unabhängigen Viererspaltenmenge und der reinen Relation abgeleitet werden.
Auf seinen Randkarten steht diese Ableitung nicht mehr automatisch zur
Verfügung. Für die R34-Verwendungen ist deshalb die im Zieltheorem bereits
explizit vorhandene Annahme **Potenzrang vier** maßgeblich; ebenso bleibt
**Formenrang drei** ausdrücklich erhalten.

Eine stärkere Aussage nur aus zehn verschiedenen Wurzeln, irgendeiner vollen
Relation und Produktmitgliedschaft würde durch diesen Scope-Audit allein
nicht gerechtfertigt. Für das tatsächlich erklärte Zieltheorem besteht diese
Lücke nicht.

Der auditierte Schluss lautet daher genau: Unter den sechs angegebenen
Wurzel-, Rang-, Relations- und Produktannahmen gibt es keine nichttriviale
projektive Involution, die eine der fünf Formlinien fixiert und ein anderes
Paar dieser Formlinien vertauscht. Die behauptete Nichtexistenz einer solchen
Teilsymmetrie darf nicht mit der Nichtexistenz sämtlicher Fünfformenpunkte oder
einer Lösung der allgemeinen Hodge-Aufgabe verwechselt werden.
