# R36: Paritätsreduktion und vollständiger Ausschluss des Zweiges e = −c

## Aussage und minimale Voraussetzungen

Sei k ein Körper der Charakteristik null. Es seien die fünf binären quadratischen Formen

\[
 f_0=xy,\quad f_1=x^2+bxy+y^2,\quad f_2=x^2-bxy+y^2,
 \quad f_3=x^2+cxy+d y^2,\quad f_4=x^2+exy+h y^2
\]

paarweise nicht proportional. Insbesondere ist b ≠ 0. Es werde vorausgesetzt, dass

\[
 \sum_{i=0}^4 r_i f_i^5=0,\qquad r_i\ne0\text{ für alle }i,
 \qquad P:=\prod_{i=0}^4 f_i\in\langle f_0^5,\ldots,f_4^5\rangle.
\]

Dann gilt notwendig

\[
 d^5=h^5=1,\qquad c+e\ne0.
\]

Der Ausschluss von e = −c gilt ohne die Zusatzbedingung
Delta = −50b(d+2c²−1−2b²) ≠ 0. Er setzt weder zehn verschiedene Wurzeln noch
Quadratfreiheit, d h ≠ 0, Potenzrang vier oder Formenspann drei voraus.
Die Untersuchung des verbleibenden Zweiges d⁵ = h⁵ = 1, c + e ≠ 0 ist eine
separate Aufgabe; die vorliegende Notiz allein schließt diesen Zweig nicht aus.

## 1. Gerade und ungerade Teile

Schreibe U = x², V = y², w = xy und benutze w² = UV. Für S = U+tV gilt

\[
 (S+aw)^5=E_{t,a}+wO_{t,a},
\]

\[
 E_{t,a}=S^5+10S^3a^2UV+5Sa^4U^2V^2,
 \qquad O_{t,a}=5aS^4+10a^3S^2UV+a^5U^2V^2.
\]

Dies ist eine eindeutige Zerlegung in bezüglich x → −x gerade und ungerade
Polynome. Der gerade Teil von f₀⁵ ist null; diejenigen von f₁⁵ und f₂⁵
sind beide E₁,b. Setze

\[
 W=\langle E_{1,b},E_{d,c},E_{h,e}\rangle.
\]

Aus der reinen Potenzrelation folgt

\[
 (r_1+r_2)E_{1,b}+r_3E_{d,c}+r_4E_{h,e}=0.
\]

Da r₃ und r₄ nicht null sind, ist diese Relation nicht trivial, auch wenn
r₁ + r₂ = 0 ist. Deshalb ist dim W ≤ 2. Die Produktzugehörigkeit impliziert
P_even ∈ W.

Mit Q = (U+V)² − b²UV ergeben sich die exakten Identitäten

\[
 P_{\rm even}=UVQ\bigl((c+e)U+(ch+ed)V\bigr),
\]

\[
 P_{\rm odd}/w=Q\bigl((U+dV)(U+hV)+ceUV\bigr).
\]

## 2. Endkoeffizienten: Reduktion auf fünfte Einheitswurzeln

Die Koeffizienten von U⁵ und V⁵ in den drei Erzeugern von W sind
(1,1), (1,d⁵), (1,h⁵). Falls d⁵ ≠ 1 oder h⁵ ≠ 1, haben bereits zwei dieser
Vektoren Rang zwei. Da dim W ≤ 2, ist die Abbildung

\[
 W\longrightarrow k^2,\qquad F\longmapsto([U^5]F,[V^5]F)
\]

injektiv. Beide Endkoeffizienten von P_even sind null. Also ist P_even = 0.
Da k[U,V] ein Integritätsbereich und UVQ nicht null ist, folgt

\[
 c+e=0,\qquad ch+ed=0,
 \quad\text{also}\quad e=-c,\ c(h-d)=0.
\]

Abschnitt 3 schließt sogar den gesamten Zweig e = −c aus. Damit müssen
d⁵ = h⁵ = 1 gelten. Diese Reduktion benötigt keinen gewählten Pivot.

## 3. Der Zweig e = −c: vollständiger Ausschluss

### 3.1 c = 0

Dann ist auch e = 0. Die Formen f₃ und f₄ haben ausschließlich gerade
Exponenten in x und y. In der reinen Potenzrelation ist der Koeffizient
von x⁹y deshalb 5b(r₁−r₂). Wegen b ≠ 0 gilt r₁ = r₂. Nach dieser Substitution
ist der Koeffizient von x⁵y⁵ genau r₀: Die ungeraden Teile von f₁⁵ und f₂⁵
heben sich auf, diejenigen von f₃⁵ und f₄⁵ verschwinden. Daher r₀ = 0,
im Widerspruch zur vollen Unterstützung. d und h dürfen hierbei beliebig,
auch null, sein.

### 3.2 c ≠ 0: Erzwingen von h = d, einschließlich Delta = 0

Setze q₁ = 1 + 2b², q_d = d + 2c² und q_h = h + 2e². Die ersten beiden
Koeffizienten eines E_{t,a} in der Basis U⁵,U⁴V,…,V⁵ sind 1 und 5(t+2a²).

Falls q_d ≠ q₁, sind die ersten beiden Koeffizientenfunktionale auf
span(E₁,b,E_d,c) unabhängig. Die volle Relation drückt E_h,e als Kombination
dieser zwei Erzeuger aus. Für e = −c gilt

\[
 P_{\rm even}=c(h-d)UV^2Q.
\]

Dessen erste beiden Koeffizienten sind null. Wegen Produktzugehörigkeit
und Injektivität folgt P_even = 0, daher h = d.

Falls q_d = q₁, ziehe in der geraden Potenzrelation das q₁-fache der
U⁵-Gleichung von der durch fünf geteilten U⁴V-Gleichung ab. Das Ergebnis ist

\[
 (q_d-q_1)r_3+(q_h-q_1)r_4=0.
\]

Da e² = c² und q_d = q₁, ist dies (h−d)r₄ = 0. Wegen r₄ ≠ 0 folgt erneut
h = d. Dieser zweite Fall ist genau der Pivot-Ausnahmezweig Delta = 0.

Es bleibt somit ausschließlich die doppelt gepaarte Anordnung
f₁,f₂ = U+V ± bw und f₃,f₄ = U+dV ± cw mit b c ≠ 0.

### 3.3 Die beiden geraden fünften Potenzen sind unabhängig

Setze B = b² und C = c². Angenommen E₁,b und E_d,c wären abhängig. Da beide
den Leitkoeffizienten eins haben, wären sie gleich. Für q = t + 2a² hat
E_t,a die Koeffizientenliste

\[
 \left(1,\ 5q,\ \frac54(q^2+10tq-3t^2),\
 \frac{5t}{4}(q^2+10tq-3t^2),\ 5t^3q,\ t^5\right).
\]

Die Gleichheit erzwingt q = 1 + 2B = d + 2C, d⁵ = 1 und (d³−1)q = 0.
Für q ≠ 0 folgt aus d³ = d⁵ = 1 bereits d = 1. Für q = 0 ist der
U³V²-Koeffizient von E₁,b gleich −15/4, also nicht null; die Gleichheit
des folgenden Koeffizienten, der bei E_d,c das d-fache ist, erzwingt
ebenfalls d = 1. Dann folgt C = B, also c = ±b. Damit stimmt f₃ mit f₁
oder f₂ überein. Das widerspricht der paarweisen Nichtproportionalität.

Folglich sind E₁,b und E_d,c unabhängig. Aus der geraden Potenzrelation
folgt r₁ + r₂ = r₃ + r₄ = 0. Weil P_even = 0 ist, gelten dieselben Summen
auch für die Koeffizienten einer beliebigen Produktdarstellung.

### 3.4 Ungerade Koeffizienten und explizite zentrale Identität

Definiere H_{t,A} = O_{t,a}/a für A = a². In der Basis
U⁴,U³V,U²V²,UV³,V⁴ ist

\[
 H_{t,A}=\bigl(5,\ 20t+10A,\ 30t^2+20tA+A^2,\
 20t^3+10t^2A,\ 5t^4\bigr).
\]

Die reine Relation nimmt nach Division durch w die Form

\[
 r_0U^2V^2+2r_1bH_{1,B}+2r_3cH_{d,C}=0.
\]

Der U⁴-Koeffizient gibt 2r₁b + 2r₃c = 0. Somit unterscheiden sich
H₁,B und H_d,C höchstens im zentralen Koeffizienten. Insbesondere gilt

\[
 g_1:=C+2d-B-2=0.
\]

Der zentrale Unterschied ist

\[
 K=B^2+20B+30-C^2-20dC-30d^2.
\]

Produktzugehörigkeit bedeutet wegen der bereits verschwundenen geraden
Teile und der Potenzrelation

\[
 P/w\in\langle H_{1,B},U^2V^2\rangle,
\quad
 P/w=((U+V)^2-BUV)((U+dV)^2-CUV).
\]

Der Leitkoeffizient des Produkts ist eins, der von H₁,B ist fünf. Deshalb
ist der H₁,B-Koeffizient in dieser Darstellung genau 1/5. Der letzte und
der zweite Koeffizient ergeben

\[
 g_3:=d^2-1=0,\qquad 2d-C-3B-2=0.
\]

Zusammen mit g₁ = 0 folgt g₂ := B−d+1 = 0, da

\[
 (2d-C-3B-2)+g_1+4g_2=0.
\]

Nun gilt als exakte Polynomidentität über den rationalen Zahlen

\[
 \boxed{K=-16(d-1)g_2-10g_3-g_1(2B+4+16d+g_1).}
\]

Damit ist K = 0. Die beiden H-Polynome stimmen nun vollständig überein,
und die reine Relation reduziert sich auf r₀ U²V² = 0. Wieder ist r₀ = 0,
im Widerspruch zur vollen Unterstützung. Der gesamte Zweig e = −c ist
damit ausgeschlossen.

## 4. Ergänzung: Der Fall d = h = 1

In diesem Fall lässt sich die reine Relation allein ausschließen. Sei M
die Koeffizientenmatrix der fünf Potenzen, mit Zeilen x^(10−j)y^j und
Spalten f₀⁵,…,f₄⁵. Dann gilt exakt

\[
 \det M_{\{0,1,2,3,5\},\{0,1,2,3,4\}}
 =-1000b(c^2-b^2)(e^2-b^2)(e-c).
\]

Alle Faktoren sind unter paarweiser Nichtproportionalität der fünf Formen
ungleich null: b = 0 identifiziert f₁ und f₂; c = ±b identifiziert f₃
mit einer dieser beiden Formen; e = ±b identifiziert f₄ mit einer dieser
beiden Formen; e = c identifiziert f₃ und f₄. Somit hat M Rang fünf,
und es existiert überhaupt keine nichttriviale reine Potenzrelation.
Auch diese Identität wird im Skript direkt überprüft.

## Reproduktion und Grenze

`verify_parity_reduction.py` prüft über QQ die Potenz- und Produktzerlegungen,
die Pivot-Ausnahmeidentität, sämtliche benutzten Koeffizientenformeln und die
eingerahmte Idealmitgliedschaft durch exakte Polynomexpansion. Das Skript
schreibt `parity_certificate.json`. Die linearen Injektivitätsargumente und
die vollständigen Fallunterscheidungen stehen in dieser Notiz. Es wird keine
endliche-Körper-Rechnung als Beweis über Charakteristik null verwendet.

Das Ergebnis ist ein Ausschluss einer Formfamilie beziehungsweise eine
Reduktion auf die verbleibenden Einheitswurzelfälle. Es ist weder ein Beweis
der allgemeinen rationalen Hodge-Vermutung noch eine Aussage über die
Algebraizität einer konkreten noch offenen Hodgeklasse.
