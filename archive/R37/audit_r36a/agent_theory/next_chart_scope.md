# Nächster Unteransatz: drei linear abhängige Koordinatenquadriken

Datum: 5. Dezember 2026. Nur Vorbereitung und Reichweitenprüfung;
keine neue Eliminationsrunde und keine Leerebehauptung.

## Vollständigkeit der Normalform innerhalb dieses Unteransatzes

Über einem algebraisch abgeschlossenen Körper der Charakteristik null seien
drei der fünf Quadriken linear abhängig; alle zehn Nullstellen seien einfach
und paarweise verschieden. Nach Umordnung seien dies f0,f1,f2. Ihr Spann
hat Dimension genau zwei: Proportionalität zweier Formen ist ausgeschlossen.

Normiere die beiden Wurzeln von f0 durch PGL2 zu 0 und unendlich, also
f0=xy nach Skalierung. Schreibe f2=alpha*f1+beta*f0. Wegen der verschiedenen
Formlinien sind alpha und beta nichtnull. Die x²- und y²-Koeffizienten von
f1 sind beide nichtnull, weil seine Wurzeln von denen von f0 disjunkt sind.
Ein diagonaler Variablenwechsel und eine Formskalierung normieren beide
äußeren Koeffizienten auf eins. Nach Skalierung von f2 durch alpha^-1 haben
beide Formen daher die Gestalt

    f1=x²+bxy+y²,       f2=x²+a xy+y²,       a!=b.

Auch f3 und f4 haben wegen ihrer Disjunktheit zu f0 nichtnull führende
Koeffizienten und lassen sich unabhängig monisieren. Damit lautet der
vollständige sechsparametrige Unteransatz

    f0=xy,
    f1=x²+bxy+y², f2=x²+a xy+y²,
    f3=x²+cxy+d y², f4=x²+e xy+h y².

Formskalierungen erhalten Potenzrang, vollen Relationsträger und die
Produktmitgliedschaft: Der Potenzspann ändert sich nicht und das Produkt
erhält lediglich einen nichtnull Skalar. Die Normalisierung verliert daher
keine zulässige Lösung dieses Dreier-Pencil-Unteransatzes.

Der bereits abgeschlossene R36-Fall ist a=-b. Wegen a!=b hätte man dort
b!=0. Daher darf im nächsten noch offenen Test a+b!=0 verlangt werden.
Die Randargumente d=1 beziehungsweise h=1 bleiben gültig: Unter x↔y sind
jeweils vier Formen invariant, die volle Relation erzwingt Invarianz der
fünften, also d=h=1 und Formenrang höchstens zwei.

## Exakte Pivotdeterminante

Für die Koeffizientenzeilen 0,1,2 und die Potenzspalten f1^5,f2^5,f3^5 ist

    J = [[1,1,1],
         [5b,5a,5c],
         [5+10b²,5+10a²,5d+10c²]],

    det J=25(a-b)[d-1+2c²-2c(a+b)+2ab].

Die Identität wurde direkt exakt expandiert. Der geplante nächste
14-Gleichungen-Test betrifft diesen Delta!=0-Patch unter a+b!=0 und allen
ursprünglichen offenen Bedingungen. Er ist nicht bereits eine vollständige
Entscheidung des ganzen sechsparametrigen Unteransatzes.

## Die Grenze Delta=0 bleibt ausdrücklich offen

Setze D=d-1+2c²-2c(a+b)+2ab und
H=h-1+2e²-2e(a+b)+2ab. Für alle Potenzspalten gilt die folgende verifizierte
Zeilenidentität: Zeile 2 minus 2(a+b) mal Zeile 1 minus (5-10ab) mal Zeile 0
ist null in den ersten drei Spalten und gleich 5D beziehungsweise 5H in
den letzten beiden. Aus D=0 und vollem Träger folgt deshalb H=0.

Die drei Produktkoeffizienten sind P0=0, P1=1, P2=a+b+c+e. Mitgliedschaft
im Potenzspann erzwingt damit c+e=a+b. Die ebenfalls exakt überprüfte
Identität

    H-D = h-d+2(e-c)(e+c-a-b)

liefert dann h=d. Dies sind lediglich notwendige Randbedingungen.
Insbesondere folgt bei a+b!=0 nicht e=-c; der frühere R36-Randabschluss
über zwei Paare unter x↦-x überträgt sich nicht. Dieser Rand muss in einer
späteren Aufgabe separat entschieden oder durch andere Rangpatches erfasst
werden. `verify_next_chart_scope.py` kontrolliert alle genannten
Koeffizienten- und Determinantenidentitäten exakt.
