# R19: Unabhängiger Audit der spezialisierten Obstruktionskubik

## Urteil

Geprüft wurden `r19_spezialisierte_obstruktion.md`, das gesamte zugehörige Skript, die verwendeten Formeln aus dem automatischen R19-Bericht und die feste Periodennormierung aus R05/R10/R11. **Die Ableitungsfaktoren, Quotienten und Koordinatenphasen stimmen.** Ein fehlender Omega-Faktor, eine verwechselte Parameterableitung oder eine unzulässige Ableitung der punktweisen WZ-Identität wurde nicht gefunden.

Die Vollständigkeit des quadratischen Fortsetzungssystems wird dabei aus dem separat geprüften automatischen R19-Zweig übernommen. Die hier geprüfte neue Verbindung spezialisiert dessen Koeffizienten an der jetzt exakt nachgewiesenen Hodgeklasse. Sie behauptet weder Fortsetzung in höherer Ordnung noch Algebraizität.

## 1. Gewöhnliche Ableitungen und Residuen

Die ältere Normierung ist tatsächlich \(W=Q(v,\operatorname{Res}(\Omega/F_\psi))/c\) mit konstantem \(c\ne0\). Da \(\partial_\psi F=-6M\), erhält man durch direktes Ableiten die Faktoren

\[
6,\qquad 2!6^2=72,\qquad 3!6^3=1296.
\]

Insbesondere gilt \(B/A=(W'''/W'')/18\). Eine zusätzliche variable Eichung der holomorphen Form ist hier nicht vorhanden.

In \(r=24\pi^2\mathbf H^tJ\eta\) bleibt \(\eta\) konstant. Erst am ausgewerteten Punkt wird \(\eta=(a+b\theta+d\theta^2)\mathbf H(t_0)\) eingesetzt. Aus den bilinearen Nullidentitäten folgen

\[
E_{31}=-E_{22}=-K,\qquad E_{32}=\frac12\theta K,
\qquad K=(1-z)^{-1}.
\]

Dies liefert genau

\[
\frac{\theta^3r}{\theta^2r}
=-\frac{549}{1930}+\frac{z}{2(1-z)}=-\frac9{25},
\qquad \theta^2r=\frac{512}{5}\pi^2\ne0.
\]

Für \(W=C\psi^{-1}r\), \(\partial_\psi t=-6t/\psi\), ist der Operator für die \(j\)-te Ableitung
\(C\psi^{-j-1}\prod_{m=1}^j(-m-6\theta)\).
Die im Text angegebenen Polynome für \(j=2,3\) folgen. Wegen \(r=\theta r=0\) gilt daher

\[
\frac{W'''}{W''}=-\frac6\psi\left(1+\frac{\theta^3r}{\theta^2r}\right)
=-\frac{96}{25\psi_0}.
\]

Mit \(\psi_0^3=64i/27\) und \(C=-i/(48\pi^2)\) folgt auch unabhängig \(W''=-162/5\). Sämtliche Werte

\[
\frac BA=-\frac{16}{75\psi_0},\quad
\frac DA=\frac{3\psi_0^2}{25},\quad
\frac DB=-\frac43i,
\]

sowie \(A/c=-9/20\), \(B/c=12/(125\psi_0)\), \(D/c=-27\psi_0^2/500\) sind damit korrekt und nichtnull.

## 2. Der Koordinatenwechsel einschließlich der projektiven Omegaform

Sei \(\phi:Y\mapsto x\) gegeben durch \(x_5=\tau Y_5\), \(x_j=Y_j\) für \(j<5\), \(\tau=e^{-i\pi/6}\). Die projektive Eulerform transformiert sich mit der Determinante:

\[
\phi^*\Omega_x=\tau\Omega_Y,
\qquad \phi^*M_x=\tau M_Y,
\qquad \phi^*F_{\psi_0}=F_{\mathbb Q}.
\]

Die Polarisation bleibt unter dem Isomorphismus erhalten. Für die zurückgezogene Betti-Klasse folgt deshalb

\[
A=\tau^3A_{\mathbb Q},\qquad
B=\tau^4B_{\mathbb Q}.
\]

Für ein Produkt \(\prod_{j\in I}x_j^6\) mit \(|I|=3\) ist der vollständige Faktor einschließlich \(\Omega\)
\(\tau^{1+6\epsilon}\), \(\epsilon=1\) genau dann, wenn \(5\in I\). Daher

\[
D_{\mathbb Q}^{I}=\tau^{-1-6\epsilon}D
=(-1)^\epsilon\tau^{-1}D.
\]

Das Vorzeichen der Gruppe „mit 5“ ist also erforderlich. Wegen \(\psi_0\tau=4/3\) ergeben sich genau

\[
\frac{B_{\mathbb Q}}{A_{\mathbb Q}}=-\frac4{25},\quad
\frac{D_{\mathbb Q}^{\mathrm{ohne}\,5}}{A_{\mathbb Q}}=\frac{16}{75},\quad
\frac{D_{\mathbb Q}^{\mathrm{mit}\,5}}{A_{\mathbb Q}}=-\frac{16}{75}.
\]

## 3. Deformationskoordinaten und Gradienten

Aus \(t_ax^a=s_aY^a\) folgt \(s_a=\tau^{a_5}t_a\). Daher transformieren sich die beiden kubischen Formen als

\[
C_3(t)=\tau^{-3}C_3(s)=iC_3(s),
\qquad C_6(t)=C_6^{\mathrm{ohne}\,5}(s)-C_6^{\mathrm{mit}\,5}(s).
\]

Für die **Residuenkubik auf dem neuen Modell** muss zusätzlich \(\tau^{-1}\) berücksichtigt werden. Der vollständige Vergleich lautet

\[
B_{\mathbb Q}C_3(s)+D_{\mathbb Q}^{\mathrm{ohne}\,5}C_6^{\mathrm{ohne}\,5}(s)
+D_{\mathbb Q}^{\mathrm{mit}\,5}C_6^{\mathrm{mit}\,5}(s)
=\tau^{-1}[BC_3(t(s))+DC_6(t(s))]
=-\frac{4A_{\mathbb Q}}{75}\mathcal C(s).
\]

Dies bestätigt die im Text mitgeführte Omega-Kontrolle. Der skalare Faktor ist nichtnull. Der diagonale Koordinatenwechsel ist invertierbar; seine transpose Ableitung multipliziert den Gradienten mit einer invertierbaren Matrix. Die Gradienten-Nullstellenbedingungen sind damit tatsächlich äquivalent.

Das Skript zählt alle ungeordneten Tripel mit Wiederholung auf und prüft das Charakterkriterium modulo sechs. Es liefert die behaupteten 240, 20, 20 Monome; die Liste ist kein zufälliger Scan. Die Aufteilung der C6-Terme stimmt auch kombinatorisch: zehn dreielementige Träger enthalten 5, zehn nicht; pro Träger gibt es zwei zyklische Tripel.

## 4. Grenze der Folgerung

Das Modell ist über \(\mathbb Q\) definiert und die Betti-Klasse bleibt unter dem komplexen Isomorphismus rational. Daraus folgt keine Galois-Invarianz eines algebraischen Zyklus. Die Kubik beschreibt die vollständige Bedingung für zweite Jets auf dem gewählten lokalen Schnitt, unter den Eingaben des automatischen Zweigs. Weder ihre Nullstellenmenge noch die hier bestimmten Koeffizienten beweisen Fortsetzung in allen Ordnungen, Nichtalgebraizität oder eine Lösung der allgemeinen Hodge-Vermutung.
