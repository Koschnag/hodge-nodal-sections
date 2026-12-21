# R37-D: Abschluss der verschwindenden ungeraden Pivotfaktoren

## Voraussetzungen und Beitrag zum Gesamtsatz

Betrachtet werden weiterhin die monischen Formen

\[
g_0=x^2+ay^2,\quad g_1=x^2+bxy+y^2,\quad g_2=x^2-bxy+y^2,
\quad g_3=x^2+cxy+dy^2,\quad g_4=x^2+exy+hy^2
\]

über einem algebraisch abgeschlossenen Körper der Charakteristik null. Es gelten die ursprünglichen Voraussetzungen: zehn verschiedene Nullstellen, Formenrang drei, Potenzrang vier, eine reine Relation \(\sum\rho_i g_i^5=0\) mit jedem \(\rho_i\ne0\) und Zugehörigkeit von \(P=\prod g_i\) zum Potenzspann. Insbesondere sind die Formen paarweise nicht proportional und \(b\ne0\).

Dieser Teilbeweis schließt die bislang verbliebenen Grenzen \(c=0\), \(e=0\) und

\[
c^2+2d=b^2+2.
\]

Er verwendet keine Nichtnullbedingung für den geraden oder ungeraden Pivot. Zusammen mit dem bereits abgeschlossenen Ausschluss bei \(bc(b^2-c^2-2d+2)\ne0\) ist damit **die gesamte monische Sechsparameterfamilie** unter den genannten Voraussetzungen ausgeschlossen. Nichtmonische Koeffizientencharts werden dadurch nicht behauptet abzudecken.

Die Fälle mit einer tatsächlich globalen Involution werden ausdrücklich durch den schon bewiesenen Satz R34-M ausgeschlossen; die übrigen Grenzfälle erhalten hier einen direkten Koeffizientenbeweis.

## 1. Normierte ungerade Potenzvektoren und Produkt

Setze \(U=x^2,V=y^2,w=xy\), \(B=b^2,C=c^2,E=e^2\) und

\[
Q=(U+V)^2-BUV.
\]

Der ungerade Anteil der fünften Potenz einer Form mit mittlerem Koeffizienten \(\gamma\), nach Division durch \(w\), lautet \(\gamma H_j(\gamma^2)\), mit

\[
H_j(A)=5(U+jV)^4+10A(U+jV)^2UV+A^2U^2V^2.
\]

Daher gilt für die reine Relation

\[
b(\rho_1-\rho_2)H_1(B)+c\rho_3H_d(C)+e\rho_4H_h(E)=0.\tag{O}
\]

Das Produkt besitzt den ungeraden Anteil

\[
P_{\rm odd}/w=(U+aV)Q\bigl((c+e)U+(ch+ed)V\bigr).\tag{P}
\]

Entscheidend ist die Identität

\[
H_1(B)=5Q^2+20BQUV+16B^2U^2V^2.
\]

Da \(B\ne0\) und \(\gcd(Q,UV)=1\), ist \(H_1(B)\) **nicht durch \(Q\) teilbar**. Die Teilerfremdheit folgt bereits aus \(Q(0,V)=V^2\) und \(Q(U,0)=U^2\).

## 2. Die Grenzen \(c=0\) und \(e=0\)

Sind \(c=e=0\), so fixiert \((x:y)\mapsto(-x:y)\) die Formen \(g_0,g_3,g_4\) und vertauscht \(g_1,g_2\). Dies ist eine nichttriviale Formgestaltsymmetrie und widerspricht R34 unter den hier ausdrücklich beibehaltenen Voraussetzungen.

Ist \(c=0,e\ne0\), so erzwingt (O) wegen \(e\rho_4\ne0\), dass \(H_h(E)\) proportional zu \(H_1(B)\) ist. Der gesamte ungerade Potenzspann ist dann eindimensional. Andererseits ist nach (P)

\[
P_{\rm odd}/w=e(U+aV)Q(U+dV)
\]

nicht null und durch \(Q\) teilbar. Er müsste ein nichtnulliges skalares Vielfaches von \(H_1(B)\) sein, was der gerade bewiesenen Nichtteilbarkeit widerspricht. Der Fall \(e=0,c\ne0\) ist nach Vertauschung der beiden letzten Formen identisch.

Damit dürfen im Rest des Beweises \(c,e\ne0\) angenommen werden.

## 3. Der ungerade Potenzspann hat genau Dimension zwei

Definiere

\[
W=\operatorname{span}\{H_1(B),H_d(C),H_h(E)\}.
\]

Aus (O) folgt \(\dim W\le2\). Falls \(P_{\rm odd}=0\), ergibt (P) zunächst \(e=-c\), dann \(h=d\). Das vollständige Formsystem besitzt jetzt eine nichttriviale Involution, die beide Paare vertauscht; wieder greift R34.

Es bleibt daher \(P_{\rm odd}\ne0\). Wäre \(\dim W=1\), dann müsste der nichtnullige, durch \(Q\) teilbare Produktanteil ein skalares Vielfaches von \(H_1(B)\) sein. Dies ist unmöglich. Somit \(\dim W=2\).

Auch die Paare \(H_1(B),H_d(C)\) und \(H_1(B),H_h(E)\) sind jeweils unabhängig: Wäre das erste Paar abhängig, so würde (O) mit \(e\rho_4\ne0\) auch den dritten Vektor in denselben eindimensionalen Spann zwingen. Für das andere Paar gilt dasselbe Argument.

Diese Unabhängigkeit ist nicht mit der Nichtverschwindung eines bestimmten Zweizeilenpivots gleichzusetzen. Gerade dieser Unterschied ermöglicht den folgenden Randbeweis.

## 4. Verschwindender ungerader Zweizeilenpivot

Angenommen sei

\[
C+2d=B+2=:t.
\]

Die ersten beiden Koeffizienten von (O) erzwingen wegen \(e\rho_4\ne0\) zugleich

\[
E+2h=t.
\]

In der Reihenfolge \(U^4,U^3V,U^2V^2,UV^3,V^4\) lauten die drei Vektoren daher

\[
H_j(t-2j)=\bigl(5,10t,t^2+16jt-6j^2,10j^2t,5j^4\bigr),
\quad j=1,d,h.
\]

Die beiden Differenzen \(H_d-H_1\), \(H_h-H_1\) sind nicht null und proportional: Sie liegen in dem eindimensionalen Unterraum von \(W\), dessen führender Koeffizient null ist.

Zunächst sind \(d,h\ne1\). Denn etwa \(d=1\) ergäbe \(C=B\), also \(c=\pm b\) und damit eine doppelte projektive Form. Ebenso ist \(d\ne h\): Andernfalls wäre \(C=E\), also \(e=c\) mit doppelter Form oder \(e=-c\) mit dem bereits ausgeschlossenen verschwindenden Produktanteil.

## 5. Die Restdeterminante bleibt ohne Pivotdivision gültig

Die beiden Reste von \(H_1(B),H_d(C)\) bei Division durch \(Q\) besitzen die Determinante

\[
80B^2(d^2-1)T_d,
\qquad T_d=B(d^2+1)+2C-2(d-1)^2.
\]

Da ihr zweidimensionaler Spann den nichtnulligen, durch \(Q\) teilbaren Produktanteil enthält, muss diese Determinante verschwinden. Hier wird weder durch den ungeraden Abstand noch durch den geraden Pivot dividiert. Dasselbe gilt mit \(d,C\) durch \(h,E\) ersetzt.

Auf dem betrachteten Rand ist

\[
T_d=(t-4)d^2+3t-4,
\qquad T_h=(t-4)h^2+3t-4.
\]

### 5.1. Ein Endparameter mit Quadrat eins

Wäre \(d^2=1\), dann wegen \(d\ne1\) gerade \(d=-1\). Der Vektor \(H_d-H_1\) hätte ausschließlich den mittleren Koeffizienten \(-32t\). Seine Nichtnullheit erzwingt \(t\ne0\).

Die Proportionalität von \(H_h-H_1\) zu diesem Vektor erzwingt nun im vorletzten Koeffizienten \(10t(h^2-1)=0\), also \(h^2=1\). Mit \(h\ne1\) folgt \(h=-1=d\), ein Widerspruch. Der Fall \(h^2=1\) ist symmetrisch. Somit sind beide Quadrate von eins verschieden.

### 5.2. Beide Restfaktoren \(T_d,T_h\) verschwinden

Nun folgt aus den Restdeterminanten \(T_d=T_h=0\), also

\[
(t-4)(d^2-h^2)=0.
\]

Für \(t=4\) wäre schon \(T_d=8\ne0\). Daher \(d^2=h^2\); wegen \(d\ne h\) folgt \(h=-d\), und insbesondere \(d\ne0\).

Wäre \(t\ne0\), so hätten die beiden proportionalen Differenzvektoren denselben nichtnulligen vorletzten Koeffizienten \(10t(d^2-1)\). Sie müssten deshalb identisch sein. Ihre mittleren Koeffizienten unterscheiden sich aber um \(-32dt\ne0\), ein Widerspruch.

Damit bleibt nur

\[
t=0,\quad B=-2,\quad d^2=-1,\quad h=-d,
\quad C=-2d,\quad E=2d.
\]

## 6. Letzter komplexer Randfall: unabhängige Endkoeffizientenrechnung

Hier lauten die ungeraden Vektoren

\[
H_1=(5,0,-6,0,5),
\qquad H_d=H_h=(5,0,6,0,5).
\]

Sie sind unabhängig; der Minor aus erster und mittlerer Zeile hat Determinante \(60\). Dieser Nachweis gilt ausdrücklich trotz verschwindendem Zweizeilenpivot.

Normiere \(\rho_4=1\) und setze \(r=e/c\). Aus \(E/C=-1\) folgt \(r^2=-1\). Die reine ungerade Relation ergibt

\[
\rho_1=\rho_2,\qquad \rho_3=-r.
\]

Für \(\tau=rd\) ist \(\tau^2=1\). Der ungerade Produktanteil, dividiert durch seinen nichtnulligen führenden Skalar, hat die Quartik

\[
(U+aV)(U+\tau V)Q.
\]

Jeder Vektor im Spann von \(H_1,H_d\) hat gleichen ersten und letzten Koeffizienten. Also \(a\tau=1\), damit \(a=\tau=\pm1\).

Nach Division der geraden reinen Relation durch \(1-r\ne0\) sind ihre erste und letzte Gleichung

\[
u+v+1=0,\qquad ua^5+v-\tau^5=0,
\]

wobei \(u=\rho_0/(1-r)\ne0\) ist. Für \(a=\tau=1\) widersprechen sich beide Gleichungen um zwei. Für \(a=\tau=-1\) folgt \(u=0\), ebenfalls ein Widerspruch.

Damit ist auch der letzte Randfall ausgeschlossen. Es wird an keiner Stelle durch \(d+h\), den verschwindenden ungeraden Abstand oder den geraden Pivot dividiert.

## 7. Reproduktion und Abhängigkeiten

`verify_zero_odd_gap_boundary.py` baut die tatsächlichen Formen und Potenzanteile auf und prüft exakt über \(\mathbb Q\): die Produktparität, die Nichtteilbarkeitsidentität, die Restdeterminante ohne Pivotdivision, sämtliche spezialisierten Koeffizienten und die abschließende komplexe Endkoeffizientenrechnung. Lauf und Ergebnis sind `verify_zero_odd_gap_boundary.log` und `zero_odd_gap_boundary_verification.json`.

R34 wird nur für die zwei Fälle mit einer tatsächlich vorhandenen globalen Involution verwendet. Die Erweiterung auf die gesamte monische Familie setzt die separat abgeschlossene Beweiskette im nichtverschwindenden ungeraden Pivot voraus; dieser Text ersetzt deren Oktik-, Niedriggrad- und sonstige Ausnahmezertifikate nicht.
