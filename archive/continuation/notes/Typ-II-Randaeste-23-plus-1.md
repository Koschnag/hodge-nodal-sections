# Typ-II-Rand: 23 echte einfache Kegelschnittäste und eine Doppelgerade

6. Dezember 2026. Abgegrenzter eigener Stücksatz zu [Notiz 8444](Chowform-und-Randkorrektur-auf-der-markierten-Kurve.md). Unabhängige QS: PASS für genau die unten genannten 24 Typ-II-Endrichtungen. Keine Aussage über alle Randäste, die markierte geometrische Komponente, ihren exakten Grad oder D(Z).

## Ausgangsgleichungen und lokaler Ausschnitt

Auf X10 gilt F(x)=sum(x_j^6)-10 product(x_j). Die normierte Familie [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) wird nach der Aufblasung (a,e,g,i)=z(1,E,G,I) geschrieben als

q=(z+s+s², z-s+s², zE+ds+cs², zE-ds+cs², zG+fs², zI+hs²).

Setze H_j=[s^(2j)]F(q)/z^(6,4,2,0,0,0,0)_j. Alle H_j sind Polynome; ungerade Koeffizienten verschwinden. Bei z=0 sind sie, in Reihenfolge j=0,...,6,

1. 2+2E^6+G^6+I^6-10E²GI,
2. 30(1+d²E^4)+10(d²+E²)GI,
3. 30(1+d^4E²)-10d²GI,
4. 2+2d^6,
5. 30(1+d^4c²)-10d²fh,
6. 30(1+d²c^4)+10(d²+c²)fh,
7. 2+2c^6+f^6+h^6-10c²fh.

Fixiere einen Typ-II-Randpunkt:
d^6=-1, c²=-d², fh=6/d², f^6+h^6=-64.
Es gibt 144 solche Punkte: sechs d, zwei c und zwölf geordnete Paare (f,h).

Betrachte ausschließlich die 24 Typ-II-Richtungen
E²=-d², GI=6/d², G^6+I^6=-64.
Die Anzahl folgt aus zwei E-Wahlen und den zwei verschiedenen Wurzeln von Y²+64Y+6^6, jeweils mit sechs sechsten Wurzeln für G; I wird durch GI bestimmt. Die Diskriminante ist -182528, also ungleich null.

## Exakter Char0-Jacobi-Beweis

Für die ersten drei Gleichungen gilt identisch
D(E,G,I;d)=det d(H0,H1,H2)/d(E,G,I)
=12 E (I^6-G^6)(-900d^4E²-100d²GI-300d^6).
Auf Typ II vereinfacht dies zu -14400 E(I^6-G^6), also einer von null verschiedenen Zahl.

Der Determinant der letzten vier Gleichungen nach (d,c,f,h) ist -12d^5 D(c,f,h;d). Der gesamte 7×7-Jacobi-Determinant nach (E,G,I,d,c,f,h) ist daher
-12d^5 D(E,G,I;d)D(c,f,h;d) != 0.

Der algebraische beziehungsweise formale implizite Funktionensatz gibt an jedem dieser 24 Punkte eine eindeutige glatte Kurve, deren lokaler Parameter z ist. Nach Komplettierung ist der lokale Ring C[[z]]. Insbesondere ist z dort kein Nullteiler. Somit stimmt in genau diesen Lokalringen das Ideal (H0,...,H6) mit seiner z-Sättigung überein. Das bloße Dividieren der sieben ursprünglichen Generatoren beweist KEINE globale Idealsättigung; eine solche wird hier nicht behauptet. Für z!=0 sind die dividierten Gleichungen äquivalent zu F(q)=0.

## Weshalb genau 23 davon echte Kegelschnitte sind

Schreibe die drei Koeffizientenvektoren als
A=z(1,1,E,E,G,I), U=(1,-1,d,-d,0,0), C=(1,1,c,c,f,h).

Sind die normierten symmetrischen Endrichtungen (E,G,I) und (c,f,h) verschieden, sind A/z und C unabhängig. U ist antisymmetrisch unter (01)(23) und daher unabhängig von beiden. Ein geeigneter 3×3-Minor von (A,U,C) ist z mal eine Einheit. Für z!=0 haben die sechs Quadriken also Koeffizientenrang drei, spannen alle binären Quadriken und betten P1 als glatten ebenen Kegelschnitt ein. Dies betrifft genau 23 der 24 Typ-II-Richtungen.

Für die eine identische Richtung E=c,G=f,I=h existiert der exakte Ast mit d,c,f,h konstant und A=zC. Die Randgleichungen sind genau die Koeffizientenidentität F(sU+tC)=0. Daher löst q=sU+(z+s²)C alle Gleichungen identisch. Wegen der bereits bewiesenen lokalen Eindeutigkeit ist dies der einzige Ast an dieser Richtung. Er parametrisiert eine Gerade mit Grad zwei und ist kein eingebetteter glatter Kegelschnitt.

Folglich sind insgesamt 144*23=3312 normierte lokale Kegelschnittäste nachgewiesen. Das zählt weder verschiedene Hilbertkomponenten noch die Äste der markierten Komponente. Die zwei zusätzlichen Typ-I-Richtungen an jedem Typ-II-Randpunkt gehören NICHT zum hier geprüften Satz.

## Offene Verbindung zum Forschungsziel

Weder ein Pfad dieser Äste zur in [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) markierten geometrischen Komponente noch ein vollständiger Komponentenzerfall ist bisher bewiesen. Die involutive Vertauschung der Endrichtungen kann Komponenten vertauschen. Daher folgen aus 3312 weder ein Grad dieser markierten Fläche noch eine positive projizierte Norm.
