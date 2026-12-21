# R14 — Abhängigkeitsaudit des in R13 bewiesenen Rang-1170-Satzes

## Urteil und Umfang

**Bei der gezielten Prüfung wurde keine logische Lücke im folgenden, von R14 benötigten Satz gefunden:**

Für jeden endlichen Parameter
\[
\psi\in B=\mathbf A^1_{\mathbf C}\setminus\mu_6
\]
ist der rationale primitive Unterraum
\[
W_{\mathrm{pur},\psi}
=W_{001245,\psi}\oplus W_{001344,\psi}
 \oplus W_{002244,\psi}\oplus W_{001335,\psi}
\]
vom Rang \(360+360+90+360=1170\) durch rationale algebraische Flächenklassen auf \(X_\psi\) erzeugt.

Geprüft wurden die Abhängigkeiten und Quantoren des Satzes, insbesondere der rationale Abstieg und die Aussage für **jede** glatte Faser. Dies ist keine erneute vollständige Ausführung der großen Rangprogramme und keine formale Verifikation. Gelesen wurden insbesondere:

- `hodge_r13_forschungsbericht.md`, §§1–4;
- `hodge_r09_forschungsbericht.md`, §2, sowie `hodge_auto_abgleich/hodge_r08_buendelbeweis.md`, §§2–6;
- `hodge_r13_zykluspruefung.py` und `hodge_r13_rest360_pruefung.py`;
- `r12_quadratic_pushforward.md`, `r12_ci223_rest360_geometry.md` und `r13_abschluss_logikaudit.md`.

Das Ergebnis betrifft diesen bestimmten Unterraum. Es behauptet nicht, dass die gesamte rationale Hodgekohomologie jeder speziellen Dworkfaser Rang 1170 hätte oder damit vollständig behandelt wäre.

## 1. Der rationale Zielraum ist tatsächlich definiert

Die faserweisen \(G\)-Automorphismen wirken auf dem rationalen Bettikohomologie-Lokalsystem. Für eine unter Galoiskonjugation stabile Menge \(S\) komplexer Charaktere ist der Summenprojektor
\[
e_S=\frac1{|G|}\sum_{g\in G}
       \left(\sum_{\chi\in S}\chi(g)^{-1}\right)g^*
\]
ein Element von \(\mathbf Q[G]\). Hier haben alle Charakterwerte Ordnung höchstens sechs; die einzige nichttriviale Galoisoperation ist Inversion. Die vier verwendeten Mustermengen sind inversionsstabil. Ihre Räume sind daher rationale direkte Unterlokalsysteme.

Die Projektoren sind flach und erhalten die Hodgefiltration. Die Ränge ihrer Einschränkungen auf die Hodgebündel sind lokal konstant: Ein holomorpher idempotenter Endomorphismus eines Vektorbündels besitzt lokal konstanten Rang. Somit genügt die Fermatberechnung aller Hodgezahlen, um den durchgehenden Typ \((2,2)\) zu beweisen. Die Aussage beruht nicht auf der unzulässigen Behauptung, beliebige einzelne Hodgeklassen blieben unter Paralleltransport Hodgeklassen.

Die vier Mustermengen sind disjunkt. Deshalb addieren sich die unabhängig erzeugten Ränge tatsächlich zu 1170.

## 2. Komplexer Charakterrang liefert hier rationalen algebraischen Rang

Sei \(A_{\mathbf Q,\psi}\) der rationale Spann tatsächlicher algebraischer Zyklusklassen auf \(X_\psi\). Für eine endliche Menge solcher Klassen gilt
\[
\dim_{\mathbf Q}\operatorname{span}_{\mathbf Q}\{\gamma_i\}
=
\dim_{\mathbf C}\operatorname{span}_{\mathbf C}\{\gamma_i\}.
\]
Alle in R13 benutzten Erzeuger sind derartige Klassen: Flächen, ihre Automorphismustranslate, rationale primitive Projektionen und rationale \(G\)-Projektoren. Dass die Flächengleichungen oder Automorphismen komplexe Koeffizienten besitzen, ändert die Rationalität ihrer singulären Bettiklassen nicht.

Ein einzelner komplexer Charakterprojektor wird **nicht** als rationaler Zyklus ausgegeben. Die komplexen Projektoren bestimmen ausschließlich den Rang des bereits rational definierten Spanns. Anschließend isoliert der rationale Musterprojektor den gewünschten rationalen Summanden. Dieser Unterschied ist in den beiden Rangbeweisen eingehalten.

Die tatsächliche Klassenformel wurde nochmals direkt mit Villaflor Loyolas Theorem 1.1 abgeglichen. Der Satz setzt einen vollständigen Schnitt mit seinem erzeugenden Ideal in einer glatten umgebenden Hypersurface voraus; der Träger selbst muss nicht glatt sein. Der Text erläutert ausdrücklich die Reduktion des singulären Falls durch Deformation. Die in R13 verwendeten vollständigen Schnitte erfüllen diese Voraussetzungen am Fermatpunkt. Damit repräsentieren die Jacobi-Determinanten tatsächliche primitive Zyklusklassen, keine nur formal ausgewählten Residuen.

Primärquelle: Roberto Villaflor Loyola, *Periods of complete intersection algebraic cycles*, Theorem 1.1 und Erläuterung nach Theorem 1.2, [arXiv:1812.03964v5](https://arxiv.org/pdf/1812.03964).

### Ergänzende Absicherung der modularen Zertifikate

Für den Rang 90 ist \(\mathbf Z[\zeta_6]\) ein in \(\mathbf C\) eingebetteter Bereich. Ein nichtnull Determinant nach Reduktion \(\zeta_6\mapsto3\) modulo sieben kann daher nicht von einem in Charakteristik null verschwindenden Determinanten stammen.

Für den Rang 360 ist dieselbe Schlussfolgerung gültig; die benötigte Einbettung des präsentierten Rings lässt sich ausdrücklich begründen:
\[
R=\mathbf Z[c,\zeta]/(c^3-2,\zeta^2-\zeta+1)
\hookrightarrow\mathbf C.
\]
Das Polynom \(x^3-2\) ist nach Eisenstein irreduzibel über \(\mathbf Q\). Es bleibt über dem quadratischen Körper \(\mathbf Q(\zeta_6)\) irreduzibel: Ein reduzibles kubisches Polynom hätte dort eine Wurzel, deren Grad über \(\mathbf Q\) zugleich drei wäre und zwei teilen müsste. Der Ring \(R\) ist als \(\mathbf Z\)-Modul frei vom Rang sechs und bildet sich deshalb injektiv in den so erhaltenen Körper ab. Die Reduktion \(c\mapsto4,\zeta\mapsto6\) modulo 31 respektiert beide Relationen. Der im Zertifikat nichtnull reduzierte Determinant ist folglich auch bei den gewählten komplexen Wurzeln nicht null.

Dies präzisiert eine Voraussetzung des Zertifikatarguments, erfordert aber keine Änderung seines Ergebnisses.

## 3. Die zusätzlichen 90 und 360 Richtungen sind geometrisch realisiert

Beim 90er-Block reicht die einzelne \(G\rtimes S_6\)-Bahn nur für Rang 30. R13 benutzt für den fehlenden Rang ausdrücklich die tatsächlichen Familien über gedrehten Parametern:
\[
F_\psi(gx)=F_{\eta\psi}(x).
\]
Eine Fläche in \(X_{\eta\psi}\) wird durch \(g\) zu einer Fläche in \(X_\psi\). Die volle Fermatdiagonalgruppe wird also ausschließlich am Fermatpunkt als faserweise Gruppe verwendet; ihre benötigten Bilder besitzen außerhalb dieses Punkts die angegebenen geometrischen Fortsetzungen. Damit ist der Sprung von 30 auf 90 zulässig.

Beim 360er-Block kommen die zwei unabhängigen Komponenten eines \(G\)-Charakters aus zwei tatsächlichen Wurzeln \(c,\omega c\) der Parameterkubik, nicht aus einer frei gewählten komplexen Kombination. Der Zweierdeterminant
\[
-c^3(\omega^2-\omega)\ne0
\]
trennt die beiden Fermatlinien. Die fasererhaltenden \(G\)- und Koordinatenpermutationen treffen alle 180 Charaktere. Das ergibt den angegebenen Rang 360.

Die Codeabbildungen für Permutationen und Diagonalaktionen entsprechen tatsächlichen Bildern der Zyklusklassen; ein globales Vorzeichen oder ein gemeinsamer nichtnull Vergleichsfaktor verändert keinen Rang.

## 4. Der Transport beweist die Aussage für jede glatte Faser

Die beiden neuen Konstruktionen sind auf ihren Parametercovern flache, reine vollständige Schnitte. Diese Flatheit ist entscheidend. Eine bloße Fermatklassenrechnung oder endliche Monodromie hätte den gewünschten Algebraizitätstransfer nicht geliefert.

Die globale algebraische Zyklusklasse der totalen Flächenfamilie in der glatten totalen Dworkfamilie schränkt sich durch regulären Gysin-Pullback auf den schematischen Faserzyklus mit seinen Vielfachheiten ein. Flatheit verhindert zusätzliche vertikale Komponenten und macht diesen Faserschnitt korrekt. Durch Ehresmanns lokale Trivialisierung sind die Faserklassen flache Bettisektionen. Die Singularität des Flächenträgers stört dieses Argument nicht.

Man nimmt ein gemeinsames endliches étales Cover, auf dem sämtliche ausgewählten Zweige und Familien existieren, und die Zusammenhangskomponente durch die verwendeten Fermatdaten. Eine solche nichtleere Komponente ist surjektiv über \(B\): Ihr Bild ist wegen Étaleness offen und wegen Endlichkeit abgeschlossen. Am Fermatpunkt bewiesene lineare Unabhängigkeit bleibt unter Paralleltransport erhalten. Außerdem bleiben die Klassen im behaupteten Musterblock, weil die entsprechenden flachen Projektoren ihre anderen Komponenten überall annullieren.

Daher besitzt jeder Zielparameter einen Lift, auf dessen Faser die konkreten Zyklen den erforderlichen Rang erzeugen. Diese Faser ist kanonisch \(X_\psi\). Es ist **kein Abstieg jedes einzelnen Zyklus unter der Deckgruppe** erforderlich: Die Hodge-Vermutung für \(X_\psi/\mathbf C\) verlangt die Existenz von Zyklen auf dieser komplexen Faser, nicht deren Definition über einem vorgegebenen kleineren Parameterkörper.

Insbesondere bleiben die zusätzlichen Trägersingularitäten bei \(\psi^6=32/27\) unschädlich. Dort ist die umgebende Dworkfaser glatt, das Parametercover étale und die Zyklusfamilie flach. Der Beweis nimmt keine dort fehlschlagende simultane glatte Auflösung an.

## 5. Die alten 720 Dimensionen und der Nullparameter sind abgedeckt

Für \(\psi\ne0\) ist die alte Aussage ein faserweiser geometrischer Existenzbeweis. Die entscheidenden Schritte wurden auf ihre Anschlussstellen geprüft:

1. Die zwölf fehlenden \(K\)-Charaktere treten in keiner Kohomologie einer glatten Büschelfaser auf. Damit verschwindet die betreffende gesamte Kohomologie des offenen Büschels durch die äquivariante Leray-Sequenz.
2. Borel–Moore-Lokalisierung und der surjektive Pushforward der glatten Aufblasung tragen folglich die **vollen Zielisotypien**, nicht nur einige getestete Klassen, auf den entfernten Fasern.
3. Der nichtnodale Rand \(A=0\) wird für beliebige Homologieklassen behandelt. Sein offener Torusteil trägt keine nichttriviale Zielisotypie; Randflächen haben im Ziel nur ambientes Bild.
4. Die übrigen nodalen Fasern besitzen algebraisch erzeugte vierte Homologie. Verwendet wird Poincaré-Dualität auf ihrer glatten Auflösung und anschließend ein surjektiver Homologiepushforward, nicht Poincaré-Dualität auf der singulären Dreifalt.
5. Die triviale Richtung des nodalen \(H_4\) schiebt sich auf \(h^2\); sie kann deshalb keine übersehene primitive Zielkomponente liefern.

Die Projektionen und eigentlichen Pushforwards sind rational und erhalten Algebraizität. Die Charakterzählung umfasst genau die beiden alten Muster. Der alte Beweis benötigt keine gemeinsame Überdeckung mit den neuen 450 Klassen.

Der dort ausgeschlossene Parameter \(\psi=0\) wird in R13 separat durch Fermatebenen erledigt. Alle Fermatlifts der beiden alten Muster besitzen eine Paarung mit Exponentensummen sechs. Die zugehörigen Ebenen-Determinanten haben nichtnull Komponenten in sämtlichen benötigten Linien; ihre volle Fermatdiagonalbahn trennt diese Linien. Der rationale Musterprojektor erhält den algebraischen Spann. Damit fehlen am Nullparameter keine der alten 720 Dimensionen.

## Ergebnis für R14

Die verwendete Abhängigkeit ist gültig:
\[
W_{\mathrm{pur},\psi}\subset
\operatorname{im}\!\left(
\operatorname{CH}^2(X_\psi)_{\mathbf Q}
\longrightarrow H^4(X_\psi,\mathbf Q)
\right)
\quad\text{für jedes }\psi\in B.
\]

Die wesentlichen Grenzen bleiben: endliche glatte Parameter, rationale Zyklusklassen und genau der bezeichnete primitive Rang-1170-Summand. Weder der Rang-fünf-Spezialpunktrest noch andere zusätzliche Hodgeklassen spezieller Fasern werden durch diesen Abhängigkeitsaudit entschieden. Für den in R14 separat bewiesenen Ausschluss zusätzlicher rationaler Hodgeklassen bei sehr allgemeinen Parametern ist R13 jedoch eine ausreichende und logisch geschlossene Algebraizitätsgrundlage.
