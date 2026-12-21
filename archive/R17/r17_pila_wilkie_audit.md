# R17 — Gegenaudit des Pila–Wilkie-Schlusses

**Stand: 5. Dezember 2026.** Geprüft wurden `r17_perioden_zaehlung.md`, das zugehörige Programm und Zertifikat sowie die vorausgesetzten Randfortsetzungen und Normschranken aus R15/R16. Die Originalfassung von Pila–Wilkie wurde erneut nachgelesen. Dieser Audit ist eine interne mathematische Gegenprüfung, keine formale Verifikation und keine externe Begutachtung.

## Ergebnis

Der Schluss ist korrekt: Für die festgelegte geometrische Markierung auf dem ganzen offenen Segment \(0<\psi<1\) gilt für verschiedene rationale invariante Hodge-Linien

\[
N(H)\ll_\varepsilon H^\varepsilon,
\qquad
M(K)\ll_\varepsilon K^\varepsilon.
\]

Dabei bezeichnet \(H\) die Projektivhöhe des primitiven Koordinatenvektors und \(K\) die geometrische Norm desselben primitiven Erzeugers im rationalen Koordinatengitter \(L\). Die Normschranke ist keine Aussage über beliebige rationale Skalierungen, alle integralen Vielfachen oder das noch nicht identifizierte integrale Betti-Gitter.

## 1. Definierbarkeit trotz unbeschränkten Bildes

Die Eingabe aus R16 ist eine gemeinsame meromorphe Fortsetzung von \(A(1-\xi^2),C(1-\xi^2)\) auf eine komplexe Umgebung des kompakten Intervalls \([0,1]\). Die Wahl einer zusammenhängenden Umgebung ist durch analytische Fortsetzung der festgelegten Zweige möglich; der endliche Doppelbasiswechsel beseitigt die tatsächliche involutorische Konifoldmonodromie. Auf dem offenen reellen Intervall gibt es keine Pole.

Nach Verkleinerung der Umgebung bleiben nur mögliche Randpole. Ein ausreichend großes \(m\) macht mit \(h(\xi)=\xi^m(1-\xi)^m\) beide Funktionen \(hA,hC\) auf einer Umgebung des gesamten kompakten Intervalls reell analytisch. Nach einer affinen Umparametrisierung sind ihre Einschränkungen Funktionen der Struktur \(\mathbf R_{\rm an}\). Die Bildkurve kann durch die Formel

\[
\exists\xi\;(0<\xi<1\ \land\ h(\xi)x=(hA)(\xi)\ \land\ h(\xi)y=(hC)(\xi))
\]

definiert werden. Wegen \(h\ne0\) im Inneren ist diese Beschreibung exakt. Sie verlangt keine Beschränktheit von \(x,y\). Eine Aufteilung in kompakte Teilintervalle mit nichtuniformen Konstanten wird daher nicht benötigt.

## 2. Der algebraische Teil ist leer

Die Kurve ist wegen der strikten Monotonie von \(C\) der Graph einer stetigen Funktion über einem Intervall in der zweiten Koordinate. Eine positive dimensionale zusammenhängende semialgebraische Teilmenge enthielte einen nichttrivialen semialgebraischen Bogen. Dessen Projektion auf die zweite Koordinate enthält ein offenes Intervall; die entsprechende Parameterteilmenge enthält damit ebenfalls ein offenes Intervall.

Ein semialgebraischer Bogen in der Ebene hat einen echten algebraischen Zariskiabschluss und erfüllt daher eine nichtnull reelle Polynomrelation. Diese Relation würde auf einem offenen Stück unserer analytischen Kurve gelten und durch den Identitätssatz auf dem gesamten verbundenen Segment. Das widerspricht der zuvor unabhängig geprüften komplexen Nichtalgebraizität aus Katz-Monodromie und dominanter Grassmannprojektion. Somit ist \(\mathcal C^{\rm alg}=\varnothing\).

## 3. Der tatsächlich zitierte Zählsatz

Pila–Wilkie, *The rational points of a definable set*, [Autorenfassung](https://eprints.maths.manchester.ac.uk/942/1/The_rational_points.pdf), Theorem 1.8, ist für beliebige definierbare \(X\subset\mathbf R^n\) formuliert. Eine Beschränktheitsannahme steht dort nicht. Definition 1.3 verwendet

\[
H(a/b)=\max(|a|,b),\quad \gcd(a,b)=1,\ b>0,
\qquad H(x_1,\dots,x_n)=\max_i H(x_i),
\]

und Definition 1.5 den algebraischen Teil als Vereinigung der positiven dimensionalen verbundenen semialgebraischen Teilmengen. Alle Voraussetzungen des aufgerufenen Satzes sind daher erfüllt.

## 4. Höhe und Norm sind richtig miteinander verglichen

Für den primitiven Vertreter \((a,b,0,0,d)\) mit \(d>0\) gilt \(A=a/d,C=b/d\). Das einzelne Kürzen von \(a/d\) oder \(b/d\) kann Zähler und Nenner nur verkleinern. Somit ist

\[
H_{\rm aff}(A,C)\le H_{\rm proj}([a:b:d]).
\]

Pila–Wilkie schätzt also tatsächlich eine Obermenge der in \(N(H)\) gezählten Punkte ab. Ein umgekehrter Höhenvergleich wird nicht benötigt. Wegen der Monotonie von \(C\) zählt jeder rationale Kurvenpunkt genau einen Parameter im Segment.

Aus \(C<-1\) und \(A+C>61/3\) folgt \(b<-d\), \(a>|b|\) und daher \(H_{\rm proj}=a\). Mit \(u=-b-d>0\) ergibt die geometrische Gramform

\[
18Q=3a^2-1152d^2+3u^2+(58a-1152d)u.
\]

Die bereits zertifizierte Schranke \(a/d>97/2\) macht den letzten Koeffizienten positiv und gibt \(d^2<4a^2/9409\). Deshalb

\[
Q>\frac{23619}{169362}a^2
=\frac{7873}{56454}a^2>\frac19a^2,
\qquad H_{\rm proj}<3\sqrt Q.
\]

Anwendung der Höhenschranke mit Exponent \(2\varepsilon\) liefert \(M(K)\le N(3\sqrt K)\ll_\varepsilon K^\varepsilon\). Die endliche Vereinigung der sechs geometrisch transportierten radialen Segmente ändert nur die implizite Konstante.

## 5. Präzisierung und Aussagegrenzen

Empfohlen wurde nur eine zusätzliche explizite Definition des Koordinatengitters im Beweistext:

\[
L=\mathbf Z\alpha\oplus\mathbf Z\beta_0\oplus\mathbf Z\beta_1\oplus\mathbf Z\beta_2\oplus\mathbf Z\beta_3.
\]

Dieses Gitter ist nicht als tatsächliche integrale Betti-Kohomologie identifiziert. Der Satz zählt primitive Richtungen. An einem einzigen rationalen Hodgepunkt gäbe es bereits \(\asymp\sqrt K\) ganzzahlige Vielfache einer festen positiven Klasse bis Norm \(K\); solche Vielfachen werden ausdrücklich nicht gezählt.

Die asymptotische Schranke ist nicht effektiv gemacht, beweist weder Endlichkeit noch Leere der rationalen Punktmenge und findet keinen neuen speziellen Hodgepunkt. Sie ist eine überprüfte Anwendung bekannter allgemeiner Sätze auf den vorliegenden markierten Periodenbogen.
