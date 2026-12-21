# Unabhängige Gegenprüfung des neuen Viererperiodenausschlusses

4. Dezember 2026. Gegenprüfung des von periods_r10 entwickelten Arguments. Ergebnis: Die Phasen, die Gamma-Normierungen, die Koeffizientenschranken und der Schluss für den vierdimensionalen rationalen Raum sind korrekt. Die endlichen symbolischen Kontrollen stehen in r10_modular_perioden_audit.py und wurden mit Exitcode null ausgeführt.

## 1. Geometrische Klassen und exakte Phasen

Sei \(\zeta=e^{2\pi i/6}\), und sei \(\beta_j=T_{\zeta^j}\alpha\) der tatsächliche Konifoldtransport um \(\zeta^j\), mit der aus dem Zugang zu \(1\) geometrisch rotierten Schleife. Alle Klassen werden anschließend auf dem Gebiet \(U\) aus R05 vom Fermatpunkt aus transportiert.

Die Faserisomorphie

\[
R_j:X_\psi\longrightarrow X_{\zeta^j\psi},
\qquad x_0\longmapsto\zeta^{-j}x_0
\]

liefert \(R_j^*\omega_{\zeta^j\psi}=\zeta^{-j}\omega_\psi\) und
\(R_j^*\alpha_{\zeta^j\psi}=(-1)^j\alpha_\psi\). Letzteres ist am Fermatpunkt die Parität der beiden Ebenenorbits und gilt anschließend durch Natürlichkeit des Transports.

Für die entsprechend rotierten Schleifen gilt dieselbe Klassenrelation für \(\beta_j\) und \(\beta_0\). Bei gemeinsamer Periodennormierung folgt daher

\[
B_j(\psi)=\zeta^{2j}B_0(\zeta^{-j}\psi),
\qquad B_0=P_0-2D.
\]

Der Faktor ist festgelegt; ein unbekannter relativer komplexer Skalar darf hier nicht eingeführt werden. Ebenso wird kein ungeprüfter Companionindex an die Stelle des geometrischen Schleifenindex gesetzt.

## 2. Die Fermatkoeffizienten

Setze

\[
f_m(\psi)=\psi^m\sum_{n\ge0}c_{m,n}\psi^{6n},\qquad
c_{m,n}=\frac{((m+1)/6)_n^5}
{\prod_{\ell=1}^5((m+1+\ell)/6)_n}.
\]

Alle Koeffizienten sind positiv, und \(P_0=f_2\). Die korrekte Fermatentwicklung der in R09 exakt normierten Reflexionsperiode ist

\[
D=\sum_{m=0}^4(-1)^m d_m f_m,\qquad d_m>0.
\]

Die Vorzeichen folgen aus den Gammafaktoren: Im Residuum bei \(s=-m/6\) haben genau \(m\) der übrigen Faktoren Argument im Intervall \((-1,0)\), also negatives Vorzeichen.

Mit
\[
C_*=\frac{\prod_{j=1}^5\Gamma(j/6)}{18\pi^2}
\]
gilt
\[
d_m=(-1)^m C_*
\frac{\prod_{k=0,\ k\ne m}^4\Gamma((k-m)/6)}
{\Gamma((5-m)/6)^5}.
\]

Die Identifikation der Residuen mit Taylor-Anfangskoeffizienten ist zulässig: \(D=(P_0-B_0)/2\) ist eine Lösung der am Fermatpunkt gewöhnlichen Picard–Fuchs-Gleichung und daher dort analytisch. In der Variablen \(x=-6\log\psi\) erzeugt der Anfangsterm \(\psi^m=e^{-mx/6}\) einen einfachen Laplacepol bei \(s=-m/6\) mit genau seinem Koeffizienten als Residuum.

## 3. Kontrolle der imaginären Teile

Schreibe

\[
U=d_0f_0-d_4f_4,\qquad V=d_1f_1-d_3f_3.
\]

Die fünf Koeffizienten von \(B_0\) lauten
\((-2d_0,\,2d_1,\,1-2d_2,\,2d_3,\,-2d_4)\).
Für die Rotation \(j\) erhält der \(m\)-te Koeffizient den Faktor
\(\zeta^{j(2-m)}\). Daraus folgt exakt

\[
\operatorname{Im}B_1=\sqrt3(V-U),\qquad
\operatorname{Im}B_2=\sqrt3(V+U)
\quad (0<\psi<1).
\]

Diese Formeln wurden separat in \(\mathbf Q(i,\sqrt3)\) symbolisch überprüft. \(P_0\) und \(B_0\) sind auf diesem Intervall reell. Die gemeinsame eventuell komplexe globale Periodennormierung ist unschädlich: Vor Bildung der imaginären Teile wird die ganze Hodgegleichung durch denselben nichtnull Faktor dividiert.

## 4. Gamma-Gleichheiten und Positivität von U und V

Aus der Gammaquotienten-Asymptotik folgt

\[
C_m:=\lim_{n\to\infty} n^{5/2}c_{m,n}
=\frac{\prod_{\ell=1}^5\Gamma((m+1+\ell)/6)}
{\Gamma((m+1)/6)^5}.
\]

Die Gamma-Rekursion ergibt exakt

\[
d_0C_0=d_4C_4,\qquad d_1C_1=d_3C_3.
\]

Hier werden keine numerischen Gammawerte oder Näherungsschranken benötigt. Die Gleichheiten wurden durch explizite Reduktion jedes Arguments mit \(\Gamma(x+1)=x\Gamma(x)\) kontrolliert.

Der Koeffizientenquotient
\[
R_m(n)=\frac{c_{m,n+1}}{c_{m,n}}
=\frac{(n+(m+1)/6)^5}
{\prod_{\ell=1}^5(n+(m+1+\ell)/6)}
\]
ist streng wachsend im reellen Parameter \(a=(m+1)/6\), denn
\[
\frac{\partial}{\partial a}\log R(a,n)
=\frac5{n+a}-\sum_{\ell=1}^5\frac1{n+a+\ell/6}>0.
\]

Daher fallen \(d_0c_{0,n}/(d_4c_{4,n})\) und
\(d_1c_{1,n}/(d_3c_{3,n})\) streng gegen eins. Jeder endliche Quotient ist größer als eins. Mit \(0<\psi<1\) folgt gliedweise \(U>0\) und \(V>0\).

## 5. Die beiden Ableitungen

Definiere

\[
u_n=\frac{d_0\,6(n+1)c_{0,n+1}}
{d_4(6n+4)c_{4,n}},
\qquad
v_n=\frac{d_1(6n+1)c_{1,n}}
{d_3(6n+3)c_{3,n}}.
\]

Die obigen Gamma-Gleichheiten geben \(\lim u_n=\lim v_n=1\). Unabhängige Substitution der Koeffizientenrekursion ergibt

\[
\frac{u_{n+1}}{u_n}
=\frac{(3n+2)(6n+7)^6}{(3n+5)(6n+5)^5(6n+11)}>1,
\]
\[
\frac{v_{n+1}}{v_n}
=\frac{(3n+1)^5(3n+4)(6n+7)}
{(3n+2)^6(6n+1)}<1.
\]

Nach Multiplikation mit den positiven Nennern lauten die positiven Zähler der beiden Differenzen zur Eins:

\[
69984n^5+356400n^4+710640n^3+695736n^2+334926n+63423,
\]
\[
2187n^5+5670n^4+5400n^3+2403n^2+495n+36.
\]

Also gilt \(u_n<1<v_n\) für jedes \(n\ge0\). Nun ist die Reindexierung entscheidend:

\[
U'=\sum_{n\ge0}d_4(6n+4)c_{4,n}\psi^{6n+3}(u_n\psi^2-1)<0,
\]
\[
V'=\sum_{n\ge0}d_3(6n+3)c_{3,n}\psi^{6n}(v_n-\psi^2)>0.
\]

Alle Reihen und ihre Ableitungen konvergieren lokal gleichmäßig auf \(0<\psi<1\); gliedweise Differentiation ist dort zulässig. Zusammen ergibt dies
\[
U>0,\quad U'<0,\quad V>0,\quad V'>0.
\]

## 6. Ausschluss und tatsächliche Dimension

Die Determinante der imaginären Perioden und Ableitungen ist

\[
\begin{vmatrix}
\operatorname{Im}B_1&\operatorname{Im}B_2\\
\operatorname{Im}B_1'&\operatorname{Im}B_2'
\end{vmatrix}
=-6(UV'-U'V)<0.
\]

Für eine rationale, sogar reelle, Linearkombination
\[
a\alpha+b\beta_0+c\beta_1+d\beta_2
\]
erzwingen die imaginären Teile der beiden Hodgegleichungen deshalb \(c=d=0\). Der bereits in R09 bewiesene Zweierwronskian erzwingt danach \(a=b=0\). Dies schließt alle nichtnull rationalen Hodgeklassen des angegebenen Raums auf dem ganzen Intervall aus.

Der Raum hat wirklich Dimension vier. In den Fermatkoeffizienten mit Indizes \(m=0,1,3\) haben die drei Perioden \(B_0,B_1,B_2\), nach nichtnull Zeilenskalierung, die Vandermondematrix

\[
\bigl((\zeta^{2-m})^j\bigr)_{m=0,1,3;\ j=0,1,2}.
\]

Die drei Basen \(\zeta^2,\zeta,\zeta^{-1}\) sind verschieden; die Determinante ist nichtnull. \(P_0=f_2\) fügt eine unabhängige vierte Richtung hinzu. Diese Kontrolle benötigt keine Zuordnung zu einer beliebig gewählten Companionbasis.

## Grenze

Der Ausschluss erfasst einen genau bezeichneten vierdimensionalen rationalen Teilraum des fünfdimensionalen invarianten Systems, auf dem reellen Intervall beziehungsweise seinen geometrisch rotierten Gegenstücken. Es ist kein Ausschluss aller rationalen Klassen des Rang-fünf-Systems und kein Beweis der allgemeinen Hodge-Vermutung.

Grundlage sind die geometrische Markierung und die normierte Reflexionsperiode aus den bisherigen manuellen R05/R09-Berichten. Die Gamma-Rekursion und die Gammaquotienten-Asymptotik sind etwa in NIST DLMF 5.5(i) und 5.11(iii) dokumentiert: https://dlmf.nist.gov/5.5#i und https://dlmf.nist.gov/5.11#iii .
