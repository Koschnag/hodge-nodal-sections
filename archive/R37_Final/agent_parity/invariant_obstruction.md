# R37: Koordinatenfreies Dreiformen-Hindernis

## Aussage

Für eine binäre quadratische Form f=Ax²+Bxy+Cy² setze

\[
 \Delta(f)=B^2-4AC,
 \qquad
 D(f,g)=B_fB_g-2(A_fC_g+A_gC_f).
\]

Für drei verschiedene Indizes definiere

\[
 \boxed{I_{i;jk}=D(f_i,f_j)^2\Delta(f_k)
                 -D(f_i,f_k)^2\Delta(f_j).}
\]

**Algebraisches Lemma.** Seien f_i,f_j,f_k quadratfreie binäre quadratische
Formen über einem algebraisch abgeschlossenen Körper der Charakteristik null,
und hätten f_j,f_k keine gemeinsame Wurzel. Ist I_{i;jk}=0, dann gibt es eine
nichttriviale projektive Involution, unter der f_i eine gerade Eigenform ist
und die beiden Formlinien von f_j,f_k vertauscht werden.

Umgekehrt erzwingt jede solche Involution I_{i;jk}=0. Sogar eine Involution,
die f_i als ungerade Eigenform erhält und f_j,f_k vertauscht, erzwingt dieselbe
Gleichung. Die Nullbedingung ist somit eine intrinsische Bedingung an die drei
projektiven Formlinien.

**Folgerung im Forschungsproblem mit vollständigen Hypothesen.** Es seien
f₀,…,f₄ fünf binäre quadratische Formen, deren zehn Wurzeln sämtlich
verschieden sind. Zusätzlich gelte ausdrücklich

\[
 \dim\langle f_0,\ldots,f_4\rangle=3,\qquad
 \dim\langle f_0^5,\ldots,f_4^5\rangle=4.
\]

Die dadurch bis auf Skalierung eindeutige reine Relation
\(\sum_{i=0}^4 r_i f_i^5=0\) habe volle Unterstützung, also r_i ≠ 0 für
alle fünf Indizes. Ferner gelte
\(\prod_{i=0}^4 f_i\in\langle f_0^5,\ldots,f_4^5\rangle\).
Unter diesen vollständigen Voraussetzungen des abgeschlossenen
R37-Ausschlusses gilt notwendig

\[
 \boxed{I_{i;jk}\ne0\quad\text{für alle verschiedenen }i,j,k.}
\]

Hier wird der geometrische R37-Ausschluss einschließlich seiner dort
behandelten Normalisierungs- und Pivotränder verwendet. Das algebraische
Lemma allein behauptet diesen Ausschluss nicht.

## 1. Normierung des Resultanten und der Polarform

Direkt gelten

\[
 D(f,f)=\Delta(f),\qquad
 \Delta(f+g)=\Delta(f)+2D(f,g)+\Delta(g),
\]

und mit dem homogenen Sylvester-Resultanten in der angegebenen Reihenfolge

\[
 \boxed{4\operatorname{Res}(f,g)=D(f,g)^2-\Delta(f)\Delta(g).}
\]

Die Konstante vier und das Vorzeichen werden im Prüfer mit der vollständigen
4×4-Sylvestermatrix kontrolliert. Für quadratfreie Formen sind die
Diskriminanten nicht null; für disjunkte Wurzelpaare ist der Resultant nicht
null.

## 2. Wahl von alpha ohne verlorenen Nullzweig

Schreibe Delta_j=Delta(f_j), Delta_k=Delta(f_k) und D_ij=D(f_i,f_j).
Gesucht wird alpha mit

\[
 \alpha^2\Delta_k=\Delta_j,\qquad D_{ij}=\alpha D_{ik}.
\]

Falls D_ik ≠ 0, ist alpha=D_ij/D_ik die richtige Wahl; die erste Gleichung
folgt dann genau aus I_{i;jk}=0. Falls D_ik=0, erzwingen I=0 und Delta_k ≠ 0
auch D_ij=0. In diesem Fall darf eine beliebige der beiden Wurzeln von
alpha²=Delta_j/Delta_k gewählt werden. Dieser Zweig wird nicht verworfen.
Da beide Diskriminanten nicht null sind, gilt stets alpha ≠ 0.

Setze q=f_j−alpha f_k. Dann

\[
 \Delta_q=\Delta_j+\alpha^2\Delta_k-2\alpha D_{jk}
         =2\Delta_j-2\alpha D_{jk}.
\]

Die Form q ist quadratfrei. Wäre Delta_q=0, wäre
D_jk=Delta_j/alpha, also D_jk²=Delta_j Delta_k und nach Abschnitt 1 der
Resultant von f_j,f_k null, ein Widerspruch. Eine direkte Polynomidentität,
die denselben Schluss zertifiziert, lautet mit
E_alpha=alpha²Delta_k−Delta_j:

\[
 \boxed{16\alpha^2\operatorname{Res}(f_j,f_k)
        =(E_\alpha-\Delta_q)^2-4\Delta_j\Delta_q.}
\]

Unter E_alpha=0 könnten Delta_q=0 und Res ≠ 0 daher nicht gleichzeitig
gelten.

## 3. Explizite Konstruktion der Involution

Für q=A_qx²+B_qxy+C_qy² setze

\[
 J_q=\begin{pmatrix}-B_q&-2C_q\\2A_q&B_q\end{pmatrix}.
\]

Es gelten exakt

\[
 J_q^2=\Delta_q\,\mathrm{Id},\qquad
 \det J_q=-\Delta_q,\qquad\operatorname{tr}J_q=0.
\]

Wegen Delta_q ≠ 0 ist J_q invertierbar. Seine Projektivklasse ist eine
nichttriviale Involution: Ihr Quadrat ist skalar; eine invertierbare
skalare Matrix hätte in Charakteristik null keine Spur null.

Für jede quadratische Form f gilt die Pullback-Identität

\[
 \boxed{J_q^*f=\Delta_q f-2D(q,f)q.}
\]

Da D(q,f_i)=D_ij−alpha D_ik=0, folgt

\[
 J_q^*f_i=\Delta_q f_i.
\]

In einer Eigenbasis von J_q hat dessen Matrix die Gestalt
diag(sqrt(Delta_q),−sqrt(Delta_q)). Nach Skalierung der Matrix wird die
Involution (u,v)→(u,−v), und die letzte Gleichung besagt genau, dass f_i
eine gerade Form Au²+Cv² ist. Quadratfreiheit von f_i gibt A C ≠ 0.

Für die beiden anderen Formen gelten sogar vor Einsetzen von E_alpha=0
die exakten Identitäten

\[
 J_q^*f_j-\alpha\Delta_q f_k=E_\alpha q,
\qquad
 \alpha J_q^*f_k-\Delta_q f_j=E_\alpha q.
\]

Somit werden bei E_alpha=0 die beiden Formlinien tatsächlich vertauscht:

\[
 J_q^*f_j=\alpha\Delta_q f_k,\qquad
 J_q^*f_k=\frac{\Delta_q}{\alpha}f_j.
\]

Alle angegebenen Skalare sind nicht null. Die Konstruktion verlangt keine
Aussage darüber, was die Involution mit den übrigen beiden Formen macht.
Genau deshalb ist der partielle Involutionsausschluss von R37 anwendbar.

## 4. Umkehrung und Unabhängigkeit von Koordinaten

Für eine invertierbare Koordinatenmatrix T gilt

\[
 \Delta(T^*f)=\det(T)^2\Delta(f),\qquad
 D(T^*f,T^*g)=\det(T)^2D(f,g).
\]

Wähle für eine projektive Involution einen Lift T mit Spur null und
T²=delta Id. Sei T* f_i=epsilon delta f_i, epsilon=±1, und T* f_j=beta f_k.
Die Kovarianz gibt

\[
 \Delta_j=(\beta/\delta)^2\Delta_k,\qquad
 D_{ij}=\epsilon(\beta/\delta)D_{ik}.
\]

Nach Quadrieren der zweiten Gleichung folgt I_{i;jk}=0. Dies beweist die
Umkehrung sowohl für gerade als auch für ungerade Fixierung von f_i.

Die Gewichte sind:

| Änderung | Multiplikator von I_{i;jk} |
|---|---|
| f_i→lambda_i f_i, f_j→lambda_j f_j, f_k→lambda_k f_k | lambda_i² lambda_j² lambda_k² |
| gemeinsame invertierbare Koordinatenänderung T | det(T)⁶ |
| Vertauschung j und k | −1 |

Insbesondere sind Null- und Nichtnullbedingungen unabhängig von den
gewählten Repräsentanten der drei Formlinien und von den Koordinaten.

## 5. Dreißig notwendige offene Faktoren

Bei fünf Formen gibt es fünf Möglichkeiten für i und jeweils sechs
ungeordnete Paare {j,k} aus den übrigen vier Indizes. Das ergibt genau
5·6=30 Faktoren. Es wird keine algebraische Unabhängigkeit dieser Faktoren
behauptet. Als Polynome in den allgemeinen Formkoeffizienten haben sie
Gesamtgrad sechs und Grad zwei in den Koeffizienten jeder beteiligten Form.

Sie können zum offenen Produkt jedes verbleibenden allgemeinen Rangpatches
hinzugefügt werden: Das schließt nach dem R37-Satz keinen zulässigen Punkt
aus. Ihre Nichtnullheit allein beweist weder einen zulässigen Punkt noch
die Lösung des allgemeinen Existenzproblems.

In einer Karte mit f₀=xy und f_j=x²+b_jxy+d_jy² vereinfacht sich ein Teil
der Bedingungen besonders:

\[
 \boxed{I_{0;jk}=4(d_jb_k^2-d_kb_j^2)\ne0.}
\]

Diese Formel wird ebenfalls direkt geprüft. Die vollständige Liste aller
dreißig allgemeinen Polynome ist in `invariant_obstruction_certificate.json`
abgelegt.

## Prüfstatus und wissenschaftliche Grenze

`invariant_obstruction.py` prüft sämtliche verwendeten Polynomidentitäten,
die Resultantennormierung, die Matrixformeln, die Skalierungsgewichte und
alle dreißig Indexkombinationen exakt über Q. Der geometrische Schluss
I≠0 setzt zusätzlich den separat bewiesenen R37-Ausschlusssatz voraus;
der Prüfer beansprucht nicht, diesen erneut zu beweisen.

Das Ergebnis sind neue notwendige offene Bedingungen für das allgemeine
Fünfformenproblem. Es ist kein Beweis der allgemeinen rationalen
Hodge-Vermutung und keine Algebraizitäts- oder Nichtalgebraizitätsaussage
über die noch offene Hodgeklasse.
