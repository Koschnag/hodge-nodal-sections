# R37-A: exakter Ausschluss des Zweiges \(e=-c\)

## Ergebnis und Reichweite

In der vorbereiteten Familie

\[
g_0=x^2+ay^2,\quad g_1=x^2+bxy+y^2,\quad g_2=x^2-bxy+y^2,
\quad g_3=x^2+cxy+dy^2,\quad g_4=x^2+exy+hy^2
\]

ist der Zweig \(e=-c\) auf dem offenen Chart

\[
\Delta_6=500bc(a-2b^2-1)(b^2-c^2-2d+2)\ne0
\]

unter den bisherigen Voraussetzungen ausgeschlossen: zehn verschiedene Nullstellen, eine reine fünfte Potenzrelation mit sämtlichen Koeffizienten ungleich null und Zugehörigkeit des Produkts zum Potenzspann. Der neue Beweis schließt \(h\ne d\) durch eine explizite Polynomidentität über \(\mathbb Q\). Der verbleibende Endfall \(h=d\) wird auf den bereits bewiesenen Symmetrieausschluss R34-M zurückgeführt. Der Zweig \(c+e\ne0\) wird hier nicht behandelt.

## 1. Normierte ungerade Potenzanteile

Setze

\[
U=x^2,\quad V=y^2,\quad w=xy,\quad B=b^2,\quad C=c^2,
\quad q=B-C-2d+2.
\]

Definiere die binäre Quartik

\[
H_j(p)=(U+jV)^4+2p(U+jV)^2UV+\frac{p^2}{5}U^2V^2.
\]

Der ungerade Anteil von \((x^2+\gamma xy+jy^2)^5\), nach Division durch \(w\), ist \(5\gamma H_j(\gamma^2)\). Die Koeffizienten von \(H_j(p)\), in der Reihenfolge \(U^4,U^3V,U^2V^2,UV^3,V^4\), sind

\[
\left(1,\ 2(p+2j),\ \frac{p^2+20pj+30j^2}{5},\ 2j^2(p+2j),\ j^4\right).
\]

Da \(q\ne0\), sind \(H_1(B)\) und \(H_d(C)\) schon anhand ihrer ersten beiden Koeffizienten unabhängig.

Im Zweig \(e=-c\) ergibt der ungerade Anteil der reinen Relation

\[
b(r_1-r_2)H_1(B)+cr_3H_d(C)-cr_4H_h(C)=0.
\]

Hier sind \(c,r_3,r_4\ne0\). Somit gehört \(H_h(C)\) zum Spann von \(H_1(B),H_d(C)\).

## 2. Nichtgepaarter Fall \(h\ne d\)

Schreibe

\[
Q=U^2+(2-B)UV+V^2,\qquad K=V(U+aV)Q.
\]

Aus der tatsächlichen Produktformel folgt

\[
P_{\rm odd}/w=c(h-d)K.
\]

Die Produktdarstellung lässt sich entlang der reinen Relation so verschieben, dass ihr Koeffizient bei \(g_4^5\) null ist. Ihr ungerader Anteil gehört deshalb ebenfalls zum Spann von \(H_1(B),H_d(C)\). Der führende Koeffizient von \(K\) ist null, der nächste ist eins. Weil die ersten beiden Koeffizienten der beiden Potenzvektoren \((1,2(B+2))\) und \((1,2(C+2d))\) sind, ergibt sich zwingend

\[
H_1(B)-H_d(C)=2qK.\tag{A}
\]

Aus der reinen Abhängigkeit und den gleichen führenden Koeffizienten folgt ebenso

\[
\frac{H_h(C)-H_d(C)}{h-d}=4K.\tag{D}
\]

Die Division durch \(h-d\) ist in diesem Zweig zulässig. Der Zähler ist auch als Polynom durch \(h-d\) teilbar.

Die ersten beiden Koeffizienten von (A) und (D) verschwinden identisch. Die übrigen drei Koeffizienten jeder Identität liefern sechs Polynome \(F_1,\ldots,F_6\in\mathbb Q[a,B,C,h,d]\). Sie werden im Prüfprogramm direkt aus den beiden Quartikidentitäten rekonstruiert, von rationalen Nennern befreit und primitiv normiert.

## 3. Exaktes algebraisches Zertifikat

Für diese sechs Polynome ist eine explizite Identität

\[
C(d-1)(h-1)=\sum_{i=1}^{6} A_i(a,B,C,h,d)F_i(a,B,C,h,d)
\tag{Z}
\]

mit \(A_i\in\mathbb Q[a,B,C,h,d]\) gespeichert. `opposite_middle_bezout.json` enthält die sechs vollständigen Multiplikatoren, insgesamt 1706 Monome. `verify_opposite_middle.py` prüft (Z) ausschließlich durch exakte Polynomrechnung über \(\mathbb Q\); für diese Prüfung wird keine Gröbner-Basis berechnet. Der explorative Gröbner-Lauf diente nur zum Finden des Targets.

Weil \(C=c^2\ne0\), folgt aus (Z)

\[
d=1\quad\text{oder}\quad h=1.
\]

Der \(V^4\)-Koeffizient von (A) lautet

\[
1-d^4=2qa.\tag{E}
\]

Für \(d=1\) ergibt (E) wegen \(q\ne0\) unmittelbar \(a=0\). Ist stattdessen \(h=1\), dann liefert der Vergleich des ersten und letzten Koeffizienten der reinen ungeraden Relation

\[
c\bigl(r_3(d^4-1)-r_4(h^4-1)\bigr)=0.
\]

Aus \(c r_3\ne0\) folgt \(d^4=1\), und (E) gibt wiederum \(a=0\). Beides widerspricht der Quadratfreiheit von \(g_0=x^2+ay^2\), die unter der Zehnnullstellenbedingung \(a\ne0\) erzwingt.

Damit ist \(e=-c,h\ne d\) ausgeschlossen.

## 4. Gepaarter Endfall \(h=d\): ausdrücklich R34-abhängig

Nun lautet das Formsystem

\[
x^2+ay^2,\quad x^2\pm bxy+y^2,\quad x^2\pm cxy+dy^2.
\]

Die nichttriviale projektive Involution \((x:y)\mapsto(-x:y)\) fixiert die erste Form und vertauscht beide Paare. Dies wird im Prüfprogramm unmittelbar kontrolliert.

R34-M besagt unter zehn verschiedenen Nullstellen, Formenrang drei, Potenzrang vier, vollem Träger der eindeutigen reinen Relation und Produktzugehörigkeit, dass die Formgestaltgruppe trivial ist. Diese Voraussetzungen gelten hier:

- \(\Delta_6\ne0\) macht die ersten vier Potenzspalten unabhängig; zusammen mit der reinen Relation ist der Potenzrang genau vier.
- Der Formenrang ist drei: \(g_1+g_2=2(x^2+y^2)\), \(g_1-g_2=2bxy\). Falls \(a\ne1\), liefert bereits \(g_0\) die dritte gerade Richtung; falls \(a=1\), liefert sie \(g_3\), sofern \(d\ne1\). Wenn \(a=d=1\), haben alle fünf Formen in den Koordinaten \(S=x^2+y^2,w=xy\) die Gestalt \(S+tw\) mit den fünf verschiedenen Steigungen \(t=0,b,-b,c,-c\). Ihre fünften Potenzen sind über die Koeffizienten von \(S^5,S^4w,\ldots,Sw^4\) durch eine Vandermonde-Matrix unabhängig. Dieser Unterfall hat bereits keine reine Relation und wird daher direkt ausgeschlossen.
- Die übrigen Bedingungen sind die Annahmen des vorbereiteten Systems.

Daher widerspricht die gezeigte nichttriviale Involution dem Satz aus R34. Für diesen Endfall beansprucht R37-A keine neue unabhängige Reproduktion sämtlicher R34-Zertifikate.

## 5. Ausführbare Prüfung

Maßgeblich sind:

- `verify_opposite_middle.py` – direkte Rekonstruktion und Prüfung;
- `opposite_middle_bezout.json` – vollständige rationale Multiplikatoren;
- `opposite_middle_verification.json` – Reichweite, Voraussetzungen und Prüfresultat;
- `verify_opposite_middle.log` – kurzer vollständiger Prüflauf.

`opposite_middle_explore.py`, `opposite_middle_gb.json` und `opposite_middle_certificate.py` dokumentieren die Herleitung beziehungsweise Generierung des Zertifikats. Die Untersuchung `same_middle_explore.py` ist eine getrennte Erkundung des Zweiges \(e=c\) und gehört nicht zu diesem Beweis.
