# R34 — Ausschluss einer einzelnen Transposition der fünf Formgeraden

Arbeite über einem algebraisch abgeschlossenen Körper der Charakteristik null.
Die fünf Quadriken besitzen zehn verschiedene Nullstellen und spannen einen
dreidimensionalen Raum. Ihre fünften Potenzen spannen V von Dimension vier;
die eindeutige Relation besitzt fünf nichtverschwindende Koeffizienten.
Zusätzlich liege P, das Produkt aller fünf Formen, in V.

Behauptung: Keine Involution von P1 kann die fünf Formgeraden permutieren und
dabei genau zwei vertauschen und drei festlassen.

## 1. Parität und zulässige Normierung

Konjugiere die Involution zu (x,y)↦(-x,y). Ihr Raum quadratischer Formen hat
Plusraum span(x²,y²) und Minusraum span(xy). Die transponierten Formen können
nach voneinander unabhängigen Skalierungen als S+D und S-D geschrieben werden,
mit S gerade und D ein nichtnull Vielfaches von xy. S ist nichtnull, sonst wären
die beiden Formen proportional. Unabhängige Formskalierung erhält Rang, Träger
der eindeutigen Relation und die Bedingung P∈V.

Höchstens eine der drei festen Formen kann ungerade sein, weil der Minusraum
eindimensional ist und die Formgeraden verschieden sind. Falls genau eine ungerade
ist, muss der ungerade Teil der vollen Relation eine nichttriviale Abhängigkeit
zwischen (S+D)^5-(S-D)^5 und (xy)^5 sein. Division durch 2D gibt

    5S^4+10S²D²+D^4 = Konstante·x^4y^4.

Für S=ax²+by² erzwingt Einsetzen x=0 beziehungsweise y=0 zunächst b=0 und a=0.
Dies widerspricht S≠0. Der Fall einer ungeraden festen Form ist ausgeschlossen.

Also sind alle drei festen Formen gerade. Wähle eine Basis U,V des zweidimensionalen
geraden Formraums und skaliere die drei Formen so, dass sie U,V,U+V sind.
Das ist eine Basiswahl im Invariantenraum, KEIN behaupteter beliebiger PGL2-Wechsel
des ursprünglichen Parameters. Insbesondere wird D² als beliebige quadratische
Form in U,V mitgeführt; es wird nicht nachträglich mit UV gleichgesetzt.

Die volle Relation ist gerade, da ihre drei festen Koeffizienten nichtnull sind.
Folglich liegt die Paarsumme (S+D)^5+(S-D)^5 im Spann von U^5,V^5,(U+V)^5.
Diese drei Potenzen sind unabhängig. Der gerade Teil von V hat daher genau
Dimension drei. Das gerade Produkt P muss ebenfalls in diesem Dreierspann liegen.

## 2. Die Produktbedingung bestimmt die Paarproduktform

Setze Q=(S+D)(S-D)=S²-D². Dann P=Q·UV(U+V).
Eine Linearkombination A U^5+B V^5+C(U+V)^5 ist genau dann durch UV(U+V)
teilbar, wenn A=B=-C. Daher gilt wegen

    U^5+V^5-(U+V)^5 = -5UV(U+V)(U²+UV+V²)

notwendig Q=κ(U²+UV+V²), κ≠0. Keine offene Lösung wird dabei wegdividiert.

Die Paarsumme ist nun exakt

    R=32S^5-40S³Q+10SQ².

Schreibe S=aU+cV. Wenn a≠0, skaliere beide Paarformen gemeinsam und normiere
S=U+cV; κ skaliert dabei quadratisch. Mit z=U/V muss R(z) im Spann
z^5,1,(z+1)^5 liegen. Für seine Koeffizienten R_j sind dafür genau die drei
Bedingungen R_2=2R_1, R_3=2R_1, R_4=R_1 erforderlich.

Nach Division durch 10 erzeugen diese drei Polynome in Q[c,κ] exakt das Ideal

    (c²-c, κ²-4κ).

Das Prüfprogramm enthält explizite Bézout-Koeffizienten für beide Richtungen:
direkte Multiplikation liefert die zwei angezeigten Generatoren aus den drei
Ausgangsgleichungen; Reduktion der Ausgangsgleichungen liefert die Rückrichtung.
Die Aussage hängt somit nicht nur von einer angegebenen Gröbnerausgabe ab.

Wegen κ≠0 verbleiben κ=4 und c=0 oder c=1. Im komplementären Chart a=0 kann
c=1 normiert werden; dieselben drei Gleichungen sind -κ(κ-4), -2κ(κ-4),
-κ(κ-4). Auch hier bleibt nur κ=4.

## 3. Jede verbleibende Relation verliert einen der fünf Koeffizienten

In der Reihenfolge U^5,V^5,(U+V)^5 lauten die Paarsummenkoeffizienten:

| S | Koeffizienten von R |
|---|---|
| U | (0,-32,32) |
| U+V | (32,32,0) |
| V | (-32,0,32) |

In jedem Fall ist also eine Relation bereits auf vier der fünf Formen getragen.
Das widerspricht der eindeutigen Relation mit vollem Fünfträger. Der Ausschluss
ist in Charakteristik null vollständig für diesen Involutionstyp.

Keine Aussage über beliebige Koniken, keine globale Nichtexistenz des
symmetriefreien Fünfträgerorts und kein neuer Chow- oder Hodge-Nachweis.
