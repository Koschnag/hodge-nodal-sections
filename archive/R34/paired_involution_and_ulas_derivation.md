# R34 — Forminvolutionen und eine ausgeschlossene Fünfträgerfamilie

Stand: 5. Dezember 2026. Eingang: R32-M und der abgeglichene R33-A-Bericht.
Die folgenden beiden Aussagen sind eigene algebraische Ableitungen. Literatur
liefert die am Ende verwendete explizite Testfamilie, keinen globalen
Vollständigkeitssatz für fünf Formen. Alle Körper sind algebraisch abgeschlossen
und haben Charakteristik null.

## 1. Jede Forminvolution hebt sich bei vollem Träger zu einer tatsächlichen Symmetrie

Seien f_0,...,f_4 Quadriken mit zehn verschiedenen Wurzeln und Spannrang drei.
Ihr Potenzspann V=span(f_i^5) habe Dimension vier. Seine eindeutige Relation
r=(r_i) habe vollen Träger, also r_i !=0. Setze P=Produkt f_i. Angenommen,
Sum lambda_i f_i^5=mu P mit allen lambda_i und mu ungleich null.

Eine **Forminvolution** ist ein nichttriviales Element T der Ordnung zwei in PGL2, das die fünf
projektiven Formlinien permutiert. Wähle einen linearen Lift mit T²=I und schreibe
f_i(T(x,y))=c_i f_sigma(i)(x,y). Dann c_i c_sigma(i)=1. An festen Indizes gilt
c_i=±1. Auf dem Koeffizientenraum wirkt S durch
(S lambda)_sigma(i)=c_i^5 lambda_i; es gilt S²=I.

Die eindeutige Potenzrelation ist eine Eigenlinie S r=kappa r, kappa=±1.
Weil alle r_i nichtnull sind, gilt an jedem festen Index c_i^5=kappa,
also c_i=kappa. Eine Involution auf fünf Indizes hat eine ungerade Anzahl
fester Indizes. Die Beiträge jedes Zweierzyklus zum Phasenprodukt sind eins.
Daher

    Produkt c_i = kappa,             P(T)=kappa P.

Aus der Produktrelation folgt S lambda-kappa lambda=d r für einen Skalar d.
Anwendung von S+kappa I liefert 0=2 kappa d r; somit d=0. Dies ist der
entscheidende Schritt: Jede zulässige Gewichtswahl, nicht nur eine symmetrisch
ausgewählte Gewichtswahl, erfüllt S lambda=kappa lambda.

Wähle A_i^5=lambda_i und tatsächliche Koordinaten Q_i=A_i f_i. Setze alpha=kappa
und zeta_i=A_i c_i/(alpha A_sigma(i)). Dann

    zeta_i^5=1,   Produkt zeta_i=1,   zeta_i zeta_sigma(i)=1,
    Q_i(T)=alpha zeta_i Q_sigma(i).

Die so definierte monomiale Abbildung ist eine Involution der Gruppe
G=(mu_5)^3 semidirekt S_5 und fixiert die tatsächliche Konik. Sie ist nicht
projektiv trivial, weil die fünf Formen Rang drei haben und damit die volle
Veronese-Einbettung von P1 parametrisieren; ein triviales Bild könnte das
nichttriviale T nicht induzieren.

**Folge:** Jeder volle Fünfträgerfall mit einer Forminvolution gehört bereits
zu den in R32 erfassten monomialen Symmetriefällen, für sämtliche zulässigen
Kernelgewichte. Ein entsprechender Chow-Schluss übernimmt die ausdrücklich
genannten früheren Sätze. Die Aussage klassifiziert nicht alle Formkonfigurationen
mit trivialem projektivem Stabilisator.

## 2. Stärkerer Ausschluss, wenn die Involution die beiden Wurzeln einer Form fixiert

Eine besondere Forminvolution fixiere die zwei Wurzeln einer Form einzeln und
vertausche die übrigen vier Formlinien paarweise. Nach PGL2, unabhängigen
Formskalierungen und einer weiteren diagonalen Koordinatenskalierung ist dies
genau der Ansatz

    f0=xy,
    f1=x²+a xy+y²,       f2=x²-a xy+y²,
    f3=x²+b xy+c y²,     f4=x²-b xy+c y².

Hier a,b,c!=0: c!=0 folgt aus den zu xy disjunkten Wurzeln; a,b!=0 aus
der paarweisen Verschiedenheit. Die Normalisierung der konstanten Komponente
von f1 auf eins ist über dem algebraischen Abschluss möglich und erhält
T:(x,y)->(-x,y). Der Fall einer invarianten Form, deren Wurzeln T vertauscht,
ist von diesem speziellen Ansatz nicht erfasst, wird aber vom Satz in §1 erfasst.

Die eindeutige volle Potenzrelation hat Eigenwert -1, da f0^5 anti-invariant ist.
Sie enthält daher die beiden Potenzdifferenzen. Setze

    D1=(f1^5-f2^5)/(10a),       D2=(f3^5-f4^5)/(10b),
    S=a²+2.

Beide D_i sind ungerade in x. Ihre Koeffizienten zu x^9y, x^7y³, x^5y^5,
x³y^7, xy^9 sind jeweils

    D1: [1, 2(a²+2), (a^4+20a²+30)/5, 2(a²+2), 1],
    D2: [1, 2(b²+2c), (b^4+20b²c+30c²)/5, 2c²(b²+2c), c^4].

Der x^9y-Koeffizient der Relation zwingt D2-D1 zu einem Vielfachen von
x^5y^5. Deshalb gelten notwendig

    c^4=1,       b²+2c=S,       (c²-1)S=0.

Unter diesen Bedingungen ist der ungerade Teil des Potenzspanns genau
span(x^5y^5,D1). Für P=f0...f4 gilt P ungerade, P_1=1 und P_9=c², wobei
P_j den Koeffizienten von x^(10-j)y^j bezeichnet. Also erzwingt P in V
zunächst c²=1. Weiter gilt

    P_3=2+2c-a²-b²=4+4c-2S.

Aus P_1=1 folgt, dass der D1-Koeffizient in einer Darstellung von P genau
eins ist. Daher P_3=2S, also S=1+c.

- c=1 ergibt S=2 und damit a²=0, entgegen der paarweisen Verschiedenheit.
- c=-1 ergibt S=0. Der zentrale Koeffizient von D2-D1 ist dann ebenfalls
  null: allgemein ist er (c-1)(16S-6c-6)/5, bei c=-1 also -32S/5.
  Folglich D2=D1 und es gibt eine Vierträgerrelation, im Widerspruch zur
  vorausgesetzten eindeutigen Fünfträgerrelation.

**Damit existiert im gesamten erklärten paarweisen Ansatz kein voller
Fünfträgerfall mit nichtverschwindendem Produktgewicht.** Das Ergebnis gilt
über Charakteristik null und beruht nicht auf einem endlichen Suchlauf.

## 3. Konkrete Primärliteraturfamilie: Ulas 2024

Maciej Ulas, *Construction of diagonal quintic threefolds with infinitely many
rational points*, arXiv:2401.17369, §3, Gleichung (1), konstruiert eine explizite
Familie von fünf Quadriken mit einer Potenzrelation. Die Arbeit beschränkt
den Ansatz ausdrücklich; sie behauptet keine Klassifikation aller komplexen
Fünfträgerrelationen. Primärquelle: https://arxiv.org/pdf/2401.17369.

In eigener Notation sind diese Formen

    q0=xy,
    q1=t(x²+y²)+(t²-1)xy,   q2=t(x²+y²)-(t²-1)xy,
    q3=t(x²-y²)-(t²+1)xy,   q4=t(x²-y²)+(t²+1)xy,

mit Relation (64t²(1-t^8), t²+1, -(t²+1), t²-1, -(t²-1)).
Ihre exakte Identität wird im beiliegenden Programm unabhängig expandiert.
Der eigene Produkt-Test ist besonders kurz: Das lineare Funktional

    L(H)=t² H_3-2(t^4+1)H_1

verschwindet auf jedem q_i^5, aber

    L(Produkt q_i)=-4t^4(t^4+1).

Ein nichtnull Produktgewicht erzwingt t=0 (degenerierte Formen) oder t^4=-1.
Im zweiten Fall verschwindet der erste Koeffizient der Potenzrelation; dies
ist ein Vierträgerfall. Somit liefert kein voller Fünfträger dieser ganzen
veröffentlichten Familie einen neuen Rang-drei-Produktfall.

Die offenen Voraussetzungen sind in der Familie nicht leer: bei t=2 haben
die Formen Rang drei, die Potenzen Rang vier, alle Relationskoeffizienten
sind nichtnull, und alle zehn Wurzeln sind verschieden. Der Ausschluss ist
also kein bloßer Ausschluss einer ohnehin leeren Testklasse. Nach Division
der letzten vier Formen durch t fällt die Familie in §2 mit
a=t-1/t, b=t+1/t, c=-1 (bis Vertauschung des letzten Paars).

## 4. Literaturgrenzen und Prüfung

Reznick, arXiv:1903.11569, Theorem 1.7, klassifiziert Viererrelationen; das
ist der bereits in R33-A verwendete Satz, kein Fünfträgersatz.
https://arxiv.org/pdf/1903.11569.

Mustaţă, arXiv:2111.01588, Proposition 1.1 und deren Beweis, rekonstruiert
Gewichte unter geeigneten Bedingungen aus Wurzelkonfigurationen. Für den
Rangabfall darf eine endliche Überdeckung nicht pauschal angenommen werden;
der positive-dimensionale Gewichtskernel bleibt explizit erhalten.
https://arxiv.org/pdf/2111.01588.

Die begrenzte Recherche lieferte keinen verwendeten allgemeinen
Vollständigkeitssatz für die verbliebenen komplexen Fünfträgerfälle.

`paired_involution_and_ulas_verify.py` prüft die Koeffizientenformeln, den
vollständigen Fallwiderspruch des paarweisen Ansatzes, die Phasen- und
Darstellungsidentitäten für beide Involutionstypen und beide Eigenzeichen,
die Ulas-Identität, das Produktfunktional sowie die offenen Bedingungen bei
t=2. Das allgemeine Liftargument ist ein ausgeschriebener Beweis, keine
formale Beweisassistentenprüfung. Keine globale Hodge-Aussage.
