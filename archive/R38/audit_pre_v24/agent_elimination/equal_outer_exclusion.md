# R38 — Vollständiger Ausschluss des Teilasts h = d

**Datum:** 6. Dezember 2026.
**Status:** eigenes ausgeschriebenes, exakt überprüftes algebraisches Teillemma. Keine Aussage über die gesamte Hodge-Vermutung.

## 1. Präziser Satz mit schwächeren Voraussetzungen

Über einem Körper \(K\) der Charakteristik null seien

\[
\begin{aligned}
g_0&=x^2+ay^2,&g_1&=x^2+bxy+y^2,&g_2&=x^2-bxy+y^2,\\
g_3&=x^2+cxy+dy^2,&g_4&=x^2+exy+dy^2.
\end{aligned}
\]

Die fünf projektiven Formlinien seien paarweise verschieden und \(c+e\ne0\).
Dann können die folgenden beiden Eigenschaften nicht gleichzeitig gelten:

\[
\sum_{i=0}^4 r_i g_i^5=0\quad\text{mit }r_3r_4\ne0,
\qquad
P:=\prod_{i=0}^4g_i\in\operatorname{span}_K(g_0^5,\ldots,g_4^5).
\]

Die Aussage benötigt weder zehn disjunkte einfache Wurzeln noch Formenrang drei, Potenzrang vier, Eindeutigkeit oder vollen Träger der Relation. Insbesondere wird keine Pivotbedingung \(\Delta_6\ne0\) vorausgesetzt.

Damit ist unter den ursprünglichen stärkeren Voraussetzungen der gesamte Teilast \(h=d\) des verbleibenden Bereichs \(c+e\ne0\) ausgeschlossen, auch auf \(\Delta_6=0\).

## 2. Zwei universelle lineare Bedingungen auf den ungeraden Teilen

Wegen verschiedener Formlinien ist \(b\ne0\) und \(e\ne c\). Zusammen mit \(c+e\ne0\) folgt

\[
e^2-c^2=(e-c)(e+c)\ne0.
\]

Mindestens eines von \(c,e\) ist nichtnull. Nach möglichem Tausch der letzten beiden Formen darf \(c\ne0\) angenommen werden; alle Voraussetzungen bleiben dabei erhalten. Eine Division durch \(e\) wird nicht vorgenommen.

Setze \(B=b^2,C=c^2,E=e^2\) und

\[
D(v,Z)=\left(1,4v+2Z,6v^2+4vZ+Z^2/5,4v^3+2v^2Z,v^4\right).
\]

Dies ist der Koeffizientenvektor der ungeraden Komponente von \((x^2+uxy+vy^2)^5\), nach Division durch \(5u\), mit \(Z=u^2\). Die betrachteten Monome sind \(x^9y,x^7y^3,x^5y^5,x^3y^7,xy^9\).

Die ungerade Potenzrelation lautet

\[
b(r_1-r_2)D(1,B)+cr_3D(d,C)+er_4D(d,E)=0.
\]

Die beiden letzten Vektoren sind unabhängig, weil der Minor ihrer ersten beiden Koordinaten \(2(E-C)\ne0\) ist. Wäre \(r_1-r_2=0\), so würde insbesondere \(cr_3=0\) folgen; Widerspruch. Daher liegt \(D(1,B)\) im Spann der beiden letzten Vektoren. Alle ungeraden Potenzvektoren liegen damit in diesem zweidimensionalen Raum; dies bleibt richtig, wenn \(e=0\) und der tatsächliche ungerade Spann kleiner ist.

Für jeden Vektor \(z=D(d,Z)\) gelten die beiden linearen Bedingungen

\[
z_4=d^4z_0,\qquad z_3=d^2z_1,
\]

wobei die Koordinaten von 0 bis 4 nummeriert sind. Anwendung auf \(D(1,B)\) liefert

\[
d^4=1,\qquad (1-d^2)(B+2)=0. \tag{2.1}
\]

Direktes Ausmultiplizieren des Produkts gibt

\[
P_{\rm odd}=(c+e)xy(x^2+ay^2)(x^2+dy^2)
\bigl((x^2+y^2)^2-Bx^2y^2\bigr).
\]

Nach Division der ungeraden Koeffizienten durch \(c+e\) ist sein Vektor

\[
W=\bigl(1,a+d+2-B,ad+(a+d)(2-B)+1,ad(2-B)+a+d,ad\bigr).
\]

Die Produktzugehörigkeit zwingt \(W\) in denselben ungeraden Spann. Die zwei linearen Bedingungen geben deshalb, unter Verwendung von (2.1),

\[
ad=1,\qquad (1-d^2)(a+d+2-B)=0. \tag{2.2}
\]

Dabei ist die zur zweiten Gleichung verwendete Identität

\[
W_3-d^2W_1=(1-d^2)(a+d+2-B)+(ad-1)(2-B).
\]

Es verbleiben genau die drei Fälle \(d^2=-1\), \(d=1\) und \(d=-1\).

## 3. Der Fall d² = −1 hat ein explizites Einheitszertifikat

Aus (2.1) und (2.2) folgen dann

\[
d^2+1=0,\quad ad-1=0,\quad B+2=0,\quad a+d+2-B=0.
\]

Diese Gleichungen sind unverträglich, denn die folgende rationale Polynomidentität gilt identisch:

\[
\boxed{1=\frac14\bigl[(a+d+2-B)+(B+2)-a(d^2+1)+d(ad-1)\bigr].}
\]

Dieser Fall ist damit vollständig ausgeschlossen, ohne Auswahl numerischer Einheitswurzeln.

## 4. Der Fall d = 1 erzwingt unabhängige fünfte Potenzen

Aus \(ad=1\) folgt \(a=1\). Setze \(S=x^2+y^2\) und \(w=xy\). Die fünf Formen lauten nun

\[
S,\quad S+bw,\quad S-bw,\quad S+cw,\quad S+ew.
\]

Wegen paarweise verschiedener Formlinien sind \(0,b,-b,c,e\) fünf verschiedene Werte. Ihre fünften Potenzen sind durch die Vandermonde-Rechnung unabhängig. Ganz explizit ist der Minor der Koeffizientenmatrix in den Zeilen \(x^{10-j}y^j\), \(j=0,1,2,3,4\), gleich

\[
\boxed{5000b^3ce(c^2-b^2)(e^2-b^2)(e-c).}
\]

Jeder Faktor ist unter der vorausgesetzten Verschiedenheit nichtnull. Das widerspricht bereits der Existenz irgendeiner nichttrivialen Potenzrelation, insbesondere einer mit \(r_3r_4\ne0\).

Die Argumentation benötigt also nicht einmal den ursprünglichen Formenrang-drei-Widerspruch, der hier ebenfalls gelten würde.

## 5. Der Fall d = −1 endet mit einer geraden Vandermonde-Rechnung

Nun ist \(a=-1\). Falls \(c=0\) oder \(e=0\), stimmt \(g_3\) beziehungsweise \(g_4\) mit \(g_0\) überein, was bereits ausgeschlossen ist. Also ist hier \(CE\ne0\).

Die Summe der beiden äußeren Koeffizienten der reinen Potenzrelation ist \(2(r_1+r_2)\). Daher gilt \(r_1+r_2=0\).

Setze \(A=x^2-y^2\). Die gerade Komponente von \((A+zxy)^5\) lautet

\[
A^5+10z^2A^3x^2y^2+5z^4Ax^4y^4.
\]

Die drei Polynome \(A^5,A^3x^2y^2,Ax^4y^4\) sind unabhängig: Ihr Minor in den geraden Zeilen 0,2,4 ist eins. Nachdem der gerade Beitrag von \(g_1,g_2\) verschwunden ist, erzwingt die gerade Potenzrelation deshalb

\[
r_0+r_3+r_4=0,\qquad Cr_3+Er_4=0,\qquad C^2r_3+E^2r_4=0.
\]

Der letzte Zweierdeterminant ist

\[
\det\begin{pmatrix}C&E\\C^2&E^2\end{pmatrix}=CE(E-C)\ne0.
\]

Folglich \(r_3=r_4=0\), im Widerspruch zur Voraussetzung. Alle Fälle sind abgeschlossen. □

## 6. Tatsächliche Prüfungen und Reichweite

`verify_equal_outer.py` erzeugt die fünf Ausgangsformen neu und prüft sämtliche verwendeten ungeraden Koeffizienten, die Produktfaktorisierung, beide universellen Linearbedingungen, das explizite Einheitszertifikat, den vollständigen fünffachen Vandermonde-Minor, alle durch verschwindende Faktoren beschriebenen Formkollisionen und die gerade Abschlussrechnung.

Der endgültige Lauf bestand **58 exakte Assertions**, Exitcode 0, mit SymPy 1.14.0. Es wurde keine Gröbnerbasis, keine Gleitkommarechnung und keine endliche Punktsuche verwendet. Die Resultatdatei `equal_outer_certificate.json` hält Voraussetzungen, nicht benötigte Voraussetzungen, Identitäten und tatsächliche Prüfpunkte fest.

Dieser Teilbeweis verwendet weder R34/R35-Symmetriesätze noch den R37-Sekantenabschluss als Lemma. Die Restriktion \(c+e\ne0\) stammt aus dem aktuellen offenen Auftrag und wird als sichtbare Voraussetzung behandelt. Ein Rückgriff auf Hodge-, Chow- oder Galois-Algebraizitätsaussagen erfolgt nicht.

**Genau verbleibender Test nach diesem Teilergebnis:** Im vorbereiteten monischen Sechsparameteransatz ist zusätzlich \(h-d\ne0\) gerechtfertigt. Den übrigen Bereich \(c+e\ne0,h-d\ne0\) einschließlich aller ursprünglichen offenen Faktoren weiterhin exakt entscheiden. Eine Leerebehauptung für diesen Rest oder für die allgemeine Siebenparameterkonfiguration wird hier nicht erhoben.
