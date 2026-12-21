# Die allgemeine Beweisaufgabe auf einem projektiven Bündel

6. Dezember 2026. Sei \(Y\) eine beliebige glatte komplexe projektive Varietät, \(E\) ein algebraisches Vektorbündel vom Rang \(r\ge1\), \(\pi:\mathbf P(E)\to Y\) dessen projektives Bündel und \(\xi=c_1(\mathcal O(1))\). Für eine rationale Klasse \(\alpha\in H^{2p}(Y,\mathbf Q)\) vom Typ \((p,p)\) sind äquivalent:

1. \(\alpha\) ist Klasse eines rationalen algebraischen Zyklus.
2. \(\xi^{r-1}\pi^*\alpha\) ist Klasse eines rationalen algebraischen Zyklus.
3. Es gibt einen rationalen algebraischen Zyklus \(Z\) auf \(\mathbf P(E)\) mit \(\pi_*\operatorname{cl}(Z)=\alpha\).

Aus 1 folgt 2 durch flachen Rückzug und Schnitt mit der algebraischen Hyperplanenklasse. Wegen \(\int_{\mathbf P^{r-1}}\xi^{r-1}=1\) und der Projektionsformel schiebt die Klasse aus 2 genau auf \(\alpha\) vor, also folgt 3. Aus 3 folgt 1, weil der eigentliche Vorschub algebraischer Zyklen mit der Zyklusklasse verträglich ist. Der Beweis gilt auch bei \(r=1\). [Projektive Bündelformel für Chowgruppen](https://stacks.math.columbia.edu/tag/02TX)

Für Rang zwei und die Konvention der eindimensionalen Quotienten gilt \(\xi^2-\pi^*c_1(E)\xi+\pi^*c_2(E)=0\), \(\pi_*1=0\) und \(\pi_*\xi=1\). In der eindeutigen Kohomologiezerlegung einer Klasse \(\pi^*a+\xi\pi^*b\) ist der Vorschub gerade \(b\). Ist die Klasse eines Zyklus auf dem Bündel vorgegeben, sind ihre beiden Komponenten algebraisch, wie auch unmittelbar aus der mit Zyklusklassen verträglichen Chow-Bündelformel folgt. Für die Schreibweise \(\Gamma=\pi^*\beta+\xi\pi^*\alpha\) erhält man konkret \(\alpha=\pi_*\Gamma\) und \(\beta=\pi_*(\xi\Gamma)-c_1(E)\alpha\). Dieser zweite Ausdruck gibt die Komponente direkt aus \(\Gamma\) zurück. Die entsprechende Vorrechnung hatte dafür lediglich eine Gleichung mit bereits bekannter \(\beta\) angegeben.

Diese bekannten Identitäten machen die offene Voraussetzung für einen Beweis sichtbar: Ein Verfahren müsste für jedes gegebene \(\alpha\) einen konkreten Zyklus mit genau diesem Vorschub konstruieren. Das Umschreiben von \(\alpha\) als Vorschub einer Kohomologieklasse erledigt die Konstruktion noch nicht.

Für eine generisch endliche surjektive projektive Abbildung \(f:Y'\to Y\) glatter projektiver Varietäten gleicher Dimension und vom Grad \(d\) gilt \(f_*f^*\alpha=d\alpha\). Wenn die Algebraizität des Rückzugs aus einer unabhängigen Konstruktion folgt, lässt sie sich durch rationalen Vorschub auf \(Y\) übertragen. Die Existenz einer solchen Konstruktion für jedes \(Y,\alpha\) bleibt offen. Vorherige Reduktion auf primitive Mittelklassen

Diese Notiz dokumentiert bekannte Projektions- und Bündelformeln als Kontrolle des allgemeinen Forschungszweigs. Sie setzt keine Eigenschaft der speziellen Dwork-Sextik voraus. [Problemstellung des Clay Mathematics Institute](https://www.claymath.org/millennium/hodge-conjecture/)
