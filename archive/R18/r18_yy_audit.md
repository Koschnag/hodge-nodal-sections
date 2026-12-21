# R18 — Unabhängiger Gegenaudit des Yifan–Yang-Operators

**Geprüft:** `r18_yy_operator.py` und `r18_yy_operator_zertifikat.json`.

**Ergebnis:** In der mathematischen Code- und Identitätslogik wurde keine Lücke gefunden. Außenquadrat, Gaugefaktor, die sechs identisch verschwindenden Restkoeffizienten und Bildrang fünf sind korrekt. Dieser Audit prüft die algebraische Rechnung; eine erneute Prüfung der Literaturfassungen war nicht Gegenstand des Auftrags.

## 1. Operatornormalform und Außenquadrat

Es wird \(\theta=z\,d/dz\) verwendet. Die Polynome im formalen Symbol \(T\) codieren Operatoren in der Linkskoeffizientenform

\[
L=\sum_j c_j(z)\theta^j.
\]

Das kommutative Expandieren in SymPy ist hier zulässig: Die Eingaben sind bereits Summen \(z^kP_k(T)\); es werden dabei keine nichtkommutativen Operatorprodukte mit eingeschobenen \(z\)-Koeffizienten ausmultipliziert. Die späteren Ableitungen der rationalen Koeffizienten werden ausdrücklich berücksichtigt.

Schreibe \(L_4=\sum_{j=0}^4c_j(z)\theta^j\) und \(a_j=-c_j/c_4\). Für einen Lösungsjet \(Y=(y,\theta y,\theta^2y,\theta^3y)^{\mathsf T}\) ist `comp_theta` genau die Matrix des Systems

\[
\theta Y=
\begin{pmatrix}
0&1&0&0\\
0&0&1&0\\
0&0&0&1\\
a_0&a_1&a_2&a_3
\end{pmatrix}Y.
\]

In der vom Programm verwendeten Reihenfolge

\[
(w_{01},w_{02},w_{03},w_{12},w_{13},w_{23}),
\qquad w_{ij}=Y_iV_j-Y_jV_i,
\]

ergibt direkte Anwendung der Produktregel

\[
\theta w=M_2w,\qquad
M_2=
\begin{pmatrix}
0&1&0&0&0&0\\
0&0&1&1&0&0\\
a_1&a_2&a_3&0&1&0\\
0&0&0&0&1&0\\
-a_0&0&0&a_2&a_3&1\\
0&-a_0&0&-a_1&0&a_3
\end{pmatrix}.
\tag{1}
\]

Dies entspricht `wedge_square`. Insbesondere stimmen die Vorzeichen beim Umordnen der beiden Indizes und die Konvention „Matrix wirkt auf einen Spaltenvektor“.

## 2. Gaugefaktor und unabhängige Identitätsprüfung

Für eine lokale nichtnull Bestimmung von

\[
g=(1-z)^{3/2}
\]

gilt

\[
q:=\frac{\theta g}{g}=-\frac{3z}{2(1-z)}.
\tag{2}
\]

Setzt man \(r_0=(1,0,0,0,0,0)\), so folgt induktiv

\[
\theta^j(gw_{01})=g\,r_jw,
\qquad
r_{j+1}=z\frac{dr_j}{dz}+r_jM_2+qr_j.
\tag{3}
\]

Das ist exakt die Rekursion im Programm. Fünf Iterationen erzeugen die sechs erforderlichen Zeilen \(r_0,\ldots,r_5\). Für \(L_5=\sum_{j=0}^5b_j(z)\theta^j\) ist der vollständig zu prüfende Rest deshalb

\[
\sum_{j=0}^5b_j(z)r_j\in\mathbf Q(z)^6.
\]

**Unabhängige Gegenrechnung:** Es wurden acht formale Jetvariablen \(y_0,\ldots,y_3,v_0,\ldots,v_3\) eingeführt. Auf dem Polynomring wurde direkt die Ableitung mit \(\theta y_i=y_{i+1}\), \(\theta y_3=\sum a_jy_j\) und den entsprechenden Regeln für \(v\) definiert. Ausgehend von \(y_0v_1-y_1v_0\) wurden fünfmal diese Ableitung und der Zusatz \(q\) angewendet. Hierbei wurde die Funktion `wedge_square` nicht verwendet. Nach Anwendung von \(L_5\) verschwanden sämtliche bilinearen Koeffizienten identisch in \(\mathbf Q(z)\).

Damit bestätigt die Gegenrechnung die sechs Nullreste des Zertifikats als rationale Funktionen, nicht nur an ausgewählten Parameterwerten. Es gilt für beliebige lokale Lösungen \(y,v\) von \(L_4\)

\[
L_5\!\left((1-z)^{3/2}
\bigl(y\theta v-(\theta y)v\bigr)\right)=0.
\tag{4}
\]

## 3. Bildrang fünf mit explizitem nichtnull Minor

Der für den Rang verwendete Punkt \(z=2\) ist zulässig. Die führenden \(\theta\)-Koeffizienten sind

\[
c_4=(1-z)^2,\qquad b_5=1-z;
\]

beide sind bei \(z=2\) nichtnull. Auch der Faktor \(z\) in \(\theta\) und eine lokale Bestimmung von \(g\) sind dort nichtnull.

Die unabhängig berechnete Matrix der fünf Zeilen \(r_0,\ldots,r_4\) lautet bei \(z=2\)

\[
A=
\begin{pmatrix}
1&0&0&0&0&0\\
3&1&0&0&0&0\\
6&6&1&1&0&0\\
-13/12&131/36&1&9&2&0\\
-14023/2592&-73/6&-85/36&-85/12&0&2
\end{pmatrix}.
\tag{5}
\]

Der Minor zu den nullbasierten Spalten \((0,1,2,4,5)\) ist untere Dreiecksgestalt mit Diagonale \((1,1,1,2,2)\). Seine Determinante beträgt daher

\[
\boxed{4\ne0}.
\]

Somit ist der Rang genau fünf. Weil Lösungen von \(L_5\) an einem gewöhnlichen Punkt eindeutig durch fünf Anfangswerte bestimmt sind, hat die durch (4) induzierte lineare Abbildung vom sechs-dimensionalen Außenquadrat-Lösungsraum auf den fünf-dimensionalen Lösungsraum von \(L_5\) vollen Bildrang und einen eindimensionalen Kern. Das ist stärker als die bloße Identität für einen einzelnen Wronskian.

## 4. Zusatzkontrolle der Frobeniuskoeffizienten

Für \(L_4=\theta^4-zP_1(\theta)+z^2P_2(\theta)\) mit der im Programm verwendeten Konstante \(P_1(0)=755/1296\) sind die ersten normalisierten Frobeniuskoeffizienten

\[
y_0=1+az+O(z^2),\qquad
y_1=y_0\log z+bz+O(z^2),
\]

\[
a=P_1(0)=\frac{755}{1296},\qquad
b=P_1'(0)-4P_1(0)=\frac{227}{648}.
\]

Daraus folgt

\[
y_0\theta y_1-(\theta y_0)y_1
=1+\frac{491}{324}z+O(z^2).
\]

Nach Multiplikation mit \(g=1-\frac32z+O(z^2)\) verbleibt der Koeffizient \(5/324\), genau der erste normalisierte Koeffizient von \(L_5\). Wird ausschließlich die Konstante durch \(757/1296\) ersetzt, erhält der Wronskian stattdessen \(490/324=245/162\). Die Angaben des Zertifikats sind konsistent. Die Einsetzung \(a=-1/6,b=-1/12\) in den im Code notierten Bogner–Reiter-Ausdruck liefert ebenfalls die Konstante \(-755/1296\) im \(z\)-Term.

## 5. Reichweite des bestandenen Audits

Die Rechnung liefert eine exakte Differentialmodul-Identität mit dem in (2) angegebenen eindimensionalen algebraischen Twist. Der Logarithmusableitungskoeffizient liegt in \(\mathbf Q(z)\), auch wenn die gewählte Lösung \(g\) selbst erst nach algebraischer Erweiterung beziehungsweise lokaler Zweigwahl geschrieben wird.

Aus dieser Rechnung allein folgen weder eine Identifikation rationaler Betti-Gitter noch eine algebraische Korrespondenz, eine neue rationale Hodgeklasse oder ein algebraischer Flächenvertreter. Die im Zertifikat angegebene begrenzte Reichweite ist angemessen.
