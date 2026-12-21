# R36 — Die scheinbar fehlenden Randpatches des partiellen Spiegelansatzes

Datum: 5. Dezember 2026. Eigenständiger Theoriepfad mit
exakter Koeffizientenkontrolle. Kein Hodge- oder Chow-Satz und kein früherer
Symmetrieausschlusssatz wird in diesem Lemma benötigt.

## Präziser Satz

Über einem algebraisch abgeschlossenen Körper F der Charakteristik null seien

    f0=xy,
    f1=x²+bxy+y², f2=x²-bxy+y²,
    f3=x²+cxy+d y², f4=x²+e xy+h y².

Die zehn projektiven Nullstellen seien einfach und paarweise verschieden.
Der Formenraum habe Dimension drei; der Potenzraum V=span(f_i^5) habe
Dimension vier, und seine eindeutige Relation

    a0 f0^5+a1 f1^5+a2 f2^5+a3 f3^5+a4 f4^5=0

habe sämtliche ai!=0. Außerdem gelte P=Produkt f_i in V. Setze

    Delta=-50b(d+2c²-1-2b²).

Dann gilt automatisch

    (d-1)(h-1)Delta != 0.

Insbesondere verliert der in R35 festgehaltene Patch Delta*(d-1)!=0
**keine zulässige volle Fünfträgerlösung innerhalb dieses partiellen
Spiegelansatzes**. Der partielle Spiegelansatz selbst ist weiterhin nur ein
Unteransatz der allgemeinen fünf Quadriken; die Aussage ist keine
Normalform für alle asymmetrischen Konfigurationen.

## 1. Offene Voraussetzungen

Es ist b!=0, weil andernfalls f1=f2. Ebenso d,h!=0, weil f3 beziehungsweise
f4 sonst eine Nullstelle mit f0=xy teilen würde. Diese Nichtnullaussagen
folgen aus den ursprünglichen offenen Bedingungen und werden nicht neu
hinzugefügt.

## 2. Der Fall d=1 ist unmöglich, unabhängig von Delta

Betrachte S(x,y)=(y,x). Bei d=1 fixiert S die vier Formen f0,f1,f2,f3
einzeln. Die volle Relation und a4!=0 implizieren deshalb

    S(f4^5)=f4^5.

Weil F[x,y] ein Integritätsbereich ist und F die fünften Einheitswurzeln
enthält, folgt S(f4)=zeta*f4 für eine Konstante zeta mit zeta^5=1.
Aus S²=id folgt gleichzeitig zeta²=1, also zeta=1. Daher S(f4)=f4 und
Koeffizientenvergleich ergibt h=1.

Dann liegen sämtliche fünf Quadriken in span(x²+y²,xy), einem Raum der
Dimension zwei. Das widerspricht dem vorausgesetzten Formenrang drei.
Durch Vertauschung von f3 und f4 ist h=1 ebenso ausgeschlossen.

Hierfür wurden weder Potenzrang vier, Produktmitgliedschaft noch die
Eindeutigkeit der Relation benötigt; der volle Koeffizient a4 genügte.
Das exakte Prüfprogramm erhält aus den Koeffizienten von
f4^5-S(f4)^5 zusätzlich die reduzierte Gröbnerbasis [h-1].

## 3. Der Fall Delta=0 ist unmöglich

Schreibe B=b², C=c², E=e². Da b!=0 ist Delta=0 äquivalent zu

    d+2C=1+2B.                                      (1)

Die Koeffizienten von x^10 und x^8 y² in der vollen Potenzrelation liefern

    a1+a2+a3+a4=0,
    (5+10B)(a1+a2)+(5d+10C)a3+(5h+10E)a4=0.

Mit (1) und a4!=0 folgt

    h+2E=1+2B.                                      (2)

Also sind bei allen fünf Potenzspalten die Koeffizienten der Zeilen 0 und 2
im Verhältnis (5+10B); bei f0^5 sind beide null. Dieses Verhältnis gilt
damit für jedes Element ihres linearen Spanns V. Für das Produkt P ist

    [x^10]P=0,              [x^8 y²]P=c+e.

Aus P in V folgt c+e=0. Somit E=C, und (1),(2) geben h=d. Die zwei letzten
Formen sind also das Paar x²±cxy+d y². Es ist c!=0, weil sie sonst
proportional beziehungsweise identisch wären.

Nun wirkt T(x,y)=(-x,y) durch

    T(f0)=-f0, T(f1)=f2, T(f2)=f1, T(f3)=f4, T(f4)=f3.

Der eindimensionale Potenzkern ist T-stabil. Da a0!=0 und T(f0^5)=-f0^5,
muss seine eindeutige Relation anti-invariant sein. Also

    a2=-a1,                a4=-a3.

Die Koeffizienten der Zeilen 1 und 3 sind dann

    10b a1+10c a3=0,
    20b(B+2)a1+20c(C+2d)a3=0.

Subtraktion des (2B+4)-fachen der ersten Gleichung von der zweiten und
Nichtnullheit von c*a3 ergeben

    B+2=C+2d.                                      (3)

Aus (1),(3) folgt 3(d-1)=0. Explizit ist

    (d+2C-1-2B)+2(B+2-C-2d)=3(1-d).

Somit d=h=1, und wieder liegen alle Formen in span(x²+y²,xy), im
Widerspruch zum Formenrang drei. Der Fall Delta=0 ist ausgeschlossen.

## 4. Ergebnis und genaue Reichweite

Die Randfälle d=1, h=1 und Delta=0 enthalten keine zulässige volle
Fünfträgerlösung mit Produktbedingung. Ein vollständiger Ausschluss des
R35-Patches Delta*(d-1)!=0 wäre folglich bereits ein vollständiger
Ausschluss des gesamten hier ausgeschriebenen partiellen Spiegelansatzes.
Das ist ein zusätzlicher Abdeckungssatz; es behauptet nicht, dass die
Saturation des Patches bereits ausgeführt oder entschieden wurde.

Das Prüfprogramm kontrolliert sämtliche verwendeten Koeffizienten,
Differenzidentitäten und die beiden kleinen algebraischen Abschlüsse exakt.
Es verwendet keine numerischen Werte und keine endliche Punktsuche.
