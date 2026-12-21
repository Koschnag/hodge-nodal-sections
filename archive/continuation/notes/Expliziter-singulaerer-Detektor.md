# Ein konkreter singulärer Schnitt erkennt eine primitive Klasse

6. Dezember 2026. Auf der glatten Sextik \(X_{10}\) nehmen wir die explizite Fläche \(Z_3\) mit \(q=x^2+y^2+z^2=0,\ q'=u^2+v^2+w^2=0,\ P=3Q\), wobei \(P=xyz,\ Q=uvw\). Ihre rationale algebraische Klasse \(\alpha=[Z_3]-2h^2\) ist primitiv und hat Selbstschnitt \(96\). Wir konstruieren hier einen irreduziblen singulären amplen Divisor, auf dessen Auflösung ihr Rückzug nicht verschwindet. Damit lässt sich das allgemeine Detektionskriterium an einer wirklichen nichtverschwindenden Klasse auf dieser vierdimensionalen Varietät prüfen. Fläche und Schnittzahlen · Allgemeines Kriterium

Setze \(D=X_{10}\cap\{q=0\}\). Seine Klasse ist \(2h\). Nach dem Lefschetzsatz ist die Picardgruppe von \(X\) gleich \(\mathbf Z h\). Jeder effektive Primdivisor hat einen positiven Koeffizienten relativ zu \(h\), wie sein Grad zeigt. Wäre \(D\) reduzibel oder nicht reduziert, bestünde sein Divisorzyklus aus zwei Hyperplanenklassen, mit Wiederholung erlaubt. Jeder effektive Divisor der Klasse \(h\) ist der Schnitt mit einer Linearform der umgebenden \(\mathbf P^5\). Das folgt aus der Restriktionssequenz für \(\mathcal O(1)\). Also wäre \(q|_X\) bis auf einen von null verschiedenen Skalar das Produkt zweier Linearformen. Ein quadratisches Polynom im Ideal der Sextik ist null. Die Faktorisierung müsste schon in \(\mathbf P^5\) gelten, im Widerspruch dazu, dass die Quadrik \(q\) Rang drei hat. Folglich ist \(D\) irreduzibel und reduziert.

Auf \(x=y=z=0,\ u^6+v^6+w^6=0\) verschwindet das Differential von \(q\). Damit ist \(D\) entlang dieser Fermatkurve singulär. An einem Toruspunkt von \(Z_3\) sind die Differentiale von \(q\) und der Sextikform \(F\) dagegen unabhängig. Andernfalls müssten sämtliche letzten drei Ableitungen von \(F\) verschwinden. Daraus folgte \(u^6=v^6=w^6=(5/3)PQ\). Mit \(P=3Q\) und \(Q\ne0\) ergäbe Multiplikation \(1=5^3\), ein Widerspruch. Das Differential von \(q\) ist an diesen Punkten nicht null. Daher liegt \(Z_3\) mit seinem generischen Punkt im glatten Gebiet von \(D\).

Wähle eine glatte projektive Auflösung \(\pi:\widetilde D\to D\), die über dem glatten Gebiet ein Isomorphismus ist, und bezeichne mit \(f:\widetilde D\to X\) die Komposition. Die strikte Transformierte \(\widetilde Z_3\) schiebt birational auf \(Z_3\) vor. Deshalb gilt
\[
 \int_{\widetilde Z_3} f^*\alpha
 =\int_{Z_3}\bigl([Z_3]-2h^2\bigr)
 =120-2\cdot12=96 .
\]
Das ist eine positive Detektion mit konkreter Gleichung und Testfläche. Für jeden glatten Gesamtschnitt aus demselben sehr amplen System \(|2h|\) verschwindet die Restriktion dieser primitiven Mittelklasse. Die Flächenkonstruktion liefert hier die gesuchte Detektionsfläche, weil \(\alpha\) unabhängig algebraisch vorliegt. Die Konstruktion aus einer beliebigen unbekannten Hodge-Klasse bleibt offen.

Die Quelle der Klasse lässt sich ebenfalls explizit schreiben. Die Dominanz von der Fermatkurve \(\mathcal F_{12}=\{U^{12}+V^{12}=T^{12}\}\) auf \(C=\{a^2+b^2+c^2=0,\ abc=r^3\}\) aus dem Flächenbeweis ist global die Abbildung
\[
 [U:V:T]\longmapsto[U^6-T^6:i(U^6+T^6):2U^3T^3:\kappa UV^4T],
 \qquad\kappa^3=-2i .
\]
Alle vier Formen haben Grad sechs und keinen gemeinsamen Nullpunkt auf der Fermatkurve. Wegen \(\deg C=6\) ist ihr Grad \(12\cdot6/6=12\). Der Graphabschluss der konstruierten rationalen Abbildung \(\mathcal F_{12}^2\dashrightarrow Z_3\) schiebt als Fundamentalzyklus auf \(432[Z_3]\) vor. Die Jacobische einer Fermatkurve ist von CM-Typ. Der hier benötigte Transfer folgt bereits aus den Gleichungen der Abbildung. [Lim, Jacobian of a cyclic quotient of a Fermat curve](https://doi.org/10.1017/S0027763000003901)

Auf der projektbezogenen diagonalinvarianten primitiven Richtung hat diese konkrete Klasse Projektorwert null. Wer in der Suche eine neue Fläche vorschlägt, muss ihre Zugehörigkeit zu dieser Richtung gesondert durch die Symmetrie- und Schnittrechnung nachweisen.
