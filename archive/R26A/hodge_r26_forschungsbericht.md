# R26-A — Ungerade Randbewertung und Galois-Spurtest für weitere Konikkomponenten

Datum: **5. Dezember 2026**. Abgeschlossene Forschungsiteration. Kein Beweis oder Gegenbeweis der allgemeinen rationalen Hodge-Vermutung; keine wissenschaftliche Priorität oder externe Begutachtung behauptet.

## 0. Ausgangspunkt und Reichweite

Sein Bericht wurde gelesen. Nächster Test dort: r=0 an A=0 oder B=0 und an den nicht vom monischen Konikchart erfassten Rändern. R25-A hatte nur doppelte Nullstellen auf den echten horizontalen Zweigen im offenen endlichen Chart gefunden.

**Neuer hergeleiteter Befund:** Im anderen, binär-monischen Chart treten tatsächlich zwei (bis zur Reihenfolge der beiden binären Wurzeln) Randpunkte mit A endlich und nichtnull, B=p=r=b=0 auf, an denen je ein glatter horizontaler vorzeichenloser Kurvenzweig existiert. Auf seiner Normalisierung gilt

    ord(r)=1, ord(B)=2, ord(p)=1, ord(b)=1,
    ord(eta^5)=1.

Dabei ist b der Koeffizient von D² nach Normierung des T²-Koeffizienten der Konik, nicht die Koordinate des früheren Quotienten N. Die Koniken sind im generischen Punkt glatt. Die drei einfachen Faktoren (3.29)–(3.30) der Walcher-Elimination verschwinden dort nicht. Nach Rückkehr zu den ursprünglichen a1,a2 und dem tatsächlichen Basiswechsel eta(s)=(k s^5−1)/(5 s^6), k∈C*, bleibt die Bewertung von r ungerade (genau 5). Folglich sind auf jeder hierdurch getroffenen vorzeichenlosen irreduziblen Komponente die beiden Vorzeichen der ursprünglichen Koniken Galois-konjugiert. Die entsprechenden Galois-Orbitspuren in der rationalen CH_1 des Torusquotienten N verschwinden. Dies ist ein positiver Test für die bisherige Nichtquadratstrategie, aber **keine Klassifikation aller irreduziblen I2-Komponenten**.

Wir unterscheiden ausdrücklich die konstruierte lokale Verzweigung eines irreduziblen Kurvenzweigs, den davon abgeleiteten globalen Nichtquadratnachweis in seinem Funktionenkörper und die offene Frage, ob alle verbleibenden Komponenten solche Zweige besitzen. Der Hodgepunkt v11 aus R19-M und frühere geometrische Reduktionen werden nicht in dieser Runde erneut zertifiziert.

## 1. Gleichungssystem und der noch offene Teil des monischen Charts

Wir arbeiten über C, mit Dwork-Quintik Y_eta: Σ z_i^5−5 eta Π z_i=0. Die Ebene und die Konik sind wie in Walcher (3.25)–(3.26), und die normalisierten Koordinaten wie in R25:

    S=a1(z1+z2), T=a2(z3+z4), D=a2(z3−z4),
    A=a1^(−5), B=a2^(−5), p=eta/(a1²a2²), c=a1 a3/a2, r=c².

Auf der Ebene ist das mit 16 multiplizierte Quintikpolynom

    F=A(S^5+10r S³D²+5r² S D⁴)+B(T^5+10T³D²+5T D⁴)
       −16(S+T)^5+5p(S+T)(S²−rD²)(T²−D²).

Dies wurde nochmals unabhängig durch Einsetzen der fünf ursprünglichen Koordinaten bestätigt. Es gilt eta^5=p^5/(A²B²). Das System ist vorzeichenlos, weil es nur von r abhängt.

Zunächst vervollständigen wir den unmittelbar vorgeschriebenen R25-Test im Chart Q=D²+uS²+vST+wT². Bei r=0 erzwingt der T^5-Koeffizient des Divisionsrests B(5w²−10w+1)=16; B=0 ist also unmöglich. Die Restgleichungen liefern mit L=5w²−10w+1

    B=16/L, v=L/[2(w−1)], u=2(w−1)−p(7w²−10w−1)/32,
    (w−3)²[p w(w−1)²−2(w+1)²]=0.

Für w≠3 sind p=2(w+1)²/[w(w−1)²], u=L²/[16w(w−1)²] und A=16−5pu. Die verbleibende Gleichung ist proportional zu (w+1)(w^4−92w³+134w²−28w+1). Die exakte GGT-Rechnung zeigt: der Zähler von A ist teilerfremd zum quartischen Faktor; bei w=−1 ist A=16. Dies sind also keine neuen A=0-Punkte.

Für w=3 gilt B=1,v=4,u=4−p,A=5p²−20p+16. Die beiden A=0-Punkte erfüllen p=2±2√5/5. Die Determinante der sechs Restgleichungen nach (A,B,u,v,w,r) lautet entlang dieser r=0-Kurve

    480000(p−1)(3p−8)(p²−12p+16).

Sie ist an beiden neuen Punkten nichtnull (GGT mit 5p²−20p+16 ist 1). Der implizite Funktionensatz zeigt, dass dort der einzige lokale Lösungskeim die r=0-Kurve selbst ist. Es gibt im endlichen D²-monischen Chart bei r=0 und AB=0 keine weitere horizontale Komponente mit generisch r≠0. Dieses Argument führt die R25-Rechnung nur gezielt in die zuvor ausgenommenen Nullfälle fort.

## 2. Der andere Chart: binäre Grenzkonik

Wir lassen nun den D²-Koeffizienten der Konik verschwinden, statt ihn auf 1 zu setzen. Die Konik sei Q=q(S,T)+bD², mit einer nichtnull binären quadratischen Form q. Untersucht wird der Rand r=b=0, A endlich nichtnull, B und p endlich. Aus Q|F folgt am Rand, dass q jede der binären Koeffizientenformen bezüglich D teilt. Der D⁴-Koeffizient ist 5BT. Da q Grad zwei hat, muss B=0 sein. Wenn p≠0, müsste q die Form −5p(S+T)S² teilen, also durch S teilbar sein. Der D^0-Koeffizient hat aber bei S=0 den Wert −16T^5. Dies ist unmöglich. Also p=0.

Der D^0-Koeffizient ist jetzt A S^5−16(S+T)^5. Für A≠0 besitzt er fünf verschiedene binäre Linearfaktoren, keiner ist S. Die Grenzkonik ist notwendig das Produkt zweier verschiedener dieser Faktoren. Wir normieren ihren T²-Koeffizienten auf 1, setzen dehomogenisiert S=1, x=1+T und schreiben für a≠0 und eine nichttriviale fünfte Einheitswurzel z:

    A=16a^5, q_0(x)=(x−a)(x−za),
    C_0(x)=(16a^5−16x^5)/q_0(x).

C_0 ist ein Polynom vom Grad drei, teilerfremd zu q_0. Die Wahl der Reihenfolge der zwei Wurzeln ist unerheblich. Weil die Grenzfaktoren teilerfremd sind, existieren im lokalen analytischen Ring in (a,B,p) eine eindeutige monische quadratische Fortsetzung q(x) und ein kubischer Quotient C(x) des D^0-Koeffizienten mit diesen Grenzwerten. Beweis: die Ableitung der Multiplikationsabbildung (q,C)↦qC ist (δq,δC)↦C_0δq+q_0δC; δq hat Grad höchstens eins, δC Grad höchstens drei. Wegen Teilerfremdheit ist ihr Kern null; Quell- und Zielraum haben beide Dimension sechs. Der analytische implizite Funktionensatz ist anwendbar.

Da F und Q gerade in D sind und Q ein Nichtnullpolynom ist, ist der Quotient ebenfalls gerade in D. Er hat die Form C(x)+D²ℓ(x), mit ℓ=l_0+l_1 x. Die sechs noch zu erfüllenden Koeffizientenbedingungen lauten exakt

    F_2=10Ar+10B(x−1)^3−5px[1+r(x−1)^2] = b C+q ℓ,
    F_4=5(Ar²−B)+5(B+pr)x = b ℓ.

Es handelt sich um vollständige Polynomidentitäten nach Homogenisierung; kein bloßes Ergebnis einer unsaturierten Resultante. Am Rand gilt ℓ=0. Damit sind sämtliche möglichen Grenzpunkte in diesem Teilchart erfasst.

## 3. Exakte implizite Auflösung und einfache Restwurzel

Behandle a,r zunächst als freie Koordinaten. Löse die vier Koeffizienten von F_2−b C−q ℓ und den x-Koeffizienten von F_4−bℓ nach (p,b,l_0,l_1,B) auf. Der letzte hat am Rand eine nichtverschwindende Ableitung 5 nach B und keine weiteren Ableitungen nach diesen Unbekannten. Nach Eliminierung von B genügt es, die lineare F_2-Abbildung zu untersuchen. Auswertung bei x=a und x=za eliminiert ℓ. Die kritischen Werte sind

    C_0(a)=−80 a³/(1−z), C_0(za)=80 z^4 a³/(1−z).

Die 2×2-Matrix für p,b ist invertierbar, denn C_0(a)/a−C_0(za)/(za) ist proportional zu a²(1+z³)/(1−z), nichtnull. Danach bestimmt die Teilung durch q_0 den linearen Quotienten ℓ eindeutig. Also ist die gesamte 5×5-Jacobimatrix invertierbar. Der implizite Funktionensatz gibt eindeutige analytische Funktionen p,b,B,ℓ von a,r. Sie verschwinden auf r=0 identisch. Die x-Gleichung von F_4 ergibt B=O(r²).

Schreibe p=P_1 r+O(r²), b=b_1 r+O(r²), ℓ=r L_1(x)+O(r²), B=B_2 r²+O(r³). Die Gleichungen erster Ordnung ergeben

    10A−5P_1 x=b_1 C_0+q_0 L_1(x).

Exakte Rechnung in Q[z]/(z^4+z³+z²+z+1) liefert

    b_1=(-4z²−2z−4)a²,
    P_1=(-32z³−64z²−32z)a^4,
    L_1(x)=16 b_1 [x+2a(1+z)].

Diese vollständige Polynomidentität wurde zusätzlich unabhängig von der Auswertung an den beiden Wurzeln kontrolliert. Der x-Koeffizient von F_4 in Ordnung zwei ergibt B_2=16 b_1²/5−P_1. Die einzige verbleibende Gleichung ist der konstante Koeffizient von F_4−bℓ. Sie ist analytisch durch r² teilbar. Ihr Quotient bei r=0 ist bis auf das einheitliche Vorzeichen

    g(a)= (32a(1+z)+16)b_1²−5(A+P_1)
        = a^4[(640z³+640z²−80)a+(160z³+640z²+160z)].

Der lineare Faktor hat genau eine einfache nichtnull Wurzel,

    a_0 = (46z³+8z²+46z)/55.

Beide Koeffizienten sind Einheiten im zyklotomischen Zahlkörper (nichtnull), ebenso g'(a_0). Der implizite Funktionensatz, jetzt für den durch r² dividierten Rest, ergibt einen eindeutigen glatten Kurvenzweig a=a(r) durch a_0. Alle sechs ursprünglichen Gleichungen gelten auf diesem Zweig identisch, nicht lediglich bis zur zweiten Ordnung. Dies ist der entscheidende Schritt gegenüber einer bloßen Puiseux-Koeffizientenrechnung: die nichtverschwindende Restableitung liefert die wirkliche Fortsetzung in allen Ordnungen. Der Zweig ist algebraisch als lokaler Zweig des ursprünglichen polynomialen Faktorisierungsortes; sein r≠0-Teil hat Dimension eins, und der r-Parameter ist auf der Normalisierung ein Uniformisierer.

Für jedes andere a≠0 ist der Restquotient bei r=0 ungleich null, sodass es dort keine generisch r≠0-Kurve gibt. Die vier Möglichkeiten z≠1 sind wegen a_0(z⁻¹)=z a_0(z) paarweise dieselben ungeordneten Wurzelpaare. Die beiden verbleibenden Werte von A sind verschieden (exakte Galoiskontrolle z→z²). In diesem Teilchart existieren somit genau zwei vorzeichenlose horizontale Randkeime. Es bleibt offen, ob sie global zur selben Komponente gehören. Der Grenzfall A=B=p=0, in dem das binäre Quintikpolynom eine fünffache Wurzel hat, ist nicht Teil dieses Beweises.

## 4. Horizontalität, Glattheit und Nichtzugehörigkeit zu den drei einfachen Faktoren

Die exakten Einheiten am neuen Punkt sind im JSON-Zertifikat vollständig angegeben. Zur Kontrolle:

    b_1=(2296(z³+z²)+2528)/605,
    P_1=−(1618432(z³+z²)+8520704)/366025,
    B_2=(21896704(z³+z²)+45840384)/366025,
    eta^5/r → (87552(z³+z²)−54272)/605.

Jede dieser Größen und A_0 ist nichtnull. Deshalb gelten die in §0 behaupteten Bewertungen genau. Insbesondere ist eta^5=p^5/(A²B²) von Ordnung 5−4=1, der Zweig also horizontal und nicht auf einer Spezialfaser konzentriert. Das binäre Quadrat q bleibt separabel, und b ist für generisches r≠0 nichtnull; die ternäre Konik ist daher glatt. Dies schließt insbesondere vollständig reduzierbare Zweige aus. Der Grenzpunkt ist degeneriert, nicht die generische Konik.

Die drei normierten binären Koeffizienten am Rand sind (q_{S²},q_{ST},q_{T²})=((1−a_0)(1−za_0),2−(1+z)a_0,1). Wir unterscheiden hier sorgfältig zwischen Walchers nach (3.27) skalierten b-Koeffizienten und seinen ursprünglichen b-Koeffizienten. In seinen skalierten b2=1-Koordinaten sind b1=q_{S²}/q_{ST}, b3=1/q_{ST}; q_{ST} ist nichtnull. Exakt geprüft sind außerdem

    4q_{S²}−3q_{ST}≠0, 4−3q_{ST}≠0,
    q_{S²}−1≠0, 4q_{S²}−q_{ST}²≠0.

Damit verschwinden weder (3−4b1)(3−4b3) noch (1−4b1b3) noch (b1−b3)² auf den generischen Zweigen. Wir verwenden die in R25 korrigierte symmetrische Variable u_W=b1+b3, nicht den Druckfehler in (3.28)–(3.30). Die neuen Zweige liegen im bislang verbleibenden Konikbereich. Eine vollständige Identifikation sämtlicher Komponenten mit dem ausgeschriebenen Q_m, einschließlich möglicher ausgefallener Nenner der Elimination in Walcher (3.28), wurde noch nicht vorgenommen. Das ist für den Vorzeichenbeweis an den tatsächlich konstruierten Koniken nicht nötig.

## 5. Der Nichtquadratnachweis über dem tatsächlichen Basiskörper

Sei Γ eine irreduzible vorzeichenlose algebraische Kurvenkomponente, die einen der obigen glatten horizontalen Zweige enthält, und K_0=C(Γ). Der Parameter r besitzt an einem Punkt der glatten projektiven Normalisierung eine einfache Nullstelle. Somit ist er in K_0 kein Quadrat. Der erste Rückwechsel fügt a1,a2 mit a1^5=1/A,a2^5=1/B hinzu. An dem betrachteten Punkt ist A eine Einheit und B hat Ordnung zwei. Die fünfte Wurzel einer komplexen lokalen Einheit existiert ohne Verzweigung. Dagegen hat 1/B Ordnung −2, also ist der Verzweigungsindex beim Wurzelziehen von a2 genau fünf: lokal schreiben wir B=r²·Einheit und benutzen ggT(2,5)=1. Dies gilt auf jeder Komponente des Rückwechsels (eine Komponente einer endlichen Erweiterung von Kurven dominiert die Ausgangskurve und besitzt Punkte über dem gegebenen Punkt). Dort gilt

    ord(r)=5, ord(a1)=0, ord(a2)=−2,
    ord(eta)=ord(p a1²a2²)=5−4=1.

Nun folgt der im Sextik-Ansatz tatsächlich benutzte Basiswechsel eta(s)=(k s^5−1)/(5s^6), k≠0. Er ist über eta=0 überall unverzweigt: die fünf endlichen Urbilder erfüllen k s^5=1, und eta'(s)=(6−k s^5)/(5s^7)=1/s^7≠0. Das sechste Urbild ist s=∞; mit h=1/s gilt eta=(k h−h^6)/5, also ebenfalls einfache Nullstelle. Daher bleibt an den Punkten über dem konstruierten Zweig ord(r)=5. Auf **jeder** irreduziblen Komponente dieser Basiswechsel, die Γ dominiert, ist r kein Quadrat. (Normalisierungen der projektiven Kurven sind proper, also wird kein Zweig durch ein affines Auslassen des Randpunkts verloren.) Dies ist ein globaler Nichtquadratnachweis mittels eines einzelnen diskreten Bewertungsrings, kein Schluss von lokaler Quadratwurzel auf eine globale.

Nach den ursprünglichen Koordinaten ist a3=(a2/a1)c und c²=r. Somit ist a3 ebenfalls nicht rational im vorzeichenlosen Komponentenkörper, und der Vorzeichenwechsel c↦−c ist eine echte quadratische Galoiskonjugation. Das reicht für den gewünschten Orbitspurtest. Eine Behauptung, dass die komplette Erweiterung über C(s) Galois oder dass alle Hauptkomponenten irreduzibel seien, ist nicht erforderlich.

## 6. Konsequenz für die Chowgruppenfrage (unter den konkreten R24-Definitionen)

Seien K'=C(s), F_alg ein algebraischer Abschluss und U der Torusanteil des generischen Dwork-Quintiks. Im R24-Ansatz ist N der Quotient mit Σ y_i=k−s^(−5), Π y_i=s^5 und π:U→N gegeben durch y_i=s z_i^5/(Π z_j). Betrachte die Bilder π_*[C∩U] in CH_1(N_{F_alg})_Q. Eine Transposition der fünf Koordinaten auf N wirkt auf dieser Gruppe mit −1: die Projektion, die zwei Koordinaten vergisst, ist endlich frei vom Grad zwei über G_m³ (die vergessenen Koordinaten sind die beiden Wurzeln einer monischen Quadratik mit invertierbarem Konstantglied). Zyklus-Push-pull ist 1+τ; auch am Verzweigungsort gilt dies mit Multiplizität zwei. CH_1(G_m³)=0 aus Homotopieinvarianz und Lokalisierung, also 1+τ=0. π ist permutationsäquivariant.

Die Transposition (12) wechselt c gegen −c und erhält S,T,D sowie die Konikgleichung. Für jeden generischen geometrischen Konikpunkt aus einer der in §5 erfassten Komponenten ist sein Vorzeichenpartner deshalb Galois-konjugiert über C(s). Seine Chowklasse ist das Negative der Ausgangsklasse. Durch Erweiterung des quadratischen Automorphismus auf den algebraischen Abschluss erhält man eine echte Galoisbahn, in welcher die signierte Orbitspur verschwindet. Formal: im Permutationsmodul der endlichen Orbitpunkte ist der konstante Vektor die Summe der ganzen Bahn; die involutive geometrische Paarung c↔−c kommutiert mit Galois und partitioniert sie in disjunkte Paare mit entgegengesetzten Bildern. Für den rationalen Spann der Klassen beliebig vieler solcher endlichen Orbits gilt entsprechend, dass seine Galois-Invarianten null sind (jedes Element ist in einem endlichen Orbitspann; Mittelung). Zusätzliche Chowrelationen gefährden die Aussage nicht. Die Injektivität des rationalen Basiswechsels in den algebraischen Abschluss für bereits abgestiegene Klassen folgt aus dem Normargument von R24 (endliche Definition der rationalen Äquivalenz, dann Push-pull).

Damit sind die vollständigen Galois-Orbitspuren der **getroffenen** weiteren Konikkomponenten ausgeschlossen, unabhängig von k≠0. Weder ihre einzelnen geometrischen Chowklassen noch sämtliche anderen Koniken sind als null nachgewiesen. Die gesuchte algebraische Darstellung von v11 oder ihre universelle Nichtexistenz ist nicht entschieden. Kein Hodge- oder Tate-Vermutungslemma wurde verwendet.

## 7. Tatsächlich ausgeführte Prüfungen und Quellen

- `hodge_r26_pruefung.py`: mit SymPy 1.14.0 tatsächlich ausgeführt, alle Assertions bestanden. Direktes Einsetzen in das ursprüngliche Quintikpolynom, exakte F_0,F_2,F_4-Koeffizienten, vollständige Nullfallprüfung im D²-monischen Chart einschließlich GGT und Jacobideterminante; im binär-monischen Chart Auswertung und Invertierbarkeit der beiden Wurzelgleichungen, unabhängige vollständige Polynomidentität erster Ordnung, Restpolynom zweiter Ordnung, einfache Restwurzel, beide F_4-Gleichungen am Punkt, Einheiten, drei einfache Faktoren, Paarvertauschung, zwei verschiedene Randwerte, und Ableitung des tatsächlichen Basiswechsels. `hodge_r26_zertifikat.json` und `hodge_r26_prueflauf.txt` stammen aus dem erfolgreichen Lauf. Keine Gleitkomma-Nullerkennung.
- Eigenständige mathematische Gegenkontrolle: Der D²-Koeffizient darf im Grenzpunkt nicht auf 1 normiert werden; zuerst wurde daher die binäre Form homogen gehalten. Die erste Restgleichung allein bestimmt keinen horizontalen Zweig. Die exakte Teilbarkeit durch r² und die einfache Wurzel des Restes ergeben die analytische Existenz, nicht nur einen formalen Näherungsterm. Die Quintikwurzelrückkehr hat Verzweigungsindex 5, nicht 10; der Grad-6-Basiswechsel wird an eta=0 separat geprüft und nicht fälschlich generell als unverzweigt angenommen. Die Nichtquadrataussage wird ausschließlich im Funktionenkörper der getroffenen Komponenten ausgesprochen. Kein offener Satz als Lemma. Separate parallele KI-Agenten waren nicht als aufrufbares Werkzeug verfügbar; daher keine unabhängige KI-Begutachtung behauptet. Keine Formalisierung in Lean/Coq.
- Johannes Walcher, *On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic*, arXiv:1201.6427v1, https://arxiv.org/html/1201.6427 , §3.5 (3.25)–(3.31), §3.6 und §5.3 (insbesondere (5.30)–(5.33) und Tabelle 1). Original-HTML gelesen. Der symmetrische Konikansatz und die Elimination sind bekannt; der Autor beweist nicht die globale Irreduzibilität aller Komponenten. Die vorliegende Randanalyse bei eta=0 ist aus dem vollständigen ursprünglichen System hergeleitet, nicht aus dessen bloßem Resultanten. Eine abschließende Neuheitsrecherche dieser lokalen Randformeln liegt nicht vor.
- Stacks Project, https://stacks.math.columbia.edu/tag/02RH (endlicher flacher Push-pull), https://stacks.math.columbia.edu/tag/02RX (Lokalisierungsfolge); Original-HTML geöffnet. Norm- und Symmetrieargument wie in R24, kein Ersatz von rationaler Äquivalenz durch Abel-Jacobi- oder algebraische Äquivalenz.

## 8. Genau nächster Test

Prüfe, welche **sämtlichen** dominanten irreduziblen Komponenten des saturierten vorzeichenlosen Konikideals durch die zwei neuen Randkeime getroffen werden. Beginne mit der absoluten Irreduzibilität des ausgeschriebenen Walcher-Polynoms Q_m in den symmetrischen binären Koeffizienten (u_W,v_W); im positiven Fall muss zusätzlich die generische Faser der Projektion des tatsächlichen Konikideals auf diesen Resultantenast bestimmt werden, einschließlich b1↔b3, weiterer p-Wurzeln und ausgeschlossener Nenner. Eine irreduzible Resultante allein ist kein Beweis der Irreduzibilität des gesamten vorzeichenlosen Konikorts. Falls weitere Komponenten nachweislich übrigbleiben, bestimme für sie den Quadratstatus über dem tatsächlichen Basiswechsel; dazu gehören die Randkeime A=B=p=0 oder Polstellen der normalisierten Parameter. Nicht erneut bloß den abgeschlossenen endlichen D²-monischen Chart prüfen. Bei Ausschöpfung des Konikwegs bleibt der konkrete R19-Kubik-/Flächenansatz eine Alternative.
