# R13 — Der gesamte reine Rang-1170-Teil der Dwork-Sextik ist algebraisch erzeugt

Manueller Forschungsabschluss, 4. Dezember 2026. Fortsetzung der Arbeiten zur allgemeinen rationalen Hodge-Vermutung. Die automatische R12 wurde während dieser manuellen Arbeit abgeschlossen und anschließend vollständig abgeglichen. Die historischen Arbeitsdateien dieser Runde behalten teilweise den Präfix `r12_`; der vorliegende Abschluss heißt **R13**.

## 0. Ergebnis und genaue Reichweite

**In der nachfolgend ausgearbeiteten und intern unabhängig geprüften Herleitung ist der bisher offene Rest des durchgehend reinen primitiven (2,2)-Summanden der Dwork-Sextik geschlossen.** Zwei konkrete Familien algebraischer Flächen liefern die fehlenden 90 und 360 Dimensionen. Mit dem früheren Rang 720 ergibt das den vollständigen Rang 1170 dieses Summanden.

Die allgemeine rationale Hodge-Vermutung ist durch diese Arbeit **weder bewiesen noch widerlegt**. Auch für die untersuchte Dworkfamilie sind zusätzliche rationale Hodgeklassen in den variierenden Charakterblöcken nicht allgemein erledigt. Die 1170 sind keine Obergrenze für die Zahl algebraischer Klassen einer Faser und kein Fortschrittsprozentsatz zur allgemeinen Vermutung. Das Clay Mathematics Institute führt die allgemeine Vermutung weiterhin als ungelöst [Q1].

Der Status ist ein ausgeschriebener mathematischer Teilbeweis mit exakten symbolischen und endlichen Rangprüfungen, unabhängigen KI-Gegenprüfungen sowie nachgelesenen Primärsätzen. Es gibt keine formale Verifikation durch einen Beweisassistenten, kein externes Peer Review und keinen Anspruch auf erstmalige Entdeckung dieser Konstruktionen.

| Rationaler Musterblock | Komplexe G-Charaktere | Rang je Charakter | Gesamtrang | Algebraizitätsnachweis |
|---|---:|---:|---:|---|
| 001245 | 360 | 1 | 360 | R08/R09; Fermatpunkt zusätzlich unten |
| 001344 | 180 | 2 | 360 | R08/R09; Fermatpunkt zusätzlich unten |
| 002244 | 30 | 3 | 90 | Erste (2,2,3)-Familie; automatische R12 und unabhängige manuelle Herleitung |
| 001335 | 180 | 2 | 360 | Zweite (2,2,3)-Familie; manueller Abschluss R13 |
| **Summe** | **750** | | **1170** | **Vollständig algebraisch auf jeder glatten Faser** |

Zusätzlich wurden die Rang-fünf-Periodenfrage und die Spin-Struktur weiter eingegrenzt. Auf dem reellen Segment 0<ψ<1 hat jede feste rationale Klasse höchstens einen Hodgepunkt. Die exakte Rationalitätskurve ist strikt konvex; ihre zweite Koordinate ist eine Bijektion auf (−∞,−1). In der ausdrücklich markierten rationalen Basis sind alle primitiven ganzzahligen Koordinatenvektoren der Höhe höchstens 22 ausgeschlossen. Die Existenz eines rationalen Punktes auf dieser Kurve bleibt offen.

## 1. Familie, rationaler Zielraum und bisherige 720 Dimensionen

Wir arbeiten mit

\[
F_\psi=\sum_{j=0}^{5}x_j^6-6\psi\prod_{j=0}^{5}x_j,
\qquad X_\psi=V(F_\psi)\subset\mathbf P^5,
\qquad B=\mathbf A^1_\mathbf C\setminus\mu_6.
\]

Alle Parameter in diesem Bericht sind endlich. Die Faser ist genau für ψ⁶≠1 glatt. Sei h die Hyperflächenklasse. Die primitive vierte Kohomologie hat Rang 2605 und Hodgezahlen (1,426,1751,426,1).

Auf der gesamten Familie wirkt

\[
G=\{(\epsilon_0,\ldots,\epsilon_5)\in\mu_6^6:
\epsilon_0\cdots\epsilon_5=1\}/\mu_6.
\]

Am Fermatpunkt ψ=0 wirkt außerdem H=μ₆⁶/μ₆. Die primitiven Fermatlinien sind durch a∈{1,…,5}⁶ mit Σaᵢ≡0 mod 6 bezeichnet. Eine Linie ist vom Typ (2,2) genau dann, wenn Σaᵢ=18. Bei der Einschränkung von H auf G werden Tupel identifiziert, die sich um eine gemeinsame Konstante modulo sechs unterscheiden.

Die vollständige Enumeration ergibt 1296 G-Charaktere mit Rangsumme 2605. Genau 750 besitzen ausschließlich Fermatlifts mit Summe 18. Sie bilden die vier Muster der Tabelle. Da G auf der ganzen glatten Familie wirkt, sind die Eigenprojektoren flach und ihre Hodgezahlen konstant. Die Summe dieser Eigenräume ist deshalb durchgehend vom Typ (2,2). Die vier Mustermengen sind unter Inversion stabil; ihre Summenprojektoren liegen in Q[G]. Wir erhalten somit rationale Unterlokalsysteme und ihren direkten Summanden

\[
W_{\mathrm{pur}}=
W_{001245}\oplus W_{001344}\oplus W_{002244}\oplus W_{001335},
\qquad\operatorname{rk}W_{\mathrm{pur}}=1170.
\]

Der Gesamtcheck `hodge_r13_gesamtpruefung.py` enumeriert alle 2605 Fermatlifts erneut und prüft diese vier Blöcke einschließlich ihrer Galoisstabilität.

### 1.1 Verwendeter R08/R09-Satz

Für ψ≠0, ψ⁶≠1 erzeugen die Flächenklassen auf den besonderen binomialen Hyperflächenschnitten xᵢ=λxⱼ genau die ersten beiden primitiven Musterblöcke, zusammen Rang 720. Die besonderen Parameter erfüllen

\[
(1+\lambda^6)^2=4\psi^6\lambda^6.
\]

Der frühere Beweis benutzt die zwölf Defektcharaktere der 216 Knoten eines solchen Schnitts, die äquivariante Leray- und Lokalisierungssequenz des aufgelösten Büschels und einen gesonderten Ausschluss der Randfasern. Für jedes Koordinatenpaar erhält man Rang 120; über alle 15 Paare zusammen entstehen genau 720 verschiedene primitive Dimensionen. Der rationale Abstieg erfolgt über Bilder algebraischer Pushforwards. Die vollständige geprüfte Herleitung liegt in `hodge_r09_forschungsbericht.md`, §2, und `hodge_auto_abgleich/hodge_r08_buendelbeweis.md`; beide sind im Archiv enthalten. Einzelgleichungen aller dabei auftretenden Weildivisoren wurden dort nicht konstruiert. Für diese alten 720 wird daher ein geometrischer Existenzbeweis verwendet.

### 1.2 Separate Schließung des Fermatpunkts

Der R08-Satz schließt ψ=0 ausdrücklich aus. Diese Stelle wird hier nicht stillschweigend übergangen. Die gültigen Fermatlifts der beiden alten Muster sind, bis auf Permutation,

\[
(1,2,3,3,4,5),\quad(1,1,2,4,5,5),\quad(1,2,2,4,4,5).
\]

Jedes Tupel lässt sich in drei Paare mit Summe sechs zerlegen. Für ein solches Paar setze f=x−ρy mit ρ⁶=−1 und

\[
g=\sum_{k=0}^{5}\rho^k x^{5-k}y^k,
\qquad x^6+y^6=fg.
\]

Dann gilt exakt

\[
\det\operatorname{Jac}(f,g)
=6\sum_{k=0}^{4}\rho^{k+1}x^{4-k}y^k.
\]

Alle Koeffizienten sind nicht null. Drei solche lineare Gleichungen definieren eine Ebene auf X₀. Der Produktdeterminant trifft jede Fermatlinie mit der gewählten Paarung. Die volle Fermatdiagonalgruppe H trennt diese Linien durch Fourierprojektion. Die Summe der beiden gewünschten G-Muster ist rational, und ihr Projektor in Q[G] erhält Algebraizität. Der rationale Spann der entsprechend projizierten Ebenenklassen enthält deshalb die ganzen alten 720 Dimensionen auf X₀. Die Charakterpaare und die Determinantenidentität werden im Gesamtcheck geprüft. Ein allgemeiner Fermat-Hodge-Satz wird für diesen Schritt nicht vorausgesetzt.

## 2. Erste neue Flächenfamilie: Rang 90

Wähle die Dreierblöcke I={0,2,4}, J={1,3,5}. Schreibe

\[
Q_I=\sum_{i\in I}x_i^2,\quad
R_I=\sum_{i\in I}x_i^4-\sum_{i<j,\ i,j\in I}x_i^2x_j^2,
\quad A=\prod_{i\in I}x_i,
\]

und entsprechend Qⱼ,Rⱼ,B für den zweiten Block. Die Identität für drei Kuben liefert, sobald κ+κ⁻¹=2ψ,

\[
\boxed{F_\psi=Q_I R_I+Q_J R_J+
3(A-\kappa B)(A-\kappa^{-1}B).}
\tag{2.1}
\]

Damit ist

\[
S_{\psi,\kappa}=V(Q_I,Q_J,A-\kappa B)
\subset X_\psi
\tag{2.2}
\]

ein vollständiger Schnitt vom Typ (2,2,3). Das Parametercover κ²−2ψκ+1=0 ist endlich étale auf B, denn seine Verzweigungspunkte ±1 sind dort entfernt; κ ist nie null. Beide Quadriken sind glatte Kegelschnitte in disjunkten Dreiergruppen. Ihr gemeinsamer Ring ist integral. Die dritte Gleichung ist darin nicht null, also ein Nichtnullteiler. Die Folge ist auf jeder Faser regulär, und die relative Familie ist flach. Die geometrischen Einzelheiten stehen in `r12_quadratic_pushforward.md`.

Die Fläche hat Grad zwölf, also primitive Klasse

\[
\gamma_{\psi,\kappa}=[S_{\psi,\kappa}]-2h^2.
\]

### 2.1 Fermatklasse und erster Rang

Für einen vollständigen Schnitt V(f₁,f₂,f₃) auf einer glatten Sextik mit F=Σfᵢgᵢ ist seine primitive Klasse ein fester nichtnull skalarer Faktor mal die (2,2)-Residuenklasse von det Jac(f₁,g₁,f₂,g₂,f₃,g₃). Das ist Villaflor Loyolas Theorem 1.1 [Q2]. Der Träger des Zyklus muss dabei nicht glatt sein.

Bei ψ=0, κ=i ergibt der direkt berechnete 6×6-Determinant

\[
-864i\,
\prod_{i<j\in I}(x_j^2-x_i^2)
\prod_{i<j\in J}(x_j^2-x_i^2).
\tag{2.3}
\]

Er besitzt 36 Monome mit nichtnull Koeffizienten; alle Exponenten sind höchstens vier. Im Fermat-Jacobiring C[x₀,…,x₅]/(x₀⁵,…,x₅⁵) überleben sie daher. Die zehn ungeordneten Zerlegungen der sechs Koordinaten in zwei Dreierblöcke treffen zusammen alle 90 Permutationen von (0,0,2,2,4,4). Diese Monome verteilen sich auf 30 G-Charakterräume mit je drei Fermatlinien.

**Nur die fasererhaltenden G- und S₆-Translate einer einzigen Familie ergeben hier Rang 30.** Der Sprung auf 90 benötigt die folgende zusätzliche geometrische Konstruktion.

### 2.2 Die erforderlichen Parameterdrehungen

Für g=diag(ε₀,…,ε₅)∈H und η=Πεᵢ gilt

\[
F_\psi(gx)=F_{\eta\psi}(x).
\]

Man konstruiert S daher zunächst auf X_{ηψ} mit κ+κ⁻¹=2ηψ und bildet anschließend mit g nach Xψ ab. Das ist eine tatsächliche Flächenfamilie auf dem gewünschten Ziel; H wird nicht fälschlich als Automorphismengruppe einer allgemeinen einzelnen Faser verwendet.

Am Fermatpunkt liefern diese Familien die volle H-Bahn von (2.3). Die H-Charaktere trennen alle 90 Linien. Da die Ausgangsklassen tatsächliche rationale Betti-Klassen sind, hat ihr rationaler Spann denselben Rang wie seine Komplexifizierung, also 90. Der flache Transport aus §4 überträgt diesen Rang auf jede glatte Faser.

Der unabhängige Audit zeigt konkreter: Es genügen drei Familien über ζʲψ, j=0,1,2, wobei ζ eine primitive sechste Einheitswurzel ist. Der gemeinsame Cover

\[
s_j^2=\zeta^{2j}\psi^2-1
\]

hat Grad acht und Gruppe (Z/2)³. Jede der drei Gruppen von Zyklen erzeugt einen rationalen Rang-30-Raum. Die drei Räume sind unabhängig. Aus

\[
[S_{\kappa}]+[S_{\kappa^{-1}}]=4h^2
\]

folgt, dass der jeweilige Wurzelaustausch auf dem primitiven Anteil das Vorzeichen wechselt. Das Monodromiebild auf W₀₀₂₂₄₄ ist exakt (Z/2)³; die drei Rang-30-Summanden sind orthogonal.

### 2.3 Konkretes Rangzertifikat

`hodge_r13_zykluspruefung.py` erzeugt 90 tatsächliche, gegebenenfalls mit einem globalen Vorzeichen versehene Zyklusklassen samt Koordinatenpermutationen und Diagonalexponenten. Nach Entfernung eines gemeinsamen nichtnull Faktors liegen die Koeffizienten in Z[ζ]. Reduktion bei ζ↦3 modulo sieben ergibt eine 90×90-Matrix mit

\[
\det M_{90}\equiv1\pmod7.
\]

Ein nichtnull Minor nach wohldefinierter Ringreduktion kann in Charakteristik null nicht verschwinden. Das ist ein exakter Rangnachweis, keine numerische Toleranzentscheidung. Das Zertifikat enthält die vollständige Matrix, die 90 geometrischen Zeugen und die Prüfsumme des erzeugenden Programms.

## 3. Zweite neue Flächenfamilie: der fehlende Rang 360

Setze τ=i√3 und wähle eine Wurzel von

\[
\boxed{c^3-3\psi^2c-2=0.}
\tag{3.1}
\]

Definiere R=x₁x₂, U=x₁³+x₂³, T=x₀x₁x₂, V=x₃x₄x₅ sowie

\[
\begin{aligned}
q_0&=x_0^2-cR,&
g_0&=x_0^4+cx_0^2R+(c^2-3\psi^2)R^2,\\
q_1&=x_3^2+x_4^2+x_5^2,&
g_1&=\sum_{j=3}^5x_j^4-\sum_{3\le i<j\le5}x_i^2x_j^2,\\
q_2&=U+\tau(V-\psi T),&
g_2&=U-\tau(V-\psi T).
\end{aligned}
\]

Die direkte Polynomrechnung ergibt ohne vorherige Parameterannahme

\[
\boxed{F_\psi-q_0g_0-q_1g_1-q_2g_2
=(c^3-3\psi^2c-2)R^3.}
\tag{3.2}
\]

Auf dem Cover (3.1) definiert folglich

\[
\boxed{Z_{\psi,c}=V(q_0,q_1,q_2)\subset X_\psi}
\tag{3.3}
\]

eine explizite algebraische Fläche. Die Diskriminante von (3.1) ist 108(ψ⁶−1), und c ist nie null. Der Cover ist endlich étale vom Grad drei auf der gesamten glatten Basis B.

Die beiden Quadriken sind geometrisch integral. Ihr gemeinsamer Ring ist integral; q₂ ist darin nicht null, beispielsweise am Punkt [0:1:0:0:0:0]. Die drei Gleichungen bilden deshalb auf jeder Faser eine reguläre Folge. Jede Fläche ist ein reiner vollständiger Schnitt vom Typ (2,2,3), Grad zwölf, und besitzt die primitive rationale algebraische Klasse γ_{ψ,c}=[Z_{ψ,c}]−2h².

### 3.1 Fermatdeterminant und zwei unabhängige Wurzeln

Am Fermatpunkt ist c³=2. Die vollständige Jacobi-Determinante lautet in der Reihenfolge (q₀,g₀,q₁,g₁,q₂,g₂)

\[
432\tau c\,x_0(x_0^2+cx_1x_2)(x_1^3-x_2^3)
\prod_{3\le i<j\le5}(x_j^2-x_i^2).
\tag{3.4}
\]

Ein umgekehrt angeordneter Vandermonde hat das entsprechende Gesamtvorzeichen. Die Rechnung wurde sowohl durch den vollen 6×6-Determinanten als auch unabhängig durch zwei 3×3-Determinanten geprüft.

Die 24 Monome überleben alle im Fermat-Jacobiring. Sie liegen ausschließlich im Muster 001335. Sie treffen zwölf G-Charaktere mit je zwei Fermatlinien. In jedem Paar ist der Koeffizientenvektor, bis auf einen nichtnull gemeinsamen Faktor und feste Vorzeichen, (c,−c²).

Für ω³=1, ω≠1 sind c und ωc zwei tatsächlich vorhandene Wurzeln von c³=2. Der entsprechende Zweierdeterminant ist

\[
\det\begin{pmatrix}c&\omega c\\-c^2&-\omega^2c^2\end{pmatrix}
=-c^3(\omega^2-\omega)\ne0.
\tag{3.5}
\]

Die G-Orbits isolieren die Charakterpaare; die Koordinatenpermutationen treffen alle 180 G-Charaktere des Musters. Es ergeben sich insgesamt 180·2=360 unabhängige Dimensionen. Ein einzelner c-Zweig hätte nur Rang 180. Für diesen zweiten Beweis sind keine Parameterdrehungen erforderlich: G⋊S₆ wirkt auf jeder festen Faser, und zwei Wurzelzweige derselben Familie liefern den vollen Rang.

Wieder werden komplexe Charakterprojektoren nur zur Berechnung der Dimension benutzt. Alle tatsächlichen Erzeuger sind geometrische, rationale Betti-Klassen. Der komplexe Rang ist daher der rationale Rang. Auf einem gemeinsamen endlichen étalen Cover lassen sich die beiden Zweige fortsetzen; §4 macht den Schluss für jede Faser gültig.

### 3.2 Konkretes 360×360-Zertifikat

`hodge_r13_rest360_pruefung.py` speichert 360 tatsächliche Zykluszeugen aus 60 Koordinatenanordnungen, fasererhaltenden G-Elementen und zwei c-Zweigen. Die Koeffizienten liegen nach Entfernung eines gemeinsamen Faktors in

\[
\mathbf Z[c,\zeta]/(c^3-2,\zeta^2-\zeta+1).
\]

Die Reduktion c↦4, ζ↦6 modulo 31 respektiert beide Relationen. Für die vollständige Matrix gilt

\[
\det M_{360}\equiv1\pmod{31}.
\]

Damit ist auch dieser Rang in Charakteristik null zertifiziert. Die Auswahl der Zeugen verwendet einen festen Zufallsstartwert; die anschließend gespeicherte Matrix und ihr nichtnull Determinant sind ein vollständig deterministisch nachprüfbarer Beweiszeuge. Die Gültigkeit hängt nicht von einer statistischen Erfolgswahrscheinlichkeit ab.

## 4. Die entscheidende Brücke: gültig auf allen glatten Fasern

Eine Klassenrechnung allein am Fermatpunkt würde für den behaupteten Familiensatz nicht genügen. Hier existieren die Zyklen selbst über den angegebenen Parametercovern.

### 4.1 Relative Flatheit

Für die zweite Familie lässt sie sich elementar über einem lokalen diskreten Bewertungsring A der glatten Basiskurve prüfen. Der Ring

\[
A[x_0,\ldots,x_5]/(q_0,q_1)
\]

ist frei über A[x₁,x₂,x₄,x₅], mit Basis 1,x₀,x₃,x₀x₃, da beide Quadriken monisch in x₀² beziehungsweise x₃² sind. Ist t ein Basisparameter und tr=q₂s, so ergibt die Reduktion modulo t wegen des integralen Faserrings und des nichtnull Elements q₂, dass s=ts₁. Die Torsionsfreiheit des ersten Quotienten liefert r=q₂s₁. Der endgültige Quotient hat somit keine t-Torsion und ist über A flach. Das gleiche faserweise reguläre-Folge-Kriterium gilt für die erste Familie.

Die zweite Familie ist sogar auf jeder Faser integral. Außerhalb der beiden Endkegelschnitte ist deren Join ein G_m-Bündel über C₀×C₁. Dort lautet die Flächengleichung r³H(p)+τV(q)=0. Die Funktion V hat sechs einfache Nullstellen auf C₁, also ist −τV/H im Funktionenkörper kein Kubus. Die kubische Gleichung ist irreduzibel. Randteile haben höchstens Dimension eins; die reine Cohen–Macaulay-Eigenschaft schließt zusätzliche Flächenkomponenten oder eingebettete Reste aus. Details stehen in `r12_ci223_rest360_geometry.md`.

### 4.2 Zyklusklassenlemma

Sei p:𝓧→C glatt und projektiv über einer glatten komplexen Kurve, und sei 𝓢⊂𝓧 eine flache Familie reiner Kodimension r. Dann bilden [𝓢_c] flache integrale Abschnitte von R²ʳp_*Z.

**Beweis.** Der glatte totale Raum 𝓧 besitzt Poincaré-Dualität zur Borel–Moore-Homologie. Der Fundamentalzyklus von 𝓢 definiert daher eine globale Klasse β∈H²ʳ(𝓧,Z). Für die reguläre Fasereinbettung i_c liefert Flatheit den Gysin-Schnitt i_c^![𝓢]=[𝓢_c], mit den schematischen Vielfachheiten. Die Verträglichkeit der Zyklusklasse mit diesem Schnitt ergibt i_c^*β=[𝓢_c]. Diese Verträglichkeit ist Fulton, Lemma 19.1.3 und Theorem 19.2, beziehungsweise Corollary 19.2(b) [Q3]. Über einer kleinen kontrahierbaren analytischen Umgebung ist die glatte eigentliche Familie differentiell trivial. Die Einschränkungen derselben globalen Klasse stimmen unter diesem Paralleltransport überein. Das beweist das Lemma.

Die Voraussetzungen sind für beide konstruierten Familien erfüllt. Die am Fermatpunkt unabhängigen Klassen bleiben auf einer gemeinsamen Zusammenhangskomponente des endlichen étalen Covers unabhängig. Eine solche nichtleere Komponente ist über der zusammenhängenden Basis B surjektiv. Deshalb erhält **jede** glatte Faser den nachgewiesenen Rang. Es wird keine variationale Hodge-Vermutung vorausgesetzt.

### 4.3 Zusätzliche Flächensingularitäten sind berücksichtigt

Auf der ersten Konik der zweiten Familie kann man x₀=√c·st, x₁=s², x₂=t² setzen. Der relevante kubische Schnitt wird

\[
s^6-\tau\psi\sqrt c\,s^3t^3+t^6.
\]

Seine Diskriminante als Polynom in s³/t³ ist −(c³+2). Sie verschwindet auf bestimmten Zweigen bei ψ⁶=32/27. Diese Parameter liegen auf der glatten Dworkbasis; die Trägerflächen erhalten dort schwerere Singularitäten. Eine unverändert glatte simultane Auflösung wurde deshalb nicht angenommen. Das Flatheits-/Gysinlemma bleibt dort gültig, ebenso der gesamte Rangnachweis.

### 4.4 Gemeinsame Überdeckung korrekt behandeln

Die Covers des 90er- und des 360er-Blocks sind nicht unabhängig. Es gilt

\[
\prod_{j=0}^{2}(\zeta^{2j}\psi^2-1)=\psi^6-1.
\]

Der 8er-Cover und der S₃-Galoiscover teilen somit das quadratische Diskriminantencover. Eine gemeinsame Zusammenhangskomponente hat Grad 24, nicht 48. Für den Beweis genügt ihre Endlichkeit, Étaleness und Surjektivität. Der Gesamtcheck verifiziert die angegebene Produktidentität. Für den alten 720er-Satz wird keine zusätzliche gemeinsame 24er-Überdeckung behauptet.

## 5. Schnittzahlen und genaue Monodromie der zweiten Familie

Für jede der neuen Flächen S ist die Einbettung S⊂Xψ regulär von Kodimension zwei. Wären alle drei Koeffizienten gᵢ einer Zerlegung F=Σqᵢgᵢ gleichzeitig null auf S, wäre dF dort null; dies widerspräche der Glattheit von Xψ. Lokal kann deshalb einer der drei Umgebungs-Erzeuger durch F ersetzt werden. Die Normalbündelsequenz gibt

\[
c(N_{S/X})=\frac{(1+2h)^2(1+3h)}{1+6h}
=1+h+10h^2+\cdots.
\]

Somit sind, auch bei singulärem S,

\[
[S]^2=10\deg S=120,\qquad
([S]-2h^2)^2=96.
\tag{5.1}
\]

Für die drei c-Wurzeln c₁,c₂,c₃ hängt q₂ nicht von c ab. Die Vieta-Beziehungen liefern die stärkere gemeinsame Identität

\[
F_\psi=q_1g_1+q_2g_2+
\prod_{j=1}^{3}(x_0^2-c_jx_1x_2).
\]

Der Schnitt Xψ∩V(q₁,q₂) zerfällt als Zyklus in die drei integralen Flächen, jeweils mit Vielfachheit eins. Verschiedene Faktoren teilen keine Flächenkomponente. Daher

\[
\sum_{j=1}^{3}[Z_{\psi,c_j}]=6h^2,
\qquad \gamma_1+\gamma_2+\gamma_3=0.
\tag{5.2}
\]

Der kubische Cover hat Monodromie S₃: Eine rationale Wurzel über C(ψ) müsste wegen der Monizität ein Polynom vom Grad höchstens eins sein; Koeffizientenvergleich zeigt, dass keines existiert. Die Diskriminante 108(ψ⁶−1) ist wegen ihrer einfachen Nullstellen kein Quadrat. Ein irreduzibles kubisches Polynom mit nichtquadratischer Diskriminante hat Galoisgruppe S₃.

Die Monodromie permutiert die tatsächlich flachen Klassen γᵢ und erhält ihre Paarung. Alle Kreuzschnitte sind also gleich. Aus (5.1) und (5.2) folgt

\[
\gamma_i\cdot\gamma_j=-48\quad(i\ne j),
\qquad
\operatorname{Gram}(\gamma_1,\gamma_2)=
\begin{pmatrix}96&-48\\-48&96\end{pmatrix},
\qquad\det=6912.
\]

Das liefert einen vom großen Residuenrang unabhängigen geometrischen Nachweis von zwei rationalen Richtungen pro fester Koordinatenkonstruktion.

Die global definierten G- und S₆-Automorphismen kommutieren mit dem Paralleltransport. Jeder Orbitoperator liefert deshalb einen Quotienten der dreidimensionalen Permutationsdarstellung mit Summenrelation null. Der ganze Rang-360-Raum ist ein Quotient einer Summe rationaler S₃-Standarddarstellungen. Halbeinfachheit und der geprüfte Rang ergeben

\[
\boxed{W_{001335}\simeq\mathrm{Std}_{S_3}^{\oplus180}.}
\]

Es gibt keinen zusätzlichen Monodromietwist auf einem Multiplizitätsraum: Der Kern der Wurzelpermutation fixiert sämtliche geometrischen Erzeuger. Die Standarddarstellung ist treu; das Monodromiebild ist genau S₃.

Damit sind alle vier Blöcke aus §1 auf jeder glatten Faser algebraisch. Das ist der behauptete Rang-1170-Satz.

## 6. Neue globale Einschränkung im variierenden Rang-fünf-System

Dieser Abschnitt betrifft einen anderen, nicht durchgehend reinen Summanden. Sei V der primitive G-invariante Raum vom Rang fünf. Die früher geometrisch markierte rationale Basis ist (α,β₀,β₁,β₂,β₃). Auf I=(0,1) reduziert R11 jede mögliche rationale Hodgeklasse zwingend auf span_Q(α,β₀,β₃). In einer gemeinsamen festen Periodennormierung seien P,B,N die reellen Perioden dieser drei Klassen, mit P=f₂>0 und N(ψ)=B(−ψ).

Die vollständige neue Herleitung einschließlich aller Endpunktschranken steht in `r12_perioden_rationalitaet.md`; die abschließende Gegenprüfung liegt in `r12_perioden_abschlussaudit.md`. Hier werden die entscheidenden Schritte wiedergegeben.

### 6.1 Positiver dritter Wronskian und globale Eindeutigkeit

R09/R11 liefern W₂=PB′−P′B>0. Außerdem ist eine reelle flache Klasse genau dann Hodge, wenn ihre Periode und deren erste Ableitung verschwinden. Am Hodgepunkt einer nichtnull Klasse verschwindet die zweite Ableitung nicht: Die mittlere Higgsabbildung ist durch das in R05 geprüfte nichtnull Jacobi-Ringelement M² repräsentiert, und die eindimensionale mittlere Hodge-Linie hat nichtdegenerierte Paarung.

Wäre

\[
W_3=\det\begin{pmatrix}P&B&N\\P'&B'&N'\\P''&B''&N''\end{pmatrix}
\]

irgendwo null, gäbe es eine nichtnull reelle Kombination der drei tatsächlichen unabhängigen Klassen mit drei verschwindenden Jets. Das widerspricht dem vorigen Satz. Die Fermatentwicklung gibt W₃(0)=16d₀d₁>0, also W₃>0 auf I.

Setze r=B/P und s=N/P. Dann ist r′=W₂/P²>0; die früher bewiesenen Endwerte machen r zu einer Bijektion I→(−∞,1). Ferner

\[
\frac{d^2s}{dr^2}=\frac{W_3}{P^3(r')^3}>0.
\]

Eine Periode, dividiert durch P, hat die Form a+br+ds(r). Ihre zweite Ableitung hat für d≠0 ein festes striktes Vorzeichen; für d=0 ist sie affin. Rolle schließt mehr als zwei Nullstellen mit Vielfachheit aus. Ein Hodgepunkt ist eine doppelte Nullstelle. Daher besitzt **jede feste nichtnull rationale Klasse des ganzen Rang-fünf-Systems höchstens einen Hodgepunkt auf I**. Die Klassen außerhalb des Dreierraums sind bereits durch R11 ausgeschlossen.

### 6.2 Strikt konvexe Rationalitätskurve

Normiere den β₃-Koeffizienten auf eins. Die Hodgegleichungen ergeben exakt

\[
C=-\frac{ds}{dr},\qquad A=r\frac{ds}{dr}-s,
\qquad A\alpha+C\beta_0+\beta_3\text{ ist die mögliche Hodge-Linie}.
\]

Somit C′<0, A′=−rC′ und d²A/dC²=−r′/C′>0. Die Kurve ist streng konvex. Die Fermatentwicklung gibt C(0⁺)=−1 und A(ψ)=2d₁/ψ+O(1).

Der rechte Endwert C(1⁻)=−∞ wird analytisch, ohne Gleitkommaschätzung, bewiesen. Schreibe f_m=ψ^mH_m(ψ⁶) mit

\[
H_m(t)=\sum_{n\ge0}
\frac{((m+1)/6)_n^5}{\prod_{\ell=1}^{5}((m+1+\ell)/6)_n}t^n.
\]

Die Koeffizienten sind positiv und von Ordnung n^(−5/2). Die schon bestimmte Fortsetzung D=Σ(−1)^m d_mf_m hat d_m>0, d₂=16/3, B=P−2D und D,D′→0 am rechten Ende. Setze O=d₁f₁+d₃f₃ und v=O/P; dann s=r−4v.

Die Gamma-Integraldarstellung und strikte Jensen-Ungleichung liefern d₁/d₃>6. Ein exakter Koeffizientenvergleich mit h_n=binom(2n,n)/(4^n(n+1)²) ergibt H₃+6tH₃′≤1339/315<6. Der benötigte Quotientendifferenz-Zähler ist ein Polynom mit ausschließlich positiven Koeffizienten und wird vollständig im Programm geprüft. Da H₁/H₂ fällt, folgt

\[
v'(\psi)<-\frac{551}{315}\frac{d_3}{H_2(\psi^6)}<0
\]

bis zum Endpunkt. Gleichzeitig r′→0⁺, während s′(1⁻)=−4v′(1⁻)>0. Deshalb C=−s′/r′→−∞. Wir haben die vollständige Bijektion

\[
\boxed{C:(0,1)\xrightarrow{\sim}(-\infty,-1),
\quad C\text{ streng fallend}.}
\]

Zu jedem rationalen b<−1 gibt es genau einen Parameter ψ_b=C⁻¹(b). Die noch offene Frage lautet exakt, für welche b auch A(ψ_b) rational ist. Konvexität allein beantwortet diese arithmetische Frage nicht.

### 6.3 Ein globaler Höhenausschluss

Die Summe A+C fällt streng. Ihr Grenzwert ist

\[
K=-\frac{N(1^-)}{P(1^-)}
=\frac{61}{3}+4\frac{d_0f_0(1)+d_4f_4(1)}{P(1)}
>\frac{61}{3}.
\]

Somit gelten auf ganz I die strikten Ungleichungen C<−1 und A+C>K>61/3. Schreibe eine mögliche rationale Hodge-Linie mit primitiven ganzzahligen Koordinaten als aα+bβ₀+dβ₃ und wähle das Vorzeichen mit d≥1. Dann

\[
b\le-d-1,\qquad
a+b\ge\left\lfloor\frac{61d}{3}\right\rfloor+1,
\qquad
a\ge\left\lfloor\frac{61d}{3}\right\rfloor+d+2\ge23.
\]

**Alle Kandidaten mit maximalem absoluten primitiven Koordinatenwert höchstens 22 sind auf dem ganzen offenen Segment ausgeschlossen.** Das betrifft die gesamte feste Rang-fünf-Basis, da β₁ und β₂ ohnehin verschwinden müssen. Die Höhe bezieht sich auf Koordinaten in dieser rationalen Basis; sie ist weder eine Höhe im integralen Kohomologiegitter noch der Grad eines algebraischen Zyklus. ψ=0 ist nicht enthalten; dort ist α selbst eine Hodgeklasse.

Ein neuer rationaler Hodgepunkt wurde nicht gefunden. Die möglichen komplexen Parameter außerhalb der betrachteten radialen Segmente sind durch diesen Satz nicht behandelt.

## 7. Spin-Struktur: präzise Reformulierung und Grenze des Modularansatzes

Die unabhängige Notiz `r12_rank5_struktur.md` samt Code beweist für V einen rationalen Wittindex zwei. Ein ausdrücklich angegebener rationaler Basiswechsel bringt die geometrisch verglichene Form auf

\[
q=z^2+2x_1y_1+2x_2y_2.
\]

Die gerade Clifford-Algebra wird durch eine explizite Matrixdarstellung als M₄(Q) realisiert. Auf dem vierdimensionalen symplektischen Raum erhält man Matrizen J_v mit

\[
\operatorname{tr}J_v=0,\qquad J_v^t\Omega=\Omega J_v,
\qquad J_v^2=q(v)I.
\]

Die entsprechende Spin-Hodge-Struktur S hat Gewicht drei und Hodgezahlen (1,1,1,1), mit V≅Λ²₀S(1). Nach einer begründeten endlichen étalen Überdeckung hebt sich auch die Monodromie rational. Dabei werden erst Determinante und Spinornorm durch einen endlichen Index beseitigt; die Fundamentalgruppe der offenen Basiskurve ist frei, sodass sich Generatoren heben lassen.

Die Aussage über Hodgeklassen wird damit exakt

\[
0\ne v\in V_\mathbf Q\cap V^{2,2}
\quad\Longleftrightarrow\quad
J_v\in\operatorname{End}_{\mathrm{HS}}(S),
\quad J_v^2=dI, d>0.
\]

Für nichtquadratisches d ist das reelle quadratische Multiplikation; für ein rationales Quadrat zerfällt S durch rationale Hodgeprojektoren in zwei zweidimensionale Strukturen. Ein geometrischer Dreifaltigkeitsursprung von S oder eine algebraische Korrespondenz für J_v wird daraus nicht gefolgert.

Der naheliegende Transfer des früheren Rang-vier-Modulararguments funktioniert hier nicht. Die holomorphe Ebene F²S hat hermitesche Signatur (1,1), also nicht die für Siegel nötige Positivität. Die positive Weil-Lagrangeebene S³⁰⊕S¹² besitzt umgekehrt eine überall nichtnull antiholomorphe Ableitung. Diese wird durch die mittlere Higgsabbildung von S gemessen, die der bereits geprüften obersten nichtnull Higgsabbildung von V entspricht. Damit fehlt konkret eine holomorphe Siegelperiodenabbildung. Die generellen Hodge-theoretischen Grundlagen wurden mit Filip und Dettweiler–Sabbah abgeglichen [Q5,Q6].

Das ist eine zusätzliche Strukturinformation über das offene Problem. Sie beweist weder Algebraizität aller Hodgeparameter noch Nichtalgebraizität einer rationalen Klasse.

## 8. Tatsächlicher Prüfumfang und Abgleich der automatischen R12

Während der manuellen Arbeit wurde automatisch eine eigenständige R12 abgeschlossen. R12 beweist unabhängig den 90er-Block mit derselben elementaren Dreieridentität und korrekten Parameterdrehungen; ihre separate Orbitmatrix hat Rang 90 modulo 13. Ihr damals offener 360er-Block wird durch §3 geschlossen. Ihre Aussagen werden in der Historie bewahrt und nicht als weiterhin aktuelle offene Aufgabe behandelt.

In der manuellen R13 wurden folgende Programme mit Python 3.12.16 und SymPy 1.14.0 tatsächlich ausgeführt, jeweils Exitcode 0:

| Programm | Tatsächlicher Prüfinhalt |
|---|---|
| hodge_r13_zykluspruefung.py | Erste Identität, kompletter Fermatdeterminant, Charaktere, 90×90-Zertifikat modulo 7 |
| hodge_r13_rest360_pruefung.py | Zweite Identität, Coverdiskriminante, kompletter Determinant, 360×360-Zertifikat modulo 31 |
| hodge_r13_gesamtpruefung.py | Alle 2605 Fermatlifts, reine Rangsumme 1170, alte 720 am Fermatpunkt, Schnittzahlen, Coverrelation und Zertifikatidentität |
| r12_quadratic_pushforward.py | Unabhängige Geometrieidentitäten der ersten Familie |
| r12_ci223_rest360_geometry.py | Zweite Geometrieidentität, zusätzliche Singularitätsparameter, Normalbündelrechnung |
| r12_rest360_ansatz.py | Unabhängige 360er-Konstruktion und vollständige Charakterpaarung |
| r12_ci223_diagonal_audit.py | Unabhängige Rang-30-/Rang-90-Prüfung aller Charakterräume |
| r12_ci223_rest360_audit.py | Unabhängiger Einzweigrang 180, Zweizweigrang 360 und Dreizweigrelation |
| r12_perioden_rationalitaet.py | Wronskianidentitäten, positive Koeffizientenpolynome, Endpunktschranken und ganzzahlige Folgerung |
| r12_rank5_struktur.py | Rationale Wittbasis, Cliffordrelationen, Bilddimension 16 und Hodgegewichte |

`hodge_r13_prueflauf.json` protokolliert Versionen, Zeiten, Exitcodes, Programmprüfsummen und die vollständigen Ausgabedateien. Die große Topologie- und Hodgeargumentation wird nicht als durch diese endlichen Programme formal bewiesen bezeichnet. Ihre ausgeschriebenen Beweise und unabhängigen Einwandsprüfungen sind separate Bestandteile des Archivs.

## 9. Was offen bleibt und was als Nächstes untersucht werden soll

1. **Variierende Charakterblöcke.** Der primitive Komplementraum zu W_pur hat Rang 2605−1170=1435. Diese Zahl zählt Kohomologiedimensionen, keine 1435 bereits vorhandenen rationalen Hodgeklassen. Zu entscheiden ist, welche rationalen mittleren Hodgeklassen dort an besonderen Parametern auftreten und wie man sie algebraisch darstellt. Eine Hodgeaussage selbst für sehr allgemeine Dworkfasern wird hier noch nicht aus ungeprüften Irreduzibilitätsannahmen abgeleitet.
2. **Exakte Rang-fünf-Arithmetik.** Auf 0<ψ<1 lautet der nächste präzise Test A(C⁻¹(b))∈Q für b∈Q, b<−1. Die globalen Schranken sollen zur Auswahl begründeter Kandidaten dienen. Numerische Nähe zu rationalen Zahlen wäre kein Rationalitätsbeweis. Die Spin-Endomorphismen liefern eine alternative Formulierung, derzeit keinen Modularitätssatz.
3. **Ausnahmepushforward aus R11.** Bei ψ⁶=1/4 und λ⁶=−1 beträgt der binomiale Quadrikdefekt acht. Das tatsächliche Bild seiner zusätzlichen Klassen in Xψ ist weiterhin offen. Die zurückgestellte äquivariante Entwurfsnotiz deutet neben bereits algebraischen reinen Blöcken auch auf den gemischten Block 000222; deshalb darf der Rang-1170-Abschluss diesen Test nicht pauschal als erledigt erklären. Die genaue äquivariante Defektsequenz und der Pushforward wären gesondert abzuschließen.
4. **Allgemeines Ziel.** Eine Lösung der rationalen Hodge-Vermutung für beliebige glatte projektive Varietäten erfordert zusätzliche Ideen. Keine der obigen Rangrechnungen ersetzt den Nachweis, dass jede rationale Hodgeklasse algebraisch ist, oder den vollständigen Ausschluss aller algebraischen Zyklusrepräsentanten für eine konkrete Klasse.

Die nächste Forschungsrunde ist **R14**. Die Suche nach den schon geschlossenen 450 reinen Dimensionen soll nicht wiederholt werden.

## 10. Quellen und Beweisdateien

Primärquellen, in dieser Runde tatsächlich geöffnet und hinsichtlich der verwendeten Aussagen geprüft:

- **[Q1]** Clay Mathematics Institute, *Hodge Conjecture*, Statusseite, abgerufen am 4. Dezember 2026: https://www.claymath.org/millennium/hodge-conjecture/
- **[Q2]** Roberto Villaflor Loyola, *Periods of complete intersection algebraic cycles*, Theorem 1.1 und anschließende Erläuterung zur Deformation singulärer vollständiger Schnitte. https://arxiv.org/pdf/1812.03964 ; veröffentlichte Fassung DOI 10.1007/s00229-021-01290-x. Verwendet wird die Klassenformel, nicht ein Satz über die hier konstruierten ganzen Dwork-Unterräume.
- **[Q3]** William Fulton, *Intersection Theory*, Lemma 19.1.3, Theorem 19.2 und Corollary 19.2(b), für die Zyklusklassenverträglichkeit; Corollary 6.3 für Selbstschnitte regulärer Einbettungen. Verlagsnachweis https://link.springer.com/book/10.1007/978-3-662-02421-8.
- **[Q4]** NIST DLMF, §5.2, Gleichung 5.2.1, Gamma-Integraldarstellung, https://dlmf.nist.gov/5.2 ; §5.11(iii), Gleichung 5.11.12, Gammaquotienten-Asymptotik, https://dlmf.nist.gov/5.11 .
- **[Q5]** Simion Filip, *Global properties of some weight 3 variations of Hodge structure*, insbesondere die Periodengeometrie bei Hodgezahlen (1,1,1,1). https://ems.press/content/book-chapter-files/28288 ; DOI 10.4171/8ECM/38.
- **[Q6]** Michael Dettweiler und Claude Sabbah, *Hodge Theory of the Middle Convolution*, Proposition 2.4.2 zur Eindeutigkeit einer polarisierten komplexen VHS auf einem irreduziblen lokalen System, bis auf Hodgeverschiebung. https://ems.press/content/serial-article-files/41214 .

Die neuen Familienidentitäten, konkreten Ränge, Cover- und Schnittargumente sowie die Periodenfolgerungen werden in diesem Bericht und den beigefügten Notizen hergeleitet; sie werden nicht als Aussagen der oben genannten Autoren ausgegeben.

Eine Startanleitung steht in `hodge_r13_README.md`.
