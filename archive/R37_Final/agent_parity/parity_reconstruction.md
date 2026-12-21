# R37: Paritätsrekonstruktion und abgeschlossene Sonderzweige

## Voraussetzungen und Ergebnisumfang

Betrachtet werden

\[
 g_0=x^2+ay^2,\quad g_{1,2}=x^2\pm bxy+y^2,\quad
 g_3=x^2+cxy+dy^2,\quad g_4=x^2+exy+hy^2
\]

über Charakteristik null auf der vorbereiteten Karte

\[
 \Delta_6=500bc(a-2b^2-1)(b^2-c^2-2d+2)\ne0.
\]

Vorausgesetzt werden eine reine Relation mit sämtlichen fünf Koeffizienten
ungleich null und Produktzugehörigkeit zum Potenzspann. Die ursprüngliche
Karte verlangt außerdem zehn verschiedene Wurzeln. Für die meisten
algebraischen Schritte genügt paarweise Nichtproportionalität; beim Rückgriff
auf R36 im Zweig a = 1 werden die Wurzelbedingungen ausdrücklich benutzt.

Diese Notiz gibt eine exakte, kompakte Rekonstruktion des gesamten
Vierzehngleichungssystems und schließt zwei Sonderzweige ab:

- a = 1 ist mittels einer expliziten Koordinatenänderung durch R36 ausgeschlossen.
- h = d und c + e ≠ 0 sind auf der angegebenen Karte ausgeschlossen.

Eine globale Lösung oder ein globaler Ausschluss der Sechsparameterkarte
wird durch diese Notiz allein nicht behauptet.

## 1. Paritätsräume und erster Zwang e ≠ 0

Schreibe U = x², V = y², w = xy und B = b², C = c², E = e². Definiere

\[
 \mathcal E_{t,A}=(U+tV)^5+10A(U+tV)^3UV+5A^2(U+tV)U^2V^2,
\]

\[
 \mathcal H_{t,A}=5(U+tV)^4+10A(U+tV)^2UV+A^2U^2V^2.
\]

Dann ist (U+tV+zw)⁵ = E_{t,z²} + zw H_{t,z²}. Setze

\[
 S=B+2,\quad T=C+2d,\quad R=E+2h.
\]

Die Koeffizientenliste von H_{t,A}, mit q = A+2t, lautet

\[
 (5,\ 10q,\ q^2+16tq-6t^2,\ 10t^2q,\ 5t^4).
\]

Wegen Delta₆ ≠ 0 sind b,c und T−S ungleich null. Somit sind H₁,B und H_d,C
bereits auf ihren ersten beiden Koeffizienten unabhängig.

Für eine volle Relation mit Koeffizienten r_i lautet der ungerade Teil

\[
 b(r_1-r_2)H_{1,B}+cr_3H_{d,C}+er_4H_{h,E}=0.
\]

Wäre e = 0, erzwänge die Unabhängigkeit cr₃ = 0, ein Widerspruch. Daher
e ≠ 0. Mit r₄ = 1 folgt

\[
 H_{h,E}=\alpha H_{1,B}+\beta H_{d,C},\quad
 \alpha=\frac{T-R}{T-S},\quad \beta=\frac{R-S}{T-S}.
\]

Die ersten zwei Koeffizienten stimmen definitionsgemäß überein; die übrigen
drei ergeben genau drei reine ungerade Gleichungen. Außerdem

\[
 r_3=-\frac ec\beta,\qquad
 D:=r_1-r_2=-\frac eb\alpha.
\]

Volle Unterstützung erzwingt zusätzlich R−S ≠ 0.

## 2. Vollständige Rekonstruktion der reinen Relation

Setze Z₁ = 1+2B, Z_d = d+2C, Z_h = h+2E. Der Faktor a−Z₁ ist nach Wahl
des Pivots nicht null. Die ersten beiden geraden Koeffizienten liefern

\[
 r_0=-\frac{Z_h-Z_1+r_3(Z_d-Z_1)}{a-Z_1},\qquad
 A:=r_1+r_2=-r_0-r_3-1.
\]

Damit sind

\[
 r_1=(A+D)/2,\quad r_2=(A-D)/2,\quad r_3=-e\beta/c,\quad r_4=1
\]

eindeutig festgelegt. Die vier verbliebenen geraden Koeffizienten der
Identität

\[
 r_0(U+aV)^5+A\mathcal E_{1,B}+r_3\mathcal E_{d,C}
       +\mathcal E_{h,E}=0
\]

geben genau vier weitere reine Gleichungen. Die Nichtnullbedingungen für
volle Unterstützung sind äquivalent zu r₀ ≠ 0, R−S ≠ 0 und A²−D² ≠ 0,
zusammen mit den bereits gesicherten Nichtnullfaktoren b,c,e,T−S.

## 3. Vollständige Rekonstruktion einer Produktdarstellung

Setze Q = (U+V)²−BUV, L = c+e und K = ch+ed. Die Produktteile sind

\[
 P_{\rm odd}/w=(U+aV)Q(LU+KV),
\]

\[
 P_{\rm even}=(U+aV)Q\bigl((U+dV)(U+hV)+ceUV\bigr).
\]

Wegen r₄ ≠ 0 kann die Produktdarstellung so gewählt werden, dass ihr
g₄⁵-Koeffizient null ist. Bezeichne p_j die fünf Koeffizienten des
ungeraden Produkts nach Division durch w und v_j die sechs Koeffizienten
des geraden Produkts. Es gilt

\[
 p_0=L,\quad p_1=K+(a+2-B)L,\quad
 p_2=(a+2-B)K+(1+a(2-B))L,
\]

\[
 p_3=(1+a(2-B))K+aL,\quad p_4=aK,
 \qquad v_0=1,\quad v_1=a+2-B+d+h+ce.
\]

Setze

\[
 \eta_3=\frac{p_1-2Sp_0}{10(T-S)},\quad
 \eta_1=\frac{p_0}{5}-\eta_3,\quad
 \lambda_3=\eta_3/c,\quad D_\lambda=\eta_1/b.
\]

Die drei verbleibenden Koeffizienten der quartischen Gleichung

\[
 P_{\rm odd}/w=\eta_1H_{1,B}+\eta_3H_{d,C}
\]

sind die drei ungeraden Produktgleichungen. Die ersten zwei geraden
Koeffizienten geben

\[
 \lambda_0=
 \frac{v_1/5-Z_1-\lambda_3(Z_d-Z_1)}{a-Z_1},\quad
 A_\lambda=1-\lambda_0-\lambda_3,
\]

\[
 \lambda_1=(A_\lambda+D_\lambda)/2,\qquad
 \lambda_2=(A_\lambda-D_\lambda)/2,\qquad \lambda_4=0.
\]

Die vier übrigen geraden Koeffizienten ergeben die letzten vier Gleichungen.
Insgesamt sind dies 3+4+3+4 = 14 Gleichungen. Der Prüfer rekonstruiert sie
direkt aus den fünf Ausgangsformen und vergleicht jeden der elf Koeffizienten
mit der ursprünglichen Matrixdarstellung. Insbesondere stimmen die ersten
vier Zeilen ohne Zusatzgleichungen; auf dem invertierbaren Vierzeilenpivot
ist diese Darstellung daher dieselbe wie die Cramer-Rekonstruktion.

## 4. Produktteilbarkeit als niedrigergradiges Hindernis

Der ungerade Produktteil ist durch Q teilbar und liegt im zweidimensionalen
Spann von H₁,B und H_d,C. Setzt man V = 1, ist die Determinante der beiden
Restkoeffizienten modulo Q exakt

\[
 -80B^2(d^2-1)
 \bigl(B(d^2+1)+2C-2(d-1)^2\bigr).
\]

Falls P_odd nicht null ist, müssen die Restklassen der beiden H-Polynome
abhängig sein. Da B ≠ 0, folgt

\[
 (d^2-1)T_d=0,\qquad
 T_d=B(d^2+1)+2C-2(d-1)^2.
\]

L ≠ 0 genügt dafür, dass P_odd nicht null ist. Das ist eine notwendige
Bedingung; ihre Erfüllung allein beweist weder Produktzugehörigkeit noch
die Existenz einer vollen Relation.

## 5. Vollständiger Ausschluss von h = d bei L ≠ 0

### 5.1 Reduktion auf vierte Einheitswurzeln

Falls E = C, gilt e = ±c. Für e = c stimmen g₃ und g₄ überein; für e = −c
ist L = 0. Daher ist in diesem Abschnitt E−C ≠ 0.

Die drei H-Polynome H₁,B,H_d,C,H_d,E müssen abhängig sein. Zwei ihrer
Koeffizientenminoren sind exakt

\[
 D_{014}=250(C-E)(d^4-1),\qquad
 D_{013}=500(B+2)(C-E)(d^2-1).
\]

Somit ist d⁴ = 1. Die Fälle d = 1, d = −1 und d² = −1 decken dies über
einem algebraischen Abschluss vollständig ab.

### 5.2 d = 1

Der weitere reine ungerade Minor ist

\[
 D_{012}=-50(B-C)(B-E)(C-E).
\]

Der Pivot gibt B ≠ C; außerdem ist C ≠ E. Deshalb ist E = B. Dann ist
e = ±b und g₄ stimmt mit g₁ oder g₂ überein. Das widerspricht der
Nichtproportionalität.

### 5.3 d² = −1

Aus D₀₁₃ = 0 folgt B = −2. Unter d² = −1 wird

\[
 T_d=2(C+2d).
\]

Der ungerade Pivot verlangt T−S = C+2d ≠ 0, weil S = B+2 = 0 ist.
Also ist T_d ≠ 0. Gleichzeitig ist d²−1 ≠ 0. Dies widerspricht der
notwendigen Produktteilbarkeit aus Abschnitt 4.

### 5.4 d = −1

Beide H-Polynome haben gleichen ersten und letzten Koeffizienten fünf.
Daher muss das ungerade Produkt gleiche Endkoeffizienten haben. Weil
h = d = −1 ist, sind diese L und −aL. Aus L ≠ 0 folgt a = −1.

Unter Vertauschung U ↔ V sind E₁,B symmetrisch und sämtliche
(U−V)⁵, E_{−1,C}, E_{−1,E} antisymmetrisch. Der gerade Teil der reinen
Relation erzwingt daher A = r₁+r₂ = 0. Nach Division durch U−V bleibt

\[
 (r_0+r_3+r_4)(U-V)^4
 +10(Cr_3+Er_4)(U-V)^2UV
 +5(C^2r_3+E^2r_4)U^2V^2=0.
\]

Die drei angezeigten quartischen Polynome sind unabhängig. Deshalb sind
Cr₃+Er₄ = C²r₃+E²r₄ = 0. Die Determinante dieses Zweigleichungssystems ist
CE(E−C), die wegen c,e ≠ 0 und E ≠ C nicht null ist. Daraus folgt
r₃ = r₄ = 0, im Widerspruch zur vollen Unterstützung.

Damit ist h = d bei L ≠ 0 vollständig ausgeschlossen.

## 6. a = 1 führt exakt auf den bereits ausgeschlossenen R36-Fall

Für a = 1 setze

\[
 s=x+iy,\qquad t=ix+y,
 \qquad x=(s-it)/2,\quad y=(t-is)/2.
\]

Die Transformation ist invertierbar. Es gilt exakt

\[
 g_0=-ist,
\quad
 g_1=-\frac{ib}{4}\left(s^2+\frac4b st+t^2\right),
\quad
 g_2=\frac{ib}{4}\left(s^2-\frac4b st+t^2\right).
\]

Außerdem wird g₃ zu

\[
 \frac14\bigl((1-d-ic)s^2-2i(1+d)st+(d-1-ic)t^2\bigr),
\]

und entsprechend g₄ mit c,d durch e,h ersetzt. Die beiden Achsen s = 0
und t = 0 sind die Wurzeln von g₀. Wegen der vorausgesetzten disjunkten
Wurzelpaare verschwinden die beiden Endkoeffizienten der transformierten
g₃ und g₄ nicht. Somit können die übrigen Formen monisch normiert werden.

Nach den nicht null seienden Einzelskalierungen ist dies genau die in R36
vollständig ausgeschlossene Familie mit erster Form st und vertauschtem
Paar s² ± (4/b)st + t². Nichtproportionalität, volle Unterstützung und
Produktzugehörigkeit bleiben unter invertierbaren Koordinatenänderungen
und Einzelskalierungen der Formen erhalten. Daher ist a = 1 ausgeschlossen.

Der zugrunde liegende andere involutive Koordinatenwechsel ist
(x,y) → (−y,x). Er fixiert die beiden Wurzeln von g₀ einzeln und
vertauscht g₁,g₂. Eine Invarianz der gesamten Fünfermenge unter der
ursprünglichen Involution x → −x wird hierbei nicht behauptet.

## Reproduktion

`verify_compact_reconstruction.py` überprüft alle angegebenen Identitäten
über exakter rationaler beziehungsweise rational-komplexer Arithmetik.
Es schreibt `compact_reconstruction_certificate.json`, einschließlich der
vierzehn rationalen Restgleichungen und der rekonstruierten Koeffizienten.
Die Nichtnullannahmen und logischen Fallunterscheidungen sind in dieser
Notiz angegeben. Andere Parameterzweige bleiben von diesem Teilbeweis offen.
