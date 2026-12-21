# R13 — Unabhängiger Audit des letzten reinen Rang-360-Blocks und seiner S₃-Monodromie

4. Dezember 2026. Der Dateipräfix `r12_` stammt aus der begonnenen manuellen Runde; nach Abgleich mit der inzwischen abgeschlossenen automatischen R12 wird dieser manuelle Abschluss als R13 geführt.

## 1. Ergebnis

**Die zweite Flächenfamilie erzeugt tatsächlich den gesamten reinen Musterblock \(001335\) von rationalem Rang 360.** Ein einzelner Zweig des kubischen Parameters erzeugt unter \(G\) und \(S_6\) Rang 180. Zwei verschiedene Wurzeln des gleichen kubischen Parameters erzeugen zusammen Rang 360. Zusätzliche gedrehte Parameterfamilien über \(\eta\psi\) sind für diesen Schluss nicht erforderlich.

Die genaue rationale Monodromiedarstellung dieses Blocks ist

\[
\mathrm{Std}_{S_3}\otimes_\mathbf Q\mathbf Q^{180}.
\]

Ihr Bild ist also exakt \(S_3\); jede lokale Schleife um einen der sechs ausgeschlossenen Dworkparameter wirkt als Transposition in der Standarddarstellung, jeweils mit Multiplizität 180.

Mit dem früheren Rang 720 und dem unabhängig geprüften neuen Rang 90 sind damit **alle 1170 Dimensionen des durchgehend reinen primitiven \((2,2)\)-Anteils** algebraisch erzeugt. Das ist eine Aussage über einen genau bestimmten direkten Summanden dieser Familie. Sie entscheidet weder alle übrigen Hodgekomponenten besonderer Fasern noch die allgemeine Hodge-Vermutung.

## 2. Gleichungen und geprüfte geometrische Brücke

Sei \(\epsilon=i\sqrt3\), und wähle

\[
c^3-3\psi^2c-2=0.
\]

Setze

\[
\begin{aligned}
Q_0&=x_0^2-cx_1x_2, &Q_1&=x_3^2+x_4^2+x_5^2,\\
U&=x_1^3+x_2^3, &T&=x_0x_1x_2, &V&=x_3x_4x_5,\\
Q_2&=U+\epsilon(V-\psi T),\\
G_0&=x_0^4+cx_0^2x_1x_2+c^2x_1^2x_2^2,\\
G_1&=x_3^4+x_4^4+x_5^4-x_3^2x_4^2-x_3^2x_5^2-x_4^2x_5^2.
\end{aligned}
\]

Die eigene symbolische Rechnung bestätigt

\[
F_\psi=Q_0(G_0-3\psi^2x_1^2x_2^2)
+Q_1G_1+Q_2\bigl(U-\epsilon(V-\psi T)\bigr).
\tag{1}
\]

Die Fläche \(Z_{c,\psi}=V(Q_0,Q_1,Q_2)\) ist ein vollständiger Schnitt vom Typ \((2,2,3)\) in \(X_\psi\). Da \(c\ne0\), sind beide Dreivariablenquadriken irreduzibel. Nach ihrem Quotient bleibt ein Integritätsring. Der Term \(\epsilon V\) von Bigrad \((0,3)\) kann nicht durch die übrigen Terme von Bigrad \((3,0)\) verschwinden. Daher ist auch \(Q_2\) ein Nichtnullteiler.

Die zusätzliche Geometrienotiz `r12_ci223_rest360_geometry.md` beweist Integrität der Fasern und relative Flatheit. Diese Beweise wurden unabhängig gelesen und geprüft. Insbesondere funktioniert das lokale DVR-Argument: Im regulären Umgebungsring erzeugen die drei Gleichungen ein Ideal der erwarteten Höhe; der Quotient ist Cohen–Macaulay, und keine Komponente kann in einer zweidimensionalen Faser liegen. Der lokale Basisparameter ist damit ein Nichtnullteiler. Torsionsfreiheit über dem DVR ergibt Flatheit.

Auch der entscheidende Zyklusklassentransport in Abschnitt 4 der Geometrienotiz ist gültig. Im glatten totalen Raum der Dworkfamilie ergibt der relative Fundamentalzyklus über Borel–Moore-Homologie und Poincaré-Dualität eine globale gewöhnliche Klasse in \(H^4\). Wegen Flatheit ist der reguläre Gysin-Pullback auf eine Faser genau deren schematischer Fundamentalzyklus mit den richtigen Vielfachheiten. Die Kompatibilität der Zyklusklasse mit diesem Pullback identifiziert die Faserklasse mit der Einschränkung der globalen Klasse. Unter einer lokalen Ehresmann-Trivialisierung sind diese Einschränkungen homotop und deshalb integral lokal konstant.

Der Transport erfordert weder eine glatte Trägerfläche noch eine simultane Auflösung. Deshalb bleibt er bei den zusätzlichen Flächendegenerationen \(\psi^6=32/27\) gültig. Hier wird ausdrücklich kein Normalitäts- oder gleichbleibender Knotentyp der Flächen vorausgesetzt.

Die primitive Klasse lautet

\[
\gamma_{c,\psi}=[Z_{c,\psi}]-2h^2. \tag{2}
\]

Sie ist eine tatsächliche rationale, sogar integrale algebraische Klasse und auf dem kubischen Parametercover flach.

## 3. Exakter Fermatdeterminant

Am Fermatpunkt gilt \(c^3=2\). Für die ersten drei Variablen ergibt eine unabhängige direkte Rechnung

\[
\det\operatorname{Jac}(Q_0,G_0,U)
=-18c\,x_0(x_0^2+cx_1x_2)(x_1^3-x_2^3). \tag{3}
\]

Für die letzten drei Variablen ist

\[
\det\operatorname{Jac}(Q_1,G_1,V)
=-12\mathcal V,
\quad
\mathcal V=(x_3^2-x_4^2)(x_3^2-x_5^2)(x_4^2-x_5^2).
\]

Die letzte Zeilenpaartransformation \((U,V)\mapsto(U+\epsilon V,U-\epsilon V)\) hat Determinante \(-2\epsilon\). Folglich lautet der vollständige Jacobideterminant exakt

\[
P_c=-432\epsilon\,c\,x_0(x_0^2+cx_1x_2)
(x_1^3-x_2^3)\mathcal V. \tag{4}
\]

Auch ein eigener direkter \(6\times6\)-Determinantenlauf bestätigt (4). Er enthält 24 Monome; kein Exponent ist größer als vier, sodass die Fermat-Jacobireduktion keinen dieser Terme entfernt.

Nach Theorem 1.1 von Villaflor Loyola repräsentiert (4), bis auf den gleichen universellen nichtnull Faktor, die primitive Zyklusklasse. Die Flächen am Fermatpunkt sind reduzierte vollständige Schnitte; ihre zwölf gewöhnlichen Doppelpunkte verhindern die Anwendung des Satzes nicht. Der Primärsatz und sein erklärender Einleitungsabsatz zur Deformation singulärer vollständiger Schnitte wurden im Original geöffnet.

Die beiden Monomtypen von (4) sind

\[
\begin{array}{c|c|c}
\text{erste drei Exponenten}&\text{letzte drei Exponenten}&\text{Koeffizient}\hline
(3,3,0)\text{ oder }(3,0,3)&\operatorname{Perm}(4,2,0)&\text{nichtnull Konstante}\cdot c\\
(1,4,1)\text{ oder }(1,1,4)&\operatorname{Perm}(4,2,0)&\text{nichtnull Konstante}\cdot c^2.
\end{array}
\]

Die vollen \(H\)-Charaktere entstehen wie üblich durch Addition von eins in jeder Koordinate. Nach Einschränkung auf \(G\) haben beide Zeilen ausschließlich das Muster \(001335\). Je ein Monom der ersten und zweiten Zeile gehören zum gleichen \(G\)-Charakter; die volle Fermatcharakterdifferenz ist eine gemeinsame Verschiebung um zwei oder vier.

## 4. Warum zwei Wurzelzweige den Rang verdoppeln

Der \(S_6\)-Orbit ist bis auf globale Vorzeichen durch 60 Polynome beschrieben: Man wählt ein erstes Tripel aus den sechs Variablen und darin die ausgezeichnete Variable für die Rolle von \(x_0\). Die übrigen beiden Variablen im ersten Tripel können vertauscht werden, was nur ein globales Vorzeichen ändert; dasselbe gilt für die Ordnung im zweiten Vandermondetripel.

Diese 60 Polynome treffen zusammen genau 360 verschiedene Fermatmonome. Sie verteilen sich auf 180 \(G\)-Charaktere mit jeweils zwei vollen Fermatlinien. Die eigene exakte Rechnung zeigt für jeden einzelnen Charakter:

- Alle Orbitvektoren eines festen \(c\) liegen auf einer einzigen Linie.
- Ein nichtnull Saatvektor hat beide Komponenten ungleich null, eine proportional zu \(c\), die andere proportional zu \(c^2\).
- Für \(\omega=e^{2\pi i/3}\) sind die Vektoren zu \(c\) und \(\omega c\) unabhängig. Der relevante Determinant ist ein nichtnull konstanter Faktor mal

\[
c^3(\omega^2-\omega)\ne0. \tag{5}
\]

Damit beträgt der Rang eines einzelnen Zweiges 180 und der Rang zweier verschiedener Zweige 360. Dies wurde für alle 180 Charakterräume separat mit exakten symbolischen Koeffizienten geprüft, ohne numerische Perioden oder Toleranzschwellen.

Für den rationalen Schluss werden die gesamten endlichen \(G\)- und \(S_6\)-Orbits tatsächlicher Zyklusklassen benutzt. Diese Klassen liegen in rationaler Bettikohomologie. Die komplexe Charakterzerlegung bestimmt lediglich die Dimension ihrer Komplexifizierung, die mit der rationalen Dimension übereinstimmt. Die zwei Fermatwurzeln werden anschließend auf einem gemeinsamen endlichen étalen Cover fortgesetzt, beispielsweise dem Galoisabschluss des kubischen Covers. Die flachen Zyklusklassen behalten auf dessen zusammenhängender Komponente ihren Rang. Jede ursprüngliche glatte Faser besitzt ein Urbild dort. Der volle Rang 360 ist damit auf jeder glatten Dworkfaser algebraisch realisiert.

## 5. Direkte geometrische Relation der drei Wurzelzyklen

Die dritte Gleichung \(Q_2\) ist unabhängig von \(c\). Für die drei Wurzeln \(c_1,c_2,c_3\) gilt

\[
\sum c_j=0,\qquad\sum_{i<j}c_ic_j=-3\psi^2,
\qquad c_1c_2c_3=2.
\]

Deshalb gilt die stärkere gemeinsame Zerlegung

\[
F_\psi=Q_1G_1+Q_2\bigl(U-\epsilon(V-\psi T)\bigr)
+\prod_{j=1}^3(x_0^2-c_jx_1x_2). \tag{6}
\]

Auf \(Q_1=Q_2=0\) zerfällt der Schnitt mit \(X_\psi\) somit in genau die drei Flächen \(Z_{c_j,\psi}\), jeweils mit Multiplizität eins. Zwei verschiedene Faktoren erzwingen gemeinsam \(x_0=0\) und \(x_1x_2=0\); ihre gemeinsamen Teilmengen haben höchstens Dimension eins, also keine gemeinsame Flächenkomponente. Daher gilt als Zyklusgleichung

\[
\sum_{j=1}^3[Z_{c_j,\psi}]=6h^2,
\qquad
\sum_{j=1}^3\gamma_{c_j,\psi}=0. \tag{7}
\]

Dies ist eine unmittelbare algebraische Relation und keine nur numerisch oder durch analytische Fortsetzung vermutete Abhängigkeit. Sie stimmt mit \(P_c+P_{\omega c}+P_{\omega^2c}=0\) am Fermatpunkt überein.

## 6. Exakte Monodromie S₃ und ihre Multiplizität

Das kubische Parametercover hat Diskriminante

\[
\operatorname{disc}_c(c^3-3\psi^2c-2)=108(\psi^6-1). \tag{8}
\]

Es ist daher über der gesamten glatten Dworkbasis endlich étale. Seine projektive Abschließung ist die ebene Kubik

\[
\overline C:\quad c^3-3\psi^2c-2z^3=0.
\]

Diese Kubik ist glatt: Die drei partiellen Ableitungen sind \(3(c^2-\psi^2)\), \(-6\psi c\) und \(-6z^2\). Ihr gemeinsames Verschwinden würde \(z=0\), \(\psi c=0\), \(c^2=\psi^2\) und damit den verbotenen Nullvektor erzwingen. Eine glatte ebene Kubik ist geometrisch irreduzibel, weil verschiedene projektive Komponenten sich nach Bézout treffen und dort einen singulären Punkt erzeugen würden. Also ist das dreiblättrige Cover zusammenhängend.

An jedem der sechs einfachen Nullpunkte der Diskriminante liegt genau eine doppelte und eine einfache Wurzel vor. Eine kleine Schleife vertauscht genau zwei Wurzeln. Die Deckmonodromie ist deshalb eine transitive Untergruppe von \(S_3\), die eine Transposition enthält, und somit ganz \(S_3\). Am Punkt unendlich sind die drei lokalen Zweige unverzweigt; dies ist für den Gruppenschluss nicht erforderlich.

Auf den Zyklusklassen permutiert eine solche Schleife genau die drei \(c\)-Wurzeln. Die \(G\)- und \(S_6\)-Automorphismen sind in der gesamten Dworkfamilie definiert und kommutieren mit dem Paralleltransport. Für jeden einzelnen Orbitoperator \(\rho\) entsteht daher ein Monodromiemodul aus

\[
\rho\gamma_{c_1},\quad\rho\gamma_{c_2},\quad\rho\gamma_{c_3},
\]

mit der Relation ihrer Summe null. Folglich ist der gesamte neue Raum ein Quotient einer endlichen direkten Summe rationaler Standarddarstellungen von \(S_3\). Diese Standarddarstellung ist über \(\mathbf Q\) irreduzibel; Darstellungen der endlichen Gruppe \(S_3\) sind in Charakteristik null halbeinfach. Der Quotient ist deshalb ebenfalls eine direkte Summe von Standarddarstellungen. Aus dem geprüften Rang 360 folgt genau die Multiplizität 180:

\[
W_{001335}\simeq\mathrm{Std}_{S_3}^{\oplus180}. \tag{9}
\]

Die Standarddarstellung ist treu. Das Monodromiebild auf dem Raum selbst ist somit ebenfalls genau \(S_3\), nicht lediglich ein Quotient, der möglicherweise kleiner wäre. Die triviale oder die Vorzeichendarstellung treten in diesem Block nicht auf.

## 7. Gesamtfolge und methodische Grenzen

Die Muster \(001245\), \(001344\), \(002244\) und \(001335\) sind disjunkte \(G\)-Isotypensummen und haben zusammen Dimension

\[
360+360+90+360=1170.
\]

Für die ersten beiden summierten Räume liegt der frühere geprüfte Rang-720-Beweis vor; der neue Rang-90-Audit und dieser Rang-360-Audit realisieren die beiden übrigen Muster. Damit ist der gesamte durchgehend reine \((2,2)\)-Summand dieser Familie algebraisch.

Diese Aussage lässt die gemischten, variierenden Hodgeblöcke unberührt. Für eine allgemeine Hodgevermutungsaussage über alle Fasern müsste zusätzlich jede dort auftretende rationale mittlere Hodgeklasse behandelt werden. Insbesondere wird aus dem Ergebnis kein allgemeiner Hodge-Beweis abgeleitet.

## Reproduktion und geprüfte Grundlage

`python r12_ci223_rest360_audit.py` schreibt `r12_ci223_rest360_audit_output.json`. Der Lauf ist abgeschlossen und sämtliche Assertions sind bestanden. Geprüft sind die Familienidentität, die Diskriminante, der kleine und vollständige Jacobideterminant, sämtliche Monome und Charakterzuordnungen, alle 180 Einzweigränge, alle 180 Zweizweigränge und die Dreizweigrelation am Fermatpunkt. Die irreduzible Covergeometrie, der flache Zyklusklassentransport und die Darstellungstheorie sind die vorstehenden mathematischen Beweise; sie werden nicht als maschinenformalisiert bezeichnet.

Primärquelle für die Zyklusklassenformel: Roberto Villaflor Loyola, *Periods of complete intersection algebraic cycles*, Theorem 1.1, arXiv:1812.03964v5; veröffentlichte Fassung DOI 10.1007/s00229-021-01290-x. https://arxiv.org/pdf/1812.03964

Zusätzlich unabhängig geprüfte lokale Geometriegrundlage: `r12_ci223_rest360_geometry.md`, insbesondere das globale Zyklusklassen-/Gysinlemma in Abschnitt 4. Die konkrete determinantentheoretische, charaktertheoretische und Monodromieprüfung dieser Datei wurde separat ausgeführt. Es wird kein Neuheitsanspruch gegenüber der gesamten Literatur erhoben.
