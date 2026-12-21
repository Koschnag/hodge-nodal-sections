# R25-A — Lokale Verzweigung des Vorzeichenparameters bei Walchers Koniken

Datum: 5. Dezember 2026. Abgeschlossene Forschungsiteration, kein Beweis oder Gegenbeweis der allgemeinen rationalen Hodge-Vermutung. Neuheit gegenüber der Fachliteratur nicht abschließend geprüft. Die R19-M-Hodgeklasse v11 und die R20–24-Reduktionen sind Vorbefunde, nicht in diesem Lauf erneut zertifiziert.

## Ausgangslage und präzise Behauptung

Status und nächste Aufgabe gelesen. R24-Bericht und nächste Aufgabe gelesen: prüfe Walchers verbleibende Koniken I2 auf Galoiswechsel des Vorzeichens von a3, nach Basiswechsel eta(s)=(k s^5−1)/(5 s^6), k∈C*. Dieser Lauf untersucht zunächst exakt die endlichen Nullstellen des quadrierten Vorzeichenparameters im offenen Normalisierungschart. Die vollständige globale Primärzerlegung und der globale Quadratstatus sind NICHT bestimmt.

**Eigener hergeleiteter Satz (lokaler Ausschluss einfacher Nullstellen):** Betrachte die komplexe Dwork-Familie Y_eta: Σ_{i=1}^5 z_i^5−5 eta Π z_i=0. Verwende den Z2^−-invarianten Konikansatz von Walcher (3.25)–(3.26), mit a1 a2 b4≠0, und die unten definierten affinen normalisierten Koordinaten A,B,p,r,u,v,w. Der Vorzeichenparameter ist c mit c²=r. Auf jeder über eta^5 dominanten eindimensionalen Komponente, deren allgemeines Mitglied eine glatte Konik mit r≠0 ist, hat jede Nullstelle von r, die in diesem endlichen Chart mit A B≠0 liegt, **genau Ordnung zwei** auf der Normalisierung. Die einzigen solchen Punkte in den vorzeichenlosen normalisierten Koordinaten sind

    (A,B,p,r,u,v,w)=(5p0²−20p0+16, 1, p0, 0, 4−p0, 4, 3),
    p0=6±2√5.

An jedem dieser beiden Punkte existiert tatsächlich ein glatter dominanter vorzeichenloser Kurvenzweig, mit glatter Konik und eta^5=1 im Spezialpunkt. Für h=w−3 gilt auf ihm

    r=(11−p0)/240 · h²+O(h³),
    eta^5=1+25(p0−8)/144 · h²+O(h³).

Somit ist die Vorzeichenüberlagerung hier lokal unverzweigt. Dies gilt auch nach Rücknahme der fünften Wurzeln und nach dem tatsächlichen Basiswechsel eta(s) an Punkten über diesem Chart. Keine Aussage über die Ränder A B=0, b4=0 oder Pole der normalisierten Parameter. Insbesondere folgt **nicht**, dass r im globalen Funktionenkörper ein Quadrat ist, noch dass alle Konikspuren verschwinden.

## 1. Exaktes Gleichungssystem ohne Resultantenartefakte

Walchers Ebene ist z5=−a1(z1+z2)−a2(z3+z4), z1−z2=−a3(z3−z4), die Konikgleichung in den verbleibenden Summen und der Differenz b1(z1+z2)^2+b2(z1+z2)(z3+z4)+b3(z3+z4)^2+b4(z3−z4)^2=0. Setze

    S=a1(z1+z2), T=a2(z3+z4), D=a2(z3−z4), W=D²,
    A=a1^(−5), B=a2^(−5), p=eta/(a1² a2²), c=a1 a3/a2, r=c²,
    u=b1 a2²/(b4 a1²), v=b2 a2/(b4 a1), w=b3/b4.

Dann z1=(S−cD)/(2a1), z2=(S+cD)/(2a1), z3=(T+D)/(2a2), z4=(T−D)/(2a2), z5=−S−T. Die Konik ist Q=W+uS²+vST+wT²=0; glatt genau dann, wenn δ=4uw−v²≠0. eta^5=p^5/(A²B²). Das mit 16 multiplizierte restringierte Quintikpolynom lautet exakt

    F=A(S^5+10r S³ W+5r² S W²)+B(T^5+10T³ W+5T W²)
      −16(S+T)^5+5p(S+T)(S²−rW)(T²−W).

Dies ist unabhängig direkt mit den fünf ursprünglichen Koordinaten ausmultipliziert worden. Da Q monisch in W ist, ist Q|F genau äquivalent zu den sechs Gleichungen f_i=[S^(5−i)T^i]F(S,T,−uS²−vST−wT²)=0 (i=0,…,5). Auch als Polynome in D ist das exakt die Division durch Q, ohne weitere Restterme. Damit erhält man in diesem Chart das vollständige Konikideal ohne Resultanten-Scheinlösungen. Der gesättigte offene Idealrest ist die Kontraktion der Lokalisierung bei A B r δ (zusätzlich v, falls Walchers b2≠0-Chart verlangt wird), äquivalent zur Elimination von t aus (f_0,…,f_5, t A B r δ v−1). Eine globale Gröbnerbasis oder Primärzerlegung dieses Ideals wurde nicht berechnet. Die folgende lokale Analyse bestimmt dennoch exakt die r=0-Randkeime der relevanten Komponenten, indem alle tatsächlich nur im Rand liegenden sowie vertikalen/reduziblen Zweige entfernt werden.

Walchers Text in (3.28)–(3.30) enthält eine Vorzeichen-/Variableninkonsistenz: für die symmetrischen Faktoren muss seine Variable u_W=b1+b3 (nicht b1−b3) sein, v_W=b1 b3. Dann stimmen (3.30) und (3.6.3) algebraisch. Hier sind u,v,w anders definiert, keine Übernahme dieser Inkonsistenz.

## 2. Vollständige Nullstellenanalyse r=0 im endlichen Chart

Setze L=5w²−10w+1. Bei r=0 ergeben sich

    f0=A+5pu−16,
    f1=5(Bu²+p(u+v)−16),
    f2=5(2Buv+p(v+w+1)−32),
    f3=5(2Bu(w−1)+Bv²+p(w+1)−32),
    f4=10(Bv(w−1)−8),
    f5=B L−16.

Aus den letzten beiden Gleichungen folgen L≠0, w≠1, B=16/L, v=L/(2(w−1))≠0. Aus f2=0 folgt u=2(w−1)−p(7w²−10w−1)/32. f3 reduziert sich auf

    −10(w−3)²[p w(w−1)²−2(w+1)²]/[(w−1)² L]=0.

**Wichtig: (w−3)² darf nicht wegdividiert werden.** Der erste explorative Lösungsweg hatte nur den generischen Faktor behandelt; die so übersehene ganze Komponente wurde im selben Lauf wieder aufgenommen. Damit gibt es genau zwei Fälle.

(a) w≠3. Dann w≠0 und p=2(w+1)²/[w(w−1)²], u=L²/[16w(w−1)²], A=16−5pu. Die verbleibende Gleichung ist

    f1=−5(w−3)(w+1)q(w)/[16w²(w−1)^4]=0,
    q(w)=w^4−92w³+134w²−28w+1.

w=−1 und die vier verschiedenen Wurzeln von q sind die einzigen Möglichkeiten. Alle haben A B u v w≠0 (exakte GGT- und Restrechnungen; w=−1 direkt), δ=0, also zwei verschiedene Geraden D=±(l S+m T) mit l m≠0. Die vier q-Punkte haben eta^5=128/3, der Punkt w=−1 hat eta=0. Die 6×6-Jacobimatrix ∂f/∂(A,B,u,v,w,p) ist an diesen Punkten invertierbar: exakte Inverse modulo q, bei w=−1 Determinante −2560000. Somit existiert jeweils genau ein glatter analytischer Kurvenkeim mit Parameter r.

(b) w=3. Es bleibt die ganze r=0-Kurve L0: B=1,v=4,u=4−p,A=5p²−20p+16, δ=32−12p. Jede glatte Konik auf L0 wird von (12) punktweise fixiert. Deren Bildklasse im Quotienten ist daher null nach R24 (ungerade Transposition wirkt mit −1 auf CH_1). Um die generischen r≠0-Zweige zu finden, berechnet man

    det ∂f/∂(A,B,u,v,w,r)|L0 =480000(p−1)(3p−8)(p²−12p+16).

Abseits dieser vier Ausnahmewerte ist L0 der einzige lokale Keim. Punkte mit A=0 sind nicht Teil unseres Satzes. Es bleiben p=1, 8/3, 6±2√5.

## 3. Warum die fünf Punkte aus (a) ausschließlich zu reduzierbaren Koniken führen

Dies ist eine geometrische Gegenprüfung gegen den naiven Schluss aus δ=0 nur im Spezialpunkt; ein endlicher Taylor-Test allein könnte nicht beweisen, dass δ identisch null ist.

Mustaţă, Theorem 5.1, beschreibt den relativen Geradenraum der Dwork-Quintik über der affinen eta-Linie als Vereinigung einer glatten Fläche und 375 Geradensektionen, die jeweils in einer Koordinatenhyperfläche liegen. Für die zwei Geraden aus (a) sind S,T unabhängige Koordinaten und D=±(l S+m T) mit l,m≠0. In den ursprünglichen z-Koordinaten verschwindet keine Koordinatenform identisch: z1,z2 sind proportional zu S, z3,z4 enthalten beide einen nichtnull S-Term, z5=−S−T. Daher liegt jede dieser Geraden auf der glatten Fläche, nicht auf den 375 Sektionen. Dies gilt auch für eta=0 und singuläre Quintikfasern, da der Satz den relativen Raum über ganz C behandelt.

Sei τ=(12)(34), V=V_+⊕V_- mit Dimensionen 3,2. In einer Grassmannkarte ist die Bedingung, dass die Projektion einer 2-Ebene (projektiven Geraden) auf V_- Rang ≤1 hat, eine einzige Determinantengleichung. Auf der glatten zweidimensionalen relativen Geradenfläche hat ihr Nullort durch den betrachteten Punkt lokale Dimension mindestens eins (Hauptidealsatz; falls identisch null, sogar zwei). Im offenen Bereich, in dem Projektion auf V_- Rang 1 und Projektion auf V_+ Rang 2 hat, ist die Gerade von τ(L) verschieden, schneidet sie in einem Fixpunkt, und spannt gemeinsam mit ihr eine τ-stabile projektive Ebene auf. Beide Geraden bilden eine reduzierte ebene Konik. Die Ebene und die Konik liegen lokal in den verwendeten ursprünglichen Charts a1 a2 b4≠0. Die Konstruktion ist algebraisch (Span und Vereinigung), liefert nach Normalisierung der Parameter ein Bild im vorzeichenlosen Gleichungsort, und hat endliche Fasern: A,B bestimmen a1,a2 bis auf fünfte Wurzeln, r das Vorzeichen von a3, die Konik höchstens zwei Geraden. Das Bild enthält also einen positiven-dimensionalen reduzierbaren Konikkeim durch den betreffenden Punkt. Der dort eindeutig bestimmte glatte Kurvenkeim aus §2(a) ist deshalb ganz in δ=0 enthalten. Die fünf Fälle sind nicht Grenzen einer generisch glatten r≠0-Konikkurve. Insbesondere wäre es falsch, ihre einfache r-Nullstelle für den gewünschten globalen Galoiswechsel zu benutzen.

## 4. Die vier Ausnahmen von L0

Für p=1 und p=8/3 werden die ersten fünf Gleichungen f0,…,f4 lokal nach A,B,u,v,w aufgelöst. Die 5×5-Minore ist auf L0 10000 p(p²−12p+16), also an beiden Punkten nicht null. Die unabhängigen Variablen sind p,r. Es bleibt eine analytische skalare Restgleichung H(p,r)=0. Sie ist durch r teilbar, denn H(p,0)=0 auf L0. Der Hessian des Restes lässt sich ohne formale Auflösung bestimmen: sei J=Jac(f), λJ=0 mit λ_5=1, und K die beiden Tangentenvektoren der durch die ersten fünf Gleichungen bestimmten Fläche. Dann Hess(H)=K^t(Σ_i λ_i Hess(f_i))K, weil die zweiten Ableitungen der impliziten Auflösung mit λJ verschwinden. Hier sind die Matrizen exakt

    p=1:       [[0,−240],[−240,0]],
    p=8/3:     [[0,90],[90,0]].

H/r hat also in beiden Fällen eine einfache p-Ableitung. Der implizite Funktionensatz ergibt neben L0 genau einen weiteren glatten Kurvenkeim mit Parameter r. Bei p=1 ist dieser explizit A=B=p=1, u=w=3/(1+r), v=4/(1+r), was in sämtlichen sechs Gleichungen exakt eingesetzt wurde. eta^5=1 konstant, also nur eine vertikale Familie auf einer singulären Quintik; kein generischer Konikzweig. Bei p=8/3 ist δ=0 im Spezialpunkt, und beide Geraden erfüllen genau die Voraussetzungen des Arguments §3 (u=4/3,v=4,w=3). Dort liefert die Geradenkorrespondenz einen reduzierbaren positiven-dimensionalen Keim. L0 ist außer am Punkt nicht reduzierbar; also ist der zweite Keim ganz reduzierbar. Auch diese einfache r-Nullstelle ist ungeeignet.

## 5. Echte horizontale Zweige bei p0=6±2√5

Setze m=p²−12p+16. An seinen Nullstellen wird eine andere 5×5-Minore benötigt. Die erste Wahl wie in §4 ist singulär; die korrigierte Wahl löst f0,…,f4 nach A,B,u,v,r auf, mit freien Koordinaten p,w. Inverse exakt in Q[p]/(m) geprüft, daher gültig an beiden komplexen Punkten. Schreibe h=w−3. Der verbleibende Rest H(p,h) ist durch h teilbar, weil der Keim L0=h=0 besteht. Der Tangentialmatrix K (Reihenfolge A,B,u,v,r,p,w) und Resthessian sind

    K=[[10p−20,50p−80],[0,−5/4],[−1,2−p],[0,3],[0,0],[1,0],[0,1]],
    Hess(H)=[[0,9p/4−24],[9p/4−24,5p−60]]  mod m.

Die gemischte Ableitung ist eine Einheit modulo m. Also H/h=0 definiert genau einen zweiten glatten Kurvenzweig, mit Parameter h und p'(0)=−5p0/6. Seine Tangente (in derselben Reihenfolge) ist

    (160/3−100p0/3, −5/4, 2−p0/6, 3, 0, −5p0/6, 1).

Der Koeffizient von h² im abhängigen Variablenvektor, berechnet zunächst mit linearer Vorgabe für p, ist

    (616/9−533p0/12, 1+p0/64, 2p0/3−1/4, 1/12−p0/48, (11−p0)/240).

Die tatsächliche unbekannte zweite Ordnung von p addiert ein Vielfaches der ersten K-Spalte. Deren r-Eintrag ist null, deshalb ist der angegebene r-Koeffizient exakt. Auch eta^5 ist entlang L0 an p0 stationär; der unbekannte p-Koeffizient fällt damit bei der zweiten Ordnung von eta^5 weg. Direktes Einsetzen in p^5−A²B² kontrolliert die behauptete eta^5-Entwicklung unabhängig von der Hessianrechnung. Da p0 weder 11 noch 8 ist, sind beide Koeffizienten von h² nichtnull. Der Zweig ist horizontal und r hat exakt Ordnung zwei. δ(p0)=32−12p0≠0, sodass die Koniken generisch glatt sind. Die Koniken liegen generisch außerhalb der drei einfachen Walcher-Faktoren: in seinem b2=1-Chart sind b1=u/v, b3=w/v; bei p0 ist b3=3/4, aber (w/v)'=−5/16≠0, b1≠3/4, b1≠b3 und 4b1b3≠1. Dies sind Kandidaten des verbleibenden I2-Bereichs, ohne Anspruch auf globale Identifikation seiner irreduziblen Komponenten oder auf Auflösung des vollständigen Resultanten.

Ein nichtverschwindender komplexer Einheitenterm besitzt eine lokale Quadratwurzel. Daher spaltet c²=r lokal auf dem h-Zweig. Die Rückkehr zu a1,a2 durch fünfte Wurzeln von A,B ist hier étale (Einheiten); a3² und r unterscheiden sich um ein Quadrat. Auf jeder Normalisierung nach dem tatsächlichen eta(s)-Basiswechsel multipliziert sich die Bewertung durch den jeweiligen Verzweigungsindex, bleibt also gerade. Auch nach diesem Basiswechsel ist das gefundene lokale Hindernis gegen einen Beweis durch eine einfache Nullstelle unverändert. Damit ist die präzise Behauptung aus der Einleitung bewiesen.

## 6. Einordnung in den Hodge-Ansatz, nächste Aufgabe

R24 hatte die Hoffnung formuliert, den Vorzeichenwechsel der I2-Koniken durch eine ungerade Nullstellenbewertung zu erzwingen. Diese Strategie scheitert im vollständigen endlichen Chart A B≠0, b4≠0: die scheinbar geeigneten einfachen Nullstellen gehören zu reduzierbaren oder vertikalen Zweigen; auf echten horizontalen glatten Zweigen sind die Nullstellen doppelt. Der Ansatz bleibt global offen. Ein überall gerader Divisor allein würde ohnehin noch keinen globalen Quadratnachweis liefern (mögliche nichttriviale étale Doppelüberlagerung, 2-Torsion der Picardgruppe). Nur falls c²=r nach dem konkreten Basiswechsel im jeweiligen Komponentenkörper kein Quadrat ist, folgt aus der dadurch erzwungenen Galoiskonjugation c→−c (Transposition (12)) der verschwindende Chow-Transfer dieser Orbitklasse. Umgekehrt beweist ein Quadrat keine Nichtnullklasse. Dieser konditionale Schritt verwendet lediglich den in R24 hergeleiteten Vorzeichen-Push-pull, keine Hodge-Vermutung. Weder allgemeine Koniken noch alle Flächenzyklen noch Algebraizität/Nichtalgebraizität von v11 sind entschieden.

**Genau nächster Test:** Prüfe den Rand A=0 oder B=0 der vorzeichenlosen Konikkurven mit r=0, einschließlich der dort ausfallenden Normalisierung. Bestimme auf dem saturierten Rest (A B r δ v≠0 im generischen Punkt) die möglichen Puiseux-Bewertungen von r und von eta^5=p^5/(A²B²); entferne vertikale und vollständig reduzible Zweige vor der Galoisentscheidung. Wenn dort keine ungeraden Bewertungen vorkommen, untersuche die Polstellen und b4=0 im nächsten Chart. Nicht erneut bloß den oben vollständig entschiedenen endlichen Bereich testen. Alternative nach Ausschöpfung der Koniken: die R19-Obstruktionskubik oder explizite Flächenkonstruktion.

## 7. Geprüfte Quellen, tatsächliche Prüfungen und Grenzen

- Johannes Walcher, *On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic*, arXiv:1201.6427, Original-HTML https://arxiv.org/html/1201.6427 , §3.5 (3.25)–(3.31), §3.6.3–3.6.5, §5.3. Der Konikansatz und die drei einfachen Faktoren sind bekannt; der Autor behauptet ausdrücklich nicht die Irreduzibilität aller Komponenten. Die lokale Rechnung hier wurde aus dem ursprünglichen Gleichungssystem hergeleitet, nicht aus einer angenommenen globalen Irreduzibilität.
- Anca Mustaţă, *Degree 1 Curves in the Dwork Pencil and the Mirror Quintic*, arXiv:math/0311252, Original-HTML https://arxiv.org/html/math/0311252 , Theorem 5.1: entscheidend die glatte relative Geradenfläche plus 375 Sektionen. Die Anwendung des Rangorts auf ihr ist die eigene geometrische Gegenprüfung. Keine Behauptung, dass das gesamte Geradenschema glatt sei.
- Reproduzierbares Programm `hodge_r25_pruefung.py`, tatsächliche Ausgabe `hodge_r25_prueflauf.txt`. SymPy exakte rationale Polynomrechnung: ursprüngliches Quintikpolynom unabhängig eingesetzt, r=0-Elimination, GGT zum quartischen Polynom und Inverse modulo q, volle Jacobideterminante auf L0, explizite vertikale Familie, drei Resthessianfälle, zweite Ordnung und direkte Substitution in die ersten fünf Gleichungen und p^5−A²B². Abschlusslauf erfolgreich (alle Assertions). Frühere explorative Fehler: Division durch w−3 blendete L0 aus; erste Minorenwahl bei m=0 war singulär. Beides korrigiert und im Endbeweis berücksichtigt. Keine numerische Evidenz als Beweis. Keine separate KI-Agentenfunktion verfügbar; alternative exakte Rechnungen und eigene mathematische Gegenprüfung, keine formale Verifikation/externe Begutachtung. Keine Publikation oder externe Rechenleistung.
