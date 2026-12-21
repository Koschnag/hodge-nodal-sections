# R28-A — Vollständige Resultantenidentität und Ausschluss der generischen Scheinäste

**Datum: 5. Dezember 2026.** Eigenständige abgeschlossene Forschungsiteration. Keine wissenschaftliche Priorität oder externe Begutachtung behauptet. Kein allgemeiner Hodge-Beweis/Gegenbeweis.

## 0. Ausgangspunkt und Ergebnis

Der R27-Bericht wurde gelesen. Nächster Test dort: die vollständige Resultante exakt berechnen, die zusätzlichen Faktoren identifizieren und die R26-Randkeime eindeutig dem Hauptast zuordnen. Genau dieser Test wurde ausgeführt.

**Neue intern exakt geprüfte Ergebnisse:**

1. Vollständige Faktorisierung der Resultante der beiden aus dem ursprünglichen Koniksystem hergeleiteten Restpolynome: Totalgrad 220, Bigrad (133,133), 10420 nichtverschwindende Koeffizienten. Walchers Hauptpolynom P ist ein Faktor der Multiplizität eins. Neben den bekannten Faktoren und der Rekonstruktionsdeterminante Δ erscheinen zwei quartische Faktoren sowie ein Faktor vom Totalgrad 15. Ihre vollständigen Koeffizienten sind im Zertifikat gespeichert.
2. Entgegen dem einfachen in R27 vorgeschlagenen lokalen Einheitentest liegt ein R26-Randpunkt auch auf einem der quartischen Faktoren. Der exakte Tangententest beweist dennoch, dass der horizontale R26-Zweig nicht auf diesem Quartikast liegt. Somit gehört er tatsächlich zum Hauptast P, ohne Rückgriff auf eine ungeschriebene Nennerannahme bei Walcher.
3. Mit den jetzt erneut geprüften Resultaten von R26/R27 existiert genau eine generisch über P dominante vorzeichenlose Konikkomponente im b2=1-Chart; ihre Funktionenkörperprojektion hat Grad eins. Der Vorzeichenparameter r ist auf jeder Komponente der tatsächlichen Rückwechsel über C(s) kein Quadrat. Die Galois-Orbitspuren der gesamten Hauptkomponente im untersuchten rationalen Chowgruppenquotienten verschwinden. Das ist ein Ausschluss dieses Zyklusspanns, nicht aller algebraischen Zyklen.
4. Beide quartischen zusätzlichen Faktoren sowie der Faktor vom Grad 15 führen generisch zu keiner tatsächlichen Koniklösung mit AB≠0. Beim Grad-15-Faktor wird insbesondere die singuläre lineare Rekonstruktion untersucht, nicht stillschweigend entfernt. Der explizite endliche Körpertest liefert einen Nichtnullzeugen für die generische Restresultante in der noch freien Variable.

**Grenzen:** Alle Aussagen zur Komponentenkontrolle gelten über dem generischen Punkt der angegebenen Projektionskurven. Nicht untersucht: Δ=0 im ursprünglichen System, konstante Projektionsbilder (einschließlich über speziellen Punkten der jetzt ausgeschlossenen Faktoren), b2=0 und andere Konikfamilien außerhalb des Walcher-Ansatzes. Die allgemeine Hodge-Vermutung und die algebraische Darstellung von v11 bleiben offen. Die analytische Existenz der R26-Keime wird aus dem dort ausgeschriebenen impliziten Funktionsargument übernommen und dessen exakte algebraische Voraussetzungen erneut geprüft; keine formale Verifikation des gesamten mathematischen Beweises behauptet.

## 1. Ausgangsgleichungen und Beweis der exakten Resultante

Notation aus R26/R27: Über C, mit S,T,D0 den Ebenenkoordinaten, ist das eingeschränkte Quintikpolynom

    F=A(S^5+10r S^3 D0^2+5r^2 S D0^4)
      +B(T^5+10T^3 D0^2+5T D0^4)
      -16(S+T)^5+5p(S+T)(S^2-rD0^2)(T^2-D0^2).

Q=x S²+ST+y T²+b D0²; der kubische Quotient ist c1 S³+c2 S²T+c3 ST²+c4 T³+D0²(e1 S+e2 T). A=a1^(-5), B=a2^(-5), r=(a1 a3/a2)^2, p=eta/(a1²a2²). In den folgenden Matrizen verwenden wir a,d für die Zähler von A,B und Δ für die erste Rekonstruktionsdeterminante (in den Programmen `A,B,D`); Θ ist die zweite Determinante (Programm `T`). Die Ebenenvariable D0 ist nicht Δ.

    M = [[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]],
    Δ=det(M)=x²y²−3xy+1,
    N=adj(M)(−80,−160+5p,−160+5p,−80)^t,
    a=16Δ+xN1, d=16Δ+yN4.

Für Δ≠0 gilt c=N/Δ, A=a/Δ, B=d/Δ. Mit Ei=Δei lautet das vollständige D0²-System

    L = [[N1,x,0,−10a], [N2,1,x,0], [N3,y,1,5pΔ], [N4,0,y,5pΔ]],
    L (b,E1,E2,r)^t = (−5pΔ,−5pΔ,0,10d)^t.

Seien Θ=det(L), Vi die vier Cramer-Determinanten (i=0,1,2,3). Für jede tatsächliche Lösung gelten auch bei Θ=0 die adjungierten Relationen Θ(b,E1,E2,r)=(V0,V1,V2,V3). Die beiden D0⁴-Bedingungen sind b E1=5a r²+5pΔr, b E2=5d+5pΔr. Daraus folgen die notwendigen Polynome

    f = V0 V1−5a V3²−5pΔ V3 Θ,
    g = V0 V2−5d Θ²−5pΔ V3 Θ.

Bei ΔΘ≠0 sind f=g=0 auch hinreichend für die Faktorisierung. Beide Polynome haben p-Grad 5. Ihr numerischer Inhalt als p-Polynome über Z[x,y] ist 3125; der sonstige Inhalt ist eins. Sei R(x,y) die Determinante der 10×10-Matrix der Abbildung (U,V)↦Uf/3125+Vg/3125, Grad U,V≤4, in aufsteigender Koeffizientenreihenfolge und mit U-Block vor V-Block. Die genaue Vorzeichenkonvention ist hier festgelegt.

Die Berechnung ergibt die **exakte Identität**

    R = −2^104 · Δ^25 · (4xy−1)^5 · (x−y)^7 · (4x−3) · (4y−3)
         · P · Hx² · Hy² · J^4,

wobei P=Q_m(x+y,xy) aus Walcher (3.31) (Grad 25),

    Hy=x²y²−10xy³+10xy²−3xy+5y⁴−10y³+10y²−5y+1,
    Hx=Hy(y,x),

und J das symmetrische Polynom vom Totalgrad 15 und Bigrad (10,10) aus `factorization.json` ist. Seine führenden Terme in lexikographischer Ordnung beginnen mit 1152x^10 y^5−432x^10 y^4+1728x^9 y^5. Die Datei enthält J vollständig, nicht nur einen Hash. Die Faktoren Hx,Hy,J sind irreduzibel über Q (siehe §3); über C wird keine absolute Irreduzibilität dieser drei Faktoren vorausgesetzt. R27 liefert absolute Irreduzibilität von P. Δ selbst zerfällt über C in zwei Faktoren mit xy konstant.

### Zertifizierte Berechnung ohne numerische Näherung

Der direkte Symbolik-Resultantenversuch mit SymPy wurde wegen hohen Rechenaufwands abgebrochen. Stattdessen wurde die komplette Determinante mittels injektiver Kronecker-Substitution und exakter GMP-Ganzzahlarithmetik berechnet. Für die normalisierte Sylvestermatrix sei Lmax die maximale L1-Koeffizientennorm ihrer Einträge. Jeder Koeffizient der Determinante ist betragsmäßig durch H=10!·Lmax^10 beschränkt (Leibnizformel und Submultiplikativität der L1-Norm). Beide partiellen Grade sind durch 160 beschränkt. Setze Bbase=2^476>2H und x=Bbase, y=Bbase^161. Der Monomindex i+161j ist auf dem gesamten Gradrechteck injektiv. Die ganzzahlige Determinante der ausgewerteten Matrix, per fraction-free Bareiss-Algorithmus (mit getesteter exakter Division und Zeilenvertauschung) berechnet, kodiert daher alle Koeffizienten eindeutig in balancierten Basis-Bbase-Ziffern. Negative Ziffern werden als Vertreter in [−Bbase/2,Bbase/2) dekodiert. Induktion über die Ziffern beweist die eindeutige Rekonstruktion; kein Übertrag kann einen anderen Koeffizienten vortäuschen. Die Endziffernprüfung liefert Rest null, alle Koeffizienten erfüllen die Schranke. Das ist eine exakte vollständige Determinantenrechnung, keine Interpolation aus wenigen Punkten.

Anschließend: exakte Division durch P (Rest null), sukzessive Division durch die fünf kleinen Faktoren, Faktorisierung des verbleibenden Polynoms und direkte Rückmultiplikation sämtlicher Faktoren als dünnbesetzte Polynome über Z. Die Multiplikation stimmt mit allen 10420 primitiven Determinantenkoeffizienten überein. Als zusätzliche unabhängige arithmetische Kontrolle wurde die ursprüngliche Sylvesterdeterminante an sechs ganzzahligen Punkten mit SymPys exakter Matrixdeterminante neu berechnet: (0,0), (1,3), (2,5), (−1,2), (3,−2), (7,4). Alle stimmen einschließlich Vorzeichen und Faktor 2^104 überein. Die sechs Punktprüfungen allein wären kein Identitätsbeweis; der vollständige Kronecker-Bareiss-Test ist der Identitätsbeweis. Die Daten `result.json`, `factorization.json` und der Quellcode ermöglichen die Reproduktion.

## 2. Zuordnung der R26-Randkeime zum Hauptast: reparierter lokaler Beweis

R26 konstruiert durch den impliziten Funktionensatz glatte horizontale Kurvenkeime mit r als Uniformisierer an den Randpunkten

    z^4+z^3+z²+z+1=0, a0=(46z³+8z²+46z)/55,
    A=16a0^5, B=p=r=b=0.

Die binären Wurzeln in t=1+T/S sind t1=a0, t2=z a0. Ihre normierten Koeffizienten sind qS=(1−a0)(1−za0), qST=2−(1+z)a0, x=qS/qST, y=1/qST. R26 liefert am Rand B'=0 und p'=P1=(−32z³−64z²−32z)a0^4. R27 prüft die Nichtkonstanz der Projektion, P=0, ΔΘ≠0, sowie die Nichtnullheit beider partiellen Ableitungen von P.

**Neue, relevante Korrektur des vorgeschlagenen Tests:** Die übrigen Faktoren sind nicht sämtlich Einheiten an diesem Punkt. Exakte Auswertung in Q[z]/(z^4+z^3+z²+z+1) zeigt Hy=0, aber Hx,J,Δ,4xy−1,x−y,4x−3,4y−3≠0. Daher genügt der bloße Punktnachweis P=0 nicht zur Identifikation der horizontalen Komponente.

Das D0^0-Polynom in t lautet A−16t^5+B(t−1)^5+5p t(t−1)^2. Die Wurzeln bleiben analytisch einfach. Am Rand ergibt Differentiation mit unbekanntem a'(0) (A=16 a^5):

    t1'=a' + 5P1 a0(a0−1)²/(80a0^4),
    t2'=z a' + 5P1 z a0(z a0−1)²/(80(z a0)^4).

Aus qS=(1−t1)(1−t2), qST=2−t1−t2 und qT=1 folgt per Quotientenregel die Projektionstangente. Für das von a' abhängige Stück liefert der exakte Test ∇Hy·d(x,y)/da=0. Für das übrige Stück (p'=P1, B'=0) liefert er

    dHy/dr = −2831841(z³+z²)/684648008 − 76950603/342324004 ≠ 0.

Also ist Hy auf dem horizontalen Keim nicht identisch null, unabhängig vom unbekannten a'(0). Das gilt für beide R26-Randtypen durch Galoiskonjugation z↦z². Auch sämtliche anderen Faktoren außer P sind dort nicht identisch null, weil sie schon am Randpunkt Einheiten sind. Der vollständige Resultantenbeweis §1 impliziert, dass P auf jedem dieser Keime identisch verschwindet: Im Integritätsbereich des analytischen Keimrings muss mindestens ein Faktor identisch verschwinden. Da die Projektion nichtkonstant ist, ist ihr Bild Zariski-dicht in der absolut irreduziblen Kurve P=0. Damit ist die in R27 noch bedingte Verbindung jetzt unbedingt hergestellt (unter den expliziten Gleichungsvoraussetzungen von R26, deren algebraische Tests erneut ausgeführt wurden).

Der unabhängige Tangententest für P liefert zudem ∇P·d(x,y)/da≠0 und bestimmt daher a'(0) auf diesem Hauptzweig exakt; der Wert steht in `tangent_certificate.json`. Er wird hier nicht als notwendiges Beweislemma verwendet.

### Folgerung für die Hauptkomponente

R27 beweist: Über C(P) haben f,g höchsten gemeinsamen Teiler von Grad höchstens eins; die GCD-Existenz folgt nun auch aus der exakten Resultante. Die Rekonstruktion ist bei Existenz generisch eindeutig, ΔΘ≠0, ABrb(4xy−1)≠0. Daher gibt es genau eine vorzeichenlose reduzierte Komponente, die P dominiert, mit Funktionenkörper C(P). Jeder R26-Keim liegt in ihr. R26 zeigt für r eine einfache Nullstelle, nach Hinzunahme von a1^5=1/A und a2^5=1/B Verzweigungsindex fünf (ord(B)=2), folglich ord(r)=5 und ord(eta)=1. Der konkrete Basistausch eta(s)=(k s^5−1)/(5s^6), k≠0, ist über eta=0 überall unverzweigt (auch bei s=∞). Auf jeder irreduziblen Rückwechselkomponente bleibt eine solche ungerade Bewertung, also r kein Quadrat. Dies folgt auf der glatten projektiven Normalisierung; eine affinen Randpunkt auslassende Darstellung ändert den Funktionenkörper nicht.

Im konkreten Quotienten N des generischen Quintiktorus wirkt die Transposition (12) auf CH_1(N_{C(s)^alg})_Q mit −1, denn die Projektion, welche die beiden vertauschten Koordinaten vergisst, ist endlich frei vom Grad zwei über G_m³. Auf Zyklen gilt Push-pull in dieser Richtung 1+τ (an Verzweigungsorten mit Multiplizitäten), und CH_1(G_m³)=0. Die Vorzeicheninvolution r=c², c↦−c, entspricht (12) und ist über dem vorzeichenlosen Komponentenkörper echte Galoiskonjugation. Damit zerfallen die endlichen Galois-Orbits der geometrischen Konikpunkte in Paare mit entgegengesetzten Chowklassen. Die Spuren und die Galois-Invarianten ihres rationalen Spanns verschwinden. Dies ist exakt die R26-Konsequenz, nun für die gesamte über P dominante Komponente und ihre Rückwechsel. Kein Schluss auf einzelne geometrische Chowklassen, alle Koniken oder alle Flächenzyklen.

## 3. Generische Ausschlüsse der drei zusätzlichen Faktoren

Zunächst sind Hy,Hx,J irreduzibel über Q. Zertifikate: primitive Reduktion als Polynom in x über F_l[y] (GCD aller Koeffizienten konstant), erhaltener Totalgrad, erhaltener x-Grad bei der Spezialisierung y=a, irreduzibles spezialisiertes Polynom. Die Rabin-Prüfung mit exakter modularer Potenzierung und GCD wurde für alle drei ausgeführt, zusätzlich zur SymPy-Irreduzibilitätsprüfung.

| Faktor | l | a | aufsteigende Koeffizienten |
|---|---:|---:|---|
| Hy | 7 | 1 | 1,4,1 |
| Hx | 7 | 0 | 1,2,3,4,5 |
| J | 11 | 1 | 7,0,9,1,9,3,7,9,1,2,5 |

Die Primitivität und Graderhaltung erzwingen Irreduzibilität der bivariaten Reduktion und dann Irreduzibilität über Q per Gauss-Lemma/Homogenisierung. Für die folgenden generischen Aussagen genügt dies: Die geometrischen irreduziblen Faktoren jedes über Q irreduziblen Polynoms sind über Q transitiv konjugiert. Ein rationales Polynom, das auf einer geometrischen Komponente identisch null ist, verschwindet somit auf allen und ist durch den rationalen Faktor teilbar. Dasselbe Argument gilt für rational definierte Minoren und Nenner. Daher kann ein über Q nachgewiesener generischer Nichtnullzeuge auf jeder geometrischen Komponente verwendet werden; absolute Irreduzibilität von Hy,Hx,J ist nicht nötig.

### 3.1 Zwei Quartiken

Durch exakte polynomiale Division ergibt sich sowohl auf Hy als auf Hx identisch f(x,y,0)=g(x,y,0)=0. Auf Hy gilt d(x,y,0)=0; auf Hx gilt a(x,y,0)=0. Beide p-Grade bleiben jeweils fünf. Die modularen Sylvesterrangtests lauten:

| Faktor | Primzahl | Punkt (x,y) | GCD der spezialisierten f,g |
|---|---:|---|---|
| Hy | 19 | (1,9) | p |
| Hx | 19 | (2,7) | p |

Die Punkte liegen auf dem jeweiligen Faktor, Δ≠0; die beiden p-Grade sind fünf. Ein solcher GCD-Grad eins ist äquivalent zu einem nichtnull 9×9-Minor der Sylvestermatrix. Der Minor kann daher nicht identisch auf dem rationalen irreduziblen Faktor in Charakteristik null verschwinden. Somit ist der generische GCD-Grad höchstens eins, und der schon exakt nachgewiesene gemeinsame Faktor p ist der einzige. Bei einer tatsächlichen Lösung über einem generischen Punkt eines solchen Asts muss p=0 gelten, auch wenn Θ=0 (die notwendigen Gleichungen gelten ohne Division durch Θ). Weil Δ generisch nichtnull ist, erzwingt dies auf Hy B=0 bzw. auf Hx A=0. Beides widerspricht der Voraussetzung A=a1^(-5), B=a2^(-5)≠0 im ursprünglichen Chart. Daher kein über die Quartiken dominanter tatsächlicher Konikast mit AB≠0.

### 3.2 Der Grad-15-Faktor J — Singularität ausdrücklich behandelt

Die Eliminationspolynome f,g haben hier gemeinsame Wurzeln, die wegen Θ=0 nicht einfach per Cramer rekonstruiert werden dürfen. Wir behandeln das ursprüngliche lineare System.

Sei w(p)=prem_p(V0,Θ)=w1 p+w0 (Pseudo-Rest ohne Division durch den Leitkoeffizienten). Die exakte Rechnung über Q[x,y] ergibt Grad eins und w1 mod J≠0. Setze p0=−w0/w1 im Funktionenkörper von J. Für H=Θ,V0,V1,V2,V3 wurden die Identitäten

    sum_i H_i (−w0)^i w1^(deg_p H−i) = 0 mod J

jeweils vollständig durch polynomiale Division geprüft. Folglich verschwinden alle fünf Polynome bei p=p0. In f und g ist dann jeder Summand durch (p−p0)² teilbar. Der generische GCD hat somit Grad mindestens zwei. Modulo 17 am Punkt (8,15) auf J, Δ≠0, haben beide p-Polynome Grad fünf und GCD p²−6p−8=(p−3)². Das ergibt durch denselben Sylvesterrangschluss Grad höchstens zwei in Charakteristik null. Also ist generisch der einzige mögliche p-Wert p0 und Θ(p0)=0.

Die lineare Rekonstruktion muss nun bei Θ=0 direkt geprüft werden. Modulo 17 am gleichen Punkt sind w0=1,w1=11 für die ungekürzten Pseudo-Restkoeffizienten, daher p0=3. Das augmentierte System L|R lautet dort

    [4, 8, 0,10 |15]
    [1, 1, 8, 0 |15]
    [2,15, 1, 2 | 0]
    [16,0,15, 2 |13].

Der Minor der ersten drei Zeilen/Spalten ist 1 modulo 17, also generisch nichtnull. Θ=0 und alle vier Cramer-Determinanten null bedeuten, dass die augmentierte 4×5-Matrix Rang drei hat; das lineare System ist konsistent. Die ersten drei Gleichungen lösen b,E1,E2 rational als affine Funktionen von r, die vierte ist dann automatisch erfüllt. Diese Parametrisierung ist im lokalen Ring am angegebenen modularen Punkt regulär, denn w1 und der Pivotminor sind Einheiten. Die verbleibenden D0⁴-Gleichungen sind zwei Polynome vom Grad höchstens zwei in r. Am modularen Punkt lautet die affine Lösung

    (b,E1,E2,r)=(8r−1,−r−4,−3r−6,r),

und die beiden Restpolynome sind

    −3r²+r+4,  −7r²+4r+8    (mod 17).

Beide haben Grad zwei, GCD eins und Resultante 10 modulo 17. Daher ist auch die Resultante der generischen Restpolynome (mit Grad zwei) nichtnull im Funktionenkörper von J. Begründung: Sie ist regulär im genannten lokalen Ring, und ihre Reduktion ist nichtnull. Die Nullteilerfreiheit und die Irreduzibilität von J über Q übertragen dies auf alle geometrischen Komponenten. Somit existiert über dem generischen Punkt von J **keine** Lösung des ursprünglichen Koniksystems, selbst wenn man die singuläre lineare Rekonstruktion zulässt. Dieser Schritt ist stärker als das bloße Entfernen eines Faktors mit verschwindendem Nenner.

## 4. Prüfstatus, Fehler, Quellen, nächste Aufgabe

Tatsächlich ausgeführt: `exact.py` mit `det.cpp` (GMP-Bareiss; vollständige Grad- und Koeffizientenschranken; exakte Division und Faktorberechnung); `local.py` und `tangent.py` (algebraische Zahlkörperarithmetik Q(z)); `verify.py` (Rückmultiplikation sämtlicher Faktoren; sechs unabhängige ganzzahlige Determinantenkontrollen); `classification.py` (drei Rabin-Prüfungen; exakte Quartikdivisionen; GCD-Rangtests; fünf vollständige Pseudo-Restidentitäten modulo J; singulärer Rang-3-Test und Nichtnullresultante). Dazu wurden die entscheidenden R26- und R27-Programme erneut ausgeführt und bestanden. Die ausführbaren Programme, vollständige Zertifikate und tatsächlichen Ausgaben befinden sich im Reproduktionspaket. Keine Gleitkomma-Nullerkennung.

Fehler/Umwege: Die direkte SymPy-Resultante wurde wegen Rechenaufwands abgebrochen; sie wird nicht als erfolgreicher Test gezählt. Der erste explorative GCD-Suchlauf enthielt einen Importfehler (fehlendes D) und einen ungeeigneten Punkt auf mehreren Faktoren; korrigiert im abschließenden eigenständigen `classification.py`. Eine entscheidende mathematische Gefahr wurde tatsächlich gefunden: Hy verschwindet am R26-Randpunkt, entgegen dem naheliegenden Einheitentest. Sie wurde durch den ausgeschriebenen exakten Tangententest behoben. Die GCD-Spezialisierungen sind ausschließlich als obere Ranggrenzen verwendet, niemals als alleinige Existenzbeweise in Charakteristik null. Interne alternative Rechenwege und mathematische Schlussketten dienen der Gegenprüfung. Keine formale Lean/Coq-Zertifizierung oder externe Begutachtung.

Primärquelle: Johannes Walcher, *On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic*, arXiv:1201.6427v1, https://arxiv.org/html/1201.6427 , §3.5 (3.25)–(3.31), §3.6. Original-HTML in diesem Lauf erneut gelesen. Walcher gibt die nach Entfernung von Scheinästen verkürzte Resultante an; die tatsächliche vollständige Identität für unsere ausdrücklich definierten f,g wird hier neu berechnet. Sein u=b1−b3 in der Zeile vor (3.29) ist mit (3.30) nicht vereinbar; korrekt ist u=x+y. Der Autor lässt globale Irreduzibilitätsfragen offen; keine wissenschaftliche Priorität der hier hergeleiteten Ausschlüsse wird ohne weitergehende Recherche behauptet. Stacks Project, https://stacks.math.columbia.edu/tag/02RH und https://stacks.math.columbia.edu/tag/02RX , Push-pull und Lokalisierung, Original-HTML erneut gelesen. Der zusätzliche Push-pull in der anderen Richtung 1+τ folgt direkt aus der endlichen quadratischen Projektion wie in R26.

**Genau nächster Test:** Behandle Δ=0 im ursprünglichen b2=1-System ohne Cramer-Division. Setze xy=(3±√5)/2, bestimme die Rang-3-Kompatibilität von M c=RHS, parametrisiere alle kubischen Quotienten und eliminiere die verbleibenden D0²- und D0⁴-Koeffizienten mit AB≠0, r≠0 und glatter Konik. Unterscheide generisch dominante Kurven und isolierte Projektionspunkte mit positiver Faserdimension. Anschließend erst die konstanten Bilder und b2=0 bearbeiten. Die abgeschlossene Hauptkomponente und die generisch ausgeschlossenen Hx,Hy,J nicht erneut prüfen, außer bei konkretem Fehlerverdacht. Die bekannten einfachen Walcher-Faktoren werden im vorliegenden Lauf nicht erneut klassifiziert.

Kein Hodge- oder Tate-Vermutungslemma benutzt. Das Scheitern des Hauptkonikansatzes beweist nicht die Nichtalgebraizität von v11 oder die allgemeine Hodge-Vermutung. Ziel bleibt ein allgemeiner Beweis oder Gegenbeweis.
