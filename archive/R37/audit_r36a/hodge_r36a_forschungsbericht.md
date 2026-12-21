# R36-A — Unabhängige Gegenprüfung des partiellen Spiegelansatzes

**Forschungsdatum:** 5. Dezember 2026.
**Status:** abgeschlossene algebraische Forschungsiteration; eigener, ausgeschriebener und exakt gegengeprüfter Ausschluss innerhalb des unten angegebenen Unteransatzes. Keine Prioritätsbehauptung, keine formale Beweisassistentenprüfung und kein Lösungskandidat für die allgemeine rationale Hodge-Vermutung.

## Versionsabgleich und endgültige Einordnung

Dieser Lauf begann mit der tatsächlich gelesenen Version 21. Beim erneuten

R36-M hatte denselben Familienausschluss bereits unter schwächeren
Voraussetzungen gespeichert. Version 22 wurde anschließend vollständig

Der folgende Beweis wird deshalb **als unabhängige Gegenprüfung R36-A und
nicht als weiterer neuer Familienausschluss** eingeordnet. Er bestätigt den
für R35 verlangten Fall mit eigener Randbehandlung, einem eigenständigen
antireziproken Beweis und anderen kleinen Eliminationszertifikaten. Er
behauptet nicht, selbst die stärkeren minimalen Voraussetzungen der parallelen
R36-M-Runde nachgewiesen zu haben.

Der kanonische Folgetest aus Version 22 ist der Sechsparameteransatz mit
gerader fixer Form `g0=x²+a y²`. Die in Abschnitt 11 dieses Auditberichts
vorbereitete Dreier-Pencil-Alternative ersetzt diesen Folgetest **nicht**.
Die anschließende neue Arbeit an dessen Teilast `e=-c` wird getrennt als R37
berichtet.

## 1. Unabhängig überprüfter Befund und tatsächlicher Ausgangsstand

Der in R35 ausdrücklich vorbereitete nächste Test ist entschieden: Das Ideal der dort gespeicherten vierzehn Gleichungen, saturiert nach sämtlichen dort angegebenen offenen Faktoren, ist das **Einheitsideal**. Darüber hinaus sind die zuvor ausgesparten Ränder `Delta=0` und `d=1` unter den ursprünglichen Voraussetzungen unmöglich. Damit ist der **gesamte ausgeschriebene partielle Spiegelansatz** ausgeschlossen, einschließlich komplexer und sonstiger algebraischer Parameter.

Die Entscheidung erfolgte durch eine vollständige endliche Fallzerlegung mit kleinen exakten Polynomzertifikaten. Es wurde keine einzige große Gröbnerbasis des vollständigen saturierten Ideals berechnet; eine solche Berechnung wird auch nicht behauptet. Der Schluss auf das Einheitsideal folgt aus dem bewiesenen geometrischen Leerheitsresultat und dem Nullstellensatz, wie in Abschnitt 8 erläutert.

Die aktuelle R35-Eingabe wurde bytegleich in das Reproduktionspaket übernommen. Die sehr frühen Ausgangsdateien wurden in diesem Lauf nicht erneut als unabhängig verifizierte Grundlage ausgegeben. Die fortlaufende Hodge-/Perioden-/Chow-Kette wird durch die vorliegende rein algebraische Rechnung nicht rückwirkend zertifiziert.

## 2. Präziser Satz mit sämtlichen Voraussetzungen

Sei \(K\) ein algebraisch abgeschlossener Körper der Charakteristik null. Für \(b,c,d,e,h\in K\) betrachte die fünf binären Quadriken

\[
\begin{aligned}
 f_0&=xy,\\
 f_1&=x^2+bxy+y^2, & f_2&=x^2-bxy+y^2,\\
 f_3&=x^2+cxy+dy^2, & f_4&=x^2+exy+hy^2.
\end{aligned}
\]

Setze \(V=\operatorname{span}_K(f_0^5,\ldots,f_4^5)\) und \(P=\prod_{i=0}^4f_i\).

**Satz R36.** Es gibt keine solche Konfiguration, die alle folgenden Bedingungen erfüllt:

1. Die fünf Quadriken besitzen insgesamt zehn verschiedene projektive Nullstellen; insbesondere ist jede Quadrik quadratfrei und die Nullstellenmengen sind paarweise disjunkt.
2. Der von den fünf Quadriken aufgespannte Formenraum hat Dimension drei.
3. \(\dim_K V=4\).
4. Die somit bis auf einen Skalar eindeutige Relation \(\sum_{i=0}^4 a_i f_i^5=0\) hat \(a_i\ne0\) für jedes \(i\).
5. \(P\in V\).

Hier wird **keine** Spiegelbeziehung zwischen \(f_3\) und \(f_4\) vorausgesetzt. Auch die später verwendeten Bedingungen \(\Delta\ne0\) und \(d\ne1\) sind keine zusätzlichen Voraussetzungen des Satzes: Sie werden zunächst hergeleitet.

Dieser Satz ist ein Ausschluss eines speziellen fünfparametrigen Formenorts. Er ist weder eine Normalform aller fünf Quadriken noch eine Aussage über sämtliche Hodge-Klassen. Der allgemeine volle Fünfträgerort bleibt offen.

## 3. Rekonstruktion des vorbereiteten Gleichungssystems

Die Zeile \(j\) der Koeffizientenmatrix \(M\) ist der Koeffizient von \(x^{10-j}y^j\), \(0\le j\le10\); die Spalten sind \(f_i^5\). Der Produktvektor wird ebenfalls mit \(P\) bezeichnet. Setze

\[
 J=M[\{0,1,2\},\{1,2,3\}],\qquad
 D=2b^2-2c^2-d+1,\qquad \Delta=\det J=50bD.
\]

Mit \(u=\operatorname{adj}(J)M[\{0,1,2\},4]\) und \(v=\operatorname{adj}(J)P[\{0,1,2\}]\) definiere

\[
 A=\Delta M_4-M_{1,2,3}u,\qquad R=\Delta P-M_{1,2,3}v.
\]

In den Zeilen 0,1,2 verschwinden beide Vektoren identisch. R35s vierzehn Gleichungen sind genau

\[
 A_j=R_j=0,\qquad j\in\{3,4,6,7,8,9,10\}.
\]

Da \(f_0^5=x^5y^5\) nur in Zeile 5 einen Koeffizienten besitzt, sind diese Gleichungen auf \(\Delta\ne0\) äquivalent zu

\[
 M(-A_5,-u_1,-u_2,-u_3,\Delta)^t=0,
\]
\[
 M(R_5,v_1,v_2,v_3,0)^t=\Delta P.
\]

Die Spalten \(M_0,M_1,M_2,M_3\) sind wegen \(\det J\ne0\) unabhängig. Deshalb ist der Potenzrang genau vier, sobald die sieben Potenzgleichungen gelten. Voller Relationsträger bedeutet genau \(A_5u_1u_2u_3\Delta\ne0\).

Die weiteren Nichtnullfaktoren des R35-Systems sind \(d-1\), die fünf Diskriminanten und die zehn homogenen paarweisen Resultanten. Diese resultantenbasierten Bedingungen erfassen auch Nullstellen im Unendlichen. Der Formenrang drei folgt auf diesem Patch schon aus \(d\ne1\), da \(\det(f_0,f_1,f_3)=1-d\) in der Basis \((x^2,xy,y^2)\).

Damit beschreibt die Eingabe exakt den beabsichtigten offenen Ort.

## 4. Die bisher ausgesparten Ränder sind unmöglich

Aus den disjunkten Wurzeln folgen \(b\ne0\) und \(dh\ne0\). Sonst wären \(f_1=f_2\) oder eine der letzten Formen hätte eine Nullstelle mit \(xy\) gemeinsam.

### 4.1 Ausschluss von \(d=1\) und \(h=1\)

Setze \(S(x,y)=(y,x)\). Bei \(d=1\) fixiert \(S\) die vier Formen \(f_0,f_1,f_2,f_3\) einzeln. Anwendung von \(S\) auf die volle Relation und Subtraktion der ursprünglichen Relation liefert wegen \(a_4\ne0\)

\[
 S(f_4)^5=f_4^5.
\]

Im Integritätsbereich \(K[x,y]\) folgt \(S(f_4)=\zeta f_4\) für eine fünfte Einheitswurzel \(\zeta\). Wegen \(S^2=1\) gilt zugleich \(\zeta^2=1\); also \(\zeta=1\). Damit ist \(h=1\). Alle fünf Formen liegen dann in \(\operatorname{span}(x^2+y^2,xy)\), entgegen dem Formenrang drei. Durch Vertauschung der letzten beiden Formen ist auch \(h=1\) ausgeschlossen.

### 4.2 Ausschluss von \(\Delta=0\)

Schreibe \(B=b^2,C=c^2,E=e^2\). Wegen \(b\ne0\) bedeutet \(\Delta=0\)

\[
 d+2C=1+2B. \tag{4.1}
\]

Die Zeilen 0 und 2 der vollen Potenzrelation liefern unter dieser Voraussetzung und wegen \(a_4\ne0\)

\[
 h+2E=1+2B. \tag{4.2}
\]

Somit gilt auf dem gesamten Raum \(V\) die Zeilenidentität \(H_2=(5+10B)H_0\). Für das Produkt sind aber \(P_0=0\) und \(P_2=c+e\). Aus \(P\in V\) folgt \(e=-c\), also \(h=d\). Hier ist \(c\ne0\), da sonst \(f_3=f_4\).

Die Involution \(T(x,y)=(-x,y)\) vertauscht jetzt die beiden Formpaare und negiert \(f_0\). Der eindimensionale Relationsraum ist \(T\)-stabil. Wegen \(a_0\ne0\) muss die Relation Eigenwert \(-1\) haben, also \(a_2=-a_1\) und \(a_4=-a_3\). Ihre Zeilen 1 und 3 sind

\[
 10ba_1+10ca_3=0,\qquad
 20b(B+2)a_1+20c(C+2d)a_3=0.
\]

Da \(ca_3\ne0\), folgt \(B+2=C+2d\). Zusammen mit (4.1) ergibt dies \(3(d-1)=0\), im Widerspruch zu Abschnitt 4.1. Damit gilt für jede hypothetische Konfiguration automatisch

\[
 \boxed{\Delta(d-1)(h-1)\ne0.}
\]

Dieser Randabschluss verwendet keinen früheren Symmetriesatz.

## 5. Vollständige Fallzerlegung und der Zweig \(e=-c\)

Direkte Expansion der letzten Produktgleichung ergibt

\[
 R_{10}=10b(c+e)(d-1)\Phi_5(d),\qquad
 \Phi_5(d)=d^4+d^3+d^2+d+1.
\]

Weil \(b(d-1)\ne0\), bleiben genau die Fälle \(e=-c\) und \(\Phi_5(d)=0\), wobei im zweiten Fall nach Behandlung des ersten \(c+e\ne0\) angenommen werden darf.

Im Fall \(e=-c\) lauten drei weitere exakte Produktidentitäten

\[
\begin{aligned}
 R_3&=-50bD(3b^2+c^2-d-h+2),\\
 R_4&=-50bcD(d-h),\\
 R_9&=50bD(dh-1).
\end{aligned}
\]

Hier sind \(bD\ne0\), also folgen

\[
 3B+C-d-h+2=0,\qquad c(d-h)=0,\qquad dh=1. \tag{5.1}
\]

**Fall \(c=0\).** Dann ist auch \(e=0\); \(f_3,f_4\) sind gerade in \(x\). Der ungerade Anteil der Potenzrelation lautet

\[
 a_0(xy)^5+\frac{a_1-a_2}{2}(f_1^5-f_2^5)=0.
\]

Sein Koeffizient von \(x^9y\) erzwingt wegen \(b\ne0\) zunächst \(a_1=a_2\), danach \(a_0=0\). Das widerspricht vollem Träger.

**Fall \(c\ne0\).** Aus (5.1) folgt \(h=d\) und \(d^2=1\). Wegen \(d\ne1\) ist \(d=h=-1\). Wie in Abschnitt 4.2 ist die eindeutige Relation unter \(T\) anti-invariant. Ihre Zeilen 1 und 3 liefern \(C=B+4\). Die erste Gleichung in (5.1) ist jetzt \(3B+C+4=0\); folglich

\[
 B=-2,\qquad C=2.
\]

Für \(z\ne0\) setze

\[
 O(t,z)=\frac{(x^2+zxy+ty^2)^5-(x^2-zxy+ty^2)^5}{10z}.
\]

Seine fünf ungeraden Koeffizienten sind

\[
 1,\quad 4t+2z^2,\quad
 6t^2+4tz^2+z^4/5,\quad t^2(4t+2z^2),\quad t^4.
\]

Bei \(b^2=-2,c^2=2\) ergibt sich daher die exakte Identität

\[
 O(1,b)=O(-1,c)=x^9y-\frac65x^5y^5+xy^9.
\]

Es existiert also die nichttriviale Relation

\[
 c(f_1^5-f_2^5)-b(f_3^5-f_4^5)=0,
\]

deren \(f_0^5\)-Koeffizient null ist. Dies widerspricht der Eindeutigkeit einer vollen Relation bei Potenzrang vier. Der ganze Zweig \(e=-c\) ist ausgeschlossen. Auch dieser Beweis benötigt keinen früheren Symmetriesatz.

## 6. Primitiver fünfter Zweig: eigenständiger Abschluss

Nun gilt \(\Phi_5(d)=0\) und \(c+e\ne0\). Also ist \(d\) eine primitive fünfte Einheitswurzel. Die Differenz der äußersten Zeilen der vollen Potenzrelation ist

\[
 a_3(d^5-1)+a_4(h^5-1)=0.
\]

Da \(a_4\ne0\), folgt \(h^5=1\). Somit ist \(h\in\{1,d,d^2,d^3,d^4\}\). Der Fall \(h=1\) wurde bereits in Abschnitt 4 ausgeschlossen.

### 6.1 Antireziproke Koeffizienten und zulässige Divisionen

Setze \(\mathcal A(F)=F(x,y)-F(y,x)\). Die ersten drei Formen und ihre fünften Potenzen sind unter \(x\leftrightarrow y\) invariant. Die drei Potenzen sind unabhängig: In einer Relation liefern nacheinander die Zeilen 0,1,5 wegen \(b\ne0\) das Verschwinden aller drei Koeffizienten.

Für \(g=x^2+uxy+vy^2\) sind die ersten vier antireziproken Koeffizienten von \(g^5\)

\[
\begin{aligned}
 A_1(u,v)&=5u(1-v^4),\\
 A_2(u,v)&=5(v+2u^2)(1-v^3),\\
 A_3(u,v)&=10u(2v+u^2)(1-v^2),\\
 A_4(u,v)&=5(2v^2+6u^2v+u^4)(1-v).
\end{aligned}
\]

Für \(h\) primitiv liefert der erste Antikoeffizient der vollen Relation \(c=0\) genau dann, wenn \(e=0\). Beide null sind wegen desselben ungeraden Relationsarguments wie in Abschnitt 5 unmöglich. Also gilt nun \(ce\ne0\).

Insbesondere ist \(\mathcal A(f_3^5)\ne0\). Aus der vollen Relation folgt, dass \(\mathcal A(f_3^5)\) und \(\mathcal A(f_4^5)\) proportional sind. Daher ist das Bild von \(\mathcal A|_V\) eindimensional und sein Kern genau

\[
 \ker(\mathcal A|_V)=\operatorname{span}(f_0^5,f_1^5,f_2^5).
\]

Dies verwendet **keine** vorausgesetzte Stabilität von \(V\) unter der Vertauschung von \(x,y\). Weil \(P\in V\), ist \(\mathcal A(P)\) proportional zu \(\mathcal A(f_3^5)\). Die ersten beiden Produkt-Antikoeffizienten sind

\[
 1-dh,\qquad K=c(1-h)+e(1-d),
\]

während \([x^8y^2]P=c+e\).

### 6.2 Die Fälle \(h=d\) und \(h=d^{-1}\)

Für \(h=d\) liefert der erste Antikoeffizient \(a_4/a_3=-c/e\). Der dritte ergibt danach \(c(c^2-e^2)=0\). Also ist \(e=\pm c\). Bei \(e=c\) sind \(f_3=f_4\), bei \(e=-c\) wäre \(c+e=0\). Beides ist ausgeschlossen.

Für \(h=d^{-1}\) ist der erste Produkt-Antikoeffizient null, derjenige von \(f_3^5\) jedoch nichtnull. Daher ist \(\mathcal A(P)=0\) und somit

\[
 P\in\operatorname{span}(f_0^5,f_1^5,f_2^5).
\]

Wegen \([x^{10}]P=0\) müssen die Koeffizienten von \(f_1^5\) und \(f_2^5\) in einer solchen Darstellung entgegengesetzt sein. Der resultierende Raum \(\operatorname{span}((xy)^5,f_1^5-f_2^5)\) besitzt ausschließlich ungerade \(y\)-Exponenten. Andererseits ist \([x^8y^2]P=c+e\ne0\). Widerspruch.

Es bleiben \(h=d^2\) und \(h=d^3\). Vertauscht man die letzten beiden Formen im zweiten Fall, so ist mit \(d'=d^3,h'=d\) wieder \(h'=(d')^2\). Alle Voraussetzungen bleiben erhalten. Es genügt deshalb der Fall \(h=d^2\).

### 6.3 Der Fall \(h=d^2\): explizites Einheitszertifikat

Schreibe \(r=d\), \(C=c^2\ne0\) und \(q=e/c\ne0\). Rechne im Körper \(\mathbb Q[r]/(\Phi_5(r))\). Sämtliche Faktoren \(1-r^j\), \(1\le j\le4\), sind nichtnull. Der erste Antikoeffizient der Potenzrelation liefert

\[
 \frac{a_4}{a_3}=-\frac{T}{q},\qquad T=\frac{1-r^4}{1-r^8}.
\]

Die Proportionalität der ersten beiden Produkt-Antikoeffizienten zu denen von \(f_3^5\) ergibt

\[
 C[(1-r^2)+q(1-r)](1-r^4)-(1-r^3)^2(r+2C)=0.
\]

Modulo \(\Phi_5\) lautet dies

\[
 Cq(r^3+r^2+3)+5Cr^3-2r^3-3r^2-3r-2=0.
\]

Da \(r^3+r^2+3\) die Reduktion von \((1-r)(1-r^4)\) ist, darf danach aufgelöst werden:

\[
 q=-2r^3+r+1+\frac{r^3+2r^2+2r+1}{C}.
\]

Der zweite und dritte Antikoeffizient der Potenzrelation liefern

\[
\begin{aligned}
 q(1-r^3)(r+2C)-T(1-r^6)(r^2+2q^2C)&=0,\\
 (1-r^2)(C+2r)-T(1-r^4)(q^2C+2r^2)&=0.
\end{aligned}
\]

Nach Einsetzen der Rekonstruktion für \(q\), Multiplikation mit \(C\) und Reduktion modulo \(\Phi_5\) entstehen

\[
\begin{aligned}
g_2={}&(6r^3+2r^2-2r+4)C^2-(6r^3+12r^2+6r+6)C-2r^3-r^2+r+2,\\
g_3={}&(6-6r^2)C^2+(-10r^3+10r)C+2r^3+4r^2+3r+1.
\end{aligned}
\]

Beide müssten null sein. Ihre Resultante ist modulo \(\Phi_5\)

\[
 R_* = 20(7r^3+7r^2+1).
\]

Die folgende vollständig explizite Identität macht den Widerspruch überprüfbar. Setze

\[
\begin{aligned}
u_1&=-168r^3+264r^2+96r+48,&
u_0&=552r^3+224r^2+276r+328,\\
v_1&=400r^3+160r^2+200r+240,&
v_0&=-188r^3-176r^2-164r-352.
\end{aligned}
\]

Dann gilt

\[
 (u_1C+u_0)g_2+(v_1C+v_0)g_3\equiv R_*\pmod{\Phi_5(r)},
\]

und zugleich

\[
 R_*\frac{7r^3+7r^2+6}{1100}\equiv1\pmod{\Phi_5(r)}.
\]

Ein gemeinsames Verschwinden von \(g_2,g_3\) würde daher \(1=0\) ergeben. Das Zertifikat gilt für jede primitive fünfte Einheitswurzel. Damit sind alle Fälle abgeschlossen und Satz R36 ist bewiesen. □

## 7. Unabhängige algebraische Gegenprüfungen

Drei parallele Agenten bearbeiteten Randabdeckung, Elimination und Audit getrennt. Der Hauptlauf las die Beweise, prüfte die Fallabdeckung und führte die endgültigen Programme selbst aus.

### 7.1 Ein anderer Weg über drei lineare Systeme

Der Audit-Agent verwendet für die primitiven Fälle ausschließlich die Produktgleichungen, nachdem \(h^5=1\) aus der Potenzrelation feststeht. Zusätzlich zur Zerlegung aus Abschnitt 5 gilt exakt

\[
 R_9=50b\{D(dh-1)+c(c+e)(d^4-1)\}.
\]

Für \(h=d^k\), \(k=1,2,3\), folgen \(c\ne0\) sowie mit \(C=c^2\), \(w=1+e/c\)

\[
 Cw=\alpha_kD,\qquad
 \alpha_k=\frac{d^{k+1}-1}{1-d^4}.
\]

Nach \(b^2=C+(d-1+D)/2\), \(e=(w-1)c\), \(w=\alpha_kD/C\) werden die drei Ausdrücke

\[
 R_3/(25bD),\quad R_7/(25bD),\quad CR_8/(50bcD)
\]

zu einem linearen System \(N_k(C,D,1)^t=0\). Alle genannten Nenner sind vorher als nichtnull bewiesen. Die exakt aus den Produktgleichungen erzeugten Matrizen haben Determinanten

\[
\begin{aligned}
 \det N_1&=-2(43d^3-14d-14),\\
 \det N_2&=6d(17d^2+26d+17),\\
 \det N_3&=-2(21d^2+13d+21)
\end{aligned}
\qquad\pmod{\Phi_5(d)}.
\]

Es sind sämtlich Einheiten; explizite Inverse sind im JSON-Zertifikat und im ausgeschriebenen Auditbeweis enthalten und wurden nachmultipliziert. Das lineare System würde jeweils \((C,D,1)=(0,0,0)\) erzwingen.

Für \(h=d^4\) ergibt \(R_9=0\) stattdessen \(c=0,e\ne0\). Zwei Produktgleichungen reduzieren sich auf

\[
 Q=-6B^2-2Bd^3-2Bd^2+3Bd-9B-d^3-2d^2+2d-4=0,
\]
\[
 L=2Bd-2B-d^3-2d^2-2=0,
\]

mit \(B=b^2\). Ihre Resultante in \(B\) ist modulo \(\Phi_5\) gleich \(2d^3+14d+14\), mit Inversem \(-(7d^3+d^2+7d)/110\). Dies gibt einen zweiten Abschluss dieses Falls. Eine im Hauptlauf separat gewählte Kombination aus Produktzeile 4 und 8 ergab die ebenfalls unabhängig bestätigte Resultante \(-34d^3+20d^2-23d+2\ne0\).

Der eigenständige Auditbericht schließt seinen Zweig \(e=-c\) mittels des früheren elementaren R34/R35-Stabilisatorsatzes. **Der hier vorgelegte Gesamtbeweis braucht diese Abhängigkeit nicht:** Abschnitt 5 ersetzt sie durch die explizite Vierträgerrelation. Ebenso sind die im Einzelgutachten zunächst noch offenen Ränder durch Abschnitt 4 dieses Gesamtberichts abgeschlossen.

### 7.2 Zweite Herleitung der Resultante

Der Theorie-Agent erzeugte die antireziproken Koeffizienten unabhängig neu. Seine beiden Quadriken sind \((r^3-1)g_2\) und \((r^3-1)g_3\). Ihre Resultante reduziert sich auf

\[
 -100(13r^2+19r+13),
\]

mit exakter Norm \(302500000000\) nach \(\mathbb Q\). Die Norm von \(R_*\) ist \(484000000\); wegen \(\operatorname{Norm}(r^3-1)=5\) unterscheiden sich die Normen um \(5^4=625\), wie für zwei quadratische Polynome erforderlich. Auch die multiplikative Identität zwischen beiden Resultanten wurde exakt geprüft. Diese Gegenprüfung ist kein Modellkonsens als Beweis, sondern eine zweite nachvollziehbare Polynomrechnung.

## 8. Folgerung für die verlangte Saturation

Abschnitt 3 beweist die Äquivalenz zwischen Punkten von \(V(I)\) mit \(s\ne0\) und dem verlangten offenen Formenort. Abschnitte 4–6 beweisen dessen Leerheit über der algebraischen Abschließung.

Damit hat das Ideal \((I,1-zs)\subset\mathbb Q[b,c,d,e,h,z]\) keinen geometrischen Punkt. Wäre es echt, besäße es nach dem schwachen Nullstellensatz einen Punkt über einer endlichen Erweiterung von \(\mathbb Q\), also über \(\overline{\mathbb Q}\); Widerspruch. Folglich

\[
 (I,1-zs)=(1),\qquad \boxed{I:s^\infty=(1).}
\]

Die zweite Aussage folgt auch unmittelbar durch die Identifikation des ersten Quotienten mit der Lokalisierung \((\mathbb Q[b,c,d,e,h]/I)_s\). Dies ist ein gewöhnlicher kommutativ-algebraischer Schluss; es wird kein Hodge- oder Chow-Lemma eingesetzt. Der genaue globale Exponent \(N\) mit \(s^N\in I\) und eine einzige globale Bézoutdarstellung für alle ursprünglichen Generatoren wurden nicht berechnet. Die angegebene Saturation ist trotzdem durch den vollständigen Beweis bestimmt.

## 9. Tatsächlich ausgeführte Prüfungen

Alle beweistragenden Rechnungen erfolgten mit exakter rationaler Polynom- oder Quotientenringarithmetik in Python/SymPy 1.14.0. Es wurden keine numerischen Näherungen und keine erfolglosen endlichen Zyklensuchen als Beweis verwendet.

| Programm im Reproduktionspaket | Tatsächliches Ergebnis | Zweck |
|---|---:|---|
| `agent_theory/verify_boundary_patch.py` | 25 Assertions, Exitcode 0 | Randabdeckung, Zeilenidentitäten, zwei kleine Gröbnerbasen |
| `agent_elimination/e_minus_c_certificate.py` | 13 Assertions, Exitcode 0 | direkter Abschluss des Spiegelzweigs ohne früheren Symmetriesatz |
| `agent_elimination/primitive_fifth_certificate.py` | 30 Assertions, Exitcode 0 | Antikoeffizienten, Rekonstruktion, Resultante, explizite Bézoutidentität und Inverses |
| `agent_audit/audit_chart.py` | 127 Assertions, Exitcode 0 | Eingabeäquivalenz, alle offenen Faktoren, drei lineare Zertifikate, alternative Resultanten |
| `agent_theory/verify_primitive_fifth_audit.py` | 20 Assertions, Exitcode 0 | unabhängige antireziproke Rechnung und Vergleich beider Zertifikate |
| `agent_theory/verify_next_chart_scope.py` | alle enthaltenen exakten Assertions bestanden, Exitcode 0 | Reichweite der nächsten Normalform und notwendige Randbedingungen |
| `prepare_next_test.py` | 24 Assertions, Exitcode 0 | nur Vorbereitung des nächsten vierzehn-Gleichungen-Systems |

Die Prüfzahlen zählen auch sich überschneidende Identitäten; sie sind keine Anzahl unabhängiger Beweise. Die Hauptbeweise enthalten zusätzlich logische Schritte, insbesondere Rangargumente, Nichtnullbedingungen und die vollständige Fallabdeckung. Diese wurden textuell gegengeprüft. Eine Lean-/Coq-Formalisierung oder externe Begutachtung fand nicht statt.

Ein anfänglicher technischer Assertionsfehler im Audit beruhte auf Koeffizientenextraktion aus einem nicht expandierten Ausdruck; explizites Expandieren korrigierte die Prüfung. Keine im endgültigen Beweis verwendete mathematische Formel musste dafür geändert werden. Explorative Rechnungen sind nicht Grundlage des Ausschlusses. Die im Reproduktionspaket benannten endgültigen Programme und Zertifikate sind maßgeblich.

## 10. Geprüfte Primärquellen und Abgrenzung

**Bekanntes Resultat:** The Stacks Project, [Theorem 10.34.1, Tag 00FV, Hilbert Nullstellensatz](https://stacks.math.columbia.edu/tag/00FV), am 5. Dezember 2026 geöffnet und geprüft. Verwendet ausschließlich für den Schluss von geometrischer Leerheit auf das Einheitsideal im endlich erzeugten \(\mathbb Q\)-Algebra-Kontext.

**Geprüfte Vergleichsquelle:** Maciej Ulas, [Construction of diagonal quintic threefolds with infinitely many rational points, arXiv:2401.17369v1](https://arxiv.org/pdf/2401.17369), §3, PDF-Seiten 3–4, am 5. Dezember 2026 gelesen. Dort wird derselbe eingeschränkte Formenansatz ohne unsere zusätzliche Produktbedingung behandelt. Bestimmte quadratische Eliminantenfaktoren werden wegen rationaler Parameter verworfen; Lösungen über algebraischen Erweiterungen werden ausdrücklich erwähnt. Diese Rationalitätsargumente werden hier nicht auf komplexe Parameter übertragen. Der vorliegende Ausschluss folgt aus den vollständig ausgeschriebenen eigenen Identitäten.

**Eigenes überprüftes Ergebnis:** Satz R36 und die Saturationsfolgerung dieses Berichts, begrenzt auf die genannten Formen- und Rangvoraussetzungen. Keine Behauptung, dass das Resultat in der Literatur neu ist.

**Unverändert offen:** Existenz des allgemeinen vollen Fünfträgerorts, die übrigen allgemeinen Rangpatches, der Quotienten-Chow- und Galoisabstieg sowie die allgemeine rationale Hodge-Vermutung. Auch die frühere, im Protokoll so bezeichnete Algebraizitätsfrage zu `v11` ist hier nicht entschieden. Aus einem Ausschluss eines speziellen Konikenansatzes folgt weder ein Beweis noch ein Gegenbeispiel zur Hodge-Vermutung.

## 11. Vorbereitete Alternative; nicht der kanonische Folgetest

Der erledigte Spiegelansatz wird nicht nochmals untersucht. Die während der Gegenprüfung vorbereitete Alternative erweitert ihn auf drei **beliebige linear abhängige** Koordinatenquadriken:

\[
\begin{aligned}
 f_0&=xy,\\
 f_1&=x^2+bxy+y^2, & f_2&=x^2+axy+y^2,\\
 f_3&=x^2+cxy+dy^2, & f_4&=x^2+exy+hy^2.
\end{aligned}
\]

Diese Normalform deckt den Dreier-Pencil-Unterfall unter der Zehn-Wurzel-Voraussetzung ab: Nach Normierung von \(f_0\) auf \(xy\) ist \(f_2=\alpha f_1+\beta f_0\) mit \(\alpha\beta\ne0\). Disjunktheit zu \(xy\) macht beide äußeren Koeffizienten von \(f_1\) nichtnull. Ein diagonaler Variablenwechsel und Skalierungen normieren sie bei \(f_1,f_2\) auf eins. Die übrigen Formen sind ebenfalls monisierbar. Alle Formskalierungen erhalten Potenzrang, vollen Relationsträger und Produktmitgliedschaft.

Es gilt \(a\ne b\). Der Teil \(a+b=0\) ist gerade der jetzt ausgeschlossene R36-Fall. Als **möglicher zusätzlicher Rechentest** wurde daher vorbereitet:

> Bestimme über \(\mathbb Q\) die Saturation der vierzehn Gleichungen aus `next_test_system.json` des R36-Pakets für diesen Sechsparameteransatz auf dem Patch
> \[
> (a+b)(d-1)\Delta_6\ne0,\qquad
> \Delta_6=25(a-b)[d-1+2c^2-2c(a+b)+2ab],
> \]
Liefere entweder einen vollständigen Leerheitsbeweis mit exakten Zertifikaten oder einen exakt überprüften zulässigen Punkt beziehungsweise eine Komponente.

Die vierzehn Gleichungen entstehen wieder aus den Pivotzeilen 0,1,2 und den Restzeilen 3,4,6,7,8,9,10. `prepare_next_test.py` erzeugt sie samt voller offener Faktorenliste. Es hat die Determinante, die mittlere Rekonstruktion und alle Zeilengleichungen exakt geprüft. **Dieses neue System ist nur vorbereitet; seine Saturation oder Existenz wurde in R36 nicht entschieden.**

Der Rand \(\Delta_6=0\) wird ausdrücklich nicht durch diesen Test erfasst. Dort liefern volle Relation und Produktbedingung lediglich die bereits exakt überprüften notwendigen Bedingungen \(c+e=a+b\) und \(h=d\). Anders als in R36 folgt bei \(a+b\ne0\) nicht \(e=-c\); der alte Randabschluss darf nicht übertragen werden. Der allgemeine Ort, auf dem jede Dreierauswahl der fünf Formen linear unabhängig ist, bleibt ebenfalls außerhalb dieses nächsten Tests.

Diese Erweiterung ist begründet: Sie entfernt eine bisher feste Gleichung zwischen den drei Pencilformen und deckt damit einen größeren geometrisch definierten Unterfall ab. Die letzten Läufe besitzen mit dem R35-Residualkubikbefund und dem vorliegenden vollständigen Ausschluss neuen mathematischen Inhalt; die Regel für drei inhaltsleere Läufe ist nicht ausgelöst.

## 12. Reproduktion

Das Paket enthält die R35-Eingabe, die endgültigen Programme, erzeugte JSON-Zertifikate, die voneinander unabhängig verfassten Einzelbeweise, diesen Gesamtbericht, den vorbereiteten nächsten Test und ein Dateihash-Verzeichnis. `run_checks.py` führt ausschließlich die aufgeführten lokalen exakten Prüfprogramme aus und speichert ihre tatsächlichen Ausgaben.

Einzelgutachten enthalten teilweise ihren damaligen engeren Zwischenstand; für die endgültige Randabdeckung und die Beseitigung der R34-Abhängigkeit ist dieser Gesamtbericht maßgeblich; der kanonische nächste Test steht im R37-Gesamtbericht. Eine begrenzte Vorrechnung wird dort nicht nachträglich als allgemeiner Beweis umgedeutet.

Dieser Bericht erfindet keine noch nicht erfolgte Speicherbestätigung.
