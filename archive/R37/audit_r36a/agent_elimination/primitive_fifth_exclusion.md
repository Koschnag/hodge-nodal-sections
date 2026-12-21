# R36 — Vollständiger Ausschluss des primitiven Fünferwurzelastes

Datum: 5. Dezember 2026. Eigenständige exakte Herleitung des
Prüfagenten `r36_elimination`; kein Hodge- oder Chow-Lemma. Der frühere
Symmetriesatz wird im folgenden Beweis nicht benötigt.

## 1. Aussage und Verbindung zum vorbereiteten Patch

Sei F algebraisch abgeschlossen, Charakteristik null. Es seien

\[
 f_0=xy,\quad f_{1,2}=x^2\pm bxy+y^2,\quad
 f_3=x^2+cxy+dy^2,\quad f_4=x^2+exy+hy^2.
\]

Die zehn projektiven Nullstellen seien verschieden, die Formen sollen einen
dreidimensionalen Raum aufspannen, und V=span(f_i^5) habe Dimension vier.
Die eindeutige Relation \(\sum a_i f_i^5=0\) habe alle \(a_i\ne0\).
Zusätzlich sei P=Produkt f_i in V.

**Lemma.** Unter diesen Bedingungen sind \(d^5=h^5=1\), \(d\ne1\) und
\(c+e\ne0\) unmöglich.

Für den R35-Patch liefert die letzte Produktgleichung

    10 b(c+e)(d-1)(d^4+d^3+d^2+d+1)=0.

Wegen Delta*(d-1)!=0 ist b!=0. Nach Behandlung des anderen Asts e=-c
bleibt daher d eine primitive fünfte Einheitswurzel. Die Differenz der
äußeren Koeffizienten der vollen Potenzrelation lautet

    a3(d^5-1)+a4(h^5-1)=0.

Da a4!=0, folgt h^5=1. Das Lemma entscheidet somit genau diesen verbliebenen
Ast. Der eigentliche Lemmabeweis verwendet keine Pivotdivision und gilt
auch ohne die zusätzliche Delta-Annahme.

## 2. Umkehrung und die relevanten Koeffizienten

Setze \(\iota(x,y)=(y,x)\) und \(\mathcal A(H)=H-H\circ\iota\).
Die drei Formen f0,f1,f2 werden einzeln von iota fixiert. Ihre fünften
Potenzen sind unabhängig: Der x^10-Koeffizient einer Relation gibt
a1+a2=0, der x^9y-Koeffizient gibt 5b(a1-a2)=0, danach gibt der
x^5y^5-Koeffizient a0=0. Hier ist b!=0 wegen verschiedener Formlinien.

Für g=x²+u xy+v y² sind die ersten vier antipalindromischen Koeffizienten
von g^5, in der Reihenfolge x^(10-j)y^j für j=1,2,3,4:

\[
\begin{aligned}
 A_1(u,v)&=5u(1-v^4),\\
 A_2(u,v)&=5(v+2u^2)(1-v^3),\\
 A_3(u,v)&=10u(2v+u^2)(1-v^2),\\
 A_4(u,v)&=5(2v^2+6u^2v+u^4)(1-v).
\end{aligned}
\]

Die volle Potenzrelation impliziert
\(a_3\mathcal A(f_3^5)+a_4\mathcal A(f_4^5)=0\).
Sobald \(\mathcal A(f_3^5)\ne0\), ist also \(\mathcal A(V)\) genau eine
Gerade. Folglich müssen die Antikoeffizienten des Produkts proportional
zu denen von f3^5 sein. Außerdem ist der Kern von A auf V genau
span(f0^5,f1^5,f2^5), weil dieser Kern bereits drei unabhängige Elemente
enthält und dim V=4 ist. Eine Stabilität von V unter iota wird dafür nicht
vorausgesetzt.

Die ersten zwei Antikoeffizienten des Produkts sind besonders einfach:

\[
 [x^9y]\mathcal A(P)=1-dh,\qquad
 [x^8y^2]\mathcal A(P)=K:=c(1-h)+e(1-d).
\]

Weiter ist \([x^8y^2]P=c+e\). Alle diese Identitäten werden unmittelbar aus
dem Produkt der fünf Quadriken expandiert; sie enthalten keinen Parameter b.

## 3. Sämtliche Rand- und einfachen Wurzelfälle

Da d eine primitive fünfte Einheitswurzel ist, ist h=d^k für ein
k in {0,1,2,3,4}.

**h=1.** Die vierte Form ist ebenfalls iota-invariant. Die volle Relation
erzwingt A(f3^5)=0. Dessen erster Koeffizient gibt c=0. Dann ist der zweite
Koeffizient aber 5d(1-d³)!=0. Dieser Fall ist unmöglich.

Im Folgenden ist h selbst primitiv. Der erste Antikoeffizient der vollen
Relation zeigt c=0 genau dann, wenn e=0. Falls beide null sind, sind f3,f4
gerade in x. Der ungerade Anteil der Potenzrelation bezüglich x->-x lautet

    a0(xy)^5+(a1-a2)(f1^5-f2^5)/2=0.

Der x^9y-Koeffizient erzwingt a1=a2, danach folgt a0=0, ein Widerspruch.
Wir dürfen daher in allen übrigen Fällen c e!=0 verwenden.

**h=d.** Schreibe tau=a4/a3. Der erste Antikoeffizient liefert tau=-c/e.
Der dritte liefert danach c(c²-e²)=0. Also e=±c. Bei e=c sind f3 und f4
gleich; bei e=-c wäre c+e=0. Beide Möglichkeiten sind ausgeschlossen.

**h=d^-1.** Der erste Antikoeffizient des Produkts ist null, während derjenige
von f3^5 nichtnull ist. Die Proportionalität erzwingt A(P)=0 und insbesondere
K=0. Daraus folgt e=c/d. Da P im Kern von A auf V liegt, gilt

    P in span(f0^5,f1^5,f2^5).

Der x^10-Koeffizient von P ist null. Deshalb müssen die Koeffizienten von
f1^5 und f2^5 in einer solchen Darstellung entgegengesetzt sein. Also wäre
P in span((xy)^5,f1^5-f2^5), einem Raum ausschließlich ungerader
y-Exponenten. Andererseits ist [x^8y²]P=c+e!=0. Widerspruch. Diese
Argumentation verwendet keinen zuvor bewiesenen Symmetrieausschluss.

Es bleiben h=d² und h=d³. Durch Vertauschung der beiden letzten Formen
wird der zweite Fall zum ersten: Für d'=d³ und h'=d gilt h'=(d')².
Alle Voraussetzungen und die Bedingung c+e!=0 bleiben dabei erhalten.

## 4. Der verbleibende Fall h=d²: zwei inkompatible Quadriken

Schreibe r=d, C=c²!=0 und q=e/c!=0. Rechnungen mit r erfolgen modulo

\[
 \Phi_5(r)=r^4+r^3+r^2+r+1.
\]

Die volle Potenzrelation bestimmt aus dem ersten Antikoeffizienten

\[
 \tau=-T/q,\qquad T=\frac{1-r^4}{1-r^8}.
\]

Der Nenner ist nichtnull. Der Vergleich der ersten beiden Antikoeffizienten
des Produkts mit denen von f3^5 liefert nach Multiplikation mit zulässigen
Nennern die Gleichung

\[
 C[(1-r^2)+q(1-r)](1-r^4)
 -(1-r^3)(r+2C)(1-r^3)=0.
\]

Modulo Phi5 lautet sie

\[
 Cq(r^3+r^2+3)+5Cr^3-2r^3-3r^2-3r-2=0.
\]

Der Faktor r³+r²+3 ist die Reduktion von (1-r)(1-r⁴), also nichtnull.
Es folgt die eindeutige Rekonstruktion

\[
 q=a+\beta/C,\qquad
 a=-2r^3+r+1,\quad\beta=r^3+2r^2+2r+1.
\]

Der zweite und dritte Antikoeffizient der Potenzrelation sind nun

\[
\begin{aligned}
 q(1-r^3)(r+2C)-T(1-r^6)(r^2+2q^2C)&=0,\\
 (1-r^2)(C+2r)-T(1-r^4)(q^2C+2r^2)&=0.
\end{aligned}
\]

Einsetzen der Rekonstruktion, Multiplikation mit C und Reduktion modulo
Phi5 ergeben die beiden notwendigen Quadriken in C:

\[
\begin{aligned}
g_2={}&(6r^3+2r^2-2r+4)C^2
      -(6r^3+12r^2+6r+6)C-2r^3-r^2+r+2,\\
g_3={}&(6-6r^2)C^2+(-10r^3+10r)C
      +2r^3+4r^2+3r+1.
\end{aligned}
\]

Ihre Resultante hat den exakten Rest

\[
 \operatorname{Res}_C(g_2,g_3)
 \equiv 20(7r^3+7r^2+1)\pmod{\Phi_5(r)}.
\]

Dieser Rest ist eine Einheit; ein explizites inverses Polynom ist

\[
 \frac{7r^3+7r^2+6}{1100},\qquad
 20(7r^3+7r^2+1)\frac{7r^3+7r^2+6}{1100}
 \equiv1\pmod{\Phi_5(r)}.
\]

Somit haben g2 und g3 keine gemeinsame Nullstelle. Das ist ein exakter
charakteristisch-null Widerspruch, kein endlicher Suchlauf. Alle Fälle
k=0,1,2,3,4 sind damit abgeschlossen. QED.

## 5. Explizites Idealzertifikat und tatsächlich ausgeführte Prüfung

Das Programm `primitive_fifth_certificate.py` erzeugt die Antikoeffizienten
erneut aus den fünf Quadriken, kontrolliert die Rekonstruktion und alle
angegebenen Gleichungen und berechnet die 4x4-Sylvestermatrix exakt. Aus ihrer
Adjugierten erhält es die Polynomidentität

    (u1*C+u0)g2+(v1*C+v0)g3 = R modulo Phi5,

mit R=20(7r³+7r²+1) und

    u1=-168r³+264r²+96r+48,
    u0=552r³+224r²+276r+328,
    v1=400r³+160r²+200r+240,
    v0=-188r³-176r²-164r-352.

Multiplikation mit dem oben angezeigten inversen Polynom gibt ein explizites
Einheitszertifikat. Direkte Multiplikation verifiziert es. Zusätzlich ist
die Norm des Resultantenrests nach QQ gleich 484000000, also nichtnull.
Die Text-/JSON-Ausgaben nennen die tatsächlich bestandenen Assertions.

Eine vorherige explorative Gröbnerrechnung im Fall h=d lieferte lediglich
den ausgeschlossenen Faktor c+e zusammen mit Delta=0; der endgültige Beweis
verwendet dieses Experiment nicht. Die vollständige R36-Saturation des
geplanten Patches folgt durch Kombination dieses Lemmas mit dem separat
behandelten Ast e=-c und den ausdrücklich geltenden Offenheitsbedingungen.
Keine Aussage über beliebige siebenparametrige Konfigurationen oder über
einen allgemeinen Hodge-Beweis wird daraus abgeleitet.
