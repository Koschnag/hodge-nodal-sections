# Unabhängiger Audit des modularen Ausschlusses aus R06

4. Dezember 2026. Geprüft wurden hodge_auto_abgleich/hodge_r06_modularer_ausschluss.md und dessen exaktes Prüfprogramm. Dieser Text ändert den historischen Bericht nicht.

## Urteil

Der Ausschluss trägt: Für den rationalen Rang-vier-Block des selbstinversen Diagonalcharakters \((0,0,0,0,3,3)\) der glatten Dwork-Sextik ist jeder Parameter mit einer nichtnull rationalen Hodgeklasse algebraisch über \(\mathbf Q\).

Es wurde keine Lücke gefunden, die diesen Schluss verhindert. Insbesondere sind die zwei häufigen Fehlschlüsse hier vermieden:

- Aus Borels Algebraizität über \(\mathbf C\) wird nicht unmittelbar Algebraizität über \(\overline{\mathbf Q}\) gefolgert. Der zusätzliche Starrheitsschritt nach einer Modulkurve vom Geschlecht drei ist vorhanden und gültig.
- Zariski-Dichtheit wird nicht mit arithmetischem endlichem Index der tatsächlichen Monodromie verwechselt. Die Periodenabbildung wird in einen größeren, tatsächlich arithmetischen Quotienten aufgenommen; ihre eigene Monodromie darf darin dünn sein.

Der Ausschluss beweist keine Algebraizität der Hodgeklassen auf der Dwork-Sextik. Eine rationale Hodge-Isomorphie mit elliptischen Tensorfaktoren wird nicht als algebraische Korrespondenz ausgegeben.

## 1. Geometrischer Block und Differentialgleichung

Der Charakter ist selbstinvers und hat Werte in \(\{\pm1\}\). Sein Gruppenprojektor ist deshalb rational. Am Fermatpunkt sind die vier Residuenmonome

\[
x_4^3x_5^3,\quad
x_0x_1x_2x_3x_4^4x_5^4,\quad
x_0^3x_1^3x_2^3x_3^3,\quad
x_0^4x_1^4x_2^4x_3^4x_4x_5
\]

vom Hodge-Typ \((3,1),(2,2),(2,2),(1,3)\). Die faserweise Gruppenwirkung macht ihren Gesamtblock zu einer rationalen polarisierten Variation mit Hodgezahlen \((0,1,2,1,0)\). Nach Tate-Twist hat sie Gewicht zwei und Hodgezahlen \((1,2,1)\).

Die Periode von \(\operatorname{Res}(x_4^3x_5^3\Omega/F_\psi^2)\) erfüllt

\[
D(D-1)(D-3)(D-4)W=\psi^6(D+1)^3(D+4)W.
\]

Die zugrunde liegende Rekursion wurde unabhängig unmittelbar aus sechs Griffiths-Reduktionen kontrolliert. Für den Koeffizientensprung \(k-6\to k\) ergibt sich vor Kürzung

\[
\frac{k+1}{k-5}
\frac{(k-5)^4(k-2)^2}{(k+1)k(k-1)(k-2)(k-3)(k-4)}
=
\frac{(k-5)^3(k-2)}{k(k-1)(k-3)(k-4)}.
\]

Die vier anfänglichen nichtverschwindenden Residuen liefern die volle Ordnung vier. Mit \(t=\psi^6\), \(y=\psi W\) und \(\theta=t\,d/dt\) erhält man exakt die Operatoren in R06.

Die Abstammung auf die punktierte \(t\)-Basis ist tatsächlich rational auf Betti-Kohomologie: Die Decktransformationen werden durch die algebraischen Faserisomorphismen \(x_0\mapsto\zeta x_0\) realisiert, erfüllen die Gruppenregel und kommutieren mit dem Projektor. Der Faktor \(\psi\) kompensiert den Determinantenfaktor der Residuenform. Hier wird die rationale Struktur geometrisch gewonnen, nicht aus rationalen ODE-Koeffizienten erfunden.

## 2. Companiondarstellung und rationale Form

Beukers–Heckman, Propositionen 3.2, 3.3 und Theorem 3.5, sind anwendbar: Die beiden Spektren sind disjunkt. Sie identifizieren die komplexe Monodromie mit den Companionmatrizen der Polynome

\[
(X-1)^3(X+1),\qquad X^4+X^2+1.
\]

Der Übergang von komplexer zu rationaler Konjugation ist korrekt. Der Intertwinerraum zwischen zwei rationalen Darstellungen ist über \(\mathbf Q\) definiert. Seine komplexen Punkte enthalten eine invertierbare Matrix. Folglich ist das Determinantenpolynom dort nicht identisch null und besitzt auch einen rationalen Punkt, an dem es nicht verschwindet.

Das ursprüngliche Programm wurde erfolgreich ausgeführt. Es bestätigt:

\[
Q=\begin{pmatrix}
2&2&-1&-4\\2&2&2&-1\\-1&2&2&2\\-4&-1&2&2
\end{pmatrix},\qquad
\det Q=81,\qquad A^TQA=B^TQB=Q.
\]

Die Invarianzgleichungen haben einen eindimensionalen Lösungsraum. Die Vektoren \((1,-1,0,0)\) und \((0,0,1,-1)\) bilden eine total isotrope rationale Ebene. Die Form ist daher über \(\mathbf Q\) gespalten. Ihre Proportionalität zur geometrischen rationalen Polarisation folgt aus der Eindeutigkeit.

Die Matrix \(A^2\) ist unipotent. Für \(N=\log A^2\) spannen die sechs \(B\)-Konjugierten zusammen mit ihren Kommutatoren die sechsdimensionale Lie-Algebra \(\mathfrak{so}(Q)\). Der im Bericht angegebene Nichtnullminor hat tatsächlich Determinante \(-1296\). Weil die ganzzahligen Potenzen einer nichttrivialen unipotenten Matrix die zugehörige Einparametergruppe Zariski-dicht erzeugen, gehört \(N\) zum Lie-Algebraabschluss. Der Schluss auf den vollen zusammenhängenden Abschluss \(\operatorname{SO}(Q)\) ist gültig.

## 3. Warum ein modularer Quotient zulässig ist

Im gespaltenen rationalen Raum kann \(Q\), bis auf einen rationalen Skalar, als Determinante auf \(\operatorname{Mat}_2(\mathbf Q)\) geschrieben werden. Die projektive isotrope Quadrik ist die rationale Segre-Fläche. Eine Komponente des Periodengebiets ist nach passender rationaler Koordinatenwahl \(\mathfrak H\times\mathfrak H\).

Die tatsächliche Monodromie erhält ein Gitter \(\Lambda\). Dieses ist mit \(\operatorname{Mat}_2(\mathbf Z)\) kommensurabel. Nach Übergang zu einer Untergruppe endlichen Index erhält die Monodromie beide Gitter: Sie permutiert nur endlich viele Zwischenlattices zwischen \(d\Lambda\) und \(d^{-1}\Lambda\).

Nach einem weiteren endlichen Übergang werden die beiden Segre-Scharen einzeln erhalten. Ein entsprechender rationaler linearer Automorphismus ist von der Form \(cP\otimes R\), mit \(P,R\in\operatorname{GL}_2(\mathbf Q)\). Wähle beide Faktoren primitiv ganzzahlig. Dann ist der ggT sämtlicher Einträge von \(P\otimes R\) gleich eins. Die Ganzzahligkeit des vierdimensionalen Automorphismus erzwingt \(c\in\mathbf Z\). Seine Unimodularität gibt

\[
c^4\det(P)^2\det(R)^2=1.
\]

Also sind \(c=\pm1\) und \(\det(P),\det(R)=\pm1\). Die Erhaltung der gewählten Halbebenenkomponente macht beide Determinanten positiv. Die projektiven Faktoren liegen somit in \(\operatorname{PSL}_2(\mathbf Z)\).

Reduktion modulo sieben hat endliches Bild. Ihr Kern liefert eine weitere endliche Überlagerung mit zwei holomorphen Periodenabbildungen nach \(Y(7)\). Die Gruppe, auf die Borel angewandt wird, ist die Hauptkongruenzgruppe der Stufe sieben; sie ist arithmetisch und torsionsfrei. Die tatsächliche Monodromie selbst braucht keinen endlichen Index darin zu haben.

## 4. Die beiden Definitionskörperfragen sind geschlossen

### 4.1 Die endliche Überlagerung samt Basismorphismus

Die punktierte \(\psi\)-Basis ist über \(\overline{\mathbf Q}\) definiert. Riemanns Existenzsatz macht die endliche analytische Überlagerung zu einer endlichen étalen algebraischen Überlagerung über \(\mathbf C\).

Die Kategorie endlicher étaler Überlagerungen bleibt bei Erweiterung algebraisch abgeschlossener Körper in Charakteristik null unverändert. Damit stammen sowohl die Überlagerung als auch ihre Abbildung auf die \(\psi\)-Basis von \(\overline{\mathbf Q}\). Die im R06-Bericht genannte SGA-Grundlage ist sachlich richtig; für eine direkt lesbare explizite moderne Primärdarstellung kann Shurui Liu, Theorem 1.1 und Theorem 2.5, ergänzt werden. Es genügt nicht, nur die abstrakte Kurve als Belyi-Kurve zu erkennen; der verwendete Kategorienabstieg liefert ausdrücklich den Morphismus.

### 4.2 Die Periodenmorphismen

Borels Theorem A erstreckt die holomorphen Abbildungen \(C^\circ\to Y(7)\) über die endlich vielen fehlenden Punkte zu Morphismen

\[
f_i:C\longrightarrow X(7)
\]

der glatten projektiven Kompaktifizierungen. Algebraizität über \(\mathbf C\) folgt aus GAGA. Der Erweiterungssatz verlangt die arithmetische torsionsfreie Zielgruppe; diese Voraussetzung wurde im vorherigen Abschnitt hergestellt.

Die beiden Morphismen sind nichtkonstant. Sonst wäre eine der Halbebenenkoordinaten auf der universellen Überlagerung konstant und die entsprechende Monodromieprojektion läge in einem echten Punktstabilisator. Das widerspricht dem vollen Lie-Algebraabschluss.

Da \(X(7)\) Geschlecht drei hat, besitzt ein nichtkonstanter Morphismus \(f:C_\mathbf C\to X(7)_\mathbf C\) keinen infinitesimalen Deformationsraum:

\[
H^0(C,f^*T_{X(7)})=0,\qquad
\deg f^*T_{X(7)}=\deg(f)(2-2g(X(7)))<0.
\]

Der entsprechende Punkt des über \(\overline{\mathbf Q}\) definierten Hom-Schemas ist isoliert. Da dieses lokal von endlichem Typ ist, stammt ein solcher isolierter komplexer Punkt von einem algebraischen Punkt über \(\overline{\mathbf Q}\). Folglich sind beide \(f_i\) und damit beide \(j_i\) über \(\overline{\mathbf Q}\) definiert.

Dies ist der entscheidende zusätzliche arithmetische Schritt. Die Aussage wäre ohne ihn unvollständig; in R06 ist er jedoch vorhanden und korrekt.

## 5. Hodgeklasse, Isogenierelation und Nichtidentität

Ein nichtnull rationaler Hodgevektor führt im Segremodell auf

\[
a\tau_1\tau_2+b\tau_1+c\tau_2+d=0,\qquad a,b,c,d\in\mathbf Q.
\]

Eine Koeffizientenmatrix vom Rang eins würde diese Gleichung in reelle lineare Faktoren zerlegen. Solche Faktoren können in der oberen Halbebene nicht verschwinden. Also ist die Matrix invertierbar und liefert
\(\tau_2=m\tau_1\) mit \(m\in\operatorname{PGL}_2^+(\mathbf Q)\).

Nach primitiver ganzzahliger Normierung besitzt \(m\) positive ganzzahlige Determinante \(n\). Seine Smith-Normalform hat Elementarteiler \(1,n\). Die beiden elliptischen Kurven sind damit zyklisch \(n\)-isogen, und

\[
\Phi_n(j_1,j_2)=0.
\]

Für kein \(n\) kann diese Beziehung identisch auf \(C\) gelten. Eine identische Beziehung würde auf der universellen Überlagerung eine identische Beziehung \(\tau_2=m\tau_1\) für ein festes rationales \(m\) erzwingen. Hier ist das Abzählbarkeitsargument im Bericht zulässig: Der Überlagerungsraum ist eine zweit abzählbare Riemannsche Fläche; die Nullstellen einer nichtidentischen holomorphen Funktion sind diskret und abzählbar. Abzählbar viele solche Nullstellenmengen können nicht den ganzen Überlagerungsraum überdecken.

Die Monodromieäquivarianz und Nichtkonstanz von \(\tau_1\) würden dann

\[
\rho_2(\gamma)=m\rho_1(\gamma)m^{-1}
\]

für jede Schleife geben. Der Abschluss läge in einem dreidimensionalen Diagonalgraphen, im Widerspruch zur nachgewiesenen sechsdimensionalen Lie-Algebra.

Also ist \(\Phi_n(j_1,j_2)\) eine nichtnull rationale Funktion über \(\overline{\mathbf Q}\). Ihre Nullstellen sind algebraische Punkte von \(C\). Ihr Bild unter dem ebenfalls über \(\overline{\mathbf Q}\) definierten Basismorphismus ist algebraisch. Der ausgesparte Parameter \(\psi=0\) ist bereits algebraisch.

## 6. Präzise Konsequenz

Die transzendente Hodgeparameterroute ist für diesen Rang-vier-Block ausgeschlossen. Die Existenz dichter algebraischer Hodgeparameter ist damit vereinbar; Dichtheit liefert keine Transzendenz.

Nicht gefolgert werden:

- die Algebraizität sämtlicher Hodgeklassen dieses Blocks;
- eine algebraische Korrespondenz zur Konstruktion der elliptischen Tensorfaktoren;
- ein entsprechender Ausschluss für den primitiven \(G\)-invarianten Rang-fünf-Block;
- eine Lösung der allgemeinen rationalen Hodge-Vermutung.

Der Audit ist eine unabhängige mathematische Gegenprüfung mit exakt ausgeführten Rechnungen, keine formale Beweisassistentenprüfung oder externe Begutachtung.

## Primärquellen und Abrufhinweise

- Beukers–Heckman, Monodromy for the hypergeometric function nFn−1, Propositionen 3.2/3.3 und Theorem 3.5. Original-PDF geöffnet und die genannten Stellen gelesen: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
- Borel, Some metric properties of arithmetic quotients of symmetric spaces and an extension theorem, Theorem A. Der Primärtext des Theorems war im Suchindex vollständig zugänglich; der direkte PDF-Abruf führte in dieser Runde auf eine Zugriffszwischenseite. Die Voraussetzungen sind oben ausdrücklich abgeglichen: https://projecteuclid.org/journals/journal-of-differential-geometry/volume-6/issue-4/Some-metric-properties-of-arithmetic-quotients-of-symmetric-spaces-and/10.4310/jdg/1214430642.pdf
- Shurui Liu, Künneth formula for étale fundamental groups in characteristic 0, Theorem 1.1 und 2.5. Direkter Primärbeweis des benötigten Kategorienabstiegs: https://shurui.people.stanford.edu/sites/g/files/sbiybj24951/files/media/file/kunneth_pi1-2.pdf
- Baker–González-Jiménez–González–Poonen, Finiteness results for modular curves of genus at least 2, Abschnitt 5.3, Theorem 5.7. Ergänzende de-Franchis-Grundlage; der für den Abstieg benötigte Starrheitsbeweis ist oben direkt ausgeschrieben: https://math.mit.edu/~poonen/papers/finiteness.pdf
- Andrew Sutherland, Classical modular polynomials. Primärdarstellung der modularen Polynome als Gleichungen für zyklische Isogenien: https://math.mit.edu/~drew/ClassicalModPolys.html
