# R31-M — Randklassifikation und Abschluss der Koniken mit Permutationssymmetrie

**Stand: 5. Dezember 2026.** Abgeschlossene Forschungsiteration nach R30-M. Die neuen Aussagen sind exakte interne Herleitungen mit unabhängigen algebraischen Gegenrechnungen. Keine externe Begutachtung, keine formale Beweisassistentenprüfung und kein Anspruch auf wissenschaftliche Priorität.

## 1. Ergebnis und genaue Reichweite

Der in R30 offengebliebene Rand \(a_1=0,\ a_2a_3\neq0\) ist vollständig klassifiziert. Eine glatte Konik dieses Randansatzes existiert genau dann, wenn \(\zeta=\eta^5\) die Gleichung

\[
\boxed{180249344\zeta^4-88422411088\zeta^3
+3246872530979\zeta^2-11502201690\zeta+360855=0}
\]

erfüllt. Das Polynom besitzt vier verschiedene, von 0 und 1 verschiedene Nullstellen. Damit gibt es **genau zwanzig verschiedene komplexe Quintikparameter \(\eta\)** mit solchen Randkoniken. Das ist keine Anzahl ursprünglicher projektiver Koniken. Die entsprechenden Familien sind vertikal: Über einer nichtkonstanten Basis \(\eta(s)\) existiert in diesem Rand keine Konik.

Zusätzlich ist der außerhalb der bisherigen Ebenennormierung liegende projektive Chart vollständig behandelt. Dort bleiben über nichtkonstanter Basis ausschließlich die bereits durch R24 behandelten Koniken in Ebenen durch isolierte Randgeraden.

Die vollständige Klassifikation der invariant aufgespannten Ebenen schließt damit alle glatten Koniken ab, die unter einer Doppeltransposition invariant sind. Zwei kurze zusätzliche Argumente behandeln Dreier- und Fünferzyklen. Unter den ausdrücklich übernommenen früheren Chow-Sätzen ergibt sich schließlich:

> Der rationale Spann der Quotientenklassen aller glatten Koniken mit nichttrivialem \(S_5\)-Permutationsstabilisator, einschließlich ihrer erlaubten Phasenbilder, besitzt über dem tatsächlich verwendeten Grundkörper keine nichtverschwindenden Galoisinvarianten.

Die allgemeine rationale Hodge-Vermutung, die Algebraizität der früher betrachteten Klasse \(v_{11}\) und die entsprechende Frage für allgemeine Koniken bleiben offen. Die früheren Hodge-Periodenbehauptungen werden hier nicht erneut zertifiziert und werden für die neuen algebraischen Rechnungen nicht benötigt.

## 2. Gemeinsame geometrische Definitionen

Sei

\[
Y_\eta:\quad \sum_{i=1}^{5}z_i^5-5\eta\prod_{i=1}^{5}z_i=0
\subset\mathbf P^4.
\]

Für den Abstieg verwenden wir wie zuvor

\[
K=\mathbf C(s),\qquad \eta(s)=\frac{ks^5-1}{5s^6},
\qquad k\in\mathbf C^\times,
\]

und einen algebraischen Abschluss \(F=\overline K\). Diese rationale Funktion ist nichtkonstant. Sei \(U\) das offene Stück von \(Y_{\eta(s)}\), auf dem alle fünf Koordinaten nichtnull sind. Der endliche Phasenquotient ist

\[
\pi:U\longrightarrow N,\qquad
y_i=\frac{s z_i^5}{\prod_jz_j},
\]

\[
N=\left\{\sum y_i=k-s^{-5},\quad\prod y_i=s^5\right\}.
\]

Die Phasengruppe ist \(H\simeq(\mu_5)^3\); \(\pi\) ist \(H\)-invariant und permutationsäquivariant. Alle Chowgruppen haben rationale Koeffizienten.

Die vorliegenden neuen Koeffizientenrechnungen sind unabhängig von der Interpretation als Chowklassen. Erst die Aussagen zum Zyklusspann verwenden R24 und den R30-Abschluss einschließlich seiner R28-/R29-Abhängigkeiten.

## 3. Vollständige Klassifikation des affinen Randes

### 3.1 Originalgleichungen und zulässige Normierung

Der ursprüngliche Walcher-Ansatz lautet

\[
z_5=-a_1(z_1+z_2)-a_2(z_3+z_4),\qquad
z_1-z_2=-a_3(z_3-z_4).
\]

Setze \(a_1=0\), \(a_2a_3\neq0\), und schreibe

\[
S=z_1+z_2,\quad T=z_3+z_4,\quad Z=z_3-z_4,\quad
r=a_3^2,\quad \alpha=a_2^5,\quad \tau=\eta a_2.
\]

Die sechs Koeffizienten des Restes entstehen aus

\[
\begin{aligned}
\mathcal F_\partial={}&S^5+10rS^3Z^2+5r^2SZ^4
 +(1-16\alpha)T^5+10T^3Z^2+5TZ^4\\
&+5\tau T(S^2-rZ^2)(T^2-Z^2)
\end{aligned}
\]

durch Division durch \(Z^2+uS^2+vST+wT^2\). Diese Formel wurde direkt mit den ursprünglichen fünf Koordinaten überprüft, nicht nur aus einem früheren Eliminationssystem übernommen.

Für einen besonders kleinen Eliminationsweg setze

\[
S=a_3X,\quad \lambda=a_3^5,\quad
\beta=\eta a_2a_3^2,\quad
\chi=a_3^2u,\quad h=a_3v.
\]

Dann sind

\[
Q=Z^2+\chi X^2+hXT+wT^2,\qquad
\eta^5=\frac{\beta^5}{\lambda^2\alpha},
\]

und sechzehnmal die restringierte Quintik ist

\[
\begin{aligned}
\mathcal F={}&\lambda(X^5+10X^3Z^2+5XZ^4)
 +(1-16\alpha)T^5+10T^3Z^2+5TZ^4\\
&+5\beta T(X^2-Z^2)(T^2-Z^2).
\end{aligned}
\]

Glattheit ist äquivalent zu \(4\chi w-h^2\neq0\). Der höchste Koeffizient erzwingt

\[
\chi^2-2\chi+\frac15=0,\qquad
\chi=1\pm\frac2{\sqrt5}.
\]

Insbesondere sind \(\chi,\chi-1,15\chi-1\) nichtnull. Setze \(m=\lambda h\) und \(D=\lambda^2\). Stets gilt \(D\neq0\). Wenn \(m=0\), folgt \(h=0\), und der nächste Koeffizient erzwingt \(w=0\); die Konik wäre singulär. Daher gilt im glatten Fall auch \(m\neq0\).

### 3.2 Zwei lineare Gleichungen statt einer großen Gröbnerrechnung

Definiere im quadratischen Konstantenkörper

\[
\begin{aligned}
b&=-\frac{10(\chi-1)m+10\chi-1}{15\chi-1},\\
B_0&=(2\chi+1)b+2\chi,\\
d&=-\frac{m(m+B_0)}{2(\chi-1)},\\
H_0&=(\chi+1)b-2\chi,\\
A_0&=(b+1)m^2+(2m+B_0)d,\\
e&=m(b-2),\\
C_0&=2m(b+1)d+d^2.
\end{aligned}
\]

Die ersten beiden mittleren Koeffizienten geben \(\beta=b\) und \(Dw=d\). Die letzten beiden mittleren Gleichungen sind genau

\[
H_0D+A_0=0,\qquad eD+C_0=0.
\]

Eine freie Sonderfaser in \(D\) ist ausgeschlossen: Aus \(e=0\) folgt wegen \(m\neq0\), dass \(b=2\). Dann ist \(H_0=2\). Die beiden Koeffizienten von \(D\) können also niemals gleichzeitig verschwinden.

Die eliminierte Bedingung faktorisiert exakt modulo \(\chi^2-2\chi+1/5\):

\[
\begin{aligned}
H_0C_0-eA_0
={}&-\frac{5m^2}{1024}\frac{180\chi-341}{2}\\
&\cdot(8m-9\chi+1)
\left(640m^2+20(41\chi+1)m+19-185\chi\right).
\end{aligned}
\]

Der konstante Faktor \(180\chi-341\) ist für beide \(\chi\)-Werte nichtnull. Der lineare Faktor rekonstruiert

\[
m=\frac{9\chi-1}{8},\quad
D=-\frac{65\chi-7}{2048},\quad
w=-2(3\chi-1).
\]

Dort gilt \(4\chi Dw-m^2=0\), also ist die Konik singulär.

Es bleibt exakt die quadratische Gleichung

\[
640m^2+20(41\chi+1)m+19-185\chi=0.
\]

Für beide \(\chi\)-Werte ist sie separabel. In den beiden endlichen Quotientenalgebren sind \(m,H_0,D,\alpha,\beta\) und \(4\chi Dw-m^2\) Einheiten. Diese Aussagen wurden jeweils durch exakte Polynom-ggT und nichtverschwindende Resultanten geprüft; die Werte sind im Zertifikat enthalten. Die Rekonstruktion lautet

\[
D=-A_0/H_0,\qquad w=d/D,\qquad
\alpha=\frac{5(b+1)w^2+(5b-10)w+1}{16}.
\]

Sämtliche sechs ursprünglichen Restkoeffizienten verschwinden bei dieser Rekonstruktion.

### 3.3 Genau vier Werte von \(\eta^5\), mit bewiesener Existenz

Für \(\chi=1\pm2/\sqrt5\) erfüllen die jeweiligen zwei Werte \(\zeta=\eta^5\) genau

\[
\zeta^2+\frac{-1985771\pm743319\sqrt5}{8096}\zeta
+\frac{6885\pm2511\sqrt5}{89056}=0.
\]

Das Produkt beider Polynome ist das in §1 angegebene rationale Quartikpolynom, geteilt durch \(180249344\). Der exakte ggT mit seiner Ableitung sowie mit \(\zeta(\zeta-1)\) ist jeweils 1. Alle vier Werte sind daher verschieden, nichtnull und ungleich 1.

Es handelt sich um tatsächliche Lösungen, nicht nur notwendige Kandidaten. Für eine rekonstruierte Lösung wähle \(a_3^{10}=D\), setze \(\lambda=a_3^5\), \(h=m/\lambda\), und wähle irgendeine fünfte Wurzel \(\eta\) von \(b^5/(D\alpha)\). Dann setze

\[
a_2=\frac{b}{\eta a_3^2},\qquad
u=\frac{\chi}{a_3^2},\qquad v=\frac h{a_3}.
\]

Es gilt \(a_2^5=\alpha\). Die geprüften Restidentitäten zeigen \(\mathcal F_\partial=Q\cdot C\) für einen kubischen Quotienten; die geprüfte Determinante garantiert Glattheit. Damit treten genau zwanzig verschiedene \(\eta\)-Werte auf.

Die unabhängige Gegenrechnung verwendet stattdessen \(c=ru,\ \rho=r\tau,\ R=r^5\). Sie erhält zwei lineare Gleichungen in \(R\) mit der Resultante

\[
-\frac{47c-5}{4}
(16\rho+5c+1)^2(8\rho+5c+1)
\left(128\rho^2+(368-160c)\rho+9-15c\right)
\]

modulo \(5c^2-10c+1\), behandelt deren Sonderfälle und gelangt zu genau demselben Quartikpolynom. Ihre zwanzig glatten normalisierten Tupel sind nicht als Anzahl ursprünglicher projektiver Koniken zu lesen; insbesondere enthält \(r=a_3^2\) das Vorzeichen von \(a_3\) nicht.

Durch Vertauschung der beiden Koordinatenpaare ist \(a_2=0,\ a_1a_3\neq0\) ebenfalls erledigt. Über dem nichtkonstanten \(\eta(s)\) kann kein solcher Parameter konstant sein; der gesamte Rand trägt daher keine generische Konik.

## 4. Der zusätzliche projektive Ebenenchart

### 4.1 Warum ein weiterer Chart nötig war

Für die Doppeltransposition \(\sigma=(12)(34)\) setze

\[
S=z_1+z_2,\quad T=z_3+z_4,\quad
D_1=z_1-z_2,\quad E=z_3-z_4,\quad W=z_5.
\]

Im Ebenentyp mit zwei geraden und einer ungeraden Eigenrichtung hat die allgemeine Ebene Gleichungen

\[
aS+bT+c_5W=0,\qquad dD_1+eE=0.
\]

Der bisherige Walcher-Ansatz normierte \(c_5=d=1\). Der Chart \(c_5=0\) war deshalb tatsächlich zusätzlich zu behandeln.

Wenn \(d=0\) oder \(e=0\), ist die Ebene punktweise durch eine ungerade Transposition fixiert; ihre Kurvenklassen sind null. Andernfalls darf man nach Paarvertauschung

\[
S=-aT,\qquad D_1=-cE,\qquad r=c^2\neq0
\]

schreiben. Der Koeffizient \(a\) darf zunächst null sein.

### 4.2 Exakte Rechnung und alle Divisionen

Die Originalkoordinaten

\[
\left(\frac{-aT-cE}{2},\frac{-aT+cE}{2},
\frac{T+E}{2},\frac{T-E}{2},W\right)
\]

liefern

\[
\begin{aligned}
\mathcal G={}&(1-a^5)T^5+10(1-a^3r)T^3E^2
 +5(1-ar^2)TE^4+16W^5\\
&-5\eta W(a^2T^2-rE^2)(T^2-E^2).
\end{aligned}
\]

Jede glatte invariante Konik hat die Form \(Q=E^2+uT^2+vTW+wW^2\). Ein ungerades Eigenpolynom wäre \(E\) mal einer linearen Form, also reduzibel. Ein gerades Polynom ohne \(E^2\)-Term wäre eine binäre Quadrik und ebenfalls geometrisch reduzibel. Die Normierung verliert daher keine glatte invariante Konik.

Der höchste Restkoeffizient ergibt

\[
\eta r w^2=\frac{16}{5},
\]

also \(\eta r w\neq0\) vor jeder entsprechenden Division. Setze

\[
A=a^2/r,\qquad B=ar^2,\qquad z=w^5.
\]

Die nächsten Koeffizienten rekonstruieren

\[
v=-\frac5{32}(B-1)w^3,\qquad
u=-\frac{A+1}{2}+\frac{75}{2048}(B-1)^2z,
\]

und erzwingen

\[
125(B-1)^3z=2048((3B-1)A+B-3).
\]

**Fall \(B=1\).** Es folgt \(A=1\), also \(r=a^2,\ a^5=1,\ c=\pm a\). Die Ebene enthält die isolierte Randgerade

\[
z_1+a z_3=z_2+a z_4=z_5=0
\]

oder die Version mit vertauschtem \(z_3,z_4\). Die Phase
\(\operatorname{diag}(a^{-1},a^{-1},1,1,a^2)\in H\) macht daraus die Standardgerade. Alle hier generisch vorhandenen Koniken sind daher durch R24 behandelt. Direkt sind \(u=-1,v=0\) und \(w^2=16/(5\eta a^2)\); das ist das bekannte I0-Paar.

**Fall \(B\neq1\).** Nach Auflösung für \(z\) bleiben

\[
\begin{aligned}
H_0={}&(71B^2+26B-1)A^2
-6(B^2+30B+1)A-B^2+26B+71,\\
H_1={}&(31B^2-14B-1)A^2
+(34B^2-100B+34)A-B^2-14B+31.
\end{aligned}
\]

Die vollständige Resultante ist

\[
\boxed{\operatorname{Res}_A(H_0,H_1)
=-102400(B-1)^4(B+1)^2(B^2-18B+1).}
\]

Damit sind nur \(B=-1,\ 9\pm4\sqrt5\) möglich. Die beiden führenden \(A\)-Koeffizienten haben ggT 1: Ihre Differenz ist \(40B(B+1)\), aber an \(B=0\) sind beide \(-1\), an \(B=-1\) beide 44. Keine freie \(A\)-Faser wird übersehen. Es bleiben höchstens sechs notwendige \((A,B,z)\)-Tupel, ohne Behauptung, dass alle glatt realisiert werden.

Insbesondere ist \(B\neq0\), also jetzt auch \(aA\neq0\). Aus

\[
a^5=A^2B,\quad r^5=B^2/A,\quad w^5=z,\quad
\eta^5=\left(\frac{16}{5}\right)^5\frac{A}{B^2z^2}
\]

folgt, dass sämtliche Parameter konstant sind. Es gibt keinen weiteren horizontalen Ast.

Eine unabhängige Gegenrechnung mit dem affinen Rest bei \(T=1\) überprüft dieselbe Resultante, alle Rekonstruktionen und die Leitkoeffizienten-Ausnahmefälle. Zusammen mit der homogenen Rechnung wird kein Punkt des parametrisierten Koniks entfernt: \(T=1\) dient dort nur zum Vergleichen der Koeffizienten eines homogenen Polynoms.

## 5. Vollständigkeit für Doppeltranspositionen

Eine glatte Konik spannt eine eindeutige projektive Ebene auf. Ist die Konik unter \(\sigma\) invariant, so auch diese Ebene. Im Umgebungsvektorraum haben die Eigenräume von \(\sigma\) Dimensionen \(3\) und \(2\). Die möglichen Eigenraumdimensionen des dreidimensionalen Ebenenvektorraums sind genau:

| Typ | Vollständige Behandlung |
|---|---|
| \((3,0)\) | Ebene punktweise durch \((12)\) fixiert; jede Quotientenklasse ist null. |
| \((1,2)\) | Enthält \(\mathbf P(V^-)=\{S=T=W=0\}\), eine isolierte Randgerade; R24 erfasst ausdrücklich alle glatten Koniken solcher Ebenen. |
| \((2,1)\), \(c_5de\neq0\) | R30 für \(a_1a_2a_3\neq0\), §3 für genau ein verschwindendes \(a_i\), leeres Torusstück bei \(a_1=a_2=0\). |
| \((2,1)\), \(d=0\) oder \(e=0\) | Punktweise ungerade Symmetrie. |
| \((2,1)\), \(c_5=0,\ de\neq0\) | Vollständiger neuer §4. |

Die Diagonalisierbarkeit in Charakteristik null und die eindeutige aufspannende Ebene machen diese Fallaufteilung erschöpfend. R30 hat bereits sämtliche glatten Konikcharts innerhalb seiner offenen Ebenennormierung behandelt, auch \(b_2=0\) und singuläre Rekonstruktionsmatrizen.

Somit gilt für den rationalen Spann der Klassen glatter \((12)(34)\)-invarianter Koniken derselbe verschwindende Galoisinvariantenbefund wie in R30. Durch Permutation gilt dies für jede Doppeltransposition. Die Aussage verwendet ausdrücklich die früheren Sätze R24, R28, R29 und R30 und ist keine erneute vollständige Prüfung aller ihrer Beweise.

## 6. Erweiterung auf jeden nichttrivialen Permutationsstabilisator

### 6.1 Ungerade Permutationen

Jede ungerade Koordinatenpermutation wirkt mit \(-1\) auf \(\mathrm{CH}_1(N_F)_{\mathbf Q}\). Der bereits benutzte Beweis ist kurz: Vergisst man zwei Koordinaten, ist \(N\to\mathbf G_m^3\) endlich frei vom Grad zwei; die beiden vergessenen Koordinaten sind die Wurzeln eines monischen quadratischen Polynoms mit invertierbarem konstantem Term. Push-pull ist \(1+\sigma\), auch an der Verzweigung mit den richtigen Längen. Da \(\mathrm{CH}_1(\mathbf G_m^3)=0\), ist \(1+\sigma=0\). Transpositionen erzeugen die Vorzeichenwirkung der gesamten Permutationsgruppe.

Ist eine Konik durch eine ungerade Permutation stabilisiert, ist ihre Quotientenklasse somit ihr eigenes Negatives und über \(\mathbf Q\) null.

### 6.2 Dreierzyklen

Sei \(\sigma=(123)\). Wirkt \(\sigma\) auf der Konik trivial, liegt ihre aufspannende Ebene im dreidimensionalen festen Eigenraum \(z_1=z_2=z_3\); eine ungerade Transposition fixiert sie punktweise.

Andernfalls wirkt \(\sigma\) auf der glatten Konik \(\mathbf P^1\) als Automorphismus der Ordnung drei. Die Darstellung auf \(\mathcal O(2)\) hat drei verschiedene Eigencharaktere, wie die Monome \(x^2,xy,y^2\) einer diagonalisierten \(\mathbf P^1\)-Wirkung zeigen. Der Umgebungsraum hat Eigenraumdimensionen \(3,1,1\). Die Ebene muss daher aus je einer Eigenrichtung bestehen.

Mit \(\omega^2+\omega+1=0\) besitzt sie die Koordinaten

\[
\begin{aligned}
z_1&=at+u+v,&z_2&=at+\omega u+\omega^2v,\\
z_3&=at+\omega^2u+\omega v,&z_4&=bt,\qquad z_5=ct,
\end{aligned}
\]

wobei \((a,b,c)\neq0\). Die ungerade Transposition \((23)\) vertauscht genau \(u,v\). Die drei möglichen quadratischen Eigenräume sind

\[
\langle t^2,uv\rangle,\qquad
\langle tu,v^2\rangle,\qquad
\langle tv,u^2\rangle.
\]

Im ersten Fall ist die Konik bereits unter \((23)\) invariant und ihre Klasse null. Im zweiten Fall hat eine glatte Konik die Gleichung
\(\alpha tu+\beta v^2\) mit \(\alpha\beta\neq0\). Ihr ungerader Partner
\(\alpha tv+\beta u^2\) ist eine verschiedene irreduzible Konik. Beide teilen das restringierte Quintikpolynom, ihr Produkt besitzt trivialen Charakter, und der verbleibende lineare Faktor müsste ein Vielfaches von \(t\) sein.

Das ist unmöglich, denn die direkte Originalkoordinatenrechnung gibt

\[
\left.\left(\sum z_i^5-5\eta\prod z_i\right)\right|_{t=0}
=15uv(u^3+v^3)\neq0.
\]

Der dritte Eigenraum wird durch \(u\leftrightarrow v\) auf den zweiten zurückgeführt. Somit liefert auch jede unter einem Dreierzyklus invariante glatte Konik individuell die Nullklasse. Es wurden keine zusätzlichen Nichtnullbedingungen an \(a,b,c\) vorausgesetzt.

### 6.3 Fünferzyklen

Ein Automorphismus der Ordnung fünf von \(\mathbf P^1\) besitzt geometrische Fixpunkte. Ein auf einer Konik trivial wirkender Fünferzyklus ist schon wegen der eindimensionalen Umgebungs-Eigenräume unmöglich. Jeder Fixpunkt einer invarianten Konik wäre daher einer der fünf Eigenpunkte

\[
(1,\rho,\rho^2,\rho^3,\rho^4),\qquad \rho^5=1.
\]

Die Quintikgleichung hat dort den Wert \(5-5\eta\). Solche Punkte liegen nur bei \(\eta=1\) auf \(Y_\eta\), also niemals über unserer nichtkonstanten generischen Basis. Es existiert dort keine glatte Konik mit Fünferzyklus-Symmetrie.

### 6.4 Gruppenabschluss und Galois-Mittelung

Ein nichttrivialer Permutationsstabilisator enthält entweder eine ungerade Permutation oder liegt in \(A_5\). Nach dem Satz von Cauchy enthält jede nichttriviale Untergruppe von \(A_5\) ein Element der Primordnung 2, 3 oder 5. Diese drei Fälle sind jetzt erledigt.

Sei \(W_{\mathrm{sym}}\subset\mathrm{CH}_1(N_F)_{\mathbf Q}\) der Spann aller
\(\pi_*[C\cap U]\), wobei \(C\) eine glatte Konik mit nichttrivialem \(S_5\)-Stabilisator oder ein \(H\)-Phasenbild einer solchen Konik ist. Dann gilt

\[
\boxed{W_{\mathrm{sym}}^{\operatorname{Gal}(F/K)}=0.}
\]

Der Schluss über Summen benötigt ein Argument: Alle Symmetrien sind über \(\mathbf C\) definiert, jede einzelne Konik über einer endlichen Erweiterung von \(K\). Ihr Galoisorbit ist endlich und bleibt im betreffenden Symmetriefall. Bei ungerader oder Dreierzyklus-Symmetrie ist jede Klasse null; bei Doppeltranspositionen ist die Orbitmittelung null nach dem zuvor geschlossenen Satz. Der Fünferzyklusfall ist leer.

Ein invariantes Element von \(W_{\mathrm{sym}}\) ist eine endliche rationale Linearkombination solcher Klassen. Die Vereinigung ihrer endlichen Orbits erzeugt einen Raum mit endlicher Galoiswirkung. Mittelung lässt das invariante Element unverändert, setzt aber jede Generatorklasse auf null. Damit ist das Element null. Unbekannte zusätzliche Chowrelationen oder eine unendliche Gesamtheit von Koniken verursachen keine Lücke. Phasenbilder haben wegen \(\pi\circ h=\pi\) dieselbe Klasse.

Nicht behauptet werden \(W_{\mathrm{sym}}=0\), eine Klassifikation aller Koniken oder eine entsprechende Aussage für beliebige gemischte Stabilisatoren in \(H\rtimes S_5\). Für eine über \(K\) definierte Klasse, deren geometrische Klasse in \(W_{\mathrm{sym}}\) liegt, folgt Verschwinden über \(K\) durch die frühere rationale Norm-/Injektivitätsbegründung. Der Transfer auf die ursprüngliche Dwork-Sextik benötigt zusätzlich die früheren Quotienten- und Lokalisierungssätze sowie \((k/6)^6\neq1\).

## 7. Tatsächlicher Prüfstand

Sechs unterschiedliche abschließende Prüfprogramme wurden in diesem Lauf auch durch den Hauptlauf ausgeführt; alle endeten mit Exitcode 0:

| Programm | Geprüfter Inhalt |
|---|---|
| boundary_elimination_verify.py | Originalkoordinaten, lineare Restgleichungen, Ausnahmefasern, singulärer Ast, beide quadratischen Zweige, alle Einheiten, exaktes Quartikpolynom und Rekonstruktion. |
| boundary_audit_verify.py | Unabhängige Koordinaten und Resultante; vollständige glatte Randklassifikation und dasselbe Quartikpolynom. |
| projective_boundary_verify.py | Homogene Originalrechnung, beide \(B\)-Fälle, vollständige Resultante, alle Leitkoeffizienten und Randgeraden. |
| projective_boundary_independent_verify.py | Unabhängige affine Koeffizientenrechnung und sämtliche relevanten projektiven Ausnahmefälle. |
| permutation_symmetry_verify.py | Dreierzyklus-Koordinaten und Eigenräume, ungerade Partner, nichtnull \(t=0\)-Rest, Fünferzyklus-Eigenpunkte. |
| original_coordinates_verify.py | Zusätzliche direkte Normierung beider neuer Charts aus den fünf Quintikkoordinaten. |

Die Gleichungen wurden exakt über \(\mathbf Q\), rationalen Funktionenkörpern oder \(\mathbf Q(\sqrt5)\) geprüft. Numerische Nullannahmen waren nicht nötig. Drei parallel arbeitende Agenten lieferten unabhängige algebraische Gegenrechnungen und Reichweitenprüfungen; sie gehören zur selben Modellfamilie und sind keine externe wissenschaftliche Begutachtung. Die geometrischen Darstellungs- und Chowargumente sind ausgeschriebene mathematische Beweise, keine formal maschinenverifizierten Sätze.

Die ersten Entwurfsprüfungen enthielten zwei korrigierte Darstellungsfehler: eine quadratische Reduktion musste nach einer Substitution erfolgen, und ein Skalarvorzeichen einer Restidentität wurde gegen das expandierte Original korrigiert. Nur die vollständigen abschließenden erfolgreichen Läufe werden als bestanden gezählt. Explorative Skripte gehören nicht zum Reproduktionspaket.

## 8. Genau nächster ununtersuchter Test

Die nächste Konikklasse besteht aus glatten Koniken, die auch nach keiner erlaubten Phase einen nichttrivialen \(S_5\)-Stabilisator besitzen. Eine weitere Normalisierung eines invariant aufgespannten Ebenencharts würde die abgeschlossene Symmetrieklasse wiederholen.

Als konkretes Anfangssystem ist ein offener Chart allgemeiner Koniken vorbereitet:

\[
\begin{aligned}
Q_1(X,Y)&=XY,\\
Q_2(X,Y)&=c(X-Y)(X-\ell Y),\\
Q_i(X,Y)&=A_iX^2+B_iXY+C_iY^2,\qquad i=3,4,5.
\end{aligned}
\]

Er entsteht aus zwei quadratfreien Koordinatenformen mit disjunkten Nullstellen durch \(\mathrm{PGL}_2\) und gemeinsame Skalierung. Nach geeigneter Wahl der dritten Form verlangen wir

\[
c\ell(\ell-1)(\ell A_3-C_3)\neq0.
\]

Der homogene Resultant der ersten beiden Formen ist \(c^2\ell\), der gewählte Rangminor ist \(c(\ell A_3-C_3)\). Es gibt deshalb keinen gemeinsamen Basispunkt, und die fünf Formen spannen den dreidimensionalen Raum der binären Quadriken. Ihr Bild ist eine glatte aufgespannte Konik.

Die Bedingung

\[
\sum_{i=1}^5Q_i^5-5\eta\prod_{i=1}^5Q_i\equiv0
\]

liefert durch Vergleich der elf Monome vom Gesamtgrad zehn in \(X,Y\) elf explizite Koeffizientengleichungen in zwölf Parametern einschließlich \(\eta\). Sie sind vollständig in next_general_conic_system.json enthalten. Das zugehörige Programm hat nur dieses Anfangssystem sowie Resultant und Rangminor geprüft: **Die Komponentenklassifikation und Entfernung der bereits erfassten Symmetrieorte sind nicht ausgeführt.**

Der nächste abgeschlossene Test soll im durch die angegebene offene Bedingung gesättigten Ideal eine über \(\eta\) dominante Komponente außerhalb der Vereinigung aller \(H\)-Phasenbilder der nichttrivialen Permutationsfixorte bestimmen oder diesen Rest exakt ausschließen. Modulare Rechnungen dürfen Kandidaten oder Zertifikate liefern; ein bloßer erfolgloser Scan genügt nicht. Bei einer tatsächlichen neuen Komponente bleibt der Chow-/Galoisabstieg über dem konkreten \(\eta(s)\) gesondert zu prüfen.

Tangentiale Koordinatenhyperflächen, gemeinsame Nullstellen ausgewählter Koordinatenformen und andere Normierungscharts liegen außerhalb dieses vorbereiteten offenen Systems. Ein Ausschluss darin wäre keine Klassifikation aller allgemeinen Koniken. Alternativ bleibt der frühere Deformationsansatz offen; für seine Anwendung auf \(v_{11}\) müsste zuerst die frühere exakte Hodge-Periodenbehauptung unabhängig überprüft werden.

## 9. Quellen, Abhängigkeiten und fortgeschriebener Stand

- Johannes Walcher, [On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic](https://arxiv.org/pdf/1201.6427), arXiv:1201.6427v1, §§3.4–3.6 und §4. Die Arbeit formuliert den Symmetrieansatz, bekannte I0-/I1-Familien und ausdrücklich die Unvollständigkeit der allgemeinen Komponentenklassifikation. Ihre numerischen Symmetriebeobachtungen werden nicht als Vollständigkeitssatz verwendet. Ihre Abel–Jacobi-Aussagen ersetzen keinen Chow-Abstieg.
- Eigene frühere Berichte R24, R28, R29 und R30: genau die in §§2, 5 und 6 benannten Chow-, Komponenten- und Basiswechselsätze. Die Aussagen des aktuellen R31-Berichts sind interne Folgerungen aus diesen Vorbefunden und den hier vollständig angegebenen neuen Rechnungen.
Historische nächste Schritte sind dem aktuellen R31-Abschluss nachgeordnet.

**Ergebnis für das Gesamtziel:** Die Koniksuche mit nichttrivialer Koordinaten-Permutationssymmetrie ist als Quelle eines nichtverschwindenden abgestiegenen Beitrags ausgeschöpft. Ein allgemeiner Hodge-Beweis, ein Gegenbeweis oder ein algebraischer Vertreter von \(v_{11}\) wurde nicht gefunden. Es wurden keine Zeitpläne geändert, keine neuen Automationen angelegt und keine Ergebnisse extern veröffentlicht.
