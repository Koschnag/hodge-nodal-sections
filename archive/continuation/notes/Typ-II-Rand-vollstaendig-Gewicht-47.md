# Folgeprüfung: gemischte Typ-I/Typ-II-Randrichtungen

6. Dezember 2026. Neuer eigener Folgebeweis nach dem separat QS-geprüften Satz 23+1. Status: unabhängige QS PASS für den lokalen finite-flat-/Verzweigungsbeweis; der vollständige a-Chart-Nachweis wurde anschließend von QS und Autor getrennt nachgerechnet. Keine markierte Komponentenzugehörigkeit und keine exakte Gradbehauptung.

Die Notation und die sieben dividierten Polynome H_j sind dieselben wie in Typ-II-Rand-Beweis.md. Fixiere einen Typ-II-Endpunkt (d0,c0,f0,h0). In den Formeln dieses Textes stehen d,c,f,h ohne Index für dessen konstante Werte.

## Vollständige Spezialfaser und endlicher flacher lokaler Ring

Betrachte die zusätzliche Typ-I-Richtung E0=sigma*d, G0=I0=0 mit sigma=+1 oder -1. Der vollständige lokale Ring ist
R=C[[z,E-E0,G,I,d-d0,c-c0,f-f0,h-h0]]/(H0,...,H6).

In R/(z) bestimmen H3,...,H6 die Variablen d,c,f,h eindeutig zu ihren konstanten Werten: ihr 4×4-Determinant ist am Typ-II-Endpunkt invertierbar. Setze x=E²/d² und P=GI. Dann gibt H2/10 die Gleichung 3(1-x)-d²P=0. Nach Elimination von P wird H1/10 gleich 6(1-x²). In der lokalen Richtung x=1 ist x+1 eine Einheit. Daher x=1,P=0; weil E+sigma*d eine Einheit ist, folgt E=sigma*d. H0 wird zu G^6+I^6. Also gilt exakt
R/(z) ≅ C[[G,I]]/(GI,G^6+I^6).

Dieser Ring hat Länge zwölf: eine Basis ist 1,I,...,I^6,G,...,G^5; die Relation G^6=-I^6 und GI=0 impliziert G^7=I^7=0.

Endlichkeit folgt hier nicht allein aus einer informellen Zählung. Im vollständigen noetherschen lokalen Ring R ist (z) wegen der artinschen Spezialfaser ein Ideal mit Radikal der maximalen Idealstruktur. Also stimmen z-adische und maximalideal-adische Topologie überein. Lifte die zwölf Basisvektoren; sukzessives Lösen modulo z und Vollständigkeit geben eine surjektive C[[z]]-lineare Abbildung C[[z]]^12 -> R. Somit ist R endlich über C[[z]].

Im regulären Potenzreihenring der Dimension acht haben H0,...,H6,z ein nulldimensionales Quotientenschema. Sie sind ein Parametersystem, daher eine reguläre Folge. Insbesondere ist R ein eindimensionaler vollständiger Durchschnitt und z ist kein Nullteiler. Somit ist R als endlicher torsionsfreier Modul über dem DVR C[[z]] frei. Sein Rang ist dim_C R/(z)=12.

## Zwei explizite gewichtete Äste

Setze K=1+sigma*d^5*c. Wegen c²=-d² und d^6=-1 gilt (sigma*d^5*c)²=-1, daher K!=0.

Für einen Ast wähle G=t und setze
I=t^5 J(t), z=t^6 Z(t),
E=sigma*d+t^6 e(t), d(t)=d+t^6 delta(t),
c(t)=c+t^6 gamma(t), f(t)=f+t^6 phi(t), h(t)=h+t^6 eta(t).

Nach Einsetzen sind alle sieben H_j durch t^6 teilbar. Bei t=0 bilden die ersten vier Gleichungen ein lineares System für (e,delta,J,Z) mit rechter Seite (-1,0,0,0) und Matrix

[12 sigma d^5,   0,          -10d²,  0    ]
[120 sigma d^5,  60d^5,       20d², 12K  ]
[60 sigma d^5,   120d^5,     -10d², 120K ]
[0,              12d^5,       0,    60K  ].

Ihr Determinant ist -6635520*d^12*sigma*K, also ungleich null. Die Lösung lautet
e=-13/(576*sigma*d^5),
delta=25/(1152*d^5),
J=7/(96*d²),
Z=-5/(1152*K).

Der verbleibende 3×3-Block nach (gamma,phi,eta) ist die Jacobi-Matrix von (H4,H5,H6) nach (c,f,h); sein Determinant ist -D(c,f,h;d), also am Typ-II-Endpunkt ebenfalls ungleich null. Der volle 7×7-Determinant der gewichteten Gleichungen ist nicht null. Daher gibt es einen eindeutigen formalen beziehungsweise algebraisch-analytischen Ast mit diesen Anfangswerten. Weil G=t, ist t ein Normalisierungsparameter; z hat Ordnung sechs.

Vertauscht man die Rollen von G und I im Ansatz, erhält man einen zweiten Ast mit Bewertungen (v(G),v(I),v(z))=(5,1,6). Der erste hat (1,5,6). Die Äste sind verschieden.

Jeder dieser beiden Äste liefert über dem DVR C[[z]] einen generischen Zweig von Grad sechs. Der oben bewiesene freie Rang zwölf lässt für weitere generische Zweige, zusätzliche generische Vielfachheiten oder nilpotente Anteile keinen Platz. z-Torsionsfreiheit beseitigt zudem einen allein auf der Spezialfaser gestützten nilpotenten Anteil. Damit sind es genau zwei reduzierte Normalisierungsäste über dieser Typ-I-Richtung.

Da am Grenzpunkt A/z=(1,1,sigma*d,sigma*d,0,0) und C=(1,1,c,c,f,h) unabhängig sind und U antisymmetrisch ist, haben die generischen Quadriken Rang drei. Beide Äste sind also echte glatte Kegelschnitte.

## Konsequenzen und Grenzen

Pro Typ-II-Endpunkt sind nach Kombination mit dem ersten Stücksatz genau 27 echte Normalisierungsäste in diesem aufgesprengten lokalen Schema bestimmt:
23 mit v(z)=1 und vier mit v(z)=6.
Hinzu kommt genau ein unramifizierter Doppelgeradenast. Der lokale z-Divisorgewichtsbeitrag der echten Äste ist 23+4*6=47; einschließlich der Doppelgeraden 48.

Für diese echten Äste gilt v(A)=v(A∧C)=v(z), v(C)=v(U)=0. Deshalb ist die lokale Minimumgröße aus [Notiz 8444](Chowform-und-Randkorrektur-auf-der-markierten-Kurve.md) gleich v(z). Dies ist kein Grad der markierten Komponente: dazu müsste man die einzelnen Äste dieser Komponente zuordnen.

Die Endinvolution verlängert sich auf dem Aufblasungschart polynomial:
(z,E,G,I,d,c,f,h) -> (z,c,f,h,d,E,G,I).
Sie identifiziert somit die gemischten lokalen Typ-I/Typ-II-Rechnungen in beiden Richtungen. Über jedem der zwölf Typ-I-Endpunkte erhält man aus den 24 Typ-II-Richtungen genau zwei der nachgewiesenen Äste pro Richtung, also 48 Äste mit v(z)=6. Typ-I/Typ-I-Richtungen sind damit NICHT erledigt.

## Vollständigkeit des a-Charts über jedem affinen Randpunkt

Sei (a0,e0,g0,i0) ein projektiver führender Normalvektor eines nichttrivialen Astes mit A->0. Die drei niedrigsten Koeffizientengleichungen liefern
F(a0,a0,e0,e0,g0,i0)=0,
30(a0^4+d²e0^4)+10(d²a0²+e0²)g0i0=0,
30(a0²+d^4e0²)-10d²g0i0=0.
Falls a0=0, gibt die letzte Gleichung g0i0=3d²e0². Die mittlere wird 60d²e0^4=0, also e0=0. Dann g0i0=0; die erste erzwingt g0^6+i0^6=0 und somit g0=i0=0. Dies widerspricht der Projektivität des führenden Normalvektors. Daher a0!=0 und v(a)=min v(A): Jeder nichttriviale Ast über dem affinen Randpunkt wird vom a-Chart erfasst.

Die Spezialfaser im a-Chart besitzt bei festem d genau die 24 einfachen Typ-II-Richtungen und die zwei Typ-I-Richtungen. Somit ist 27 echte Äste plus eine Doppelgerade eine vollständige Aussage über die Normalisierungsäste des normierten Koeffizientenschemas über jedem Typ-II-Randpunkt. Sie ist weiterhin keine Aussage über Äste einer bestimmten globalen Komponente. Die Zahl 47 ist der vollständige lokale Minimum-Summenbeitrag der echten Äste über diesem Punkt. Eine globale Sättigung des dividierten Polynomsystems wird nicht behauptet; die lokalen Ringe sind durch die oben bewiesene z-Torsionsfreiheit gesättigt.
