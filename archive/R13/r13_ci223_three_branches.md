# Manueller Abschluss R13: Die drei Zweige der zweiten Flächenfamilie

Diese Ergänzung lässt die historischen `r12_*`-Arbeitsdateien unverändert. Der vollständige Flachheits- und Betti-Beweis der zweiten Familie liegt in `r12_ci223_rest360_geometry.md`; insbesondere wird keine simultane Auflösung vorausgesetzt.

## 1. Exakte Relation der drei Flächenklassen

Seien c₁,c₂,c₃ die drei verschiedenen Wurzeln von

\[
c^3-3\psi^2c-2=0,\qquad\psi^6\ne1.
\]

Verwende die Gleichungen der zweiten Familie:

\[
Q_1=x_3^2+x_4^2+x_5^2,\quad
U=x_1^3+x_2^3,\quad T=x_0x_1x_2,\quad V=x_3x_4x_5,
\]

\[
Q_2=U+i\sqrt3(V-\psi T),\qquad
R_2=U-i\sqrt3(V-\psi T).
\]

Der kubische Faktor Q₂ hängt nicht von c ab. Nach den Vieta-Beziehungen gilt

\[
\prod_{j=1}^3(x_0^2-c_jx_1x_2)
=x_0^6-3\psi^2x_0^2x_1^2x_2^2-2x_1^3x_2^3.
\]

Damit erhält man die Identität

\[
F_\psi=Q_1G_1+
\prod_{j=1}^3(x_0^2-c_jx_1x_2)+Q_2R_2.
\tag{1}
\]

Folglich zerfällt der vollständige Durchschnitt Xψ∩V(Q₁,Q₂) als zweidimensionaler Zyklus in die drei integralen Flächen S_{c_j,ψ}, jeweils mit Vielfachheit 1. Um die Vielfachheit zu sehen, arbeitet man am generischen Punkt einer dieser Flächen: Die beiden anderen Quadrikfaktoren sind dort Einheiten, weil keine zwei dieser Flächen einen Flächenbestandteil teilen. Ihr gemeinsamer Teil ist in x₀=x₁x₂=0 enthalten und höchstens eindimensional.

Der Schnitt durch eine Quadrik und eine Kubik hat Klasse 6h². Daher

\[
\boxed{[S_{c_1,\psi}]+[S_{c_2,\psi}]+[S_{c_3,\psi}]=6h^2.}
\tag{2}
\]

Für die primitiven Klassen α_j=[S_{c_j,ψ}]−2h² folgt

\[
\boxed{\alpha_1+\alpha_2+\alpha_3=0.}
\tag{3}
\]

## 2. Die drei Klassen spannen tatsächlich genau zwei Dimensionen auf

Der kubische Parametercover hat Monodromie S₃. Das folgt direkt aus zwei elementaren Prüfungen über C(ψ):

- Das kubische Polynom ist irreduzibel. Eine rationale Wurzel wäre wegen der Monizität ein Polynom c(ψ). Gradvergleich erzwingt Grad höchstens 1. Für c=Aψ+B verlangt der Koeffizient von ψ³ entweder A=0 oder A²=3; im zweiten Fall verlangt der Koeffizient von ψ² dann B=0, während der konstante Term −2 bleibt. Eine konstante Wurzel scheitert am Koeffizienten von ψ². Somit existiert keine rationale Wurzel.
- Die Diskriminante 108(ψ⁶−1) ist wegen ihrer sechs einfachen Nullstellen kein Quadrat in C(ψ).

Ein irreduzibles kubisches Polynom mit nichtquadratischer Diskriminante hat Galoisgruppe S₃; über C ist dies die Monodromie der drei Zweige auf der unramifizierten Basis.

Der bereits bewiesene integrale Betti-Transport identifiziert die geometrischen Flächenklassen entlang jeder gehobenen Kurve. Die Monodromie vertauscht somit α₁,α₂,α₃ gemäß S₃ und erhält die Schnittform. Deshalb haben alle drei Selbstschnitte den Wert 96 und alle paarweisen Schnitte denselben Wert d. Aus (3) folgt

\[
0=\alpha_1\cdot(\alpha_1+\alpha_2+\alpha_3)=96+2d,
\]

also

\[
\boxed{\alpha_i\cdot\alpha_j=-48\quad(i\ne j).}
\tag{4}
\]

Die Gram-Matrix zweier verschiedener Zweige ist damit

\[
\begin{pmatrix}96&-48\\-48&96\end{pmatrix}
=48\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
\qquad\det=6912\ne0.
\]

Also spannen die drei primitiven Klassen auf jeder glatten Dwork-Faser einen genau zweidimensionalen rationalen algebraischen Raum auf. Dies ist ein konkreter Rangbeweis für die drei Zweige einer festen Koordinatenkonstruktion. Die separate Fermat-Charakterrechnung mit Diagonaltwists und Permutationen erweitert diese Konstruktion auf den dort geprüften größeren Raum.

Die entsprechenden nichtprimitiven Flächenklassen haben paarweisen Schnitt −24, denn [S_i]=α_i+2h² und h⁴=6. Negative Kreuzschnitte sind hier mit dem eindimensionalen gemeinsamen Schnitt vereinbar; es wird kein transversaler null-dimensionaler Schnitt behauptet.

Die Aussagen gelten auch bei ψ⁶=32/27. Dort können die Flächen singulärer werden, aber ihre Klassen bleiben durch die in der Geometrienotiz bewiesene globale Zyklusklassenargumentation flach.
