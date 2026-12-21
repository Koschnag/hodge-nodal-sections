# R35-M: Ausschluss einer einzelnen Transposition

Datum: 5. Dezember 2026. Eigenständige Herleitung im Hauptlauf,
unabhängig algebraisch und logisch gegengeprüft durch `five_support_theory`.

## Voraussetzungen und Aussage

Über einem algebraisch abgeschlossenen Körper F der Charakteristik null seien
f_1,...,f_5 binäre Quadriken mit zehn verschiedenen projektiven Nullstellen.
Der Potenzspann V=span(f_i^5) habe Dimension vier, seine eindeutige Relation
habe fünf von null verschiedene Koeffizienten, und P=Produkt f_i liege in V.
Dann kann keine nichttriviale projektive Involution die fünf Formlinien mit
Permutationstyp (12)(3)(4)(5) erhalten.

## Normalform ohne Verlust offener Fälle

Diagonalisieren wir die Involution als T(x,y)=(-x,y). Eine von T fixierte
nichtdegenerierte Formlinie ist entweder F*xy (Eigenwert -1) oder liegt im
Raum span(x²,y²) (Eigenwert +1). Die eindeutige Potenzrelation ist ein
Eigenvektor für T. Wegen ihres vollen Trägers müssen alle drei fixierten
Formen denselben Eigenwert haben. Höchstens eine von ihnen könnte xy sein;
also sind alle drei gerade und die Relation ist invariant.

Die bewegten Formen lassen sich als x²±bxy+y² normieren. Ihre x²- und
y²-Koeffizienten können nicht verschwinden: Sonst hätten die beiden Formen
eine gemeinsame Wurzel. Eine diagonale Variablenänderung und unabhängige
Formskalierungen geben die angegebene Normalform. Weiter ist b!=0, weil die
Formlinien verschieden sind. Setze X=x², Y=y² und B=b²!=0. Die drei fixierten
Formen sind L_j=X+r_j Y mit paarweise verschiedenen r_j!=0; die beiden
Koeffizienten jeder geraden Quadrik sind wegen ihrer Quadratfreiheit nichtnull.

Die drei L_j^5 sind unabhängig: Schon ihre ersten drei Koeffizienten bilden
bis zu nichtnull Zeilenskalierungen eine Vandermonde-Matrix. Die gerade
Paarsumme ist

    E=((x²+bxy+y²)^5+(x²-bxy+y²)^5)/2
     =(X+Y)^5+10BXY(X+Y)^3+5B²X²Y²(X+Y).

Die volle Relation erzwingt E in span(L_3^5,L_4^5,L_5^5), und alle drei
entsprechenden Koeffizienten müssen nichtnull sein. Der ungerade Paarteil
ist nichtnull (sein x^9 y-Koeffizient ist 10b). Deshalb ist der gerade Teil
von V genau der Spann dieser drei fixierten Potenzen. Das Produkt P ist
gerade, also muss auch P in diesem dreidimensionalen Spann liegen.

## Notwendige Apolaritätsgleichungen

Schreibe

    R=L_3 L_4 L_5=X³+e1 X²Y+e2 XY²+e3 Y³,
    Q=(X+Y)²-BXY,                 P=Q R,
    D=e3 ∂X³-e2 ∂X²∂Y+e1 ∂X∂Y²-∂Y³
     =Produkt_j (r_j ∂X-∂Y).

Jede Potenz L_j^5 wird von D vernichtet. Daher sind D(E)=D(QR)=0 notwendig.
Es wird kein Umkehrsatz zur Apolarität benötigt. In der Reihenfolge X²,XY,Y²
sind die Koeffizienten von D(E)/30:

    A0=B²e1-B²+6Be1-4Be2-6B+2e1-2e2+2e3-2,
    A1=2[(B²+6B+2)(e1-e2)+(4B+2)(e3-1)],
    A2=-B²e2+B²e3+4Be1-6Be2+6Be3+2e1-2e2+2e3-2.

Die Koeffizienten von D(QR)/6 sind:

    C0=(2-B)e1²-e1e2+(3B-6)e2+9e3,
    C1=2(e1²+3e1e3-e2²-3e2),
    C2=(6-3B)e1e3+(B-2)e2²+e1e2-9e3.

Setze e1=m+d,e2=m-d,e3=1+e. Die beiden Gleichungen A0+A2=0 und A1/2=0
sind homogen linear in d,e; ihre Determinante ist -2B³(B+8).

**Fall B!=-8.** Weil B!=0, folgen d=e=0. Die erste Gleichung wird
B[(B+2)m-B-6]=0. Bei B=-2 ist die linke Seite 8, also unmöglich.
Andernfalls m=(B+6)/(B+2). Einsetzen in C0 ergibt

    C0=2B²(B+8)/(B+2)² != 0,

ebenfalls ein Widerspruch. Keine der hier dividierten Größen kann in diesem
Fall verschwinden.

**Fall B=-8.** Die A-Gleichungen liefern e=6d/5 und m=d/5+1/3. Die drei
Produktgleichungen werden

    C0=128d(9d+25)/75,
    C1=256d(3d+5)/75,
    C2=128d(21d+25)/75.

Aus C0-(3/2)C1=256d/15 folgt d=0. Also

    e1=e2=1/3, e3=1,
    R=(X+Y)(X²-(2/3)XY+Y²).

Wähle k mit k²=-2 und setze r_±=(-1±2k)/3. Direkt gilt

    E|_(B=-8) = ((1+11k)/2)(X+r_+Y)^5
               +((1-11k)/2)(X+r_-Y)^5.

Der Koeffizient der dritten fixierten Potenz (X+Y)^5 ist null. Beide
angezeigten Koeffizienten sind nichtnull, ihr Produkt ist 243/4.
Die dadurch erhaltene Potenzrelation besitzt nur vier Trägerstellen.
Da der Potenzkern voraussetzungsgemäß eindimensional ist, kann daneben
keine Relation vollen Trägers existieren. Widerspruch. Damit ist der Satz
in allen Fällen bewiesen.

## Tatsächliche Prüfung

`verify_transposition.py` prüft die sechs Ableitungsformeln, die Determinante,
sämtliche Fallsubstitutionen und die letzte Potenzidentität exakt. Zusätzlich
wird über QQ nach Hinzufügen von Bz-1 die reduzierte Gröbnerbasis

    [z+1/8, e3-1, e2-1/3, e1-1/3, B+8]

berechnet. Das ist eine unabhängige algebraische Gegenkontrolle; der Beweis
oben benötigt keine große Eliminationsrechnung. Zwei anfängliche technische
Assertionsfehler betrafen strukturelle statt expandierte Ausdrucksgleichheit
und ganzzahlige statt monischer rationaler Gröbnerbasis-Normierung. Nach
expliziter Expandierung beziehungsweise Angabe des Grundkörpers QQ bestand
der endgültige Lauf. Keine mathematische Ausschlussbehauptung musste geändert
werden. Kein numerischer Suchlauf, kein formaler Beweisassistent und kein
Gebrauch einer Hodge- oder Chow-Aussage.
