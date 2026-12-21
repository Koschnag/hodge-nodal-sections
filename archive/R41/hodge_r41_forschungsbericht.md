# Mathe Forschung — R41: Exakte Vierjet-Bedingungen im Ein-Paar-Ast

**Datum:** 6. Dezember 2026. **Untersuchung:** noch offener Ein-Paar-Ast `2+1+1` des siebenparametrigen Konikansatzes; die allgemeine saturierte Existenzfrage `I7:S50^∞ = (1)?` bleibt unentschieden. Keine Aussage zur allgemeinen Hodge-Vermutung oder Algebraizität von `v11`.

## 1. Eingang, Modell, bewusste Reichweite

R38 hat die geometrische Überdeckung durch die Standardkarte bewiesen; R39 schließt die gemischten Koeffizientenmuster `4` und `3+1` aus, R40 das Muster `2+2`. Damit bleiben `1+1+1+1` und `2+1+1`. Die im R38-Original-JSON erhaltenen sieben reinen Gleichungen, sieben Produktgleichungen und 50 Nichtnullfaktoren werden **nicht** abgeändert.

Über einem Körper `K` der Charakteristik null seien

```
f0=x*y,
q1=x²+b*x*y+d1*y²,  q2=x²+b*x*y+d2*y²,
q3=x²+c*x*y+d3*y²,  q4=x²+e*x*y+d4*y²,
```

mit `d1 != d2` sowie `b,c,e` **paarweise verschieden**. Das ist genau ein Paar gleicher gemischter Koeffizienten unter den vier monischen Formen. Die möglichen übrigen allgemeinen Anforderungen (zehn disjunkte Wurzeln, Form- und Potenzrang, Produktzugehörigkeit, volle Relation) sind ausdrücklich **zusätzlich** und nicht Bestandteil des nachstehenden Vierjet-Satzes.

Für die reine Abhängigkeit der fünf fünften Potenzen sind nur die ersten fünf Koeffizientenzeilen der vier monischen Formen zunächst notwendig: `(xy)^5` hat dort nur Nullen. Das ist weder eine semantische Umkompilierung noch ein numerischer Test, sondern die lineare Projektion eines behaupteten Polynomausdrucks auf die Koeffizienten von `x^{10-j} y^j`, `0<=j<=4`.

## 2. Abgeschlossener Vierjet-Satz (notwendig und hinreichend **nur** für die fünf Zeilen)

Wende den invertierbaren Dreieckswechsel

```
x = X - (b/2)Y,  y=Y
```

an. Die vier monischen Formen werden dann

```
Q1=X²+uY²,              u=d1-b²/4,
Q2=X²+vY²,              v=d2-b²/4,
Q3=X²+CXY+WY²,          C=c-b, W=d3-bc/2+b²/4,
Q4=X²+EXY+ZY²,          E=e-b, Z=d4-be/2+b²/4.
```

Hier gilt `u!=v` und `CE(C-E)!=0`. Die ursprünglich erste Form ist nach dem Wechsel `(X-bY/2)Y`; ihre fünfte Potenz hat weiterhin in den Zeilen `j=0,...,4` ausschließlich Nullen.

Setze `T_C=C²+2W`, `T_E=E²+2Z`. Die 5×4-Matrix `M_low` der Koeffizienten der vier Potenzen `Q_i^5` in den Zeilen `j=0,...,4` hat **genau dann Rang drei**, wenn

```
(E1) T_C = T_E =: T,
(E2) H=(T-2u)(T-2v)+CE[3(C²+CE+E²)-4T+6(u+v)] = 0.
```

### Vollständiger Beweis

Die ersten drei Koeffizientenzeilen haben Rang drei: Der Minor mit den Spalten `Q1,Q2,Q3` ist exakt `25*C*(u-v)`, also unter den Voraussetzungen nicht null. Daher gibt es genau eine projektive lineare Relation, die diese ersten drei Zeilen annihiliert.

Aus den Zeilen `j=0,1` und der dritten Zeile ergibt sich folgender **expliziter** Nullvektor für diese Zeilen nach Einsetzung von (E1):

```
a1=(C-E)*(T-3CE-2v),
a2=(C-E)*(2u-T+3CE),
a3=2(u-v)E,
a4=-2(u-v)C.
```

Alle vier Komponenten sind Polynome, und wegen `CE(u-v)!=0` ist der Vektor ungleich null. Einsetzen in die ersten drei Zeilen ergibt exakt null. Um die Notwendigkeit von (E1) vor dessen Einsetzung zu sehen: Jede Relation der ersten drei Zeilen muss in den Positionen 3,4 ein nichttriviales Paar proportional `(E,-C)` haben, da die Zeile `j=1` `5C*a3+5E*a4=0` und `C,E!=0` gilt; andernfalls würden auch die ersten beiden Komponenten wegen `u!=v` verschwinden. Die Zeile `j=3` ergibt deshalb `10CE(T_C-T_E)=0`, also (E1).

Unter (E1) hat der obige ganzzahlige Polynomvektor in den fünf Zeilen die Residuen

```
(0,0,0,0, -5*(u-v)*(C-E)*H).
```

Dies folgt durch direkte Binomialentwicklung der vier fünften Potenzen (der beiliegende symbolische Prüfer bestätigt die exakte Identität). Da `u!=v` und `C!=E`, verschwindet das fünfte Residuum genau bei (E2). Wegen des bereits bewiesenen Rang-drei-Minors folgt die behauptete notwendige **und hinreichende** Charakterisierung der Niedrigjet-Rangbedingung. QED.

**Quantor-/Größengrenze:** Der Satz erfasst alle Parameter `b,c,e,d1,...,d4` in diesem `2+1+1`-Ast über jedem Körper mit Charakteristik null. Er entscheidet ausschließlich den Rang der fünf ersten Koeffizientenzeilen der **vier** fünften Potenzen, **nicht** den Rang des vollen 11×5-Matrixsystems und nicht die Produktgleichung. Er benötigt keine Literaturannahme.

## 3. Exaktes Gegenbeispiel zur Suffizienz der Niedrigjet-Gleichungen für die volle Potenzrelation

Im ursprünglichen R38-Standardchart wähle rational

```
(ell,b2,d2,b3,d3,b4,d4)
= (2,-3,-57/44,-2,1/4,-1,-11/4).
```

Die gemischten Koeffizienten sind `(-3,-3,-2,-1)`, also genau ein Paar. Unter dem genannten Koordinatenwechsel ergeben sich

```
u=-1/4, v=-39/11, C=1, E=2, W=-1/2, Z=-2, T=0.
```

Hier gelten (E1) und (E2) **exakt**, weshalb `rank(M_low)=3`. Dennoch hat die tatsächliche 11×5-Koeffizientenmatrix der **ursprünglichen** Formen Rang **fünf**. Als direkt prüfbares Zertifikat dient der volle 5×5-Minor mit Zeilen `0,1,2,5,6` und allen fünf Spalten:

```
det = -31591875/1936 != 0.
```

Außerdem ist in diesem Beispiel der R38-Originalpivot `3625/44 != 0`, und alle **46** im ursprünglichen R38-System genannten geometrischen Faktoren (Pivot, fünf Diskriminanten, zehn homogene Resultanten, dreißig R37-Involutionsinvarianten) sind **einzeln exakt nicht null**. Der Beispielpunkt ist ausdrücklich **keine** zulässige Konik, da er gar keine volle Potenzrelation besitzt. Er zeigt aber zugleich, dass (E1),(E2) **nicht** die gesuchte Relation implizieren und nicht schon durch die genannten geometrischen Nichtnullbedingungen verboten sind.

## 4. Ergebnis für den weiteren Existenztest

Auf jedem der sechs `2+1+1`-Hyperflächenorte `bi=bj` muss jede zulässige Lösung **zusätzlich die zwei ausdrücklich angegebenen Polynomgleichungen (E1),(E2) erfüllen**, nach passender Umordnung der vier monischen Formen und invertierbarer Dreieckskoordinatentransformation. Die Formeln enthalten außer der Division durch 2 keine Parameterdivision. Der Beweis macht weder Annahmen an einen Pivot des Originalsystems noch setzt er eine geometrische Symmetrie voraus.

Der vorige Gesamttest `I7:S50^∞=(1)?` bleibt offen. Gerade das vollständig überprüfte Gegenbeispiel zeigt, dass Niedrigjets allein keinen globalen Ausschluss erbringen. Die sechs Paar-Teilideale müssen jetzt nach Hinzunahme von (E1),(E2) an den ursprünglichen **fünfzig** Nichtnullfaktoren saturiert werden; auf dem `1+1+1+1`-Ast bleibt der allgemeine Test separat nötig.

## 5. Tatsächlich ausgeführte Prüfungen

Das beiliegende Programm `r41_ein_paar_jet_pruefung.py` wurde erfolgreich unter Python/SymPy ausgeführt. Es prüft durch exakte symbolische Expansion: (a) den 3×3-Rangminor, (b) den 4×4-Minor in den Zeilen 0..3, (c) alle fünf Residuen des angegebenen Nullvektors, (d) die Faktoridentität zur zweiten Gleichung. Unabhängig im Sinne einer getrennten **Koeffizientenberechnung** wird der ursprüngliche 11×5-Vollmatrixrang des rationalen Beispiels mit einem ausdrücklich ausgegebenen Nichtnullminor geprüft; sämtliche 46 alten geometrischen Faktoren werden unverändert aus `next_general_system.json` geparst. Keine unabhängigen KI-Agenten, formale Assistenzprüfung oder externe Begutachtung verfügbar. Eine erfolgreiche Assertion ist nicht mit einem Hodge-Beweis gleichzusetzen.

## 6. Literaturprüfung und Herkunft

- Bruce Reznick, *Linearly dependent powers of binary quadratic forms*, Pacific Journal of Mathematics 303 (2019), 729–755, DOI 10.2140/pjm.2019.303.729, https://arxiv.org/abs/1903.11569. Allgemeine Literatur zu genau dem Typ von Potenzrelationen; keine Übertragung einer eingeschränkten Vierformenklassifikation auf den vollen Fünfträger.
- Anca Mustaţă, *Singular plane sections and the conics in the Fermat quintic threefold*, Pure and Applied Mathematics Quarterly 18 (2022), 1689–1721, DOI 10.4310/PAMQ.2022.v18.n4.a12, https://arxiv.org/abs/2111.01588. Kontext der Konikrekonstruktion; kein Resultat daraus für den neuen Vierjet-Satz benötigt.
- Eingelesener historischer Stand R38–R40 einschließlich Fehlerregister und unverändertem `next_general_system.json`. Keine wissenschaftliche Neuheitsbehauptung. Nicht alle Volltexte sind im aktuellen Lauf erneut in voller Länge gelesen worden; die bibliographische Identität und der thematische Geltungsbereich wurden öffentlich geprüft.

## 7. Nächste konkrete Beweispflicht

Für jeden der sechs Ein-Paar-Aste: Parametrisiere (E1) und (E2) **ohne Verlust der fünfzig ursprünglichen offenen Bedingungen**; eliminiere mit den **höheren** Koeffizientenzeilen und der Produktbedingung; erzeuge ein vollständiges exaktes Leerezertifikat oder eine vollständig geprüfte zulässige Lösung. Der gesonderte Vierfach-verschiedene-Ast bleibt offen. Ein Ausschluss des gesamten Konikansatzes wäre noch kein Beweis der allgemeinen Hodge-Vermutung.
