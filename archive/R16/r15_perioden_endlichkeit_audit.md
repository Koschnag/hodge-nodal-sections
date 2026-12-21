# R16 — Zweiter unabhängiger Audit der arithmetischen Schlusskette

Geprüft wurden `r15_perioden_normkurve.md`, das zugehörige Programm und Zertifikat sowie die geometrische Monodromiemarkierung in `r14_perioden_spezialpunkt.md`, insbesondere Abschnitt 4.2 und die ausgeschriebene Matrix von \(T_0\). Schwerpunkt sind Sätze A und B der Periodennotiz. Die ergänzende gesamte Normanalyse in Satz C ist nicht Gegenstand dieses zweiten Audits.

**Ergebnis:** Die Aussage ist korrekt: Für jedes feste nichtnull Polynom \(R\in\overline{\mathbf Q}[U,V]\) gibt es nur endlich viele \(\psi\in(0,1)\) mit \(R(A(\psi),C(\psi))=0\). Der Beweis benötigt weder eine inverse lokale \(p\)-Koordinate am Konifoldrand noch eine unbewiesene Rationalität eines Periodenwerts. Die tatsächliche endliche Monodromie ist für den Randbeweis wesentlich.

## 1. Die transzendente Konstante ist richtig eingesetzt

Als externe Eingabe verwendet die Periodennotiz den genau bezeichneten Satz von Nesterenko, *Modular functions and transcendence questions*, Sbornik Math. 187:9 (1996), Corollary 5, S. 1321: insbesondere sind \(\pi\) und \(\Gamma(1/3)\) algebraisch unabhängig. Der vorliegende Audit prüft die Schlusskette ab dieser Eingabe; der Hauptlauf hat die genannte Originalstelle gesondert geprüft.

Damit ist

\[
\kappa=\tau^6=\left(\frac34\right)^6
\frac{\Gamma(1/3)^{36}}{\pi^{18}}
\]

transzendent. Eine algebraische \(\kappa\) würde unmittelbar eine nichtnull Polynomrelation zwischen \(\Gamma(1/3)\) und \(\pi\) über \(\overline{\mathbf Q}\) liefern. Algebraische Unabhängigkeit über \(\mathbf Q\) bleibt unter algebraischer Erweiterung des Koeffizientenkörpers erhalten: Alternativ kann man die Norm einer solchen Relation aus einem endlichen Zahlkörper nach \(\mathbf Q\) nehmen.

Die Hilfsvariable \(x=\psi/\tau\) wird in der Notiz korrekt nur zur Rechnung verwendet. Die für die Arithmetik maßgeblichen Koordinaten \(p,z\) bleiben rationale Ausdrücke in den fest markierten Betti-Koordinaten \(A,C\).

## 2. Unabhängige Kontrolle des entscheidenden Laurentkoeffizienten

Der vollständige vorhandene Testlauf wurde erneut mit Exit 0 ausgeführt. Zusätzlich lässt sich der entscheidende Koeffizient ohne erneute vollständige Reiheninversion kontrollieren.

Aus den berechneten Reihen beginnen die \(\kappa\)-Anteile bei festem \(x\) mit

\[
p_\kappa=\frac{963}{2240}x^7+O(x^9),\qquad
z_\kappa=-\frac{151}{2520}x^5+O(x^7).
\]

Beim Übergang zu **festem \(p\)** ist die Variation

\[
\left.\partial_\kappa z\right|_p
=z_\kappa-z_x\frac{p_\kappa}{p_x}.
\]

Mit \(z_x=-x^{-2}+O(1)\), \(p_x=9+O(x^2)\) erhält man

\[
\left(-\frac{151}{2520}+\frac{963}{9\cdot2240}\right)x^5
=-\frac7{576}x^5.
\]

Wegen \(x=p/9+O(p^3)\) ist der gesuchte Koeffizient somit unabhängig bestätigt:

\[
\boxed{[\kappa p^5]z(p)=-\frac7{34012224}\ne0.}
\]

Höhere Potenzen von \(\kappa\) und die nicht verwendeten hypergeometrischen Koeffizienten beginnen erst in höheren Ordnungen. Zusammen mit den exakt geprüften niedrigeren Termen ist daher

\[
z(p)=\frac9p+\frac{16}{9}p+\frac{40}{729}p^3+
\left(\frac{640}{59049}-\frac7{34012224}\kappa\right)p^5+O(p^7)
\]

die erforderliche exakte Laurententwicklung.

## 3. Warum daraus jede feste algebraische Relation ausgeschlossen wird

Setze

\[
w(p)=\frac{z(p)-9/p-(16/9)p-(40/729)p^3}{p^5}.
\]

Dieser Keim ist holomorph und \(w(0)\) transzendent. Wäre \(z\) algebraisch über \(\overline{\mathbf Q}(p)\), so wäre es auch \(w\). Eine nichtnull Polynomrelation \(S(p,w(p))=0\) kann durch die höchste gemeinsame \(p\)-Potenz ihrer Koeffizienten dividiert werden. Danach ist \(S(0,Y)\) ein nichtnull Polynom über \(\overline{\mathbf Q}\). Auswertung bei null würde \(S(0,w(0))=0\) ergeben, ein Widerspruch.

Dabei wird keine pauschale Rationalitätsbehauptung für sämtliche Taylor-Koeffizienten vorausgesetzt. Auch ein Newton–Puiseux-Satz ist nicht nötig.

Die Transformation

\[
C=-\frac{1+p}{1-p},\qquad
A=\frac{2z-(58/3)p}{1-p}
\]

ist birational über \(\mathbf Q\). Daher wird jedes \(0\ne R(A,C)\in\overline{\mathbf Q}[A,C]\) zu einem nichtnull rationalen Ausdruck in \(p,z\), nach Beseitigung der Nenner zu einer nichtnull Polynomrelation. Das Ausschließen eines einzigen speziellen Polynoms wäre nicht genug; die Birationalität sichert hier ausdrücklich den Schluss für **jedes** nichtnull \(R\).

Eine Relation auf irgendeinem offenen Teilintervall setzt sich analytisch bis zum Fermatkeim fort und wird dort durch das vorstehende Argument ausgeschlossen. Folglich ist \(R(A(\psi),C(\psi))\) für jedes solche \(R\) nicht identisch null.

## 4. Beide Ränder sind ausreichend kontrolliert

Am Fermatpunkt \(\psi=0\) sind die Perioden \(P,B,N\) holomorph. Die Formeln

\[
C=\frac{NP'-N'P}{PB'-P'B},\qquad
A=\frac{BN'-B'N}{PB'-P'B}
\]

geben somit meromorphe Keime. Der gemeinsame Nenner ist nicht identisch null, was schon seine nichtnull Anfangsentwicklung und auf dem offenen Intervall die bekannte Positivität zeigen. Pole verursachen deshalb keine Nullstellenhäufung.

Am anderen Rand ist die ausgeschriebene Picard–Fuchs-Gleichung regulär singulär. Entscheidend ist zusätzlich die **tatsächliche** Monodromierelation \(T_0^2=1\), die aus der geometrischen Picard–Lefschetz-Spiegelung stammt. Auf dem verwendeten Dreierraum steht sie ausdrücklich als

\[
T_0=\begin{pmatrix}0&1&19\\1&0&-19\\0&0&1\end{pmatrix},
\qquad T_0^2=I.
\]

Die quadratische Basisänderung \(\rho^2=1-\psi\) tötet diese Monodromie. Die fortgesetzten Perioden sind damit auf einer punktierten \(\rho\)-Scheibe einwertig. Reguläre Singularität liefert moderates Wachstum; eine einwertige holomorphe Funktion auf einer punktierten Scheibe mit solchem Wachstum hat höchstens einen Pol. Die Perioden sind also meromorph bei \(\rho=0\).

Auch ihre Ableitungen nach \(\psi\) sind meromorph, denn

\[
\partial_\psi=-\frac1{2\rho}\partial_\rho.
\]

Damit sind die Determinantenquotienten \(A,C\) meromorph in \(\rho\). Für dieses Argument ist weder die Umkehrbarkeit von \(p\) am Rand noch eine Festlegung seiner möglichen Ramifikationsordnung erforderlich.

Die Indizialexponenten \(0,1,2,3,3/2\) **allein** hätten wegen der Resonanzen nicht genügt, logarithmische Terme auszuschließen. Die in der Notiz ausdrücklich verwendete involutive geometrische Monodromie schließt diese Lücke. Eine unipotente nichttriviale Jordan-Komponente wäre mit \(T_0^2=1\) in Charakteristik null unvereinbar.

## 5. Endlichkeit und ihre genaue Bedeutung

Für festes \(R\ne0\) ist \(g(\psi)=R(A(\psi),C(\psi))\) im Inneren holomorph und nicht identisch null. Seine Nullstellen sind dort isoliert. An beiden Rändern besitzt es nach den angegebenen lokalen Koordinaten eine meromorphe Fortsetzung. Ein nichtnull meromorpher Keim kann keine Folge verschiedener Nullstellen gegen seinen Mittelpunkt haben. Eine solche Fortsetzung kann auch nicht identisch null sein, weil dies durch den Identitätssatz \(g\equiv0\) im Inneren erzwingen würde.

Es gibt daher an jedem Rand eine kleine Umgebung ohne weitere gegen den Rand laufende Nullstellen. Auf dem verbleibenden kompakten inneren Intervall gibt es wegen Isoliertheit nur endlich viele. Das beweist das Korollar.

Die Aussage liefert weder:

- die Irrationalität der einzelnen Werte \(A(\psi),C(\psi)\) oder \(p,z(p)\);
- die Endlichkeit oder Nichtexistenz **aller** rationalen Punkte der Kurve;
- einen einheitlichen Schnittzahlbound für verschiedene Polynome \(R\);
- die Transzendenz von \(z\) über \(\mathbf C(p)\);
- die Algebraizität einer möglicherweise auftretenden rationalen Hodgeklasse.

Die Periodennotiz trennt diese Aussagen korrekt. Die geprüfte Schlusskette ist damit abgeschlossen, ohne den verbleibenden Rationalitäts- oder Hodge-Vermutungsrest stillschweigend zu entscheiden.
