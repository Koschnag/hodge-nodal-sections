# Manuelle Fortsetzung von R05: exakter Ausschluss eines zweidimensionalen Betti-Raums

## Ergebnis

Wir verwenden die geometrisch markierte rationale Fermatklasse \(\alpha\) aus R05 und ihre tatsächliche Konifoldmonodromie \(T_0\alpha\) um \(\psi=1\). Konkret beginnt die bei null basierte Schleife \(\gamma_0\) entlang der reellen Strecke, läuft bis kurz vor eins, umkreist eins einmal in einem hinreichend kleinen Kreis und kehrt auf demselben Zugang zurück. Andere Singularitäten werden nicht umkreist. Ihre Orientierung ist wegen \(T_0^2=1\) für das Ergebnis unerheblich; ein anders monodromieveränderter Zugang ist dagegen nicht stillschweigend eingeschlossen. Die Abbildung \(w=\psi^6\) ist nahe \(\psi=1\) unverzweigt, sodass dieser Umlauf genau einen Umlauf um \(w=1\) erzeugt. Der Faktor \(\psi^2\) bleibt auf der geschlossenen Schleife unverändert.

Die gemeinsame Periodennormierung aus R05 lautet

\[
Q(\alpha,\omega_\psi)=cP_0(\psi),\qquad
Q(T_0\alpha,\omega_\psi)=cP_1(\psi),\qquad c\ne0,
\]

wobei \(P_1\) die analytische Fortsetzung von \(P_0\) entlang genau dieser geometrischen Schleife ist und

\[
P_0(\psi)=\psi^2\Phi(\psi^6),\qquad
\Phi(w)={}_5F_4\left(
\begin{matrix}\frac12,\frac12,\frac12,\frac12,\frac12\\
\frac23,\frac56,\frac76,\frac43
\end{matrix};w\right).
\]

**Satz.** Für jeden reellen Parameter \(0<\psi<1\) enthält

\[
\operatorname{span}_{\mathbf Q}(\alpha_\psi,(T_0\alpha)_\psi)
\]

keine nichtnull Hodgeklasse. Genauer gilt auf diesem ganzen Intervall

\[
\boxed{P_0P_1'-P_0'P_1>0.}
\]

Somit kann sogar keine nichtnull komplexe Linearkombination der beiden Perioden zugleich mit ihrer ersten Ableitung verschwinden. Dies ist ein neuer Ausschluss über den einzelnen Saatvektor aus R05 hinaus. Andere rationale Richtungen, andere Monodromiezugänge und nichtreelle Parameter werden nicht erfasst.

## 1. Die Reflexionsperiode als positive Faltung

Setze für \(x>0\)

\[
k_b(x)=e^{-(5/6-b)x}(1-e^{-x})^{b-1},
\qquad b\in\left\{\frac16,\frac13,\frac12,\frac23,\frac56\right\},
\]

und bezeichne Faltung auf der positiven Halbachse mit \(*\). Jeder Kern ist positiv und lokal integrierbar. Definiere

\[
\boxed{
D(\psi)=\frac1{18\pi^2}
\left(k_{1/6}*k_{1/3}*k_{1/2}*k_{2/3}*k_{5/6}\right)(-6\log\psi),
\quad0<\psi<1.
}
\tag{1}
\]

Dann lautet die exakte analytische Fortsetzungsformel

\[
\boxed{P_1(\psi)=P_0(\psi)-2D(\psi).}
\tag{2}
\]

Insbesondere gibt es in (2) keinen unbestimmten relativen Periodenfaktor.

### Herleitung aus dem Euler-Sprung

Die Euler-Darstellung von R05 verwendet vier unabhängige Beta-Variablen mit ersten Parametern \(1/2\) und zweiten Parametern

\[
(\beta_1,\beta_2,\beta_3,\beta_4)
=\left(\frac16,\frac13,\frac23,\frac56\right),
\qquad\sum_j\beta_j=2.
\]

Nach \(U_j=-\log T_j\) besitzt \(U_j\) die Dichte

\[
h_j(u)=\frac{e^{-u/2}(1-e^{-u})^{\beta_j-1}}
{B(1/2,\beta_j)},\qquad u>0.
\]

Für die Faltungsdichte \(h=h_1*h_2*h_3*h_4\) gilt daher

\[
\Phi(w)=\int_0^\infty h(u)(1-we^{-u})^{-1/2}\,du.
\tag{3}
\]

Die positive Normierungskonstante ist exakt

\[
C_0=\prod_{j=1}^4B(1/2,\beta_j)^{-1}
=\frac1{18\pi^2}.
\tag{4}
\]

Für \(s>0\) klein hat (3) am Schnitt \(w=e^s>1\) den Sprung

\[
\Phi(e^s+i0)-\Phi(e^s-i0)
=2iJ(s),
\]

\[
J(s)=\int_0^s h(u)(e^{s-u}-1)^{-1/2}\,du>0.
\tag{5}
\]

Die lokalen Exponenten am Konifold sind \(0,1,2,3,3/2\). Somit lässt sich \(\Phi\) dort schreiben als

\[
\Phi(w)=A(w)+(1-w)^{3/2}B(w),
\tag{6}
\]

mit holomorphen \(A,B\). Der Sprung von (6) ist \(2i(w-1)^{3/2}B(w)\). Also ist \(J(s)=(e^s-1)^{3/2}B(e^s)\). Die Konifoldmonodromie lässt \(A\) fest und negiert den zweiten Summanden.

Zur Fortsetzung von (5) nach \(s=-x<0\) schreibe man die Faltung für \(h(u)\) über einen festen Simplex. Weil \(\sum\beta_j=2\), ist der insgesamt ausgeklammerte Faktor \(u^{\sum\beta_j-1}=u\). Deshalb gilt auf der entlang der oberen Halbebene fortgesetzten negativen Achse

\[
h(-v)=-C_0(a_{\beta_1}*a_{\beta_2}*a_{\beta_3}*a_{\beta_4})(v),
\]

\[
a_b(v)=e^{v/2}(e^v-1)^{b-1}>0.
\]

Die inverse Quadratwurzel in (5) liefert dort den Faktor \(-i\). Folglich

\[
iJ(-x)=C_0
(a_{\beta_1}*a_{\beta_2}*a_{\beta_3}*a_{\beta_4}*r)(x),
\qquad r(v)=(1-e^{-v})^{-1/2}.
\]

Der Verzweigungsanteil der ursprünglichen Periode ist
\(\psi^2(1-\psi^6)^{3/2}B(\psi^6)=e^{-x/3}iJ(-x)\).
Verteilt man \(e^{-x/3}\) auf die fünf Faltungsfaktoren, erhält man genau die fünf Kerne aus (1). Dies beweist (1)–(2) zunächst nahe \(\psi=1\).

### Regularität und rigorose Fortsetzung auf das ganze Intervall

Schreibe jeden Kern als

\[
k_b(x)=x^{b-1}g_b(x),\qquad
g_b(x)=e^{-(5/6-b)x}
\left(\frac{1-e^{-x}}x\right)^{b-1}.
\]

Die Funktion \(g_b\) ist reell analytisch einschließlich bei null, wo \(g_b(0)=1\). In einer komplexen Umgebung jedes kompakten positiven Intervalls einschließlich null kann der benötigte holomorphe Logarithmus gewählt werden, weil \((1-e^{-x})/x\) dort keine Nullstelle hat.

Für die fünffache Faltung \(K\) folgt nach \(u_i=xt_i\)

\[
K(x)=x^{3/2}\int_{\Delta_4}
\prod_{i=1}^5t_i^{b_i-1}g_{b_i}(xt_i)\,dt,
\qquad \sum_i b_i=\frac52.
\]

Alle \(b_i>0\), deshalb ist das feste Dirichletgewicht auf dem Simplex integrierbar. Auf kompakten Parameterumgebungen sind die holomorphen übrigen Faktoren gleichmäßig beschränkt. Holomorphe Parameterintegration beweist somit Realanalytizität von \(K(x)\) für jedes \(x>0\), nicht lediglich beliebige Differenzierbarkeit. Zugleich ergibt sie die Asymptotik (7) am Ursprung.

Der geometrisch definierte Keim \(P_1\) besitzt auf dem einfach zusammenhängenden glatten Gebiet \(U\) aus R05 eine eindeutige holomorphe Fortsetzung. Daher ist

\[
E(\psi)=P_1(\psi)-P_0(\psi)+2D(\psi)
\]

auf dem zusammenhängenden Intervall \((0,1)\) reell analytisch. Die Euler-Sprungrechnung zeigt \(E=0\) auf einem offenen Teilintervall unmittelbar links von eins. Der Identitätssatz für reell analytische Funktionen liefert \(E\equiv0\) auf dem gesamten Intervall. Damit ist die globale Verwendung von (2) gerechtfertigt, ohne eine bloß glatte Fortsetzung als analytische Lösung vorauszusetzen.

### Unabhängige Normierungskontrolle

Für \(x\downarrow0\) ist die Faltung in (1) asymptotisch

\[
D(e^{-x/6})\sim
\frac{\prod_{b=1/6,1/3,1/2,2/3,5/6}\Gamma(b)}
{18\pi^2\Gamma(5/2)}x^{3/2}
=\frac8{27\sqrt3}x^{3/2}.
\tag{7}
\]

Dies stimmt exakt mit dem hypergeometrischen Verzweigungskoeffizienten

\[
\frac{\Gamma(2/3)\Gamma(5/6)\Gamma(7/6)\Gamma(4/3)
\Gamma(-3/2)}{\Gamma(1/2)^5}
=\frac8{27\sqrt3}>0
\]

überein. Insbesondere sind Vorzeichen, Quadratwurzelphase und Faktor zwei in (2) konsistent. Die Identität \(P_1=P_0-2D\) folgt auch unabhängig von der Umlauforientierung, da der lokale Monodromieeigenwert \(-1\) ist.

## 2. Strikte Monotonie der Faltung

Zwei der fünf Kerne lassen sich explizit zusammenfalten:

\[
\boxed{
(k_{5/6}*k_{2/3})(x)
=B(5/6,2/3)(1-e^{-x})^{1/2}
{}_2F_1\left(\frac23,\frac23;\frac32;1-e^{-x}\right).
}
\tag{8}
\]

Dies folgt unmittelbar aus der Substitution \(t=e^{-u}\) im Faltungsintegral, anschließend aus dem Euler-Integral und der Pfaff-Transformation der Gaußschen hypergeometrischen Funktion. Alternativ lässt sich die rechte Seite durch binomische Entwicklung des Euler-Integrals direkt überprüfen.

Alle Koeffizienten der \({}_2F_1\)-Reihe in (8) sind positiv. Ihre Variable \(1-e^{-x}\) wächst strikt von null nach eins; auch der Vorfaktor \((1-e^{-x})^{1/2}\) wächst strikt. Die Funktion \(H=k_{5/6}*k_{2/3}\) erfüllt daher

\[
H(0)=0,\qquad H'(x)>0\quad(x>0).
\]

Ihre Ableitung ist am Ursprung lokal integrierbar, denn \(H(x)=x^{1/2}\) mal einer bei null analytischen Funktion. Insbesondere ist \(H\) auf jedem kompakten Intervall einschließlich null absolutstetig. Fasse die übrigen drei Kerne zu

\[
L=k_{1/6}*k_{1/3}*k_{1/2}
\]

zusammen. Da ihre Exponentenparameter sich zu eins summieren, zeigt dieselbe Simplexformel \(L(x)=x^0\ell(x)\), wobei \(\ell\) bei null analytisch ist. Somit ist \(L\) dort stetig, endlich und positiv, und für \(x>0\) ebenfalls strikt positiv. Aus \(H(0)=0\), der absoluten Stetigkeit und Fubini folgt die Ableitungsformel

\[
\frac{d}{dx}(H*L)(x)=(H'*L)(x)
=\int_0^x H'(u)L(x-u)\,du>0.
\]

Sie gilt zunächst als schwache Ableitung; die bewiesene Realanalytizität und die lokale Integrabilität des Integranden liefern die punktweise Identität für jedes \(x>0\). Die strikte Ungleichung folgt daraus, dass beide Faktoren im Inneren des Integrationsintervalls positiv sind. Damit folgt

\[
\frac{d}{dx}D(e^{-x/6})>0.
\]

Da \(dx/d\psi=-6/\psi<0\), erhalten wir den entscheidenden Schluss

\[
\boxed{D(\psi)>0,\qquad D'(\psi)<0\quad(0<\psi<1).}
\tag{9}
\]

## 3. Wronskian und Ausschluss sämtlicher Kombinationen dieses Raums

Die Reihe von \(P_0\) hat positive Koeffizienten und beginnt mit \(\psi^2\). Daher

\[
P_0(\psi)>0,\qquad P_0'(\psi)>0\quad(0<\psi<1).
\]

Mit (2) und (9) folgt

\[
\begin{aligned}
P_0P_1'-P_0'P_1
&=P_0(P_0'-2D')-P_0'(P_0-2D)\\
&=2(P_0'D-P_0D')>0.
\end{aligned}
\tag{10}
\]

Die Matrix aus den beiden Perioden und ihren ersten Ableitungen ist somit überall invertierbar. Für Konstanten \(a,b\), auch komplexe, können

\[
aP_0+bP_1=0,\qquad aP_0'+bP_1'=0
\]

nur bei \(a=b=0\) gleichzeitig gelten. R05 identifiziert diese beiden Gleichungen für rationale Klassen exakt mit der Hodgebedingung. Damit ist der Satz bewiesen.

## 4. Stärkere Beschreibung der einzelnen Periodennullstellen

Der Quotient

\[
\rho(\psi)=\frac{P_1(\psi)}{P_0(\psi)}
=1-\frac{2D(\psi)}{P_0(\psi)}
\]

hat nach (10) strikt positive Ableitung. Für \(\psi\uparrow1\) ergibt (7) \(D\to0\). Der Grenzwert von \(P_0\) ist endlich und positiv: In (3) ist \(h(u)\asymp u\) nahe null, weshalb der Integrand bei \(w=1\) dort von Ordnung \(u^{1/2}\) und integrierbar ist. Für \(u\ge1\) ist der zusätzliche Quadratwurzelfaktor beschränkt, und \(h\) ist eine Wahrscheinlichkeitsdichte. Dominierte Konvergenz liefert deshalb \(P_0(1^-)=\Phi(1)\in(0,\infty)\), also \(\rho(1^-)=1\).

Für \(\psi\downarrow0\) gilt \(P_0(\psi)\sim\psi^2\). Fixiere etwa \(\psi_*=1/2\). Wegen \(D'<0\) ist \(D(\psi)\ge D(\psi_*)>0\) für alle \(0<\psi\le\psi_*\). Daher \(D/P_0\to+\infty\) und \(\rho(0^+)=-\infty\). Für diesen Schluss wird weder die Existenz noch eine Berechnung eines endlichen Grenzwerts von \(D\) bei null benötigt.

Somit ist \(\rho:(0,1)\to(-\infty,1)\) streng monoton und bijektiv. Für eine reelle Kombination \(aP_0+bP_1\) mit \(b\ne0\) bedeutet dies:

- Falls \(-a/b<1\), existiert genau eine Periodennullstelle im Intervall.
- Falls \(-a/b\ge1\), existiert keine solche Nullstelle.
- Jede vorhandene Nullstelle ist einfach, denn dort ist die Ableitung \(bP_0\rho'\ne0\).

Insbesondere darf eine durch Numerik gefundene Nullstelle einer solchen Periode nicht als Hodgepunkt interpretiert werden: Die zweite Hodgegleichung scheitert dort zwingend.

## 5. Symmetrische radiale Folgerung

Setze \(\zeta=e^{2\pi i/6}\) und definiere die bei null basierte geometrische Schleife \(\gamma_j\) durch Rotation der gesamten oben festgelegten Schleife \(\gamma_0\): \(\gamma_j(t)=\zeta^j\gamma_0(t)\). Sie umkreist \(\zeta^j\) mit rotiertem Zugang. Sei \(T_{\zeta^j}\) ihre tatsächliche Betti-Monodromie. Diese geometrische Indexierung wird nicht ohne Prüfung mit einem beliebigen Companionindex identifiziert.

Die Isomorphie

\[
R_j:X_\psi\longrightarrow X_{\zeta^j\psi},\qquad
[x_0:x_1:\cdots:x_5]\longmapsto[\zeta^{-j}x_0:x_1:\cdots:x_5]
\]

erfüllt

\[
R_j^*\omega_{\zeta^j\psi}=\zeta^{-j}\omega_\psi,
\qquad R_j^*\alpha_{\zeta^j\psi}=(-1)^j\alpha_\psi.
\]

Die zweite Identität gilt an der Fermatfaser durch die Ebenenorbit-Parität und anschließend auf \(U\) durch die Natürlichkeit des flachen Transports. Die entsprechend rotierte Schleife liefert ebenso

\[
R_j^*\bigl((T_{\zeta^j}\alpha)_{\zeta^j\psi}\bigr)
=(-1)^j(T_0\alpha)_\psi.
\]

Folglich werden die Perioden beider Klassen mit demselben Faktor \((-1)^j\zeta^{-j}=\zeta^{2j}\) multipliziert. Schreibt man \(P_{[j]}=Q(T_{\zeta^j}\alpha,\omega)/c\), gilt exakt

\[
P_0(\zeta^j r)=\zeta^{2j}P_0(r),\qquad
P_{[j]}(\zeta^j r)=\zeta^{2j}P_1(r).
\]

Bei Ableitung nach der ursprünglichen komplexen Koordinate \(\psi\) ist der Faktor \(\zeta^j\), und der entsprechende Wronskian wird daher mit \(\zeta^{3j}=(-1)^j\) multipliziert. Er bleibt nichtnull. Damit gibt es auf dem Segment \(\psi=\zeta^j r\), \(0<r<1\), keine nichtnull Hodgeklasse im genau bezeichneten Raum

\[
\operatorname{span}_{\mathbf Q}
\bigl(\alpha_\psi,(T_{\zeta^j}\alpha)_\psi\bigr).
\]

Diese Folgerung schließt weiterhin keine zusätzlichen willkürlichen Betti-Richtungen aus.

## 6. Reichweite und Kontrolle

Der Ausschluss gilt für den gesamten rationalen zweidimensionalen Raum \(\operatorname{span}(\alpha,T_0\alpha)\), nicht nur für eine endliche Liste seiner Vektoren. Er gilt auf dem gesamten reellen offenen Intervall \((0,1)\), nicht nur an getesteten Punkten. Die vierfache Euler-Dichte, der Sprung, die Faltungsnormierung und das Monotonieargument wurden unabhängig von einem zweiten Agenten gegengeprüft.

Es wird weder eine Aussage über alle fünf rationalen Betti-Richtungen noch über nichtreelle Parameter oder beliebig monodromieveränderte Zugänge behauptet. Die allgemeine rationale Hodge-Vermutung bleibt ungelöst. Es gibt keinen Neuheitsanspruch gegenüber der mathematischen Literatur.

## Primärquelle und Grundlage

- F. Beukers und G. Heckman, *Monodromy for the hypergeometric function nFn−1*, Invent. Math. 95 (1989), 325–354, lokale Exponenten und Propositionen 2.8–2.10 für die Konifoldreflexion: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
- Geometrische Betti-Markierung, Picard–Fuchs-Gleichung und Saatperiode: der geprüfte lokale Bericht `hodge_r05_dwork_beweis.md`. Die neuen Euler- und Faltungsargumente sind oben vollständig hergeleitet.
