# Balancierter Unendlichkeitschart und exakter Ausschluss einer gefundenen Komponente

6. Dezember2026. Eigener neuer Beleg; unabhängige QS PASS für den nachfolgend abgegrenzten Satz. Der bewiesene Kandidat liefert einen echten algebraischen Ast über a=infinity, gehört aber ausdrücklich NICHT zur in [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) markierten Koeffizientenkomponente.

## Chart und deterministische Suche

Setze a=b^-2 und
e=E/b², g=G/b², i=I/b², d=D/b.
Mit s=t/b und gemeinsamer Skalierung durch b² werden die sechs Quadriken
(1+bt+t²,1-bt+t²,E+Dt+ct²,E-Dt+ct²,G+ft²,I+ht²).

Die sieben geraden Koeffizienten von F(q)=0 definieren einen algebraischen Chart mit Parametern (b,E,D,c,G,f,I,h). Die offene Menge b!=0 bildet auf das ursprüngliche Koeffizientenschema ab; b=0 ist ein balancierter Teil des Unendlichkeitsrandes, KEINE vollständige Kompaktifizierung.

Die Fp-Fasern b=0,D!=0 wurden vollständig enumeriert. Dazu werden zunächst die Endvektoren (E,G,I) und (c,f,h) durch die beiden äußersten Koeffizienten eingeschränkt. Der Koeffizient von t² ist linear in D²; bei verschwindendem linearem Koeffizienten werden sämtliche von null verschiedenen Quadrate geprüft. Die übrigen fünf inneren Koeffizienten sowie anschließend die vollständige ursprüngliche Identität werden geprüft. Der volle 7×7-Jacobi-Rang wird an jedem Treffer berechnet.

F17: 334 mögliche Endvektoren, 24 Treffer, alle Rang5 und Quadrikenrang3.
F19: 288 Endvektoren, keine Treffer.
F23: 448 Endvektoren, 16 Treffer, alle Rang7 und Quadrikenrang3.
Diese Zahlen gelten über den genannten Primkörpern und nicht über deren algebraischen Abschlüssen.

## Echter Char0-Ast, nicht nur modularer Kandidat

Der Punkt (E,D,c,G,f,I,h)=(3,3,3,7,10,10,7) über F23 erfüllt alle sieben Gleichungen bei b=0. Die Jacobi-Determinante nach den sieben genannten Variablen ist17 modulo23. Die ganzzahlige Faser b=0 ist dort étale. Hensel hebt den Punkt eindeutig zu einem algebraischen Zahlkörperpunkt in dieser23-adischen Restklasse; der implizite Funktionensatz hebt ihn weiter eindeutig in den lokalen Parameter b. Damit existiert eine tatsächliche algebraische Kurvenkomponente mit b nicht konstant.

Die dreifache Hensel-Hebung, in derselben Variablenreihenfolge, ist

mod529: (95,463,95,467,401,401,467),
mod12167: (10675,5224,10675,11047,4104,4104,11047),
mod279841: (241848,17391,241848,169218,186609,186609,169218).

Alle sieben Koeffizienten verschwinden jeweils modulo dem angegebenen Modul. Der erste Jet in w=b² ist modulo23 (1,16,1,6,0,0,6). Ein 3×3-Koeffizientenminor ist am Ausgangspunkt D(f-G)=9 modulo23. Die generischen Quadriken betten also P1 als glatten ebenen Kegelschnitt ein.

## Komponentenfilter durch exakte Symmetrie und Eindeutigkeit

Die Involution
(E,D,c,G,f,I,h) -> (c,D,E,h,I,f,G)
bei festem b erhält das Nullstellenschema. Exakt gilt: Nach dieser Transformation ist q(t)=t² q(1/t), wobei die Zielkoordinaten4 und5 vertauscht werden. Das Programm prüft diese sechs Polynomidentitäten symbolisch.

Der F23-Ausgangspunkt ist fix unter dieser Involution. Beide transformierten Hensellösungen liegen in derselben Restklasse; wegen der invertierbaren Jacobi-Matrix sind sie identisch. Dasselbe Eindeutigkeitsargument im vollständigen lokalen Ring mit Parameter b beweist entlang des gesamten lokalen Astes
E=c, G=h, I=f.
Weil der Ast Zariski-dicht in seiner irreduziblen algebraischen Kurvenkomponente ist, gelten diese Gleichungen auf dieser Komponente identisch.

Im ursprünglichen Chart lauten sie e=ac,g=ah,i=af. Am markierten Punkt [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) modulo17 ist aber
e-ac=2-9*1=10 !=0.
Damit kann das irreduzible Bild der gefundenen Komponente nicht die markierte Komponente B sein. Das ist eine überprüfte Nichtzugehörigkeit, keine aus numerischer Nähe vermutete Zuordnung. Auch alle Galoiskonjugierten dieser Komponente bleiben in der über Q definierten abgeschlossenen Menge e=ac,g=ah,i=af und sind ausgeschlossen.

Geometrisch wirkt (45) auf jedem ihrer Kegelschnitte durch t->1/t. Die feste algebraische Gleichung e=ac reicht bereits für den Ausschluss; ein allgemeiner Satz über Stabilisatoren wird nicht benötigt.

## Valuation und verbleibende Aufgabe

Auf dem Ast ist b ein Parameter, D und ein Minor von A/b^-2 und C sind Einheiten. Daher v(A)=-2, v(C)=0,v(U)=-1,v(A∧C)=-2. Die Minimumgröße aus [Notiz 8444](Chowform-und-Randkorrektur-auf-der-markierten-Kurve.md) beträgt-4; der Beitrag zur negativen Summe wäre+4. Der b-Chart ist eine zweifache Basisänderung. Der Wert+4 gilt auch auf der Normalisierung des ursprünglichen Bildes: d=D/b mit D0!=0 hat auf dem b-Ast einen einfachen Pol; deshalb kann die lokale Abbildung auf das ursprüngliche Bild keine Verzweigungsordnung größer als eins haben. Die zwei b-Lifts dürfen nicht doppelt in einer globalen Summe gezählt werden. Dieser Beitrag darf NICHT dem Grad der markierten Fläche zugerechnet werden, weil die Komponente ausgeschlossen wurde.

Andere Punkte, nicht einfache Ränder, D=0 sowie Pole von E,c,G,f,I,h in diesem Chart sind offen. Keine vollständige Klassifikation des Unendlichkeitsrandes und keine exakte Gradermittlung.
