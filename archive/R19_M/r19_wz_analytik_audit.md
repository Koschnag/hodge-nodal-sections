# R19: Unabhängiger Gegenaudit des WZ- und Integralbeweises für Sextik-Zeile 11

## Ergebnis und Umfang

Die rationalen WZ-Rekurrenzen, die normale Konvergenz beim Übergang \(k\to\infty\), die benötigte verschobene klassische \(1/\pi\)-Identität und die Auswertung des kubischen Koeffizienten wurden unabhängig nachgerechnet. Es bleibt in dieser analytischen Kette keine numerisch angenommene Nullstelle und kein bloß geratenes Wachstumsargument.

Für die signbereinigte Reihe

\[
M(x)=\frac1{384}\sum_{n\ge0}(-1)^n
\frac{\Gamma(6(n+x)+1)}{\Gamma(n+x+1)^6}
8^{-6(n+x)}\bigl(1930(n+x)^2+549(n+x)+45\bigr)
\]

beweist die hier geprüfte Rechnung unmittelbar

\[
[x^0]M=\pi^{-2},\qquad [x^1]M=0,\qquad
[x^2]M=-\frac56,\qquad [x^3]M=0.
\]

Der vierte Koeffizient folgt zusätzlich aus der von Root separat geprüften Polarisationsnorm. Die Schlussfolgerung zur markierten Betti-Klasse benötigt außerdem die separat geprüfte Barnes-Brücke. Dieses Dokument trennt diese Zuständigkeiten; es behauptet weder die Algebraizität der Klasse noch eine allgemeine Lösung der Hodge-Vermutung. Eine Prioritätsbehauptung für die Kombination der bekannten Werkzeuge wird nicht erhoben.

## 1. Literatur und rationales Zertifikat

Der skalare Fall \(M(0)=\pi^{-2}\) ist bereits bekannt: Kam Cheong Au, [*Wilf–Zeilberger seeds and non-trivial hypergeometric identities*](https://arxiv.org/pdf/2312.14051v4), Beispiel VII, S. 17–18, beweist ihn mit WZ-Teleskopie. Die vorliegende Rechnung benutzt die günstigere Familie aus Jesús Guillera, [*The WZ method and flawless WZ pairs*](https://arxiv.org/pdf/2503.00570), §4.2, S. 5. Der dort ausgelassene rationale Begleiter wurde hier selbst rekonstruiert.

Für \(t=n+x\) setze

\[
V_n(x,k)=\frac{(-1)^n}{64^{n+x}}
\left(\frac{(1/2)_{n+x}}{(1)_{n+x}}\right)^3
\frac{\Gamma(3n+3x+k+1)\Gamma(3n+3x+2k+1/2)}
{\sqrt\pi\,4^k\Gamma(2n+2x+k+1)^3}.
\]

Hier wird nur \((-1)^n\) verwendet, keine stillschweigende komplexe Potenz \((-1)^x\). Die Multiplikationsformeln für \(\Gamma\) geben exakt

\[
V_n(x,0)=(-1)^n
\frac{\Gamma(6(n+x)+1)}{\Gamma(n+x+1)^6}8^{-6(n+x)}.
\]

Mit \(S(t,k)=768t^3/(k+3t)\) und

\[
R(t,k)=\frac{3P(t,k)}{(k+3t)(k+2t+1)^3}
\]

ist \(P\) das explizite Polynom in `r19_wz_zertifikat.py`. Der exakte symbolische Check über \(\mathbb Q(t,k)\) ergibt

\[
F_{n+1}(x,k)-F_n(x,k)=G_n(x,k+1)-G_n(x,k),
\quad F_n=V_nS(n+x,k),\quad G_n=V_nR(n+x,k).
\]

Außerdem wurden exakt geprüft:

\[
R(t,0)=1930t^2+549t+45,\qquad
\lim_{k\to\infty}\frac{R(t,k)}k=192(6t+1).
\]

Der Programmcheck allein ist kein Konvergenzbeweis; dieser folgt jetzt separat.

## 2. Die Grenzübergänge sind normal in einer komplexen Umgebung von null

Wähle \(\delta=1/16\), \(|x|\le\delta\), \(k\ge1\), \(n\ge0\). Aus dem Gammaquotienten folgt

\[
\left|\frac{V_{n+1}(x,k)}{V_n(x,k)}\right|
\le\frac1{64}
\left[
\frac{(3n+k+3+3\delta)(3n+2k+5/2+3\delta)}
{(2n+k+1-2\delta)(2n+k+2-2\delta)}
\right]^3.
\]

Der zusätzliche Faktor \(|(n+x+1/2)/(n+x+1)|^3\) ist höchstens eins. Für \(j=k-1\ge0\) ist die Differenz zwischen \(15/4\) mal dem Nenner in eckigen Klammern und dessen Zähler exakt

\[
\frac74j^2+6jn+\frac{19}4j+6n^2+9n+\frac{75}{128}>0.
\]

Daher gilt die geometrische Schranke mit

\[
q=\frac{3375}{4096}<1.
\]

Die Duplikationsformel und die auf kompakten Parameterbereichen gleichmäßige Stirling-Formel geben \(|V_0(x,k)|\le C/k\). Aus dem expliziten Polynom folgt

\[
|R(n+x,k)|\le C(n+1)(k+n+1).
\]

Zur letzten Abschätzung: Der Zähler hat Gesamtgrad höchstens sechs, jede reine \(k\)-Potenz hat Grad höchstens fünf; der Nenner ist auf diesem Bereich betragsmäßig mindestens ein positives konstantes Vielfaches von \((n+k+1)^4\). Somit

\[
|G_n(x,k)|\le C(n+1)^2q^n
\]

gleichmäßig in \(x,k\). Der Grenzübergang unter dem Summenzeichen ist daher normal. Auch alle Taylorkoeffizienten in \(x\) dürfen vertauscht werden. Für \(k=0\) liefert die konvergente hypergeometrische Reihe denselben lokalen Holomorphiebegriff.

Für die Randreihe gilt gleichmäßig \(F_0(x,k)=O(|x|^3/k^2)\) bei \(k\ge1\), während

\[
F_0(x,0)=256x^2V_0(x,0)
\]

bei null holomorph ist. Also ist auch die Randreihe normal. Es gibt keinen verlorenen Beitrag aus der gleichzeitigen Region \(n\asymp k\).

Definiere

\[
T(x)=\sum_{n\ge0}\frac{(-1)^n}{8^{n+x}}
\left(\frac{(1/2)_{n+x}}{(1)_{n+x}}\right)^3[6(n+x)+1].
\]

Die eben gerechtfertigte WZ-Teleskopie lautet exakt

\[
M(x)=\frac{T(x)}{2\sqrt2\,\pi}
+\frac1{384}\sum_{k\ge0}F_0(x,k).
\tag{A}
\]

Der Faktor folgt aus

\[
\lim_{k\to\infty}kV_n(x,k)=
\frac{(-1)^n8^{-(n+x)}}{\pi\sqrt2}
\left(\frac{(1/2)_{n+x}}{(1)_{n+x}}\right)^3.
\]

## 3. Die verschobene klassische Identität wurde zusätzlich selbständig gesichert

Die benötigte Literaturformel ist Guillera, [*More hypergeometric identities related to Ramanujan-type series*](https://arxiv.org/pdf/1104.1994v4), §2.1, Gleichung (18), S. 5. Setze

\[
E(x)=8^{-x}\left(\frac{(1/2)_x}{(1)_x}\right)^3,
\qquad
\Phi(x)=\sum_{n\ge0}
\frac{(x+1/2)_n^2}{(x+1)_n(3/2-x)_n}\,2^{-n}.
\]

Die Formel lautet

\[
T(x)=\frac{2\sqrt2}{\pi\cos\pi x}
+\frac{16x^2}{2x-1}E(x)\Phi(x).
\tag{B}
\]

Hier ist keine nur numerisch kontrollierte Carlson-Hypothese nötig. Die folgende direkte Kontiguitätsrechnung wurde unabhängig mit rationaler Algebra geprüft. Schreibe \(s_n(x)\) für den Summanden von \(\Phi\),

\[
\rho_n=\frac{s_{n+1}(x)}{s_n(x)}=
\frac{(n+x+1/2)^2}{2(n+x+1)(n+3/2-x)},
\quad
Q_n=\frac{(2n-2x+1)(2n+6x+1)}{2x-1}.
\]

Dann ist

\[
\rho_nQ_{n+1}-Q_n=
\frac{16x^2}{2x-1}
+\frac{(2x+1)^2}{4(x+1)}\frac{s_n(x+1)}{s_n(x)}.
\]

Teleskopie, deren oberer Rand wegen \(2^{-n}\) verschwindet, ergibt

\[
\frac{16x^2}{2x-1}\Phi(x)
+\frac{(2x+1)^2}{4(x+1)}\Phi(x+1)=6x+1.
\]

Ist \(C_*(x)=16x^2E(x)\Phi(x)/(2x-1)\), so folgt mit
\(E(x+1)/E(x)=(x+1/2)^3/[8(x+1)^3]\)

\[
C_*(x)+C_*(x+1)=E(x)(6x+1)=T(x)+T(x+1).
\]

Also ist \(h(x)=[T(x)-C_*(x)]\cos\pi x\) periodisch. Auf \(0\le\Re x\le1\) ist sein einziger möglicher zusätzlicher Pol bei \(x=1/2\) durch den Kosinus entfernt. Die Reihennenner verursachen dort keine anderen Pole.

Die Wachstumsabschätzung ist elementar. Auf diesem Streifen gelten

\[
\left|\frac{(x+1/2)_n}{(x+1)_n}\right|\le1,
\qquad
\left|\frac{(x+1/2)_n}{(3/2-x)_n}\right|\le2n+1.
\]

Zusammen mit \(E(x)=O(|\Im x|^{-3/2})\) folgt
\(T(x),C_*(x)=O(|\Im x|^{-1/2})\). Somit hat die ganze periodische Funktion \(h\) höchstens exponentiellen Typ \(\pi<2\pi\); das elementare Fourierkoeffizientenargument zwingt sie, konstant zu sein. Die Konstante kann ohne irgendeinen Ramanujan-Skalarwert am entfernbaren Punkt bestimmt werden:

\[
E(1/2)=\frac{2\sqrt2}{\pi^3},\qquad
\Phi(1/2)={}_2F_1(1,1;3/2;1/2)=\frac\pi2.
\]

Daraus folgen \(\operatorname{Res}_{1/2}C_*=2\sqrt2/\pi^2\) und \(h=2\sqrt2/\pi\), also (B).

**Quellenkontrolle:** Im älteren [Guillera-Text](https://arxiv.org/pdf/1104.0396), S. 5, ist im WZ-Paar zu Gleichung (6) ein Faktor \((-1)^n\) zu ergänzen. Das gedruckte Paar ohne ihn erfüllt die rationale WZ-Gleichung nicht. Mit \((-1)^{n+k}\) statt \((-1)^k\) verschwindet der Rest exakt. Der vorstehende direkte Kontiguitätsbeweis ist von diesem Druckfehler unabhängig. Er ist ebenfalls unabhängig von den ausdrücklich nur numerisch gestützten Wachstumsargumenten in späteren Abschnitten des 2013er Textes.

## 4. Unabhängige Auswertung des kubischen Koeffizienten

Setze

\[
c_n=\frac{(1/2)_n}{n!},\quad
a_k=\frac{(1/4)_k(3/4)_k}{(k!)^2}=c_{2k}c_k,
\quad \mathcal A=\sum_{k\ge1}\frac{a_k}{k},
\]

und

\[
I_1=\int_0^{\pi/4}\log\cos t\,dt,
\qquad I_2=\int_0^{\pi/8}\log\cos t\,dt.
\]

Die Identität

\[
\sum_{n\ge1}\frac{c_nu^n}{n}
=2\log\frac{2}{1+\sqrt{1-u}}
\]

folgt durch Integration des binomialen Generators. Mit
\(c_k=(2/\pi)\int_0^{\pi/2}\sin^{2k}\theta\,d\theta\)
und dem geraden Anteil des Generators erhält man

\[
\mathcal A=-\frac8\pi I_1-\frac{32}\pi I_2.
\tag{C}
\]

Die Faktoren lassen sich direkt kontrollieren:
\((1+\sqrt{1-\sin\theta})(1+\sqrt{1+\sin\theta})
=4\cos(\theta/2)\cos^2(\theta/4)\).
Die Substitutionen \(\theta/2\) und \(\theta/4\) erzeugen genau die Grenzen \(\pi/4\) und \(\pi/8\). Für den Summen-Integral-Tausch kann man zuerst innerhalb des Konvergenzradius arbeiten und dann monoton/dominierend zum Rand übergehen; \(a_k/k=O(k^{-2})\).

Zur Ableitung von \(\Phi\) setze \(t_n=c_n2^{-n}/(2n+1)\). Logarithmische Ableitung der drei Pochhammerfaktoren gibt exakt

\[
\Phi'(0)=\sum_{n\ge0}t_n
\left[3(2H_{2n}-H_n)-H_n+\frac2{2n+1}-2\right].
\]

Die geometrische Konvergenz rechtfertigt diese Ableitung. Die vier benötigten Summen wurden getrennt ausgewertet:

\[
\begin{aligned}
\sum t_n&=\frac\pi{2\sqrt2},\\
\sum t_n(2H_{2n}-H_n)&=-2\sqrt2 I_1,\\
\sum t_nH_n&=8\sqrt2 I_2-2\sqrt2 I_1,\\
\sum\frac{t_n}{2n+1}&=\sqrt2\left(I_1+\frac{3\pi}8\log2\right).
\end{aligned}
\]

Hierzu genügen die Substitution \(u=\sqrt2\sin t\) und der ebenfalls aus einer elementaren Integralrepräsentation folgende Generator

\[
\sum_{n\ge0}c_nH_nz^n=
\frac2{\sqrt{1-z}}\log\frac{1+\sqrt{1-z}}{2\sqrt{1-z}}.
\]

Zusammensetzen und (C) liefern

\[
\Phi'(0)=\frac\pi{2\sqrt2}
\left(\mathcal A+3\log2-2\right).
\tag{D}
\]

Die Randreihe in (A) hat die Entwicklung

\[
\frac1{384}\sum_{k\ge0}F_0(x,k)
=\frac23x^2+(-12\log2+2\mathcal A)x^3+O(x^4).
\]

Dabei kommt \(-12\log2\) aus \(V_0'(0,0)=-18\log2\), und der restliche Beitrag aus \(F_0(x,k)=768a_kx^3/k+O(x^4)\) für \(k\ge1\). Aus (B) mit \(E'(0)=-9\log2\) folgt für den ersten Term von (A) der quadratische Koeffizient \(1/2-2=-3/2\) und der kubische Koeffizient

\[
18\log2-4-\frac{4\sqrt2}{\pi}\Phi'(0).
\]

Deshalb sind

\[
[x^2]M=-\frac32+\frac23=-\frac56,
\]

\[
[x^3]M=6\log2-4+2\mathcal A
-\frac{4\sqrt2}{\pi}\Phi'(0)=0
\]

exakt, durch (D). Die Koeffizienten sind \([x^j]\), also bereits mit dem Faktor \(1/j!\) versehen; ein weiterer Fakultätsfaktor darf nicht eingefügt werden.

## 5. Anschluss an die separat geprüfte Polarisationsnorm

Schreibe \(u_j=[x^j]M\). Aus Roots separat bewiesener Identität \(u^tJu=193/9\), mit derselben Matrix \(J\) wie in R18, wird nach Einsetzen von \(u_0=\pi^{-2},u_1=0,u_2=-5/6\)

\[
\frac{517}{36}+\frac{2u_4}{\pi^2}=\frac{193}{9}.
\]

Damit folgt \(u_4=85\pi^2/24\). Diese letzte algebraische Folgerung wurde unabhängig nachgerechnet. Der Normwert selbst wird im Root-Dokument aus \((\theta^2H)^tJ(\theta^2H)=1/(1-z)\) hergeleitet.

**Auditurteil:** Die analytischen Teile zur vollständigen verschobenen Entwicklung der Zeile 11 tragen. Die erforderliche klassische Shift-Identität wurde zusätzlich direkt bewiesen; numerische Stichproben sind nicht Bestandteil des Beweises. Die markierte geometrische Interpretation und insbesondere die Algebraizität sind gesonderte Schritte.
