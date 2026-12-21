# R36 — Eigenständiger Abschluss des Asts e=-c

Datum: 5. Dezember 2026. Dieser kurze Beweis verwendet keinen früheren
Symmetriesatz und keine Hodge-/Chow-Aussage.

## Voraussetzungen

F sei algebraisch abgeschlossen, Charakteristik null. Die Formen seien

    f0=xy,
    f1=x²+bxy+y², f2=x²-bxy+y²,
    f3=x²+cxy+d y², f4=x²-cxy+h y².

Es gelten zehn verschiedene projektive Nullstellen, Formenrang drei,
Potenzrang vier, eindeutige Potenzrelation mit allen fünf Koeffizienten
nichtnull und P=Produkt f_i im Potenzspann. Zusätzlich sei der in R35
gewählte Patch Delta*(d-1)!=0 gegeben, wobei

    D=2b²-2c²-d+1,  Delta=50bD.

## Drei notwendige Produktgleichungen

Bezeichne M die Koeffizientenmatrix der fünf Potenzen und J ihren 3x3-Block
zu Zeilen 0,1,2 und Spalten 1,2,3. Setze v=adj(J)P_{0,1,2}. Die drei
Schurrestkoeffizienten zu Zeilen 3,4,9 faktorisieren exakt als

    R3=-50bD(3b²+c²-d-h+2),
    R4=-50bcD(d-h),
    R9=50bD(dh-1).

Wegen Delta!=0 folgt notwendig

    3b²+c²-d-h+2=0,  c(d-h)=0,  dh=1.             (P)

Es wurde nicht durch c dividiert. Dieser mögliche Rand wird gesondert behandelt.

## Fall c=0

Dann sind f3 und f4 gerade in x. Sei Summe a_i f_i^5=0 eine Relation mit
allen a_i!=0. Ihr bezüglich x->-x ungerader Teil lautet

    a0(xy)^5+(a1-a2)(f1^5-f2^5)/2=0.

Der x^9y-Koeffizient ist 5b(a1-a2); b!=0 erzwingt a1=a2. Danach wäre
a0(xy)^5=0, also a0=0. Das widerspricht dem vollen Träger.

## Fall c!=0

Aus (P) folgt h=d und d²=1. Da d!=1, gilt d=h=-1. Der Schurrest der
Potenzrelation in Zeile 3 ist nun exakt

    2000bc(b²-c²+1)(b²-c²+4)=0.

Hier ist D=2(b²-c²+1)!=0; deshalb folgt c²=b²+4. Die erste Gleichung (P)
wird 3b²+c²+4=0. Zusammen ergibt dies b²=-2 und c²=2.

Aber bei genau diesen Parametern gilt die vollständige Polynomidentität

    (f1^5-f2^5)/(10b) = (f3^5-f4^5)/(10c)
                      = x^9y-(6/5)x^5y^5+xy^9.

Also ist

    c f1^5-c f2^5-b f3^5+b f4^5=0

eine nichttriviale Relation mit Nullkoeffizient bei f0^5. Da der Potenzrang
vier und sein Kern eindimensional ist, kann zugleich keine Relation mit
fünf nichtnull Koeffizienten existieren. Widerspruch. Der ganze e=-c-Ast
auf dem erklärten Patch ist damit ausgeschlossen.

## Exakte Gegenrechnung

`e_minus_c_certificate.py` erzeugt M,J,adj(J) und sämtliche verwendeten
Schurrestkoeffizienten direkt aus den fünf Quadriken. Es prüft die drei
Produktfaktorisierungen, den c=0-Paritätswiderspruch, die entscheidende
Potenzfaktorisierung und die endgültige Vierträgeridentität durch Reduktion
modulo b²+2,c²-2. Zusätzlich wird der rekonstruierte f0-Relationskoeffizient
an diesem Ausnahmefall exakt als null verifiziert. Die Rechnung ist rein
rational-polynomial; keine numerischen Wurzelwerte oder endlichen Stichproben.

In Kombination mit `primitive_fifth_exclusion.md` ist das vorbereitete
offene R35-Patchsystem vollständig leer: Seine letzte Produktgleichung
zerlegt es erschöpfend in e=-c und den primitiven Fünferwurzelast. Über
einem algebraisch abgeschlossenen Körper hat das offene System keinen Punkt.
Äquivalent ist seine Saturation nach den erklärten offenen Faktoren das
Einheitsideal. Der Abschluss beruht auf den ausgeschriebenen exakten
Fallzertifikaten, nicht auf einer behaupteten ausgeführten großen
Gröbner-Saturation des gesamten 14-Gleichungssystems.
