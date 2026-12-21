# R38 — Unabhängiger Ausschluss des Asts h = d

**Datum:** 6. Dezember 2026.
**Status:** vollständiger elementarer Ausschluss mit exakten Identitätsprüfungen. Kein Hodge- oder Chow-Satz wird verwendet. Keine Pivotbedingung erforderlich.

## 1. Präziser Satz mit schwächeren Voraussetzungen

Sei K ein Körper der Charakteristik null. Betrachte die fünf monischen Quadriken

\[
\begin{aligned}
g_0&=x^2+ay^2,\\
g_1&=x^2+bxy+y^2,&g_2&=x^2-bxy+y^2,\\
g_3&=x^2+cxy+dy^2,&g_4&=x^2+exy+dy^2.
\end{aligned}
\]

Angenommen, die fünf Formlinien sind paarweise verschieden und \(c+e\ne0\). Dann können folgende Bedingungen nicht gleichzeitig gelten:

\[
\sum_{i=0}^4r_i g_i^5=0,\qquad r_3r_4\ne0,
\qquad P:=\prod_i g_i\in\operatorname{span}(g_0^5,\ldots,g_4^5).
\]

Der Satz benötigt weder zehn einfache Wurzeln, Formenrang drei, Potenzrang vier, Eindeutigkeit oder vollen Träger der Relation noch \(\Delta_6\ne0\). Er betrifft ausdrücklich den Ast \(h=d\) im verbleibenden Bereich \(c+e\ne0\). Der Bereich \(c+e=0\) ist hier nicht nochmals bewiesen; er gehört zum bereits abgeschlossenen R37-Befund.

## 2. Der gemeinsame ungerade Koeffizientenraum

Für die Koeffizienten von \(x^9y,x^7y^3,x^5y^5,x^3y^7,xy^9\) setze

\[
D(v,Z)=(1,4v+2Z,6v^2+4vZ+Z^2/5,4v^3+2v^2Z,v^4).
\]

Der ungerade Koeffizientenvektor von \((x^2+uxy+vy^2)^5\) ist genau \(5uD(v,u^2)\), auch bei \(u=0\) als Polynomidentität.

Setze \(B=b^2,C=c^2,E=e^2\). Wegen verschiedener erster Formpaare ist \(b\ne0\). Die ungerade Potenzrelation lautet

\[
b(r_1-r_2)D(1,B)+cr_3D(d,C)+er_4D(d,E)=0. \tag{2.1}
\]

Definiere L als den Spann der aktiven letzten ungeraden Vektoren: \(D(d,C)\) wird nur für \(c\ne0\) aufgenommen, \(D(d,E)\) nur für \(e\ne0\). Mindestens einer ist aktiv, weil \(c+e\ne0\).

**Sind beide aktiv, sind sie unabhängig.** Ihre ersten beiden Koordinaten haben Determinante \(2(E-C)\). Die Gleichheit \(E=C\) würde \((e-c)(e+c)=0\) ergeben. Wegen \(c+e\ne0\) wäre dann \(e=c\), also \(g_3=g_4\), entgegen der Voraussetzung.

Aus (2.1) folgt \(r_1-r_2\ne0\): Bei zwei aktiven Vektoren widerspräche ein Verschwinden ihrer Unabhängigkeit und \(r_3r_4\ne0\); bei genau einem aktiven Vektor bliebe ein einzelner nichtnuller Summand. Daher liegt \(D(1,B)\) in L. Der gesamte ungerade Potenzraum ist genau L.

Jeder Vektor \((z_0,z_1,z_2,z_3,z_4)\in L\) erfüllt die beiden linearen Identitäten

\[
z_4=d^4z_0,\qquad z_3=d^2z_1. \tag{2.2}
\]

Die Anwendung auf \(D(1,B)\) ergibt

\[
d^4-1=0,\qquad (1-d^2)(B+2)=0. \tag{2.3}
\]

## 3. Das Produkt erzwingt a = d und d² = 1

Direktes Ausmultiplizieren liefert

\[
P_{\rm odd}=(c+e)xy(x^2+ay^2)(x^2+dy^2)
\bigl((x^2+y^2)^2-Bx^2y^2\bigr).
\]

Sein ungerader Koeffizientenvektor nach Division durch \(c+e\ne0\) ist

\[
W=(1,a+d+2-B,ad+(a+d)(2-B)+1,ad(2-B)+a+d,ad).
\]

Wegen der Produktzugehörigkeit liegt W in L. Aus (2.2) und \(d^4=1\) folgt

\[
ad-1=0,\qquad W_3-d^2W_1=0. \tag{3.1}
\]

Für einen kompakten, direkt überprüfbaren Abschluss setze

\[
\begin{aligned}
F_1&=d^4-1,&F_2&=(1-d^2)(B+2),\\
F_3&=ad-1,&F_4&=ad(2-B)+a+d-d^2(a+d+2-B).
\end{aligned}
\]

Es gilt die **exakte Polynomidentität über \(\mathbb Q[a,B,d]\)**

\[
\boxed{F_1+d(F_2+F_4)-[1-d^2+d(2-B)]F_3=4d(1-d^2).} \tag{3.2}
\]

An einer Konfiguration verschwinden alle vier \(F_i\). Aus \(d^4=1\) folgt \(d\ne0\). Somit liefert (3.2) \(d^2=1\), und aus \(ad=1\) folgt \(a=d\). Kein Pivot, keine Diskriminante und kein ungeprüfter Ausdruck wurden invertiert.

## 4. Beide verbleibenden Vorzeichen sind unmöglich

### 4.1 a = d = 1

Alle fünf Formen liegen im Pencil \(\operatorname{span}(U,w)\), wobei \(U=x^2+y^2\) und \(w=xy\), und lauten

\[
U+t_iw,\qquad t_i\in\{0,b,-b,c,e\}.
\]

Wegen verschiedener Formlinien sind die fünf \(t_i\) verschieden. In der Basis \(U^{5-k}w^k\) haben ihre fünften Potenzen die Koeffizienten \(\binom5k t_i^k\). Der Minor mit \(0\le k\le4\) ist

\[
2500\prod_{i<j}(t_j-t_i)\ne0.
\]

Die sechs Formen \(U^{5-k}w^k\), \(0\le k\le5\), sind unabhängig: In der ursprünglichen Variablenbasis haben sie paarweise verschiedene niedrigste \(y\)-Exponenten \(k\), jeweils mit Koeffizient eins. Daher sind die fünf fünften Potenzen unabhängig. Eine Relation mit \(r_3r_4\ne0\) ist unmöglich.

Die explizite Faktorisierung des geprüften Minors ist

\[
-5000b^3ce(b-c)(b+c)(b-e)(b+e)(c-e).
\]

Wenn \(c\) oder \(e\) null wäre, läge bereits eine identische Form \(g_3=g_0\) oder \(g_4=g_0\) vor. Der Vandermondeschluss verliert also keinen Randfall.

### 4.2 a = d = −1

Setze \(S=x^2-y^2\), \(w=xy\). Die äußersten Koeffizienten der reinen Relation liefern

\[
r_1+r_2=0,\qquad r_0+r_3+r_4=0.
\]

Der gerade Anteil unter \(x\mapsto-x\) lautet damit

\[
10(r_3C+r_4E)S^3w^2+5(r_3C^2+r_4E^2)Sw^4=0.
\]

Die beiden angezeigten Formen sind unabhängig; bereits ihre kleinsten \(y\)-Exponenten 2 und 4 unterscheiden sich. Folglich

\[
\begin{pmatrix} C&E\\ C^2&E^2\end{pmatrix}
\begin{pmatrix}r_3\\r_4\end{pmatrix}=0.
\]

Falls \(c=0\) oder \(e=0\), ist \(g_3=g_0\) beziehungsweise \(g_4=g_0\), schon verboten. Andernfalls ist \(CE\ne0\), und wie in Abschnitt 2 ist \(C\ne E\). Die Determinante \(CE(E-C)\) ist also nichtnull. Daher wäre \(r_3=r_4=0\), Widerspruch. Beide Vorzeichen sind geschlossen. □

## 5. Tatsächlich ausgeführte Gegenprüfung und Quelle

`verify_equal_outer.py` rekonstruiert alle ungeraden Potenz- und Produktkoeffizienten aus den fünf Ausgangsformen, prüft die beiden strukturellen Zeilenidentitäten, die direkte Identität (3.2), den Vandermonde-Minor, die äußersten Relationszeilen und den letzten geraden Koeffizientenvergleich. **50 exakte Assertions wurden erfolgreich ausgeführt.** Der Verifier benötigt keine Gröbnerbasisrechnung.

Als Primärquelle wurde Bruce Reznick, [Linearly dependent powers of binary quadratic forms, arXiv:1903.11569v1](https://arxiv.org/pdf/1903.11569), Theorem 1.1 und dessen Umfeld geöffnet und gelesen. Theorem 1.1 gibt die klassische Unabhängigkeit von d-ten Potenzen verschiedener linearer Formen für höchstens d+1 Formen an. Die konkrete Anwendung auf U,w wird oben vollständig bewiesen; eine Klassifikation von vier Quadriken wird nicht als Klassifikation von fünf ausgegeben. Die Quelle dient der Kontrolle dieses bekannten Bausteins, nicht als Ersatz für den neuen Ausschluss.

**Genau nächster Test:** Der verbleibende Sechsparameterort mit \(c+e\ne0\) und \(h-d\ne0\), weiterhin unter den ursprünglichen offenen Faktoren. Dieses unabhängige Lemma trifft keine Aussage über seine Leere, die nichtmonischen Koeffizientenränder oder die allgemeine rationale Hodge-Vermutung.
