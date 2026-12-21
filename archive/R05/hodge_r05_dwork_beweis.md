# R05 — Dwork-Sextik: Hodgevariation, rationale Periodenbasis und ein ausgeschlossener Kandidat

**Stand: 4. Dezember 2026.**

## Ergebnis und Reichweite

Die allgemeine Hodge-Vermutung ist durch diese Runde nicht gelöst. In einer konkreten Familie von Vierfalten wurden jedoch mehrere notwendige Schritte eines möglichen Gegenbeweises vollständig ausgearbeitet:

1. Im primitiven invarianten Rang-5-Teil der Dwork-Sextik ist die infinitesimale Hodgevariation jeder nichtverschwindenden Hodgeklasse an jeder glatten endlichen Faser ungleich null.
2. Eine ausdrücklich algebraische rationale Ausgangsklasse wurde aus 108 Ebenen konstruiert; ihr Quadrat ist exakt 1/6.
3. Für ihren Paralleltransport wurde auf einem angegebenen großen einfach zusammenhängenden Gebiet bewiesen, dass nur der Fermatpunkt Hodge ist. Der Beweis gilt für das ganze Gebiet, nicht nur für endlich viele getestete Parameter.
4. Die Ausgangsklasse und vier echte Monodromietransporte bilden eine rationale Betti-Basis. Eine mögliche Verwechslung mit rationalen Koeffizienten in einer beliebigen analytischen Lösungsbasis ist damit beseitigt.
5. Die weiterhin offene Suche lässt sich als zwei exakte Periodengleichungen in dieser geometrisch markierten Basis formulieren. Es wurde kein neuer rationaler Hodgepunkt bei einem transzendenten Parameter gefunden.

Die Beweise verwenden etablierte Sätze über Residuen, vollständige Durchschnitte und hypergeometrische Monodromie. Die konkreten Ableitungen und die endlichen Rechenzertifikate wurden separat gegengeprüft. Das ist keine formale Lean-Zertifizierung und keine Behauptung mathematischer Neuheit.

## 1. Familie, Symmetrie und der genaue Teil der Kohomologie

Setze

\[
F_\psi=x_0^6+x_1^6+x_2^6+x_3^6+x_4^6+x_5^6-6\psi M,
\qquad M=x_0x_1x_2x_3x_4x_5,
\]

\[
X_\psi=(F_\psi=0)\subset\mathbb P^5,
\qquad \psi\in B=\mathbb A^1\setminus\mu_6.
\]

Die Familie ist glatt und projektiv über der über \(\mathbb Q\) definierten Kurve B. Zur Glattheit: An einem singulären projektiven Punkt gilt
\(x_i^5=\psi\prod_{j\ne i}x_j\). Ist eine Koordinate null, erzwingen die übrigen Gleichungen, dass alle Koordinaten null sind. Andernfalls liefert Multiplikation der sechs Gleichungen \(\psi^6=1\). Umgekehrt existieren für diese sechs Parameter singuläre Punkte.

Die effektiv faserweise wirkende Gruppe ist

\[
G=\{(\zeta_0,\ldots,\zeta_5)\in\mu_6^6:
\zeta_0\cdots\zeta_5=1\}/\Delta\mu_6,
\qquad |G|=6^4=1296.
\]

Untersucht wird ausschließlich

\[
V_\psi=H^4_{\mathrm{prim}}(X_\psi,\mathbb Q)^G.
\]

Dieser rationale lokale Raum hat Rang 5 und Hodgezahlen

\[
(h^{4,0},h^{3,1},h^{2,2},h^{1,3},h^{0,4})=(1,1,1,1,1).
\]

Die ambientale Klasse \(h^2\) gehört nicht zu V. Im gesamten invarianten H⁴ gibt es diese zusätzliche konstante algebraische Klasse; auf sie trifft die spätere Nichtverschwindungsaussage ausdrücklich nicht zu.

Katz behandelt diese Variation und ihre hypergeometrische Beschreibung in *Another Look at the Dwork Family*, insbesondere Corollary 8.5, Theorem 8.6 und Lemma 8.8 [K]. Der folgende Jacobi-Ring-Beweis macht die benötigte Hodgevariation zusätzlich direkt sichtbar.

## 2. Die Hodgevariation ist überall nichtnull

### 2.1 Eine Identität im Jacobi-Ring

Schreibe

\[
g_i=\frac16\frac{\partial F_\psi}{\partial x_i}
=x_i^5-\psi\prod_{j\ne i}x_j,
\qquad
R_\psi=\mathbb C[x_0,\ldots,x_5]/(g_0,\ldots,g_5).
\]

In diesem Ring gilt \(x_i^6=\psi M\). Wir zeigen

\[
\boxed{\det\left(\frac{\partial g_i}{\partial x_j}\right)
=5^6(1-\psi^6)M^4\quad\text{in }R_\psi.}
\tag{2.1}
\]

Der Identitätsterm der Determinantenentwicklung ist \(5^6M^4\). Eine andere Permutation bewegt m Indizes, wobei m≥2. Ihr Monom hat Exponent m+4 an den festen Indizes und m−2 an den bewegten Indizes. Es ist also

\[
M^{m-2}\prod_{i\text{ fest}}x_i^6,
\]

und reduziert sich mit \(x_i^6=\psi M\) zu \(\psi^{6-m}M^4\). Zusammen mit den m Faktoren −ψ aus den Nebendiagonalen gibt jeder solche Term ein Vielfaches von \(\psi^6M^4\).

Die Summe der Vorzeichen aller fixpunktfreien Permutationen auf m Elementen ist \((-1)^{m-1}(m-1)\). Damit ist die Gesamtsumme der Nichtidentitätsterme

\[
-\psi^6M^4\sum_{m=2}^6
\binom6m5^{6-m}(m-1).
\]

Die Summe ist \(5^6\); dieselbe Identität folgt aus \(\det(6I_6-J_6)=0\), wobei J die Matrix mit lauter Einsen ist. Das beweist (2.1). Für die eigentliche Hesse-Determinante von F folgt

\[
\det\operatorname{Hess}(F_\psi)=30^6(1-\psi^6)M^4
\quad\text{in }R_\psi.
\tag{2.2}
\]

Dies sind Identitäten modulo dem Jacobi-Ideal, keine gewöhnlichen Polynomidentitäten.

### 2.2 Nichtverschwindung der fünf invarianten Linien

Für eine glatte Faser haben die sechs g_i nur den Ursprung als gemeinsamen affinen Nullpunkt. Sie bilden daher eine reguläre Folge. Der graduierte Artinsche vollständige Durchschnitt R hat Sokelgrad \(6(5-1)=24\); seine Jacobi-Determinante erzeugt den nichtnull Sokel.

Wegen \(\psi^6\ne1\) folgt aus (2.1)

\[
M^4\ne0.
\]

Damit sind auch \(1,M,M^2,M^3\) nichtnull. Ein G-invariantes Monom hat sechs Exponenten, die modulo 6 übereinstimmen. In Grad 6q, 0≤q≤4, reduziert es sich mit \(x_i^6=\psi M\) zu einem skalaren Vielfachen von \(M^q\). Invariantenbildung ist hier exakt, weil G endlich ist und wir in Charakteristik null arbeiten. Folglich

\[
(R_\psi)_{6q}^G=\mathbb C M^q\qquad(0\le q\le4).
\tag{2.3}
\]

Die Griffiths-Residuenbeschreibung identifiziert diese fünf Räume mit
\(V^{4-q,q}\). Die infinitesimale Variation in Richtung \(\partial_\psi\) ist, bis auf einen nichtverschwindenden Faktor, Multiplikation mit M. Insbesondere

\[
\theta_{\partial_\psi}:V^{2,2}\longrightarrow V^{1,3}
\]

ist überall ungleich null, denn \(M^2\mapsto M^3\ne0\).

**Folgerung.** Für jede nichtnull rationale Hodgeklasse \(a\in V_\psi\) gilt

\[
\operatorname{rang}\theta_a=1.
\tag{2.4}
\]

Gemeint ist die Higgsabbildung beziehungsweise zweite Fundamentalform der Hodgefiltration. Die volle Gauss–Manin-Ableitung einer flachen Betti-Sektion ist dagegen null; diese beiden Begriffe dürfen nicht verwechselt werden.

## 3. Exakte Hodgebedingungen und Picard–Fuchs-Gleichung

Sei \(\omega_\psi\) die Residuenform
\(\operatorname{Res}(\Omega_{\mathbb P^5}/F_\psi)\), und Q_X die Cup-Produkt-Paarung. Für einen lokal flachen rationalen Vektor a setze

\[
f_a(\psi)=Q_X(a,\omega_\psi).
\]

Nach Abschnitt 2 erzeugen \(\omega\) und \(\nabla_{\partial_\psi}\omega\) den Rang-2-Raum \(F^3V\). Deshalb gilt für einen reellen, insbesondere rationalen Vektor a

\[
\boxed{a\in V^{2,2}_\psi
\iff f_a(\psi)=f_a'(\psi)=0.}
\tag{3.1}
\]

Die Orthogonalität gegen F³ beseitigt die Komponenten vom Typ (0,4) und (1,3). Da a reell ist, verschwinden auch ihre konjugierten Komponenten. Die umgekehrte Richtung folgt direkt aus den Hodge-Typen.

Für \(a\ne0\) an einem solchen Punkt ist außerdem

\[
f_a''(\psi)\ne0.
\tag{3.2}
\]

Denn die zweite Ableitung der Residuenform hat in \(F^2/F^3\) die nichtnull Klasse proportional zu \(M^2\). Die Paarung auf der eindimensionalen (2,2)-Linie ist nichtdegeneriert. Damit ist f_a an einem Hodgepunkt exakt von Ordnung zwei null. Die Gleichung f_a′=0 hat dort eine einfache Nullstelle; der Hodge-Keim ist ein reduzierter isolierter Punkt.

### 3.1 Die Normierung der Differentialgleichung

Mit \(z=\psi^{-6}\), \(\vartheta=z\,d/dz\) und **w=ψf** lautet die hypergeometrische Gleichung

\[
\left[\vartheta^5-z\prod_{k=1}^5
\left(\vartheta+\frac{k}{6}\right)\right]w=0.
\tag{3.3}
\]

Die holomorphe normierte Lösung bei z=0 ist

\[
w_0(z)=\sum_{n\ge0}\frac{(6n)!}{6^{6n}(n!)^6}z^n.
\]

Diese Normierung stimmt mit Example 3.15 von Dembélé–Panchishkin–Voight–Zudilin [DPVZ] überein, dort in der Variablen \(\lambda=z/6^6\).

Geometrisch erklärt sich der Faktor ψ durch

\[
Y_0=\psi x_0,\quad Y_i=x_i\ (i>0),\qquad
Y_z:\ zY_0^6+\sum_{i=1}^5Y_i^6-6\prod_{i=0}^5Y_i=0.
\]

Unter dieser Isomorphie für ψ≠0 zieht die Residuenform von Y zu ψω_X zurück.

Für die ungeänderte geometrische Periode f im ψ-Chart ergibt sich dagegen

\[
f^{(5)}-\psi(\psi\partial_\psi+1)^5f=0,
\]

also

\[
(1-\psi^6)f^{(5)}-15\psi^5f^{(4)}-65\psi^4f^{(3)}
-90\psi^3f''-31\psi^2f'-\psi f=0.
\tag{3.4}
\]

ψ=0 ist ein gewöhnlicher Punkt dieser Gleichung. Der z-Chart und die Form ψω eignen sich nicht zur unveränderten Auswertung am Fermatpunkt.

Für eine Potenzreihe \(f=\sum a_n\psi^n\) folgt

\[
a_{n+6}=\frac{(n+1)^5}{(n+2)(n+3)(n+4)(n+5)(n+6)}a_n,
\qquad n\ge0,
\tag{3.5}
\]

sowie \(a_5=0\). Die fünf freien Anfangswerte sind nicht automatisch rationale Betti-Koordinaten.

## 4. Eine tatsächlich algebraische rationale Ausgangsklasse

In der Fermatfaser X₀ fixiere \(\xi=e^{\pi i/6}\), \(\zeta=e^{2\pi i/6}\). Für \(a=(a_0,a_1,a_2)\in(\mathbb Z/6)^3\) betrachte die Ebenen

\[
P_a:\quad x_0=\xi\zeta^{a_0}x_1,\quad
x_2=\xi\zeta^{a_1}x_3,\quad
x_4=\xi\zeta^{a_2}x_5.
\]

Alle liegen in X₀. Die G-Wirkung teilt sie in zwei Orbits zu jeweils 108 Ebenen, bestimmt durch die Parität von \(a_0+a_1+a_2\). Bezeichne die Zyklensummen mit Z und Z′. Alle 216 Ebenen zusammen bilden innerhalb X₀ den vollständigen Durchschnitt

\[
x_0^6+x_1^6=x_2^6+x_3^6=0.
\]

Somit \([Z]+[Z']=36h^2\). Setze

\[
\boxed{\alpha=\frac{[Z]}{108}-\frac{h^2}{6}
=\frac{[Z]-[Z']}{216}.}
\tag{4.1}
\]

Diese Klasse ist rational, G-invariant und algebraisch. Sie ist primitiv, weil
\(\alpha\cdot h^2=1-6/6=0\); bei dieser Hyperfläche ist H⁶ eindimensional.

Zur Nichtverschwindung rechnen wir die Schnitte aus. Zwei Ebenen mit k übereinstimmenden Paarquotienten schneiden sich in Dimension k−1. Für k=0,1,2,3 sind die Schnittzahlen

\[
0,\quad1,\quad-4,\quad21.
\]

Die Selbstschnittzahl folgt aus \(c_2(N_{P/X})=c_2(\mathcal O(1)^3/\mathcal O(6))=21\). Bei einer Schnittlinie ergibt die Exzessformel den Grad \((3-6)-1=-4\); ein einzelner Schnittpunkt ist transversal.

Relativ zu einer festen Ebene aus Z sind die Anzahlen für k=3,2,1,0 gleich

\[
1,\quad6,\quad39,\quad62.
\]

Deshalb

\[
P\cdot Z=21-4\cdot6+39=36,
\quad Z^2=108\cdot36=3888,
\quad\boxed{\alpha^2=\frac16\ne0.}
\tag{4.2}
\]

Unabhängig ergibt die vollständige Rechnung mit beiden Orbits
\(([Z]-[Z'])^2=7776\), also denselben Wert nach Division durch 216².

Die Fermatsymmetrie \(x_0\mapsto\zeta x_0\) tauscht die Orbits. Sie wirkt auf α durch −1. Damit ist eine nichtnull rationale Betti-Klasse ausdrücklich festgelegt, ohne die Hodge-Vermutung vorauszusetzen.

## 5. Vollständiger Ausschluss dieses Kandidaten auf einem angegebenen Gebiet

Betrachte das sternförmige Gebiet

\[
U=\{\psi\in\mathbb C:\psi^6\notin[1,\infty)\}.
\tag{5.1}
\]

Es enthält 0 und entfernt genau sechs von den Singularitäten nach außen laufende Strahlen. Auf U ist der Paralleltransport von α eindeutig.

### 5.1 Die exakte Periode

Es gilt

\[
\boxed{f_\alpha(\psi)=c\,\psi^2\Phi(\psi^6),\qquad c\ne0,}
\tag{5.2}
\]

mit

\[
\Phi(z)={}_5F_4\!\left(
\begin{matrix}\tfrac12,\tfrac12,\tfrac12,\tfrac12,\tfrac12\\
\tfrac23,\tfrac56,\tfrac76,\tfrac43\end{matrix};z\right).
\tag{5.3}
\]

Beweis: Die Fermatsymmetrie erzwingt, dass nur Exponenten n≡2 modulo 6 auftreten. Äquivalent hat die n-te Ableitung der Residuenform am Fermatpunkt Eigenwert \(\zeta^{n+1}\), der mit dem Eigenwert −1 von α nur für diese n nichttrivial paaren kann. Nach (3.2) ist der ψ²-Koeffizient ungleich null. Einsetzen von n=6k+2 in (3.5) gibt für die normierten Koeffizienten

\[
\frac{b_{k+1}}{b_k}=
\frac{(k+\frac12)^5}
{(k+\frac23)(k+\frac56)(k+1)(k+\frac76)(k+\frac43)},
\quad b_0=1.
\]

Dies ist exakt die Reihe (5.3). Eine unabhängige Fermat-Residuenreduktion liefert

\[
b_k=\frac{2\,6^{6k}(\frac12)_k^6}{(6k+2)!}
=\frac{(\frac12)_k^5}
{(\frac23)_k(\frac56)_k(\frac76)_k(\frac43)_k\,k!}.
\tag{5.4}
\]

### 5.2 Ein analytischer Beweis ohne numerische Nullstellensuche

Setze \((b_1,b_2,b_3,b_4)=(2/3,5/6,7/6,4/3)\). Seien T_j unabhängige Beta-verteilte Variablen mit Parametern \((1/2,b_j-1/2)\). Alle zweiten Parameter sind positiv, nämlich \(1/6,1/3,2/3,5/6\). Die Euler-Beta-Integrale ergeben

\[
\Phi(z)=\mathbb E\left[(1-zT_1T_2T_3T_4)^{-1/2}\right],
\qquad z\in\mathbb C\setminus[1,\infty),
\tag{5.5}
\]

mit dem Hauptzweig der Quadratwurzel. Für |z|<1 folgt dies durch binomische Entwicklung und
\(\mathbb E(T_j^k)=(1/2)_k/(b_j)_k\). Das Integral ist auf der geschlitzten Ebene holomorph und setzt damit dieselbe Funktion fort.

Für jedes t∈[0,1] und z außerhalb des Schnitts liegt \(1-zt\) außerhalb der nichtpositiven reellen Achse. Sein Argument liegt strikt zwischen −π und π. Folglich

\[
\operatorname{Re}(1-zt)^{-1/2}>0.
\]

Die Mittelung gegen das positive Beta-Maß liefert

\[
\boxed{\operatorname{Re}\Phi(z)>0,
\quad z\notin[1,\infty).}
\tag{5.6}
\]

Damit verschwindet f_α auf U nur bei ψ=0. Nach (3.1) ist also

\[
\boxed{\{\psi\in U:\alpha_\psi\text{ ist Hodge}\}=\{0\}.}
\tag{5.7}
\]

Dies schließt den Paralleltransport genau dieser Klasse auf U als neuen Gegenbeispielkandidaten aus. Es ist keine Aussage über alle rationalen Klassen, alle anderen analytischen Fortsetzungen oder alle Dwork-Fasern. Insbesondere überträgt sich die Positivität in (5.6) nicht ohne Weiteres auf Monodromietransporte der Periode.

## 6. Eine geometrisch zertifizierte rationale Basis

### 6.1 Companionmatrizen und Form

Verwende die Begleitmatrizen

\[
A=\begin{pmatrix}
0&0&0&0&-1\\1&0&0&0&-1\\0&1&0&0&-1\\
0&0&1&0&-1\\0&0&0&1&-1
\end{pmatrix},\qquad
B=\begin{pmatrix}
0&0&0&0&1\\1&0&0&0&-5\\0&1&0&0&10\\
0&0&1&0&-10\\0&0&0&1&5
\end{pmatrix}.
\tag{6.1}
\]

Ihre charakteristischen Polynome sind \((T^6-1)/(T-1)\) und \((T-1)^5\). In Levelts Konvention sind

\[
h_\infty=A,\qquad h_0=B^{-1},\qquad h_1=A^{-1}B=:T.
\]

Beukers–Heckman, Theorem 3.5 [BH], liefert die simultane komplexe Konjugation dieser Darstellung mit der Monodromie der hypergeometrischen Gleichung. Wir benutzen den Satz mit den Parametern k/6 für 1≤k≤5 und fünf Nennerparametern 1.

Es gilt \(A^6=I\), T ist eine echte Spiegelung, und B ist maximal unipotent. Die bis auf Skalar eindeutige invariante symmetrische Form ist

\[
Q=\begin{pmatrix}
265&151&-119&-329&-119\\
151&265&151&-119&-329\\
-119&151&265&151&-119\\
-329&-119&151&265&151\\
-119&-329&-119&151&265
\end{pmatrix}.
\tag{6.2}
\]

Die exakte Rechnung gibt \(A^tQA=B^tQB=Q\), Determinante 61917364224 und Signatur (3,2). Die rationalen LDL-Pivots sind
\(265,47424/265,-13824/247,-54,432\).

### 6.2 Verankerung an der Ebenenklasse

Der Vektor

\[
v=(1,0,1,0,1)^t
\]

erzeugt die eindeutige −1-Eigenlinie von A. Die Standardzugänge werden so gewählt, dass der Zugang zu z=∞ dem radialen Weg ψ→0 entspricht. Für genau diese Pfadkonvention hat die Periode der Fermatklasse nach dem Descend die Form
\(w_\alpha=\psi f_\alpha=c\psi^3\Phi(\psi^6)\) und liegt bei z=∞ genau in dieser Eigenlinie. Man kann die Vergleichskonjugation daher so skalieren, dass v der wirklichen rationalen Klasse α entspricht.

Das allein würde noch keine beliebige Basis rational markieren. Deshalb verwenden wir ausdrücklich geometrische Transporte.

Wähle einen Basispunkt b mit 0<b<1 und transportiere α radial dorthin. Die Wörter

\[
\gamma_j=h_\infty^j h_1h_\infty^{-j},\qquad0\le j\le3,
\tag{6.3}
\]

liegen im Deckkern der Überdeckung \(z=\psi^{-6}\). Sie heben also zu geschlossenen Schleifen in der ursprünglichen ψ-Familie und umkreisen deren Diskriminantenpunkte. A selbst ist im ψ-Raum keine Schleife um ψ=0; die dortige Familie ist glatt.

Setze \(T_j=A^jTA^{-j}\). Es gilt exakt

\[
K=[v,T_0v,T_1v,T_2v,T_3v]
=\begin{pmatrix}
1&-5&-1&-5&-14\\
0&9&4&-4&-9\\
1&-10&-10&-9&-10\\
0&4&9&5&-5\\
1&-1&-5&-14&-19
\end{pmatrix},
\qquad\boxed{\det K=243\ne0.}
\tag{6.4}
\]

Die tatsächlichen Klassen

\[
\alpha_0=\alpha,\quad
\alpha_1=T_0^{\mathrm{geom}}\alpha,\quad\ldots,\quad
\alpha_4=T_3^{\mathrm{geom}}\alpha
\tag{6.5}
\]

sind rational, weil sie durch echte topologische Monodromie aus α entstehen. Ihre komplexe lineare Unabhängigkeit folgt aus (6.4) und bleibt unter der unbekannten simultanen Konjugation erhalten. Daher sind sie eine rationale Basis von V. Eine separate numerische Vergleichsmatrix ist für diese Feststellung nicht nötig.

Als unabhängige Alternative gilt

\[
\det[v,B^6v,B^{12}v,B^{18}v,B^{24}v]
=243\cdot6^{10}=14693280768.
\]

Die sechsten Potenzen gehören ebenfalls zur Monodromie der ursprünglichen ψ-Familie.

Da \(Q(v,v)=81\) und \(\alpha^2=1/6\), ist die geometrische Paarung im Companionmodell Q/486. In der Basis (6.5) lautet sie

\[
G_{\mathrm{geom}}=\frac1{18}
\begin{pmatrix}
3&-29&-29&-29&-29\\
-29&3&131&419&579\\
-29&131&3&131&419\\
-29&419&131&3&131\\
-29&579&419&131&3
\end{pmatrix}.
\tag{6.6}
\]

Eine nichtnull Hodgeklasse hat positives Quadrat. Dies gibt für einen möglichen Koeffizientenvektor n die notwendige Bedingung \(n^tG_{\mathrm{geom}}n>0\), aber keine hinreichende Bedingung.

### 6.3 Die Periodenbasis besitzt nur einen gemeinsamen Skalar

Setze \(P_0(\psi)=\psi^2\Phi(\psi^6)\). Für 1≤j≤4 sei P_j der analytisch entlang der gehobenen Schleife \(\gamma_{j-1}\) aus (6.3) fortgesetzte Keim von P₀, anschließend auf U fortgesetzt. Dann

\[
Q_X(\alpha_j,\omega_\psi)=cP_j(\psi)\qquad(0\le j\le4)
\]

mit demselben einzigen c≠0 aus (5.2). Es gibt keine fünf unabhängig frei wählbaren Periodenskalierungen. Für rationale Kombinationen dieser fünf P_j ist die rationale Betti-Markierung damit geometrisch abgesichert.

## 7. Das vollständige noch fehlende Gegenbeispielzertifikat

Aus R04 gilt: Ist a eine rationale algebraische Hodgeklasse einer glatten projektiven Familie über einer glatten Basis \(B/\overline{\mathbb Q}\), dann

\[
\operatorname{trdeg}_{\overline{\mathbb Q}}
\overline{\mathbb Q}(b)+\operatorname{rang}\theta_a\le\dim B.
\tag{7.1}
\]

Für die hier behandelte Kurve ist \(\dim B=1\), und der Rang ist nach (2.4) automatisch 1. Deshalb würde bereits

\[
\boxed{\psi_*\notin\overline{\mathbb Q},\quad
0\ne a\in V_{\psi_*,\mathbb Q}\cap V_{\psi_*}^{2,2}}
\tag{7.2}
\]

die allgemeine rationale Hodge-Vermutung widerlegen.

Zur Erinnerung an den geometrischen Grund von (7.1): Eine endliche rationale Zyklendarstellung von a wird durch einen Punkt eines endlichen Produkts relativer Hilbert-Schemata parametrisiert. Seine eigene \(\overline{\mathbb Q}\)-Hülle dominiert die entsprechende Basishülle. Am betrachteten generischen Punkt liegt die Abbildung im glatten offenen Ort. Eine lokale analytische Sektion verbreitet die Zyklen in alle Tangentialrichtungen dieser Basishülle; dort muss die Hodgevariation von a verschwinden. Deren Dimension ist die angegebene Transzendenzdimension. Es wird keine Grad-, Nenner- oder Effektivitätsschranke angenommen.

Mit der jetzt zertifizierten Basis kann man (7.2) ohne unbestimmte Rationalitätsannahme ausdrücken: Gesucht sind

\[
n\in\mathbb Z^5\setminus\{0\},\qquad\psi_*\notin\overline{\mathbb Q}
\]

und eine kompatible Wahl der analytischen Fortsetzungen mit

\[
\boxed{\sum_{j=0}^4n_jP_j(\psi_*)=0,
\qquad\sum_{j=0}^4n_jP_j'(\psi_*)=0.}
\tag{7.3}
\]

Rationale Nenner können in n beseitigt werden. Der gemeinsame Faktor c ist für beide Gleichungen irrelevant. Die zweite Ableitung wäre nach Abschnitt 3 automatisch ungleich null.

**Nicht gefunden wurde ein solches Paar (n,ψ*).** Die exakte Nullstellenbedingung und die Transzendenz des Parameters sind zwei weiterhin erforderliche Beweisaufgaben. Kleine numerische Werte, Integer-Relation-Algorithmen ohne Zertifikat oder ein transzendenter Wert einer nichtverschwindenden Periode lösen sie nicht.

Umgekehrt wäre selbst der Beweis, dass alle solchen Hodgeparameter algebraisch sind, noch kein allgemeiner Hodge-Beweis: (7.1) ist ein hinreichendes Ausschlusskriterium für Algebraizität, keine vollständige Charakterisierung aller nichtalgebraischen Hodgeklassen. Außerdem betrifft V nur eine Symmetriekomponente dieser Familie.

## 8. Überprüfte Grenzen anderer Abkürzungen

### 8.1 Große Monodromie ersetzt kein Argument über einzelne Punkte

Katz [K] bestimmt die volle algebraische Monodromie als O₅. Die exakte Matrixkontrolle erzeugt aus log B, seinen A-Konjugaten und Kommutatoren eine 10-dimensionale Liealgebra in so(Q); damit erhält man zusätzlich direkt die volle zusammenhängende orthogonale Gruppe. Das schließt eine generische Darstellung als vierte symmetrische Potenz einer elliptischen Rang-2-Variation aus.

Das Fehlen eines monodromieinvarianten rationalen Vektors bedeutet jedoch nicht, dass es keine isolierten rationalen Hodgeklassen gibt. Gerade diese punktförmigen Phänomene sind die offene Frage in (7.3).

### 8.2 Eine abelsche Reduktion folgt nicht aus SO₅≃PSp₄

Ein Hodgelevel von vier allein schließt abelschen Typ nicht aus. Hier ist ein stärkeres Argument verfügbar. Für die generische Hodge-Struktur V(2) sind die Typen

\[
(2,-2),(1,-1),(0,0),(-1,1),(-2,2).
\]

Die generische Hodgegruppe enthält wegen der Monodromie SO₅ und ist wegen der Polarisation darin enthalten. Ihre Liealgebra ist daher \(\bigwedge^2V(2)\) und besitzt insbesondere einen nichtnull Typ (3,−3).

Wäre diese Struktur in der von H¹ abelscher Varietäten erzeugten Tensorkategorie enthalten, wäre ihre Mumford–Tate-Liealgebra ein Hodge-kompatibler Quotient einer Liealgebra in End H¹(A). Dort treten nur Typen (−1,1),(0,0),(1,−1) auf. Ein solcher Quotient kann keinen Typ (3,−3) erhalten. Der generische Rang-5-Teil ist somit nicht von abelschem Typ. Das ist keine Aussage über Nichtabsolutheit einzelner spezieller Hodgeklassen.

### 8.3 Literaturbefunde sind keine ergänzten Beweise

Die Asai-Zerlegungen in [DPVZ] stehen ausdrücklich als Conjecture 5.1. Die Untersuchung der Mirror-Sextik in [JKK], Appendix E.3, lässt die dortige Suche nach zusätzlichen persistenten Faktorisierungen außerhalb des Fermatpunktes offen. Sie klassifiziert keine sämtlichen rationalen (2,2)-Punkte. Einzelne lineare Frobeniusfaktoren reichen ebenfalls nicht: In ungeradem orthogonalem Rang besitzt jeder einzelne Frobenius einen Eigenwert ±p², ohne dass daraus eine gemeinsame invariante Linie folgt.

[GvdH], insbesondere Seite 69, grenzt die Ergebnisse zu positiven Hodge-Loci von den weiterhin problematischen punktförmigen Fällen und numerischen Periodenwerten ab. Aus solchen Ergebnissen wurde hier kein unbelegter Definitionskörpersatz für unsere Punkte abgeleitet.

## 9. Reproduzierbare exakte Kontrollen

Das Programm **hodge_r05_pruefung.py** benötigt ausschließlich die Python-Standardbibliothek. Es kontrolliert mit ganzen Zahlen und rationalen Brüchen:

- die Gruppenordnung 1296 und den Orbit aus 108 Ebenen;
- alle 216² Schnitte für die Differenz der beiden Ebenenorbits;
- alle 720 Determinantenterme der Jacobi-Identität;
- die fünf invarianten Fermat-Grade und die Koeffizienten der Differentialgleichung;
- 31 Koeffizienten der Ausgangsperiode auf zwei Wegen und deren Differentialgleichungsrekursion;
- 21 Koeffizienten der fundamentalen hypergeometrischen Periode;
- die Konifoldbasis, alternative Monodromiebasen, ihre Determinanten und die geometrische Gram-Matrix.

Die separaten Programme **r05_counter_monodromy.py** und **r05_counter_betti_orbit.py** verwenden SymPy für die unabhängige Form-, Rang-, Liealgebra- und Orbitprüfung. Alle drei Programme wurden mit Exitcode null ausgeführt; die Ausgaben stehen im Reproduktionsarchiv. Endliche Koeffizientenkontrollen allein beweisen weder die allgemeine analytische Nichtverschwindung noch die allgemeine Hodge-Vermutung. Die entsprechenden analytischen und geometrischen Argumente stehen ausdrücklich in den Abschnitten 2–7.

## 10. Konkrete nächste Runde R06

Die rationale Basis und die Nichtverschwindung der Higgsabbildung sind jetzt erledigt. Sie sollen nicht erneut als offene Teilprobleme behandelt werden.

Die nächste Bearbeitung gilt den gemeinsamen Nullstellen (7.3): Zuerst eine nachvollziehbare analytische Fortsetzung der fünf bereits geometrisch markierten Perioden einschließlich der Zweige ausarbeiten. Danach exakte Ausschlussargumente oder einen exakt zertifizierbaren Kandidaten für rationale Kombinationen suchen. Numerik darf Kandidaten liefern, aber keine exakte Nullstellenrelation oder Transzendenzaussage ersetzen.

Der vollständig ausgeschlossene Ausgangszweig (5.7) ist gespeichert. Eine spätere Runde muss entweder andere rationale Kombinationen oder andere Zweige beziehungsweise eine wirklich andere geometrische Familie behandeln. Weder ein neuer Test desselben Ausgangszweigs noch die Wiederholung der Rationalitätswarnung zählt als neuer Fortschritt.

## Quellen

- **[K]** Nicholas M. Katz, *Another Look at the Dwork Family*, insbesondere Corollary 8.5, Theorem 8.6, Corollary 8.7, Lemma 8.8. https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf
- **[BH]** Frits Beukers und Gert Heckman, *Monodromy for the hypergeometric function nF(n−1)*, Inventiones Mathematicae 95 (1989), 325–354, Theorem 3.5. https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
- **[DPVZ]** Lassina Dembélé, Alexei Panchishkin, John Voight und Wadim Zudilin, *Special hypergeometric motives and their L-functions: Asai recognition*, Example 3.15 und Conjecture 5.1. https://arxiv.org/pdf/1906.07384
- **[JKK]** Hans Jockers, Sören Kotlewski und Pyry Kuusela, *Modular Calabi–Yau Fourfolds and Connections to M-Theory Fluxes*, JHEP 12 (2024), 052, Appendix E.3. https://arxiv.org/pdf/2312.07611
- **[GvdH]** Thomas W. Grimm und Damian van de Heisteeg, *Exact Flux Vacua, Symmetries, and the Structure of the Landscape*, besonders §§6.4 und 7, Seite 69. https://arxiv.org/pdf/2404.12422
- Claire Voisin, *Hodge loci*, zur arithmetischen Definitionskörperfrage und zur Abgrenzung von Principle B. https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeloci.pdf
- Clay Mathematics Institute, aktueller Problemstatus und offizielle Problemformulierung. https://www.claymath.org/millennium/hodge-conjecture/

Eigene Ableitungen dieser Runde: Jacobi-Identität samt Higgsfolgerung; konkreter Ebenenorbit und Schnittrechnung; explizite Ausgangsperiode samt Beta-Nichtverschwindungsargument; geometrisch verankerte Monodromiebasis und ihr Rechenzertifikat. Diese Kennzeichnung beansprucht keine Priorität gegenüber der mathematischen Literatur.
