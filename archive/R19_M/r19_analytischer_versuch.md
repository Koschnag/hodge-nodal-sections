# R19: Ein exakter verschobener Reihenbeweis für die Sextikfaser Nr. 11

## Ergebnis und Reichweite

Sei

\[
t_0=8^{-6},\qquad
H(x,t)=\sum_{n\geq0}(-1)^n
 \frac{\Gamma(6(n+x)+1)}{\Gamma(n+x+1)^6}t^{n+x},
\qquad \theta=t\frac{d}{dt},
\]

wobei \(\log t\) bei \(t=t_0>0\) reell gewählt wird. Setze

\[
P(\theta)=\frac{1930\theta^2+549\theta+45}{384},
\qquad U(x)=\left.P(\theta)H(x,t)\right|_{t=t_0}.
\]

Die folgende lokale Identität wird in §§1–7 **analytisch** bewiesen:

\[
\boxed{U(x)=\pi^{-2}-\frac56x^2+O(x^4).}\tag{A}
\]

Dabei bedeutet die Fehlerordnung ausdrücklich, dass auch die Koeffizienten von
\(x\) und \(x^3\) exakt null sind. Der Beweis verwendet ein rational prüfbares
WZ-Paar, normal konvergente Grenzübergänge, eine vollständig nachgewiesene
Rang-3-Shiftidentität und elementare Logarithmusintegrale. Es wird keine
Nullgleichung aus numerischen Resten abgeleitet.

Aus dem separat nachgewiesenen Polarisationslemma der R19-Hauptrechnung folgt
dann (§8) auch der vierte Koeffizient:

\[
\boxed{U(x)=\pi^{-2}-\frac56x^2+
                  \frac{85}{24}\pi^2x^4+O(x^5).}\tag{B}
\]

Zusammen mit der separat kontrollierten Barnes-Brücke liefert dies den konkreten
\((2,2)\)-Kandidaten an der Sextikfaser Nr. 11. Die algebraische Darstellung dieser
Klasse durch einen Zyklus und die allgemeine Hodgevermutung folgen daraus nicht.
Eine Prioritätsbehauptung wird nicht erhoben.

Der ursprünglich untersuchte positive Parameter Nr. 12,
\(\psi=5/3\), bleibt durch diesen Beweis unentschieden. Dort lautet die bisher
offene exakte Bedingung weiterhin
\(R(10^{-6})=\theta R(10^{-6})=0\) mit
\(R=3G_4-19\pi^2G_2+56\pi^4G_0\).

## 1. Literatur und die tatsächlich verwendete Identität

Die skalare Formel für Nr. 11 wurde bereits bewiesen:

\[
\sum_{n\geq0}
 \frac{(1/6)_n(1/3)_n(1/2)_n(2/3)_n(5/6)_n}{(n!)^5}
 \left(-\frac{3^6}{4^6}\right)^n
 (1930n^2+549n+45)=\frac{384}{\pi^2}.
\]

Primärquellen sind K. C. Au, *Wilf–Zeilberger seeds and non-trivial hypergeometric
identities*,
[arXiv:2312.14051v4](https://arxiv.org/pdf/2312.14051v4), Example VII,
und J. Guillera, *The WZ method and flawless WZ pairs*,
[arXiv:2503.00570v1](https://arxiv.org/pdf/2503.00570v1), §4.2.
Guilleras Darstellung liefert das unten verwendete Paar. Seine allgemeine
Carlson-Fortsetzung einer k-Familie wird hier **nicht benötigt**: Wir teleskopieren
nur über ganzzahlige \(k\geq0\) und beweisen den Grenzübergang direkt.

Die Rang-3-Shiftidentität in §4 steht bereits in Guillera,
*More hypergeometric identities related to Ramanujan-type series*,
[arXiv:1104.1994v4](https://arxiv.org/pdf/1104.1994v4), §2.1, Gleichung (18).
§4 enthält einen eigenständigen Nachweis dieser Identität mit einer expliziten
Kontiguitätsbescheinigung. So hängt unsere Rechnung weder von einer geratenen
Grenzkonstante noch von einer knapp formulierten Wachstumsaussage der Quelle ab.

Die Verbindung zu den älteren vermuteten Shiftentwicklungen findet sich in
Almkvist–Guillera,
[arXiv:1009.5202](https://arxiv.org/pdf/1009.5202), und Guillera,
[arXiv:1610.04839v3](https://arxiv.org/pdf/1610.04839v3).
Die analytische Ableitung hier ist eine projektinterne Herleitung aus bekannten
WZ-Identitäten; ihre etwaige frühere Veröffentlichung wurde nicht abschließend
geklärt.

## 2. Das WZ-Paar in einer übersichtlichen Gammaform

Schreibe

\[
h(s)=\frac{\Gamma(s+1/2)}{\sqrt\pi\,\Gamma(s+1)},
\]

\[
V(s,k)=2^{-6s-2k}h(s)^3
 \frac{\Gamma(k+3s+1)\Gamma(2k+3s+1/2)}
 {\sqrt\pi\,\Gamma(k+2s+1)^3}.\tag{2.1}
\]

Die Potenzen von 2 haben ihren gewöhnlichen reellen Logarithmus. Guilleras
Summand \(U(n,k)z^n\) ist für ganzzahliges \(n\) genau
\((-1)^nV(n,k)\). Diese Form folgt durch die Gamma-Multiplikationsformeln aus
seiner Pochhammer-Darstellung.

Setze

\[
S_*(s,k)=\frac{768s^3}{k+3s},\qquad
R_*(s,k)=\frac{3\mathcal P(s,k)}{(k+3s)(k+2s+1)^3},\tag{2.2}
\]

mit

\[
\begin{aligned}
\mathcal P(s,k)={}&(384s+64)k^5
 +(4032s^2+1920s+208)k^4\\
 &+(16928s^3+13392s^2+3192s+236)k^3\\
 &+(35472s^4+39472s^3+14832s^2+2196s+107)k^2\\
 &+(37056s^5+53472s^4+27816s^3+6300s^2+594s+15)k\\
 &+15440s^6+27552s^5+18528s^4+5764s^3+819s^2+45s.
\end{aligned}
\]

Dann bilden

\[
F(n,k)=(-1)^nV(n,k)S_*(n,k),\qquad
G(n,k)=(-1)^nV(n,k)R_*(n,k)
\]

ein WZ-Paar:

\[
F(n+1,k)-F(n,k)=G(n,k+1)-G(n,k).\tag{2.3}
\]

Dies ist eine rationale Identität, nachdem gemeinsame Gammafaktoren gekürzt
wurden; der Literatur-Audit hat den Rest exakt als null geprüft. Insbesondere

\[
R_*(s,0)=1930s^2+549s+45,
\qquad S_*(s,0)=256s^2,\tag{2.4}
\]

wobei die scheinbaren Singularitäten am Ursprung entfernt werden.

Für ein komplexes \(x\) nahe null wird nur \(s=n+x\) verschoben; der Faktor
\((-1)^n\) bleibt unverändert. Damit gibt es keine versteckte Wahl von
\((-1)^x\). Definiere

\[
g_x(k)=\sum_{n\geq0}(-1)^n V(n+x,k)R_*(n+x,k),
\qquad b(x,k)=V(x,k)S_*(x,k).
\]

Teleskopieren von (2.3) über \(n\) ergibt

\[
g_x(k+1)-g_x(k)=-b(x,k).\tag{2.5}
\]

Die Gamma-Multiplikationsformel liefert

\[
V(s,0)=\frac{\Gamma(6s+1)}{\Gamma(s+1)^6}\,8^{-6s}.
\]

Deshalb gilt exakt

\[
g_x(0)=384U(x).\tag{2.6}
\]

## 3. Grenzübergang und Randreihe sind normal konvergent

Gamma-Duplikation und Stirling ergeben, lokal gleichmäßig in \(s\),

\[
V(s,k)=\frac{8^{-s}h(s)^3}{\pi\sqrt2\,k}
          (1+O(k^{-1})),
\qquad
R_*(s,k)=192(6s+1)k+O(1).\tag{3.1}
\]

Der Übergang unter der Summe über \(n\) verlangt eine von \(k\) unabhängige
Majorante. Dafür kann \(|x|\leq\delta=1/16\), \(k\geq1\) gewählt werden. Aus (2.1)
folgt

\[
\left|\frac{V(n+1+x,k)}{V(n+x,k)}\right|
 \leq q:=\frac{(15/4)^3}{64}=\frac{3375}{4096}<1.\tag{3.2}
\]

Hier ist zunächst
\(|(n+x+1/2)/(n+x+1)|\leq1\). Die drei übrigen Quotienten lassen sich je durch
\(15/4\) abschätzen. Für den größten genügt, mit \(j=k-1\geq0\), die positive
Polynomdifferenz

\[
\begin{aligned}
&\frac{15}{4}(2n+k+1-2\delta)(2n+k+2-2\delta)\\
&\quad -(3n+k+3+3\delta)(3n+2k+5/2+3\delta)\\
&=\frac74j^2+6jn+\frac{19}{4}j+6n^2+9n+\frac{75}{128}>0.
\end{aligned}\tag{3.3}
\]

Zudem gilt gleichmäßig auf dieser x-Scheibe
\(|V(x,k)|\leq C/k\), und der explizite rationale Mate erfüllt
\(|R_*(n+x,k)|\leq C(n+1)(k+n+1)\). Daraus folgt

\[
|V(n+x,k)R_*(n+x,k)|\leq C'(n+1)^2q^n.\tag{3.4}
\]

Diese Majorante ist summierbar. Der Grenzübergang ist folglich normal in \(x\);
auch alle benötigten Taylor-Koeffizienten dürfen entnommen werden.

Definiere die Rang-3-Reihe

\[
T(x)=\sum_{n\geq0}(-1)^n8^{-(n+x)}h(n+x)^3(6(n+x)+1).
\]

Dann liefern (3.1)–(3.4)

\[
\lim_{k\to\infty}g_x(k)=\frac{192}{\pi\sqrt2}T(x).\tag{3.5}
\]

Für \(k\geq1\) gilt außerdem
\(b(x,k)=O(x^3/k^2)\), lokal gleichmäßig in \(x\). Der Term mit \(k=0\) ist
\(b(x,0)=256x^2V(x,0)\) und analytisch. Teleskopieren von (2.5) über \(k\) ist
damit gerechtfertigt und liefert die **exakte** lokale Funktionsidentität

\[
\boxed{384U(x)=\frac{192}{\pi\sqrt2}T(x)
                    +\sum_{k\geq0}b(x,k).}\tag{3.6}
\]

Insbesondere wird nicht vorausgesetzt, dass eine für ganzzahlige k bewiesene
Konstanz automatisch für komplexe k gilt.

## 4. Ein vollständiger Nachweis der Rang-3-Shiftidentität

Definiere

\[
\mathcal S(x)=\sum_{n\geq0}2^{-n}
 \frac{(x+1/2)_n^2}{(x+1)_n(3/2-x)_n},
\qquad E(x)=8^{-x}h(x)^3.
\]

Wir beweisen die bereits publizierte Identität

\[
\boxed{T(x)=\frac{2\sqrt2}{\pi\cos\pi x}
       +\frac{16x^2}{2x-1}E(x)\mathcal S(x).}\tag{4.1}
\]

### 4.1 Explizite Kontiguität

Sei \(s_n(x)\) der n-te Summand von \(\mathcal S(x)\). Dann

\[
\rho(n,x):=\frac{s_{n+1}(x)}{s_n(x)}
 =\frac{(n+x+1/2)^2}{2(n+x+1)(n+3/2-x)}.
\]

Mit

\[
A_*(x)=\frac{16x^2}{2x-1},\quad
B_*(x)=\frac{(2x+1)^2}{4(x+1)},\quad
Q(n,x)=\frac{(2n-2x+1)(2n+6x+1)}{2x-1}
\]

gilt die rationale Identität

\[
\rho(n,x)Q(n+1,x)-Q(n,x)
 =A_*(x)+B_*(x)\frac{s_n(x+1)}{s_n(x)}.\tag{4.2}
\]

Die Reihe ist geometrisch konvergent; \(s_n(x)Q(n,x)\to0\). Wegen
\(-Q(0,x)=6x+1\) ergibt Teleskopieren

\[
A_*(x)\mathcal S(x)+B_*(x)\mathcal S(x+1)=6x+1.\tag{4.3}
\]

Andererseits gilt direkt durch Indexverschiebung

\[
T(x+1)+T(x)=E(x)(6x+1).
\]

Da \(E(x+1)/E(x)=(x+1/2)^3/[8(x+1)^3]\), zeigt (4.3), dass

\[
L(x):=T(x)-\frac{16x^2}{2x-1}E(x)\mathcal S(x)
\]

die Antiperiodizität \(L(x+1)=-L(x)\) hat. Somit ist
\(M(x)=L(x)\cos\pi x\) 1-periodisch.

### 4.2 Holomorphie und Wachstum

Im Streifen \(0\leq\Re x\leq1\) sind beide Reihen normal konvergent; die einzige
mögliche Singularität des zweiten Terms liegt bei \(x=1/2\) und ist höchstens
ein einfacher Pol. Der Faktor \(\cos\pi x\) entfernt ihn. Die Periodizität
setzt \(M\) zu einer ganzen Funktion fort.

Für \(0\leq\Re x\leq1\) gelten die elementaren Schranken

\[
\left|\frac{(x+1/2)_n}{(x+1)_n}\right|\leq1,
\qquad
\left|\frac{(x+1/2)_n}{(3/2-x)_n}\right|
 \leq\frac{(3/2)_n}{(1/2)_n}=2n+1.
\]

Damit sind die Rang-3-Reihe und \(\mathcal S\) durch geometrische Reihen mit
höchstens linearen n-Faktoren kontrolliert. Stirling gibt
\(h(x)^3=O(|\Im x|^{-3/2})\), und beide Terme von \(L(x)\) sind
\(O(|\Im x|^{-1/2})\). Folglich

\[
M(x)=O(e^{\pi|\Im x|}).
\]

Eine ganze 1-periodische Funktion dieser Exponentialordnung hat nur den
konstanten Fourierkoeffizienten: Für einen Koeffizienten mit Frequenz
\(m\ne0\) wird das Fourierintegral vertikal in die Richtung verschoben, in der
\(e^{-2\pi imx}\) abfällt; der Faktor \(2\pi|m|>\pi\) erzwingt null. Damit ist
\(M\) konstant. Das ist ein unmittelbares Fourierargument und kein
Carlson-Interpolationstheorem.

### 4.3 Die Konstante ohne unverschobene Ramanujan-Formel

Bei \(x=1/2\) gilt

\[
\mathcal S(1/2)={}_2F_1(1,1;3/2;1/2)=\frac\pi2,
\qquad h(1/2)=\frac2\pi,
\qquad E(1/2)=\frac{2\sqrt2}{\pi^3}.
\]

Die hypergeometrische Auswertung folgt beispielsweise aus dem Eulerintegral
\(2\int_0^1(1+u^2)^{-1}\,du=\pi/2\). Der Pol des zweiten Terms in \(L\) hat
daher Residuum \(2\sqrt2/\pi^2\). Weil
\(\cos\pi x=-\pi(x-1/2)+O((x-1/2)^3)\), ist

\[
M(1/2)=\frac{2\sqrt2}{\pi}.
\]

Dies beweist (4.1) vollständig, einschließlich seiner Normierung.

## 5. Die benötigten Koeffizienten der WZ-Randreihe

Setze

\[
c_n=\frac{(1/2)_n}{n!},\quad
C_k=\frac{(1/4)_k(3/4)_k}{(k!)^2}=c_{2k}c_k,
\quad
\mathcal A=\sum_{k\geq1}\frac{C_k}{k}.\tag{5.1}
\]

Die Reihe für \(\mathcal A\) konvergiert absolut, da \(C_k=O(k^{-1})\).
Für \(k\geq1\) ist

\[
b(x,k)=\frac{768C_k}{k}x^3+O_k(x^4).
\]

Die normale Konvergenz aus §3 erlaubt das Summieren der Koeffizienten.
Für \(k=0\) gilt mit \(\ell=\log t_0=-18\log2\)

\[
b(x,0)=256x^2\frac{\Gamma(1+6x)}{\Gamma(1+x)^6}t_0^x
       =256x^2(1+\ell x+O(x^2)).
\]

Die lineare logarithmische Ableitung des Gammaquotienten ist null.
Insgesamt erhalten wir

\[
\frac1{384}\sum_{k\geq0}b(x,k)
 =\frac23x^2+(-12\log2+2\mathcal A)x^3+O(x^4).\tag{5.2}
\]

Es wäre falsch, den \(k=0\)-Term zu übergehen: Er beginnt schon mit \(x^2\).

## 6. Zwei elementare Integralrechnungen schließen den kubischen Term

Wir benötigen genau \(\mathcal S(0)\) und \(\mathcal S'(0)\), keine höheren
Parameterableitungen. Schreibe

\[
C=\int_0^{\pi/4}\log\cos t\,dt,
\qquad D=\int_0^{\pi/8}\log\cos t\,dt.
\]

### 6.1 Auswertung von \(\mathcal A\) durch Binomialgeneratoren

Aus \(\sum_{n\geq0}c_nu^n=(1-u)^{-1/2}\) folgt durch Integration

\[
\mathcal E(u):=\sum_{n\geq1}\frac{c_n}{n}u^n
 =2\log\frac{2}{1+\sqrt{1-u}}.\tag{6.1}
\]

Ferner ist
\(c_k=(2/\pi)\int_0^{\pi/2}\sin^{2k}\vartheta\,d\vartheta\).
Mit Tonelli beziehungsweise dominierter Konvergenz ergibt sich

\[
\mathcal A=\frac2\pi\int_0^{\pi/2}
 [\mathcal E(\sin\vartheta)+\mathcal E(-\sin\vartheta)]\,d\vartheta.
\]

Auf diesem Intervall gilt
\(\sqrt{1\pm\sin\vartheta}=\cos(\vartheta/2)\pm\sin(\vartheta/2)\).
Die Summe der beiden Logarithmen in (6.1) vereinfacht sich deshalb zu

\[
-2\log\cos(\vartheta/2)-4\log\cos(\vartheta/4).
\]

Die beiden linearen Variablenwechsel liefern exakt

\[
\boxed{\mathcal A=-\frac8\pi C-\frac{32}\pi D.}\tag{6.2}
\]

Es ist nicht nötig, \(C\) oder \(D\) einzeln durch Clausen- oder Dirichletwerte
auszuwerten.

### 6.2 Die erste Parameterableitung von \(\mathcal S\)

Bei \(x=0\) ist der n-te Summand

\[
d_n=\frac{c_n}{2n+1}\,2^{-n}.
\]

Daraus folgen unmittelbar

\[
\mathcal S(0)=\int_0^1\frac{dt}{\sqrt{1-t^2/2}}
            =\frac\pi{2\sqrt2}.\tag{6.3}
\]

Setze \(H_n=\sum_{j=1}^n1/j\) und
\(L_n=\sum_{j=0}^{n-1}(j+1/2)^{-1}=2H_{2n}-H_n\), jeweils null für \(n=0\).
Logarithmisches Ableiten des n-ten Summanden ergibt

\[
\mathcal S'(0)=\sum_{n\geq0}d_n
 \left(3L_n-H_n+\frac2{2n+1}-2\right).\tag{6.4}
\]

Die beiden benötigten harmonischen Generatoren lauten

\[
\sum_{n\geq0}c_nL_nz^n
 =-\frac{\log(1-z)}{\sqrt{1-z}},\tag{6.5}
\]

\[
\sum_{n\geq0}c_nH_nz^n
 =\frac2{\sqrt{1-z}}
 \log\frac{1+\sqrt{1-z}}{2\sqrt{1-z}}.\tag{6.6}
\]

(6.5) ist die Parameterableitung des Binomialsatzes. Für (6.6) kann man entweder
\(H_n=\int_0^1(1-v^n)/(1-v)\,dv\) einsetzen oder die Differentialgleichung

\[
(1-z)Y'(z)-\tfrac12Y(z)=\frac{(1-z)^{-1/2}-1}{z},\qquad Y(0)=0,
\]

prüfen. Die rechte Seite von (6.6) erfüllt sie exakt.

Nun wird in den integrierten Generatoren \(z=t^2/2\) und anschließend
\(t=\sqrt2\sin\vartheta\), \(0\leq\vartheta\leq\pi/4\), eingesetzt. Das gibt

\[
\sum d_nL_n=-2\sqrt2 C,\tag{6.7}
\]

\[
\sum d_nH_n=8\sqrt2 D-2\sqrt2 C.\tag{6.8}
\]

Für den verbleibenden zusätzlichen Nenner benutzt man
\(\sum c_nz^n/(2n+1)=\arcsin\sqrt z/\sqrt z\). Somit

\[
\begin{aligned}
\sum\frac{d_n}{2n+1}
 &=\sqrt2\int_0^{\pi/4}\vartheta\cot\vartheta\,d\vartheta\\
 &=\sqrt2\left(C+\frac{3\pi}{8}\log2\right).\tag{6.9}
\end{aligned}
\]

Bei der letzten Gleichheit wurden partielle Integration und
\(\int_0^{\pi/4}\log\sin\vartheta\,d\vartheta+C
=-(\pi/2)\log2\) verwendet.

Einsetzen von (6.3), (6.7)–(6.9) in (6.4) ergibt

\[
\mathcal S'(0)=-\sqrt2
 \left(2C+8D-\frac{3\pi}{4}\log2+\frac\pi2\right).
\]

Mit (6.2) folgt die entscheidende Identität

\[
\boxed{\mathcal S'(0)=\frac\pi{2\sqrt2}
            (\mathcal A+3\log2-2).}\tag{6.10}
\]

Alle Reihen in dieser Ableitung haben Argument \(1/2\) oder sind absolut
konvergente positive Randreihen; Differenzieren, Integrieren und Summieren sind
hier durch normale beziehungsweise dominierte Konvergenz abgesichert.

## 7. Zusammensetzen: die Koeffizienten 0 bis 3

Aus (3.6) und (4.1) folgt

\[
U(x)=\frac1{\pi^2\cos\pi x}
 +\frac{4\sqrt2}{\pi}\frac{x^2E(x)}{2x-1}\mathcal S(x)
 +\frac1{384}\sum_{k\geq0}b(x,k).\tag{7.1}
\]

Es gilt

\[
E(0)=1,\qquad E'(0)=-9\log2,
\qquad
\left[\frac{E(x)}{2x-1}\right]_{x=0}=-1,
\qquad
\left[\frac{d}{dx}\frac{E(x)}{2x-1}\right]_{x=0}=9\log2-2.
\]

Der konstante Term ist \(\pi^{-2}\); der lineare Term ist null. Für den
quadratischen Term ergeben die drei Summanden von (7.1) jeweils

\[
\frac12,\qquad
-\frac{4\sqrt2}{\pi}\mathcal S(0)=-2,\qquad
\frac23.
\]

Ihre Summe ist \(-5/6\). Der kubische Term lautet

\[
-\frac{4\sqrt2}{\pi}\mathcal S'(0)
 +18\log2-4-12\log2+2\mathcal A.
\]

Nach (6.10) ist dies

\[
-2(\mathcal A+3\log2-2)+6\log2-4+2\mathcal A=0.
\]

Damit ist (A) bewiesen.

## 8. Der vierte Koeffizient aus der Polarisation

Dieser Abschnitt verwendet das separat bewiesene R19-Polarisationslemma in
`r19_barnes_11.md`, §§3–4, mit dem exakten Zertifikat
`r19_polarisation.py`; es ist keine weitere WZ-Auswertung.
Setze \(H_j=[x^j]H\), \(\mathbf H=(H_0,\ldots,H_4)^t\)
und \(\mathbf U=P(\theta)\mathbf H(t_0)\). Die Matrix der konstanten
Periodenpaarung ist

\[
J=\begin{pmatrix}
16\pi^4/3&0&-5\pi^2&0&1\\
0&5\pi^2&0&-1&0\\
-5\pi^2&0&1&0&0\\
0&-1&0&0&0\\
1&0&0&0&0
\end{pmatrix}.
\]

Das Lemma lautet hier

\[
(\theta^2\mathbf H)^tJ(\theta^2\mathbf H)=\frac1{1-z},
\qquad z=-6^6t,
\]

während alle Paarungen mit \(\mathbf H,\theta\mathbf H\), die in
\(\mathbf U^tJ\mathbf U\) vorkommen, null sind. Daher gilt

\[
\mathbf U^tJ\mathbf U
 =\frac{(1930/384)^2}{1+729/4096}=\frac{193}{9}.\tag{8.1}
\]

Mit den in §7 bewiesenen Werten
\(U_0=\pi^{-2}\), \(U_1=0\), \(U_2=-5/6\) folgt schon

\[
\frac{2U_4}{\pi^2}+\frac{517}{36}=\frac{193}{9},
\qquad U_4=\frac{85\pi^2}{24}.\tag{8.2}
\]

Die kubische Komponente kommt in dieser Rechnung wegen \(U_1=0\) nicht vor.
Ihr separater Nachweis in §6 ist trotzdem wesentlich für den gesamten
Hodge-Schluss. (8.2) und §7 ergeben (B).

## 9. Hodge-Schluss und verbleibende Grenze

Die in `r19_barnes_11.md`, §§1–2 und §5, separat bewiesene Barnes-Brücke an
\(\psi=(4/3)e^{i\pi/6}\) lautet für

\[
v_{11}=23\alpha+5\beta_0+7\beta_1-2\beta_2+2\beta_3
\]

\[
W_{v_{11}}(\psi)=-\frac{i}{48\pi^2\psi}R_{11}(t),
\qquad
R_{11}=24H_4-140\pi^2H_2+313\pi^4H_0,
\qquad t=8^{-6}
\]

mit dem in der Hauptrechnung festgelegten Fortsetzungspfad. Das Periodenargument
aus R18 überträgt (B) durch die beiden bilinearen Nullidentitäten auf
\(R_{11}(t_0)=\theta R_{11}(t_0)=0\). Somit verschwinden
\(W_{v_{11}}\) und seine erste Ableitung exakt. Bei der rationalen Betti-Markierung
der Hauptrechnung ist dies der konkrete \((2,2)\)-Klassennachweis.

Die Barnes-Normierung, die rationale Markierung und das Polarisationslemma
werden hier nicht erneut aus bloßen numerischen Übereinstimmungen abgeleitet;
sie sind getrennte, genau benannte Teile der vollständigen Schlusskette. Ohne
diese Teile beweist die vorliegende Notiz bereits die exakte Reihenidentität (A).

Ein algebraischer Zyklus mit Klasse \(v_{11}\) ist durch diese Rechnung nicht
konstruiert. Ein Gegenbeispiel zur Hodgevermutung folgt ebenfalls nicht aus einer
ergebnislosen Suche nach solchen Zyklen.

## 10. Gesonderte R19-Kontrolle: die einfache Gosper-Route für Nr. 12

Für
\(T_n=\prod_{j=1}^5(j/6)_n\,z^n/(n!)^5\), \(z\ne0,1\), und ein nichtnull
Polynom \(P\) vom Grad kleiner als 5 existiert kein rationales \(r(n)\) mit

\[
T_nP(n)=T_{n+1}r(n+1)-T_nr(n).
\]

Nach Division durch \(T_n\) wäre

\[
z\frac{\prod_{j=1}^5(n+j/6)}{(n+1)^5}r(n+1)-r(n)=P(n).\tag{10.1}
\]

Hätte \(r\) einen Pol, wähle in einer seiner endlichen Polketten modulo
\(\mathbb Z\) den maximalen. Dort kann er nur durch den einzigen Pol des
Vorfaktors bei \(n=-1\) kompensiert werden. Somit liegt diese Kette in
\(\mathbb Z\), ihr Maximum ist \(-1\). An einem minimalen Pol \(c\leq-1\)
erzeugt aber \(r(n+1)\) bei \(n=c-1\leq-2\) einen nicht kompensierbaren Pol;
der Vorfaktor ist dort weder null noch unendlich. Widerspruch. Also ist \(r\)
ein Polynom. Der Pol bei \(n=-1\) in (10.1) erzwingt \(n^5\mid r(n)\).
Für \(d=\deg r\geq5\) hat die linke Seite dann Grad \(d\), denn ihr führender
Koeffizient ist \((z-1)\) mal demjenigen von \(r\). Das widerspricht \(\deg P<5\).

Dieser kleine Satz schließt nur den direkten eindimensionalen rationalen
Teleskopierer aus. Das erfolgreiche zweidimensionale WZ-Paar für Nr. 11 wird
davon nicht berührt.

## Reproduzierbare Kontrolle

`r19_shift_zertifikat.py` kontrolliert mit exakter symbolischer Arithmetik die
Kontiguität (4.2), die Generatorgleichung (6.6), die Polynommarginale (3.3),
die Kombination der Integralbeiträge, alle Koeffizienten 0–3 sowie die
Normrechnung für Koeffizient 4. Die analytischen Konvergenz- und Fourierargumente
stehen vollständig im Text; das Programm ersetzt sie nicht.
