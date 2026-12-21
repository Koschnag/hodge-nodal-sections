# R37: Unabhängige Prüfung der generischen Reduktion

## Reichweite

Diese Prüfung betrifft ausschließlich den verbleibenden Zweig nach den
gesonderten Ausschlüssen von c+e = 0, d² = 1, h² = 1 und h = ±d. Weiterhin
gelten die ursprünglichen Nichtnull-, Wurzel- und Vollunterstützungsbedingungen
der Karte Delta₆ ≠ 0. Es wird hier keine Leere des verbleibenden Systems
behauptet. Die unten aufgeführten Identitäten werden unabhängig in
`verify_generic_cross_audit.py` überprüft.

## 1. Endkoeffizienten und zulässige Divisionen

Setze B=b², C=c², E=e². Produktteilbarkeit liefert im betrachteten Zweig

\[
 T_d=B(d^2+1)+2C-2(d-1)^2=0,\qquad T_h=0.
\]

Die zweite Gleichung ist nach Vertauschung von g₃,g₄ zulässig: Der reine
ungerade Teil und volle Unterstützung erzwingen auch den vertauschten
ungeraden Koeffizientenspalt T_h−S ≠ 0. Mit

\[
 k=1-B/2,\quad C=k(d^2+1)-2d,\quad E=k(h^2+1)-2h
\]

sind die normalisierten ungeraden ersten Koeffizienten
S=4−2k, T=k(d²+1), R=k(h²+1). Die reine Endkoeffizientengleichung faktorisiert
zu

\[
 (d^2-h^2)\bigl(kK-4(d^2+h^2)\bigr)=0,
\quad K=d^2h^2+3d^2+3h^2+1.
\]

Da h ≠ ±d, folgt kK=4(d²+h²). K kann nicht null sein: Sonst wäre
d²+h²=0 und danach 1−d⁴=0, sodass eine der Größen d²,h² gleich eins wäre,
im bereits ausgeschlossenen Zweig. Somit

\[
 k=\frac{4(d^2+h^2)}K.
\]

Exakt gelten nun

\[
 T-S=\frac{4(d^4-1)}K,\quad
 R-S=\frac{4(h^4-1)}K,\quad
 S=\frac{4(d^2+1)(h^2+1)}K.
\]

Die beiden ungeraden Pivots sind nicht null, daher d⁴ ≠ 1 und h⁴ ≠ 1.
Die reine UV³-Gleichung ist nach dieser Substitution identisch erfüllt.

## 2. Die verbleibende reine ungerade Kurve in symmetrischen Variablen

Setze

\[
 s=d+h,\quad p=dh,\quad A=s^2-2p,\quad
 Z=p^2+s^2-2p+1,\quad K=p^2+3s^2-6p+1,\quad m=p+s+1.
\]

Dann ist die verbleibende reine mittlere Gleichung äquivalent zu

\[
 \boxed{G=3sK^2m+8sAZm-32AZK=0.}
\]

Genauer ist der unnormierte mittlere Rest

\[
 (T-S)M(h,R)-(T-R)M(1,S)-(R-S)M(d,T)
 =-\frac{8(d-1)(d-h)(h-1)}{K^3}\,G,
\]

mit M(t,q)=q²+16tq−6t². Sämtliche herausgezogenen Faktoren sind auf dem
betrachteten Zweig nicht null. Das kompakte G stimmt nach vollständiger
Expansion mit dem zuvor berechneten symmetrischen Polynom überein.

Auch A=d²+h² kann an einer Lösung nicht null sein: Für A=0 wird G=3sK²m,
wobei s=d+h ≠ 0, K ≠ 0 und m=(d+1)(h+1) ≠ 0 sind. Daher k ≠ 0.
Außerdem ist k ≠ 1 wegen B ≠ 0.

## 3. Gemeinsames quadratisches Produktquotientenpolynom

Modulo Q=(U+V)²−BUV gilt H₁,B = N U²V² mit
N=16B²=64(1−k)² ≠ 0. Für H_d,C ist der entsprechende Restkoeffizient

\[
 \kappa(d)=5(d^2-1)^2(k^2-1)-4C^2
 =(k^2-5)(d^4+1)-(18k^2+6)d^2+16k(d^3+d).
\]

Der durch Q teilbare Teil des zweidimensionalen ungeraden Spanns ist
deshalb die Gerade H_d,C−rho H₁,B, mit rho=kappa(d)/N. Ihr führender
Koeffizient ist 5(1−rho). Dieser Koeffizient kann an einer Lösung nicht
verschwinden, denn das ungerade Produkt hat den führenden Koeffizienten
L=c+e ≠ 0. Also N−kappa(d) ≠ 0.

Der monische Quotient nach Division durch Q hat Form

\[
 U^2+\sigma UV+\pi V^2,
\quad
 \pi=\frac{d^4-\rho}{1-\rho},\qquad
 \sigma=\frac{2kd^2-\rho(3B+2)}{1-\rho}.
\]

Die reine ungerade Relation zeigt, dass derselbe monische Quotient auch
mit h anstelle d entsteht. Ferner gilt unmittelbar

\[
 \sigma=\frac{8(\pi+p^2)}K.
\]

Für eine vollständig symmetrische Darstellung definiere

\[
 W=s\bigl((k^2-5)A-18k^2-6\bigr)+16k(s^2-p+1).
\]

Dann sind die folgenden Identitäten exakt:

\[
 \kappa(d)-\kappa(h)=(d-h)W,
\]

\[
 (d^4-1)W+sA(N-\kappa(d))
 =\frac{2(d-1)(h-1)}{K^2}G
 \quad\text{nach }k=4A/K.
\]

Auf G=0 folgt daraus W ≠ 0: Die Faktoren s,A,N−kappa(d),d⁴−1 sind
bereits nachweislich nicht null. Somit ist zulässig

\[
 \boxed{\pi=1-\frac{NsA}{W},\qquad
 \sigma=\frac{8(\pi+p^2)}K.}
\]

Es wurde weder durch d, h noch durch p dividiert.

## 4. Die verbleibende Linienwurzel und ihre mögliche Gradabsenkung

Setze r=e/c und z=(h+rd)/(1+r). Wegen c+e ≠ 0 und c ≠ 0 ist dies definiert.
Aus h ≠ d folgt z ≠ d; aus e ≠ 0 folgt z ≠ h. Umgekehrt

\[
 r=\frac{h-z}{z-d},\qquad a=\sigma-z,
\]

und die Produktfaktorisierung verlangt

\[
 z^2-\sigma z+\pi=0.
\]

Die Bedingung r²C=E ist genau

\[
 \boxed{(ks-2)z^2+2k(1-p)z+2p-ks=0.}
\]

Die direkte Identität lautet

\[
 C(h-z)^2-E(z-d)^2
 =(d-h)\bigl((ks-2)z^2+2k(1-p)z+2p-ks\bigr).
\]

**Der Faktor ks−2 darf nicht ohne weiteren Beweis invertiert werden.** Die
zweite Gleichung muss auch als lineares oder eventuell identisch
verschwindendes Polynom behandelt werden. Ein Resultantenansatz kann diese
Gradabsenkung einheitlich einschließen, sofern die übrigen offenen
Bedingungen anschließend wieder geprüft werden.

## 5. Alle acht übrigen geraden Gleichungen ohne Quadratwurzelparameter

Für d,h,z wie oben setze

\[
 \beta=\frac{h^4-1}{d^4-1},\quad\alpha=1-\beta,\quad
 Z_1=5-4k,\quad Z_d=2k(d^2+1)-3d,\quad
 Z_h=2k(h^2+1)-3h.
\]

Definiere

\[
 r_3=-r\beta,\quad
 r_0=-\frac{Z_h-Z_1-r\beta(Z_d-Z_1)}{a-Z_1},\quad
 A_r=-r_0+r\beta-1.
\]

Sei E_j(t,A) der Koeffizient U^(5−j)V^j in E_{t,A}. Die vier reinen
geraden Gleichungen, j=2,…,5, lauten

\[
 r_0\binom5j a^j+A_r E_j(1,B)
       -r\beta E_j(d,C)+E_j(h,E)=0.
\]

Für das gerade Produkt setze q=2k, t=s+rC. Seine Koeffizientenliste ist

\[
 \begin{aligned}
 v_0&=1,&v_1&=a+q+t,\\
 v_2&=p+qt+1+a(q+t),&
 v_3&=qp+t+a(p+qt+1),\\
 v_4&=p+a(qp+t),&v_5&=ap.
 \end{aligned}
\]

Die Rekonstruktionskoeffizienten sind

\[
 \lambda_3=\frac{(1+r)(\sigma-3B-2)}{10(C+2d-B-2)},\qquad
 \lambda_0=\frac{v_1/5-Z_1-\lambda_3(Z_d-Z_1)}{a-Z_1},\qquad
 A_\lambda=1-\lambda_0-\lambda_3.
\]

Die vier geraden Produktgleichungen sind

\[
 v_j-\lambda_0\binom5j a^j-A_\lambda E_j(1,B)
       -\lambda_3E_j(d,C)=0,\qquad j=2,\ldots,5.
\]

Damit hängt der verbleibende Test rational von d,h,z ab. Die Wahl der
Quadratwurzeln b,c beeinflusst diese acht Gleichungen nicht; e=rc.
Für volle Unterstützung muss insbesondere

\[
 r_0\left(A_r^2-\frac EB\alpha^2\right)\ne0
\]

gelten. Daneben bleiben alle ursprünglichen Diskriminanten-, Resultanten-
und Pivotbedingungen zu prüfen. Aus den hier gegebenen notwendigen
Kurven- und Resultantengleichungen allein folgt noch kein zulässiger Punkt.

## Prüfstatus

`verify_generic_cross_audit.py` überprüft die Endkoeffizientenfaktorisierung,
die Pivotlücken, die kompakte mittlere Gleichung G, die Kappa-, W-, Pi- und
Sigma-Identitäten, das Linienwurzelpolynom und die geraden Produktkoeffizienten
durch exakte algebraische Gleichheiten. Die zulässigen Divisionen und die
vollständigen offenen Bedingungen sind in dieser Notiz separat begründet.
