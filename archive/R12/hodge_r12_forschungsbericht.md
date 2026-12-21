# R12 — 4. Dezember 2026: 90 bisher fehlende reine Hodge-Dimensionen durch explizite Flächen

## Ausgangslage und Entscheidung

Die Liste der jüngsten Forschungsstände zeigte keinen neueren R12-Zweig. Wir bearbeiten R11, nächste Frage 3: eine neue geometrische Bauart für die 450 bislang nicht erfassten reinen Dimensionen. Sie ist aussichtsreich, weil eine elementare Identität für drei Quadrate eine tatsächliche flache Familie von Flächen liefert. Der Ausnahme-Pushforward und die Rationalitätskurve bleiben offene Aufgaben; die hier ausgeführte Runde beansprucht keine Entscheidung über beide.

## Satz (eigene Herleitung; kein Anspruch auf erstmalige Entdeckung)

Für alle komplexen ψ mit ψ^6 != 1 sei

X_ψ = {F_ψ=0} in P^5, F_ψ = Σ x_i^6 - 6ψ x_0x_1x_2x_3x_4x_5.

G = {(ζ_i) in μ_6^6 : Π ζ_i=1}/Δμ_6. G-Charaktere werden durch Tupel a in (Z/6)^6 mit Σ a_i=0 modulo gemeinsame Verschiebung beschrieben. Sei W_ψ der rationale Summand von H^4_prim(X_ψ,Q), dessen G-Charaktere durch Permutation und gemeinsame Verschiebung des Musters (0,0,2,2,4,4) entstehen. Dann dim_Q W_ψ=90, W_ψ ist rein vom Typ (2,2), und

    W_ψ ⊂ im(cl: CH^2(X_ψ)⊗Q → H^4(X_ψ,Q)).

Explizit genügen die primitiven Klassen der unten konstruierten (2,2,3)-Flächen, ihre Koordinatenpermutationen und diagonal transformierte Flächen in passend rotierten Familienfasern. Aus dem R08/R09-Trägersatz (hier nicht nochmals bewiesen) folgt kombiniert, dass 810 der 1170 durchgehend reinen primitiven Dimensionen algebraisch erzeugt werden. Der noch nicht erfasste reine Summand hat Rang 360, Muster 001335. Dies ist ein Satz über diese konkrete Familie, nicht über die allgemeine Hodge-Vermutung. Auch die 810 sind keine Obergrenze für alle algebraischen Klassen auf einer Faser.

## 1. Explizite Gleichungen und Flachheit

Schreibe A=x0 x1 x2, B=x3 x4 x5. Für zwei geordnete Dreierblöcke definiere P1=x0²+x1²+x2², P2=x3²+x4²+x5²; Qi sei im jeweiligen Block mit u=x_i²,v=x_j²,w=x_k² das Polynom u²+v²+w²-uv-uw-vw. Die elementare Identität u³+v³+w³-3uvw=(u+v+w)(u²+v²+w²-uv-uw-vw) gibt für t≠0, ψ=(t+t^{-1})/2:

    F_ψ=P1 Q1+P2 Q2+(A-tB)·3(A-t^{-1}B).

Somit liegt Z_t=V(P1,P2,A-tB) auf X_ψ. P1 und P2 sind irreduzible ternäre Quadriken in disjunkten Variablen; V(P1,P2) ist irreduzibel (Produkt irreduzibler affiner Kegel, anschließend projektiviert), dreidimensional. A-tB ist darauf nicht identisch null: wähle beide Blöcke mit nichtnull Produkten und variiere ihre relative Skalierung. Daher ist Z_t ein vollständiger Durchschnitt von Typ (2,2,3), rein zweidimensional, Grad 12. Das Ideal ist eine reguläre homogene Folge und gesättigt (arithmetisch Cohen–Macaulay, Dimension des homogenen Rings 3). Für t≠0 ist Z_t zudem reduziert: auf dem offenen Gebiet mit A,B≠0 ist die Abbildung auf die beiden glatten projektiven Koniken lokal ein G_m-Bündel vor Einsetzen der dritten Gleichung; in relativer Skalierung lautet die dritte Gleichung s³=c≠0. Sie ist dort glatt über der Konikenbasis. Am Rand A=B=0 ist jede nichtnull Dreiergruppe auf einer endlichen Menge von Konikenpunkten (ein Produktfaktor null); der projektive Rand besteht aus Verbindungsgeraden und deren Endpunkten, also Dimension höchstens eins. Jede zweidimensionale Komponente trifft somit das glatte Gebiet. Generische Reduziertheit und CM (keine eingebetteten Primideale) ergeben Reduziertheit. Irreduzibilität von Z_t wird nicht vorausgesetzt.

Auf der Basis B_0={ψ∈C: ψ^6≠1} ist die Gleichung t²−2ψt+1=0 eine étale zweifache Überlagerung: t≠0 und die Diskriminante 4(ψ²−1) ist dort ungleich null. Die Faser-Dimension und der CI-Hilbertpolynom bleiben konstant (Koszulauflösung mit Graden 2,2,3); die projektive Familie ist flach. Alternativ ist das relative Koszulargument eine Flachheitsprüfung über der glatten Kurve. Die Zyklusklasse einer relativen flachen projektiven Familie in einer glatten properen Familie bildet eine lokal konstante Sektion der rationalen Kohomologielokalsysteme. Das gilt auch bei singulären Fasern der Z-Familie und benötigt keine Hodge-Vermutung. Primitiver Anteil β_t=[Z_t]−2h², da ∫_Z h²=12 und ∫_X h⁴=6.

## 2. Exakte primitive Klasse am Fermatpunkt für diesen NEUEN Deformationszweck

Wir verwenden die Fermatfaser nur zur Markierung und zum Nachweis des Rangs von tatsächlich existierenden deformierten Zyklen. Kein Rückgriff auf den Fermat-Hodge-Satz als Algebraizitätstransfer.

Primärquelle: Roberto Villaflor Loyola, *Periods of complete intersection algebraic cycles*, arXiv:1812.03964v5 (30.3.2021), Theoreme 1.1 und 1.2, PDF-Seiten 1–2, https://arxiv.org/pdf/1812.03964. Beide Seiten wurden geöffnet und visuell geprüft. Theorem 1.1 identifiziert den primitiven Anteil eines vollständigen Durchschnitts V(f1,f2,f3) auf einer glatten Sextik mit einem nichtnull skalaren Vielfachen der (2,2)-Residuenklasse der Jacobi-Determinante der geordneten Liste (f1,g1,f2,g2,f3,g3), falls F=Σ f_i g_i. Der Satz setzt nicht die Glattheit von Z voraus (siehe auch den Kommentar nach Theorem 1.2 zur Reduktion auf glatte Z). Die Bedingungen des Satzes wurden oben überprüft; F0 ist glatt.

Am Fermatpunkt ψ=0 wählen wir t=i. Für eine Dreiergruppe (x,y,z) lautet die Determinante der Gradienten von P=x²+y²+z², Q=x⁴+y⁴+z⁴−x²y²−x²z²−y²z² und xyz genau

    D=-12 (x²−y²)(x²−z²)(y²−z²).

Die letzten beiden Zeilen der großen Determinante sind die Gradienten A−iB und 3(A+iB). Durch lineare Zeilenoperationen und Umordnung in zwei Dreierblöcke folgt, bis auf ein Vorzeichen,

    det Jac(P1,Q1,P2,Q2,A−iB,3(A+iB)) = 6i D1 D2.

Jeder Vandermonde-Faktor besteht aus sechs Monomen mit Exponenten einer Permutation von (0,2,4) und Koeffizienten ±1 vor dem Faktor −12. Das Produkt hat daher genau 36 Monome mit Koeffizienten ±864i; sämtliche Exponenten ≤4. Im Fermat-Jacobiring C[x]/(x_i^5) bleiben sie unabhängig und nichtnull. Der Griffiths-Residuenisomorphismus in Grad 12 identifiziert sie mit den jeweiligen eindimensionalen (2,2)-Eigenlinien der vollen Fermat-Diagonalgruppe H=μ_6^6/Δμ_6. Deren Charakter ist a=e+(1,…,1) für das Monom x^e (der Zusatz kommt von der Wirkung auf Ω). Die 36 Eigenlinien haben paarweise verschiedene H-Charaktere. Gruppentheoretische Fourierprojektion über C isoliert jede der 36 Linien aus der H-Bahn von β_i. Unter sämtlichen Koordinatenpermutationen wird die Vereinigung der Monomträger zu ALLEN 6!/(2!2!2!)=90 Permutationen von (0,0,2,2,4,4). Also ist der komplexe Spann der entsprechenden primitiven algebraischen Zyklen exakt der 90-dimensionale Raum der angegebenen Eigenlinien.

Zusatzkontrolle aus Schnittrechnung: Z_t ist lci in X_ψ, denn die g_i können nicht alle zusammen mit den f_i verschwinden, sonst wäre X_ψ dort singulär. Das Normalbündel ist der Kern von O_Z(2)^2⊕O_Z(3) → O_Z(6), also c_2=10h². Selbstschnitt [Z_t]²=120 und β_t²=96. Dies prüft die Nichttrivialität unabhängig von der Residuenrechnung, bestimmt aber allein nicht den Rang 90.

## 3. Rationale G-Summanden und Transport für alle glatten Parameter

Bei Beschränkung von H auf G werden Tupel a modulo gemeinsame Verschiebung identifiziert. Für jede Permutation des Musters 002244 sind genau drei Verschiebungen zulässig (alle a_i ≠0), nämlich jene mit Einträgen 1,3,5, jeweils zweimal. Ihre Summe ist 18, also Hodge-Typ (2,2) im Gewicht 4. Es gibt 90/3=30 G-Charaktere mit Rang 3. Die Menge ist stabil unter Galois auf Q(μ6) (Einheiten ±1), daher definiert sie einen rationalen direkten Summanden W. G wirkt auf der ganzen Dworkfamilie; die Projektoren kommutieren mit Paralleltransport. Rang und Hodgezahlen des Summanden sind konstant. Insbesondere W ist rein (2,2) für alle glatten ψ. Der komplexe Spann im vorherigen Abschnitt ist W_0⊗C. Da die beteiligten Zyklusklassen rational sind, ist ihr rationaler Spann W_0 (Dimension per Skalarerweiterung).

Wichtige Korrektur gegen einen möglichen Fehlschluss: Die volle Diagonalgruppe H ist NICHT auf jeder X_ψ eine Automorphismengruppe. Stattdessen sei d=(d_i) mit d_i^6=1 und ε=Π d_i. Dann gilt F_ψ(d x)=F_{εψ}(x). Folglich sendet d eine Fläche auf X_{εψ} nach X_ψ. Koordinatenpermutationen sind ohnehin Automorphismen jeder Faser. Wähle zu beliebigem ψ∈B_0 einen Weg von 0 nach ψ; entlang des mit ε rotierten Weges existiert für jede Diagonaltransformation die eindeutige Fortsetzung des Zweigs t(0)=i. Für jede Diagonaltransformation und jede Permutation erhalten wir damit über dem ursprünglichen Weg eine Familie der tatsächlichen algebraischen Flächen d·π·Z_{t(εψ)} in X_ψ. Ihr jeweiliger primitiver Betti-Kohomologieabschnitt ist der Paralleltransport der entsprechenden rationalen Klasse am Fermatpunkt. Alle 90 unabhängigen Richtungen bleiben unabhängig und im selben G-Summanden W, weil der Paralleltransport ein Isomorphismus ist und die Projektion auf W flach ist. Somit W_ψ ist rational durch algebraische Klassen erzeugt, für JEDES ψ mit ψ^6≠1. Keine Anwendung der variationalen Hodge-Vermutung, nur Transport tatsächlich existierender Zyklusfamilien.

## 4. Ausgeführte exakte Prüfungen

- hodge_r12_pruefung.py (SymPy): Polynomidentität symbolisch mit t, beide 3×3-Determinanten, volle 6×6-Determinante am Fermatpunkt durch explizite Permutationssumme, exakter Monomträger und Koeffizienten, vollständige Fermat-G-Charakterzählung und Hodge-Typen, unabhängige Chernklassenkontrolle. Ausgabe hodge_r12_ausgabe.txt; Exitcode 0.
- hodge_r12_rangkontrolle.py (nur Python-Standardbibliothek): unabhängige Implementierung der normalisierten Vandermonde-Polynome aus Permutationszeichen; tatsächliche Gaußelimination einer Orbitmatrix über F_13, mit ζ6=4. Rang exakt 90 nach 1221 Orbitzeilen; 90 Pivotzeugen protokolliert in hodge_r12_rangkontrolle.txt. Modulare Reduktion der ganzzahligen cyclotomischen Koeffizienten ist wohldefiniert; der nichtnull Minor modulo 13 liefert auch eine untere Schranke über C. Der allgemeine Transportbeweis ist analytisch/topologisch, nicht bloß eine endliche Rechnung.
- Vollständige Charakterzählung ergibt erneut 001245: 360×1, 001344: 180×2, 001335: 180×2, 002244: 30×3. Gesamtrang 1170. Diese Rechnung ist keine Wiederholung des Fermat-Hodge-Satzes, sondern kontrolliert die Zuordnung der neuen deformationsfähigen Zyklen.
- Separate KI-Prüfagenten waren in der aktuellen Werkzeugschnittstelle nicht aufrufbar. Die zweite Programmkontrolle ist keine unabhängige KI-Begutachtung. Keine formale Verifikation durch Lean, kein externes Peer Review, keine Neuheitsbehauptung.

## 5. Grenzen und genau nächster Test

Die anderen 360 reinen Richtungen mit Muster 001335 bleiben durch diese Konstruktion unerreicht; dies beweist nicht ihre Nichtalgebraizität. Der Beweis bestimmt weder den Ausnahme-Pushforward der acht Defektrichtungen aus R11 noch einen rationalen Punkt der Periodenkurve. Auch ein vollständiger Beweis für alle 1170 reinen Richtungen würde die variablen Teile von H⁴ und die allgemeine HC nicht entscheiden.

Nächster konkreter geometrischer Test: Suche nach einer zweiten deformationsfähigen CI-Familie für das Muster 001335. Ein überprüfbarer erster Ansatz sind quadratische Gleichungen P1=x0²−q, P2=x1²−r mit q,r Linearkombinationen der vier Quadrate x2²,…,x5². Setze u=x2x3, v=x4x5, und untersuche die exakte Identität

    q³+r³+Σ_{j=2}^5 x_j^6 = 3q u²+3r v².

Löse das endliche Koeffizientensystem für q,r, zunächst bis auf Permutation und Skalierung; untersuche danach gezielt allgemeinere Produkte P3=(x0 U+x1 V), Q3=(x0 H+x1 K) mit quadratischen U,V,H,K und Bedingung UK+VH=−6ψ x2x3x4x5. Es müssen echte CI-Flächen und ein nichtverschwindender Zielcharakter der Jacobi-Determinante bei ψ=0 nachgewiesen werden. Für Muster 001335 sind die zulässigen Fermat-Exponenten e unter Permutation (0,1,1,2,4,4) und (0,0,2,3,3,4); insbesondere unterscheiden sie sich von den ausschließlich geraden Exponenten der R12-Flächen. Ein positiver Test muss beide Rangrichtungen im jeweiligen G-Charakter durch tatsächlich deformierte Zyklen erzeugen oder den exakten Teilrang angeben. Ein negatives Ergebnis der eingeschränkten Identität ist kein Ausschluss anderer Flächen.
