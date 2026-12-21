# R11 — Vierer-Ausschluss und exakte Reduktion aller reellen Hodgekandidaten auf drei rationale Richtungen

4. Dezember 2026. Manuelle Fortsetzung von R09; der Dateipräfix r10_periods entstand vor dem Abgleich mit der bereits vorhandenen automatischen R10.

## Ergebnis

Sei \(V\) der primitive \(G\)-invariante rationale Rang-fünf-Raum der glatten Dwork-Sextik. Wir verwenden die in der manuellen R05 konstruierte rationale Fermatklasse \(\alpha\), ihren flachen Transport auf

\[
U=\{\psi:\psi^6\notin[1,\infty)\}
\]

und sechs **geometrisch festgelegte** Konifoldtransporte. Setze \(\zeta=e^{2\pi i/6}\). Die bei null basierte Schleife \(\gamma_0\) läuft radial zum Punkt \(1\), umkreist diesen einmal ohne andere Singularitäten und kehrt auf demselben Zugang zurück. Für \(j=0,\ldots,5\) sei \(\gamma_j=\zeta^j\gamma_0\), und

\[
\beta_j=T_{\gamma_j}\alpha.
\]

Diese Definition stimmt mit den rotierten Schleifen aus R09 überein. Sie setzt keine ungeprüfte Gleichsetzung mit Indizes einer Companionmatrix voraus.

**Satz 1.** Für jedes \(0<\psi<1\) enthält

\[
W_\psi=\operatorname{span}_{\mathbf Q}
(\alpha_\psi,\beta_{0,\psi},\beta_{1,\psi},\beta_{2,\psi})
\]

keine nichtnull Hodgeklasse. Der Ausschluss gilt sogar für den reellen Spann dieser vier rationalen Klassen.

**Satz 2.** Die fünf Klassen

\[
(\alpha,\beta_0,\beta_1,\beta_2,\beta_3)
\]

bilden eine rationale Basis von \(V\). Auf dem gesamten Intervall \(0<\psi<1\) liegt jede rationale Hodgeklasse im festen rationalen Dreierraum

\[
\boxed{S_\psi=\operatorname{span}_{\mathbf Q}
(\alpha_\psi,\beta_{0,\psi},\beta_{3,\psi}).}
\]

Dies ist eine Reduktion der gesamten reellen Parameterfrage dieses Rang-fünf-Blocks, nicht nur der Ausschluss einer weiteren endlichen Kandidatenliste. Der verbleibende Dreierraum wird nicht ausgeschlossen: Sein reeller Spann enthält für jedes solche \(\psi\) genau die reelle Hodge-Linie. Die Rationalität dieser Linie bleibt die offene Frage.

## 1. Gemeinsame Periodennormierung und rationale Markierung

Schreibe

\[
P(\psi)=Q(\alpha,\omega_\psi)/c
=\psi^2\,{}_5F_4\!\left(
\begin{matrix}1/2,1/2,1/2,1/2,1/2\\2/3,5/6,7/6,4/3\end{matrix};\psi^6\right),
\qquad c\ne0,
\]

mit demselben tatsächlichen Skalar aus R05, und

\[
B_j(\psi)=Q(\beta_j,\omega_\psi)/c.
\]

Es wird kein individueller Faktor für einzelne Perioden gewählt. Der Skalar \(c\) darf komplex sein; alle Nullstellenbedingungen werden gemeinsam durch ihn dividiert. Koeffizienten rationaler Klassen bleiben dabei rational und insbesondere reell.

Die natürliche Symmetrie
\[
R_j:X_\psi\longrightarrow X_{\zeta^j\psi},\quad
x_0\longmapsto\zeta^{-j}x_0
\]
hat \(R_j^*\omega_{\zeta^j\psi}=\zeta^{-j}\omega_\psi\) und
\(R_j^*\alpha_{\zeta^j\psi}=(-1)^j\alpha_\psi\). Natürlichkeit des Transports auf den rotierten Schleifen liefert wie in R09

\[
\boxed{B_j(\psi)=\zeta^{2j}B_0(\zeta^{-j}\psi).}
\tag{1}
\]

Die Gleichung gilt zunächst für Keime bei null und dann auf dem rotationsinvarianten Gebiet \(U\). Die rationale Basis wird unten durch diese tatsächlichen Perioden unabhängig nachgewiesen.

Für eine reelle, insbesondere rationale flache Klasse \(v\in V\) gilt aus der Hodgefiltration und der in R05 geprüften Higgsabbildung

\[
v_\psi\in H^{2,2}
\quad\Longleftrightarrow\quad
Q(v,\omega_\psi)=\frac{d}{d\psi}Q(v,\omega_\psi)=0.
\tag{2}
\]

Die Realität der Klasse ist hier wesentlich; für beliebige komplexe Klassen ist dies nicht ohne weitere Bedingungen eine Charakterisierung des mittleren Hodgegrades.

## 2. Exakte Fermatkoeffizienten des Konifoldtransports

Für \(m=0,\ldots,4\) setze \(a_m=(m+1)/6\) und

\[
f_m(\psi)=\psi^m\sum_{n\ge0}c_{m,n}\psi^{6n},\qquad
c_{m,n}=
\frac{(a_m)_n^5}{\prod_{\ell=1}^5(a_m+\ell/6)_n}.
\tag{3}
\]

Unter den fünf Nennerparametern ist immer einer gleich eins; (3) enthält daher den üblichen Faktor \(n!\). Alle \(c_{m,n}\) sind positiv, \(c_{m,0}=1\), und

\[
\frac{c_{m,n+1}}{c_{m,n}}
={\cal R}_m(n)
=\frac{(n+a_m)^5}{\prod_{\ell=1}^5(n+a_m+\ell/6)}.
\tag{4}
\]

Diese fünf Funktionen sind die Taylorlösungen der R05-Picard–Fuchs-Gleichung mit Anfangstermen \(\psi^m\). Insbesondere \(P=f_2\).

R09 beweist auf \((0,1)\) exakt

\[
B_0=P-2D,
\quad
D(e^{-x/6})=
\frac1{18\pi^2}(*_{b=1/6,1/3,1/2,2/3,5/6}k_b)(x),
\quad
k_b(x)=e^{-(5/6-b)x}(1-e^{-x})^{b-1}.
\tag{5}
\]

Da \(P\) und \(B_0\) bei \(\psi=0\) holomorphe Periodenlösungen sind, ist es auch \(D=(P-B_0)/2\).

Definiere die positive Konstante

\[
{\cal C}=\frac1{18\pi^2}\prod_{b=1/6,1/3,1/2,2/3,5/6}\Gamma(b).
\]

Für \({\rm Re}\,s>0\) ergibt die Laplacetransform der positiven Faltung

\[
{\cal L}[D(e^{-x/6})](s)
={\cal C}\,
\frac{\prod_{k=0}^4\Gamma(s+k/6)}{\Gamma(s+5/6)^5}.
\tag{6}
\]

Denn \({\cal L}[k_b](s)=B(s+5/6-b,b)\); die Faltungstransformation ist durch absolute Konvergenz gerechtfertigt.

Der Koeffizient von \(\psi^m\) in \(D\) ist das Residuum von (6) bei \(s=-m/6\). Dies benötigt keine unkontrollierte Mellin-Inversion: Man teilt das Laplaceintegral bei einem großen \(A\). Der Anteil \(0\le x\le A\) ist ganz in \(s\). Für \(x\ge A\) setzt man die konvergente Taylorreihe \(D(e^{-x/6})=\sum_{n\ge0}d_n^{\rm Tay}e^{-nx/6}\) ein. Die meromorphe Fortsetzung des Schwanzes hat bei \(s=-m/6\) genau das Residuum \(d_m^{\rm Tay}\).

Nur der Faktor \(\Gamma(s+m/6)\) hat dort einen Pol. Deshalb

\[
D=\sum_{m=0}^4(-1)^m d_m f_m,\qquad
d_m=(-1)^m{\cal C}\,
\frac{\prod_{\substack{0\le k\le4\\k\ne m}}\Gamma((k-m)/6)}
{\Gamma((5-m)/6)^5}>0.
\tag{7}
\]

Genau \(m\) Gammafaktoren im Zähler haben Argument in \((-1,0)\), sodass das Vorzeichen \((-1)^m\) exakt ist.

Für die vier benötigten Konstanten liefert die Gamma-Rekursion:

\[
\begin{aligned}
d_0&={\cal C}
\frac{\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)}
{\Gamma(5/6)^5},\\
d_1&=6{\cal C}
\frac{\Gamma(5/6)\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)}
{\Gamma(2/3)^5},\\
d_3&=36{\cal C}
\frac{\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)\Gamma(1/6)}
{\Gamma(1/3)^5},\\
d_4&=54{\cal C}
\frac{\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)}
{\Gamma(1/6)^5}.
\end{aligned}
\tag{8}
\]

Die mittlere Konstante ist \(d_2=16/3\), wie bereits in R09 gegen die geometrische Gram-Matrix kontrolliert. Für den neuen Imaginärteilbeweis wird ihr genauer Wert nicht benötigt.

Somit hat \(B_0\) in der \(f_m\)-Basis die reellen Koeffizienten

\[
(-2d_0,\ 2d_1,\ 1-2d_2,\ 2d_3,\ -2d_4).
\tag{9}
\]

## 3. Zwei entscheidende positive Funktionen

Für \(0<\psi<1\) definiere

\[
U=d_0f_0-d_4f_4,\qquad
V=d_1f_1-d_3f_3.
\tag{10}
\]

Wir beweisen vollständig

\[
\boxed{U>0,\quad U'<0,\quad V>0,\quad V'>0.}
\tag{11}
\]

### 3.1 Exakte gemeinsame Grenzwerte der Koeffizienten

Die Gammaquotienten-Asymptotik \(\Gamma(n+a)/\Gamma(n+b)\sim n^{a-b}\) gibt

\[
c_{m,n}\sim C_m n^{-5/2},\qquad
C_m=\frac{\prod_{\ell=1}^5\Gamma(a_m+\ell/6)}
{\Gamma(a_m)^5}.
\tag{12}
\]

Sie folgt aus Stirling und ist beispielsweise in DLMF 5.11.12 dokumentiert. Die verwendeten Konstanten sind

\[
\begin{aligned}
C_0&=
\frac{\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)}
{\Gamma(1/6)^5},\\
C_1&=
\frac{\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)\Gamma(1/6)}
{6\Gamma(1/3)^5},\\
C_3&=
\frac{\Gamma(5/6)\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)}
{36\Gamma(2/3)^5},\\
C_4&=
\frac{\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)}
{54\Gamma(5/6)^5}.
\end{aligned}
\tag{13}
\]

Vergleich mit (8) ergibt exakt, ohne numerische Gammaapproximation,

\[
\boxed{d_0C_0=d_4C_4,\qquad d_1C_1=d_3C_3.}
\tag{14}
\]

### 3.2 Positivität von \(U\) und \(V\)

Für festes \(n\ge0\) ist

\[
a\longmapsto \frac{(n+a)^5}{\prod_{\ell=1}^5(n+a+\ell/6)}
=\prod_{\ell=1}^5\frac{n+a}{n+a+\ell/6}
\]

strikt wachsend für \(a>0\). Daher sind die beiden positiven Folgen

\[
q_n=\frac{d_0c_{0,n}}{d_4c_{4,n}},
\qquad
p_n=\frac{d_1c_{1,n}}{d_3c_{3,n}}
\]

strikt fallend. Nach (12)–(14) gehen beide gegen eins. Somit gilt \(q_n>1\) und \(p_n>1\) für jedes \(n\).

Termweiser Vergleich der absolut konvergenten Reihen liefert

\[
U=\sum_{n\ge0}d_4c_{4,n}\psi^{6n}(q_n-\psi^4)>0,
\]

\[
V=\sum_{n\ge0}d_3c_{3,n}\psi^{6n+1}(p_n-\psi^2)>0.
\tag{15}
\]

### 3.3 Striktes Fallen von \(U\)

Setze

\[
u_n=\frac{d_0\,6(n+1)c_{0,n+1}}
{d_4(6n+4)c_{4,n}}.
\]

Aus (4) folgt exakt

\[
\frac{u_{n+1}}{u_n}
=\frac{(3n+2)(6n+7)^6}
{(3n+5)(6n+5)^5(6n+11)}.
\tag{16}
\]

Dieser Quotient ist größer als eins. Nach Subtraktion von eins ist der Zähler über dem positiven Nenner

\[
9(7776n^5+39600n^4+78960n^3+
77304n^2+37214n+7047),
\]

also strikt positiv. Zugleich folgt aus (12)–(14) \(\lim u_n=1\). Daher gilt \(0<u_n<1\) für alle \(n\).

Nach Reindexierung der Ableitung von \(f_0\) ergibt sich

\[
U'=
\sum_{n\ge0}d_4(6n+4)c_{4,n}\psi^{6n+3}
(u_n\psi^2-1)<0.
\tag{17}
\]

Alle Differentiationen und Reindexierungen sind im Konvergenzkreis \(|\psi|<1\) erlaubt.

### 3.4 Striktes Wachsen von \(V\)

Setze

\[
v_n=\frac{d_1(6n+1)c_{1,n}}
{d_3(6n+3)c_{3,n}}.
\]

Wieder liefert (4)

\[
\frac{v_{n+1}}{v_n}
=\frac{(3n+1)^5(3n+4)(6n+7)}
{(3n+2)^6(6n+1)}<1.
\tag{18}
\]

Der Zähler von eins minus diesem Quotienten ist über dem positiven Nenner

\[
9(243n^5+630n^4+600n^3+267n^2+55n+4)>0.
\]

Nach (12)–(14) geht \(v_n\) gegen eins; also ist \(v_n>1\) für jedes \(n\). Folglich

\[
V'=
\sum_{n\ge0}d_3(6n+3)c_{3,n}\psi^{6n}
(v_n-\psi^2)>0.
\tag{19}
\]

Damit ist (11) bewiesen.

## 4. Zwei komplexe Perioden geben eine invertierbare reelle Imaginärteilmatrix

Wegen \(f_m(\zeta^{-j}\psi)=\zeta^{-mj}f_m(\psi)\) folgt aus (1) und (9), für reelles \(\psi\),

\[
\boxed{
\operatorname{Im}B_1=\sqrt3(V-U),\qquad
\operatorname{Im}B_2=\sqrt3(V+U).
}
\tag{20}
\]

Die \(f_2\)-Komponente trägt in beiden Fällen nichts zum Imaginärteil bei.

Schreibe \(I_1=\operatorname{Im}B_1\) und \(I_2=\operatorname{Im}B_2\). Dann

\[
\begin{aligned}
\det\begin{pmatrix}I_1&I_2\\I_1'&I_2'\end{pmatrix}
&=I_1I_2'-I_1'I_2\\
&=-6(UV'-U'V)<0.
\end{aligned}
\tag{21}
\]

Das Vorzeichen folgt aus den vier strikten Ungleichungen (11).

Insbesondere sind \(I_1\) und \(I_2\) als reelle Periodenbedingungen an jedem Punkt des Intervalls unabhängig. \(I_1\) darf durchaus eine Nullstelle haben; entscheidend ist die gemeinsame Kontrolle von Funktion und Ableitung. Eine bloße Behauptung, alle Monodromieperioden seien reell, wäre falsch.

## 5. Vierer-Ausschluss

Sei

\[
w=a\alpha+b\beta_0+c_1\beta_1+c_2\beta_2,
\qquad a,b,c_1,c_2\in\mathbf R.
\]

Nach gemeinsamer Division durch den geometrischen Skalar \(c\) ist seine Periode
\(f=aP+bB_0+c_1B_1+c_2B_2\). \(P\) und \(B_0\) sind auf \((0,1)\) reell. Aus \(f=f'=0\) folgen daher

\[
\begin{pmatrix}I_1&I_2\\I_1'&I_2'\end{pmatrix}
\binom{c_1}{c_2}=0.
\]

Nach (21) sind \(c_1=c_2=0\). Die beiden verbleibenden Gleichungen haben gemäß R09 die Determinante

\[
W=P B_0'-P'B_0
=2(P'D-PD')>0.
\tag{22}
\]

Also sind auch \(a=b=0\). Mit (2) beweist dies Satz 1.

Die vier Klassen sind tatsächlich unabhängig: Alternativ zum eben bewiesenen injektiven reellen Perioden-Jet kann man die Fermatkoeffizienten verwenden. In den Graden \(m=0,1,3\) besitzen \(B_0,B_1,B_2\) eine nichtsinguläre Vandermondematrix in den verschiedenen Zahlen \(\zeta^2,\zeta,\zeta^{-1}\), multipliziert mit den nichtnull Faktoren aus (9). \(P=f_2\) liegt nur in der fehlenden Anfangsrichtung \(m=2\).

## 6. Rationale Fünferbasis und vollständige Dreierraumreduktion

Für \(B_0,B_1,B_2,B_3\) betrachten wir die vier Tayloranfangsgrade \(m=0,1,3,4\). Die entsprechende Matrix ist

\[
\operatorname{diag}(-2d_0,2d_1,2d_3,-2d_4)
\begin{pmatrix}
1&\zeta^2&\zeta^4&\zeta^6\\
1&\zeta&\zeta^2&\zeta^3\\
1&\zeta^{-1}&\zeta^{-2}&\zeta^{-3}\\
1&\zeta^{-2}&\zeta^{-4}&\zeta^{-6}
\end{pmatrix}.
\tag{23}
\]

Die vier Vandermondebasen \(\zeta^2,\zeta,\zeta^{-1},\zeta^{-2}\) sind verschieden; alle \(d_m\) sind positiv. Daher ist die Matrix invertierbar. Weil \(P=f_2\) in diesen vier Anfangsgraden verschwindet und im Grad zwei den Koeffizienten eins hat, sind \(P,B_0,B_1,B_2,B_3\) komplex linear unabhängig.

Alle zugrunde liegenden Klassen sind tatsächliche rationale Betti-Klassen. Ihre fünf unabhängigen Perioden beweisen daher ohne weitere Vergleichsmatrix, dass \((\alpha,\beta_0,\beta_1,\beta_2,\beta_3)\) eine rationale Basis von \(V\) ist.

Nach (1) gilt

\[
B_3(\psi)=B_0(-\psi),
\tag{24}
\]

also ist auch \(B_3\) auf \((0,1)\) reell. Eine beliebige rationale Klasse hat in der Basis (23) rationale Koeffizienten. Ihre Hodgegleichungen erzwingen durch (21) exakt das Verschwinden der Koeffizienten von \(\beta_1,\beta_2\). Somit bleibt

\[
v=a\alpha+b\beta_0+d\beta_3,\qquad a,b,d\in\mathbf Q,
\]

mit den beiden reellen Gleichungen

\[
aP+bB_0+dB_3=0,\qquad
aP'+bB_0'+dB_3'=0.
\tag{25}
\]

Dies beweist Satz 2. Ist \(d=0\), ergibt (22) bereits \(a=b=0\). Jede nichtnull rationale Hodgeklasse in diesem Intervall muss daher einen von null verschiedenen \(\beta_3\)-Koeffizienten besitzen.

### Exakte verbleibende Rationalitätsfrage

Normiere \(d=1\). Die eindeutige Lösung von (25) lautet

\[
\boxed{
A(\psi)=\frac{B_0B_3'-B_0'B_3}{W},
\qquad
C(\psi)=\frac{B_3P'-B_3'P}{W},
\quad W>0.
}
\tag{26}
\]

Der reelle Hodgegenerator ist somit

\[
h_\psi=A(\psi)\alpha_\psi+C(\psi)\beta_{0,\psi}+\beta_{3,\psi}.
\tag{27}
\]

Die Koeffizienten sind reell analytisch auf \((0,1)\), und (2), (25) zeigen, dass (27) tatsächlich die reelle Hodge-Linie erzeugt. Insbesondere wäre ein Ausschluss sämtlicher reeller Kombinationen dieses Dreierraums falsch.

Weil die drei Klassen Teil einer rationalen Basis sind, gilt exakt

\[
\boxed{
V_\psi\cap H^{2,2}(X_\psi)\cap H^4(X_\psi,\mathbf Q)\ne0
\quad\Longleftrightarrow\quad
A(\psi)\in\mathbf Q\ \text{und}\ C(\psi)\in\mathbf Q
}
\quad (0<\psi<1).
\tag{28}
\]

Für einen Gegenbeweis nach dem arithmetischen Kriterium wäre zusätzlich \(\psi\notin\overline{\mathbf Q}\) nachzuweisen. Es wurde weder ein solches Paar rationaler Werte bei einem transzendenten Parameter gefunden noch dessen Nichtexistenz bewiesen.

## 7. Symmetrien und präzise Reichweite

Aus (1) und reellen Taylorwerten von \(B_0\) folgt auf \((0,1)\)
\[
B_5=\overline{B_1},\qquad B_4=\overline{B_2}.
\]
Daher gilt der Vierer-Ausschluss auch für
\[
\operatorname{span}_{\mathbf Q}(\alpha,\beta_0,\beta_j,\beta_k),
\quad j\in\{1,5\},\quad k\in\{2,4\}.
\]

Rotation um \(\zeta^\ell\) überträgt die Aussagen auf die sechs offenen radialen Segmente \(\psi=\zeta^\ell r\), \(0<r<1\). Die Viererräume werden entsprechend durch \(\alpha,\beta_\ell,\beta_{\ell+1},\beta_{\ell+2}\) ersetzt; die vollständige Dreierraumreduktion lautet dort
\[
\operatorname{span}_{\mathbf Q}(\alpha,\beta_\ell,\beta_{\ell+3}),
\]
mit Indizes modulo sechs.

Andere komplexe Parameter, andere Monodromiezugänge, andere Charakterblöcke und allgemeine projektive Varietäten sind durch diese Aussagen nicht erledigt. Die rationale Hodge-Vermutung bleibt offen. Es wird keine mathematische Neuheit gegenüber der Literatur und keine formale Beweisassistentenprüfung behauptet.

## Kontrolle und Primärquellen

Die exakten Quotienten (16), (18), ihre positiven Differenzzähler, die Gamma-Rekursionsidentitäten (14) und die Phase-/Vandermonderechnung wurden unabhängig gegengeprüft. Das beigefügte Skript r10_periods_pruefung.py kontrolliert die endlichen Identitäten symbolisch. Die globale Aussage folgt aus dem ausgeschriebenen Reihenargument, nicht aus numerischen Stichproben.

- Vorarbeit: hodge_r05_dwork_beweis.md, geometrische rationale Ausgangsklasse, Picard–Fuchs-Gleichung und gemeinsame Periodennormierung.
- Vorarbeit: r06m_proof_monodromie_ausschluss.md, vollständige R09-Faltungsdarstellung, Wronskian (22) und geometrische Rotationskonvention.
- NIST Digital Library of Mathematical Functions, §5.11(iii), insbesondere 5.11.12 zur Gammaquotienten-Asymptotik: https://dlmf.nist.gov/5.11
- F. Beukers, G. Heckman, Monodromy for the hypergeometric function nFn−1, Invent. Math. 95 (1989), 325–354, lokale Reflexionsmonodromie: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
