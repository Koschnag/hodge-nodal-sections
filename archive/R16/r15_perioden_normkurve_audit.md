# R16 — Unabhängiger Audit der markierten Periodenkurve

Arbeitspräfix R15. Geprüft wurde `r15_perioden_normkurve.md` einschließlich des Endpunktschlusses. Die geometrische Betti-Markierung und die Periodenidentitäten aus R11–R14 werden in der bereits geprüften Form verwendet.

## 1. Bestätigte Reichweite

Die folgenden Aussagen sind durch die ausgeschriebene Rechnung abgesichert:

- Der Keim \(z(p)\) ist nicht algebraisch über \(\overline{\mathbf Q}(p)\).
- Für jedes feste nichtnull \(R\in\overline{\mathbf Q}[A,C]\) gibt es nur endlich viele \(\psi\in(0,1)\) mit \(R(A(\psi),C(\psi))=0\).
- Die normierte Schnittzahl \(F=Q(H,H)/(1-C)^2\) ist strikt fallend und strikt konvex, mit unterem Grenzwert \(32/9\).

Diese Aussagen beweisen weder die Irrationalität einzelner Werte noch Endlichkeit aller rationalen Punkte der Kurve. Über die Algebraizität des Keims **über \(\mathbf C(p)\)** wird nichts ausgesagt. Die in der Notiz gezogenen Grenzen sind richtig.

## 2. Die rationalen Projektivkoordinaten sind korrekt

Setze

\[
u=\frac{d_0f_0+d_4f_4}{f_2},\qquad
v=\frac{d_1f_1+d_3f_3}{f_2},
\]

\[
p=-\frac{C+1}{1-C},\qquad
z=\frac{A-(29/3)(C+1)}{1-C}.
\]

Die tatsächliche Periode der markierten Klasse \(H=A\alpha+C\beta_0+\beta_3\), geteilt durch den einen gemeinsamen Periodenskalar, ist exakt

\[
(1-C)f_2\,[z+2pu-2v].
\]

Bei der zweiten Hodgebedingung werden die Klassenkoeffizienten \(A,C\), und damit \(p,z\), als konstant behandelt. Nach der bereits erfüllten ersten Gleichung bleibt deshalb \(pu'-v'=0\). Somit

\[
p=v'/u',\qquad z=2(v-pu).
\]

Es wird kein Ableiten einer bewegten Klasse mit dem Ableiten einer festen Periode verwechselt. Die Transformation zwischen \((A,C)\) und \((p,z)\) ist birational über \(\mathbf Q\), sodass die Behauptung über \(\overline{\mathbf Q}\)-Polynomrelationen wirklich dieselbe bleibt.

## 3. Unabhängige Kontrolle des ersten transzendenten Koeffizienten

Die Gamma-Reflexion und -Duplikation ergeben aus den festgelegten \(d_m\)

\[
\tau=d_1=\frac{3\Gamma(1/3)^6}{4\pi^3},\quad
d_0=\tau^2/18,\quad d_3=8/\tau,\quad d_4=4/(3\tau^2).
\]

Für \(x=\psi/\tau\), \(\kappa=\tau^6\) sind die ersten relevanten Koeffizientendifferenzen

\[
c_{0,1}-c_{2,1}=-701/20160,\qquad
c_{1,1}-c_{2,1}=-473/20160.
\]

Damit erhält man unabhängig

\[
u=\frac1{18x^2}+\frac43x^2-\frac{701\kappa}{362880}x^4+O(x^8),
\quad
v=\frac1x+8x-\frac{473\kappa}{20160}x^5+O(x^7).
\]

Differenzieren und Dividieren liefert die in der Hauptnotiz angegebenen Reihen

\[
p=9x\bigl(1-8x^2+24x^4+d x^6+O(x^8)\bigr),
\quad d=107\kappa/2240-192,
\]

\[
z(x)=x^{-1}+24x-48x^3+E x^5+O(x^7),
\quad E=384-151\kappa/2520.
\]

Zur Kontrolle des entscheidenden \(p^5\)-Koeffizienten wurde **kein Reihenreversionsalgorithmus** benutzt. Die formale Residuentransformation und Integration eines formalen Differentials geben für \(n\ge1\)

\[
[p^n]z(x(p))
=\operatorname{Res}_{x=0}\frac{z(x)p'(x)}{p(x)^{n+1}}\,dx
=\frac1n[x^{n-1}]z'(x)\left(\frac{x}{p(x)}\right)^n.
\tag{1}
\]

Diese Identität ist auch bei dem einfachen Pol von \(z\) zulässig. Für \(n=5\) gilt

\[
\left(\frac{x}{p(x)}\right)^5
=9^{-5}\left(1+40x^2+840x^4+
\left(13120-\frac{107\kappa}{448}\right)x^6+O(x^8)\right).
\]

Die benötigte Koeffizientensumme in (1) lautet deshalb

\[
\frac{-13120+(107/448)\kappa+24\cdot840-144\cdot40+5E}
{5\cdot9^5}
=\boxed{\frac{640}{59049}-\frac{7\kappa}{34012224}}.
\]

Insbesondere stimmen Vorzeichen, Nenner und die Nichtnullheit des \(\kappa\)-Koeffizienten. Dieselbe Formel für \(n=1,3\) ergibt \(16/9\) und \(40/729\). Der führende Term ist \(9/p\).

## 4. Primärquelle und Algebraizitätswiderspruch

Nesterenkos Original wurde unabhängig geöffnet; die Formel von **Corollary 5, Druck-S. 1321 / PDF-S. 3**, wurde zusätzlich im Screenshot gelesen. Sie besagt tatsächlich die algebraische Unabhängigkeit von \(\pi,e^{\pi\sqrt3},\Gamma(1/3)\). Insbesondere ist der nichtkonstante Monomquotient

\[
\kappa=(3/4)^6\Gamma(1/3)^{36}/\pi^{18}
\]

transzendent. Algebraische Unabhängigkeit über \(\mathbf Q\) bleibt über der algebraischen Erweiterung \(\overline{\mathbf Q}\) erhalten.

Primärtext: [Yu. V. Nesterenko, _Modular functions and transcendence questions_](https://www.mathnet.ru/links/355e03356dc6fc78fd3325bc9aee1841/sm158_eng.pdf), [DOI](https://doi.org/10.1070/SM1996v187n09ABEH000158).

Da \(p'(0)=9/\tau\ne0\), ist \(p\) wirklich eine lokale holomorphe Koordinate. Der Keim

\[
w(p)=\frac{z(p)-9/p-(16/9)p-(40/729)p^3}{p^5}
\]

ist holomorph und hat einen transzendenten konstanten Koeffizienten. Wäre \(w\) algebraisch über \(\overline{\mathbf Q}(p)\), ließe sich eine nichtnull Polynomrelation so durch eine gemeinsame Potenz von \(p\) kürzen, dass ihre Spezialisierung bei null ein nichtnull Polynom in \(w\) bliebe. Dessen Nullstelle \(w(0)\) wäre algebraisch. Der Widerspruch ist vollständig; weder eine ungeprüfte Newton–Puiseux-Annahme noch eine rationale Normierung der Hilfsvariable \(x\) wird benutzt.

## 5. Endlichkeit der Schnitte: die beiden Ränder sind tatsächlich kontrolliert

Im Inneren von \(I\) sind \(A,C\) analytisch, weil der in R13 geprüfte Wronskiannenner nicht verschwindet. Ein nichtnull \(R\in\overline{\mathbf Q}[A,C]\) ergibt nach Abschnitt 4 keine identisch verschwindende Funktion. Ihre inneren Nullstellen sind daher isoliert.

Bei \(\psi=0\) sind alle Fermatperioden holomorph; die Determinantenquotienten \(A,C\) sind meromorph. Bei \(\psi=1\) hat die ausgeschriebene Picard–Fuchs-Gleichung eine reguläre Singularität. Das Indizialpolynom

\[
-3\rho(\rho-1)(\rho-2)(\rho-3)(2\rho-3)
\]

ist korrekt. Die integerdifferierenden Exponenten allein würden logarithmische Terme nicht ausschließen. Die Notiz ergänzt aber die entscheidende richtige Eingabe: Die tatsächliche Picard–Lefschetz-Monodromie erfüllt \(T_0^2=1\). Nach \(\xi=\sqrt{1-\psi}\) sind die Lösungen einwertig. Reguläre Singularität gibt moderates Wachstum; die einwertigen Lösungen sind damit meromorph bei \(\xi=0\). Ihre \(\psi\)-Ableitungen bleiben meromorph, weil \(\partial_\psi=-(2\xi)^{-1}\partial_\xi\). Dasselbe gilt für alle verwendeten Determinantenquotienten.

Somit kann \(R(A,C)\) an keinem Randpunkt unendlich viele gegen diesen Punkt häufende Nullstellen besitzen. Ein inneres kompaktes Restintervall enthält ebenfalls nur endlich viele Nullstellen. Der globale Endlichkeitsschluss auf \((0,1)\) ist gerechtfertigt und benutzt an der rechten Grenze keine ungeprüfte Invertierbarkeit von \(p\).

## 6. Normrechnung und ihre Grenzen

Die Gramidentität

\[
54Q(H,H)=(3A-29(C+1))^2+32(C+1)^2-864(C-1)^2
\]

ergibt genau \(F=z^2/6+16p^2/27-16\). Aus \(z_p=-2u\), \(u>0\), \(u'<0\), \(p'>0\) folgen \(z_p<0\) und \(z_{pp}>0\). Zusammen mit \(z(1^-)=32/3\) ist deshalb \(F_{pp}>0\).

Die Negativität von \(F_p\) wird in der Notiz nicht allein aus Konvexität geschlossen. Die separat verwendeten R13-Schranken \(d_1/d_3>6\) und \(H_2(1)<2\) implizieren \(u(1)>4/3\), also \(F_p(1^-)<-224/27<0\). Die steigende Ableitung bleibt somit auf dem gesamten Intervall negativ. Auch die asymptotischen Aussagen für die anders normierte Funktion \(q(C)=Q(H,H)\) stimmen. Aus der Konvexität von \(F\) wird richtigerweise keine Eindeutigkeit des Minimums von \(q\) abgeleitet.

Das vorhandene Programm `r15_perioden_normkurve.py` wurde zusätzlich unverändert ausgeführt und endete mit Exitcode 0 sowie `all exact tests passed`. Es bestätigte unter anderem den Koeffizienten \(-7/34012224\) vor \(\kappa p^5\), die direkte Periodendeterminantenherleitung und das Indizialpolynom.

**Abschließendes Urteil:** Die angegebenen strukturellen Aussagen sind bestätigt. Sie liefern keine Entscheidung, ob die Kurve einen rationalen Punkt \((p,z)\) mit \(0<p<1\) besitzt; ebenso liefern sie keinen neuen algebraischen Zyklus.

## Zusatz: uniformer Schnittzahlbound für festen Grad

Der anschließend ergänzte Abschnitt 6.1 der Hauptnotiz wurde ebenfalls gelesen und bestätigt. Für jedes feste \(D\) existiert eine endliche, hier nicht effektiv bestimmte Schranke \(N(D)\), sodass jeder nichtnull Ausdruck \(R(A,C)\) mit \(R\in\overline{\mathbf Q}[A,C]\) vom Gesamtgrad höchstens \(D\) auf \((0,1)\) höchstens \(N(D)\) Nullstellen besitzt, auch mit analytischen Vielfachheiten gezählt.

Die gemeinsame meromorphe Fortsetzung in \(\xi=\sqrt{1-\psi}\) lässt sich auf einer zusammenhängenden Umgebung von \([0,1]\) wählen. Nach Verkleinerung liegen mögliche Pole nur an den beiden Randpunkten; andernfalls genügte auch das Entfernen der endlich vielen Pole einer etwas größeren kompakten Umgebung. Ein gemeinsamer Polausgleich für Grad \(D\) macht alle eingesetzten Monome holomorph und ist im offenen reellen Intervall nichtnull.

Entscheidend ist der in der Notiz ausdrücklich verwendete **Bildraum** \(W_D\) der Einsetzungsabbildung. Ein möglicher komplexer Relationskern wird damit wirklich herausquotientiert. Auf der Einheitssphäre von \(W_D\) ist jede Funktion nichtnull. Für jede solche Funktion wählt man ein relativ kompaktes Gebiet mit stückweise glattem Rand, das \([0,1]\) enthält und auf dessen Rand die Funktion nicht verschwindet. Die Abbildung aus dem endlichdimensionalen Raum in die stetigen Funktionen auf diesem Rand ist stetig. Rouché gibt deshalb für eine Normumgebung dieser Funktion eine gemeinsame endliche Schranke der Nullstellenzahl. Eine endliche Überdeckung der kompakten Einheitssphäre liefert \(N(D)\).

Satz A garantiert schließlich, dass jedes nichtnull Polynom über \(\overline{\mathbf Q}\) ein nichtnull Element dieses Bildraums erzeugt. Eine Kompaktheit der ursprünglichen Koeffizientensphäre allein wäre bei einem möglichen komplexen Relationskern unzureichend; dieser Fehler liegt hier gerade nicht vor. Die Schranke hängt vom festen Grad und der fest markierten Kurve ab. Eine berechnete Schranke, ein gemeinsamer Bound über alle Grade oder Endlichkeit sämtlicher rationaler Punkte wird daraus nicht gewonnen.
