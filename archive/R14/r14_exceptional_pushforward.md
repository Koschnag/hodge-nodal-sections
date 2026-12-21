# R14: Die acht Defektrichtungen des außergewöhnlichen Quadrikenschnitts

## Ergebnis und Grenzen

Untersucht wird der nodale Schnitt

\[
Y=X_\psi\cap V(x_0x_1-\lambda x_2x_3),
\qquad\psi^6=\tfrac14,\quad\lambda^6=-1.
\]

Die folgenden Ergebnisse werden getrennt begründet:

1. Die natürliche äquivariante Defektsequenz identifiziert den zusätzlichen acht-dimensionalen Quellraum mit dem Dual des adjungierten Auswertungskokerns. Der kanonische Charaktertwist ist \((0,-1,-1)\).
2. Acht Richtungen werden durch explizite algebraische Flächendivisoren konstruiert. Sie entstehen aus jeweils drei Komponenten über zwei Hesse-Diskriminantenkurven; die zweite Rulung der Quadrik liefert die übrigen Charaktere.
3. Für die Differenz zweier Komponenten desselben Dreiersystems ergibt die unten vollständig ausgeführte Schnittrechnung
   \((i_*D)^2=576\). Damit ist ihr Pushforward nichtnull. Die acht verschiedenen Charakterrichtungen ergeben ein acht-dimensionales primitives Pushforward-Bild.

**Die Projektion dieses Bildes auf den gemischten Block 000222 bleibt offen.** Insbesondere werden aus Rang acht keine acht neuen gemischten Hodgeklassen abgeleitet. Die Quellcharaktere sind zugleich mit bereits algebraisch behandelten reinen Blöcken kompatibel.

Der Norm- und Rangschluss hängt ausdrücklich an der geometrischen Vergleichsrechnung in den Abschnitten 6–8, nicht an der Defektzahl allein. Die unabhängige Gegenprüfung dieser konkreten Rechnung ist im Hauptlauf getrennt zu dokumentieren. Eine Neuheit gegenüber der Literatur wird nicht beansprucht.

## 1. Natürliche äquivariante Defektsequenz

Sei

\[
W=\mathbf P_{\mathbf P^1}(\mathcal O(-1)^2\oplus\mathcal O^2),
\qquad Z\in|6\xi|
\]

die in R10–R11 benutzte kleine Auflösung der sechs festen Vertexknoten. Sie hat noch die 432 zusätzlichen Torusknoten \(\Sigma\). Blase diese im glatten W auf: \(p:\widehat W\to W\), mit glatter strikter Transformierter \(\widehat Z\) und \(L=\mathcal O_{\widehat W}(\widehat Z)\).

Die Verschwindungen aus R11 geben nach Aufblasen

\[
H^j(L^{-1})=0\ (j\le3),\quad
H^j(L^{-2})=0\ (j\le2),\quad
H^j(\Omega^1_{\widehat W}\otimes L^{-1})=0\ (j=1,2,3).
\]

Die letzte Aussage folgt auch direkt durch Twisten der natürlichen Differentialsequenz der Punktaufblasung: Die Ausnahmequotienten sind \(\Omega^1_{\mathbf P^3}(-2)\), deren Kohomologie verschwindet. Ferner ist \(H^2(\Omega^1_{\widehat W})=0\).

Einschränkungs-, Linienbündel- und Konormalsequenz liefern daher die natürliche äquivariante exakte Sequenz

\[
0\longrightarrow H^1(\Omega^1_{\widehat W})
\longrightarrow H^1(\Omega^1_{\widehat Z})
\longrightarrow H^3(L^{-2})\longrightarrow0.
\tag{1}
\]

Setze \(A=K_W+2Z\). Weil \(K_{\widehat W}+2\widehat Z=p^*A-E\), ergibt die äquivariante Serre-Dualität

\[
H^3(L^{-2})\cong H^1(W,I_\Sigma A)^*\cong D^*,
\quad
D=\operatorname{coker}\bigl(H^0(W,A)\to H^0(\Sigma,A|_\Sigma)\bigr).
\tag{2}
\]

Hier verschwinden die höheren direkten Bilder von \(\mathcal O(-E)\) und \(H^1(W,A)=0\), wie in R11 geprüft. Aus der Aufblasungsformel ist
\(H^1(\Omega^1_{\widehat W})=H^1(\Omega^1_W)\oplus\mathbf C[\Sigma]\).
Die Ausnahmeflächen sind unabhängig. Beim Übergang zu \(H_4(Z)\) quotiert man genau \(\mathbf C[\Sigma]\) aus. Die gesamte zweite Kohomologie der glatten Auflösung ist vom Typ (1,1). Poincaré-Dualität und die unveränderte H₄-Gruppe bei der kleinen Vertexauflösung geben somit

\[
H_4(Y,\mathbf C)\cong\mathbf C^2_{\mathrm{triv}}\oplus D^*
\tag{3}
\]

als K'-Darstellung. Die direkte Aufspaltung muss nicht kanonisch sein; die natürliche exakte Sequenz und die Halbeinfachheit genügen. Bei Homologie ist für den Vergleich mit kohärentem Pullback die Aktion \((g^{-1})_*\) zu verwenden.

### Der kanonische Twist

Im Chart x₅=1 schreibe

\[
(\zeta_0,\ldots,\zeta_5)
=(\tau_0,\tau_1\tau_2/\tau_0,\tau_1,\tau_2,(\tau_1\tau_2)^{-2},1).
\]

Das Quadrikpolynom q hat Gewicht \(\tau_1\tau_2\), die Dworkgleichung ist invariant und \(\det\zeta=1\). Die adjungierte kanonische Form \(\operatorname{Res}(\Omega/q)\) hat daher gegenüber \(\mathcal O(-4\xi)\) den Zusatzcharakter \((\tau_1\tau_2)^{-1}\). Folglich ist \(A=\mathcal O(8\xi)\) mit Twist \((0,-1,-1)\).

Die acht verschobenen Auswertungssignaturen sind

\[
\mathcal D=\{(2,0,2),(2,2,0),(2,2,4),(2,4,2),
(4,0,4),(4,2,4),(4,4,0),(4,4,2)\}.
\tag{4}
\]

Sie sind inversionsstabil. Keine ist trivial. Die beiden trivialen Quellrichtungen haben bereits in R11 ausschließlich das Bild \(\mathbf Qh^2\).

Primärgrundlage für die natürlichen Sequenzen ist Rams, *Defect and Hodge numbers of hypersurfaces*, Lemmas 2.1–2.4 und Beweis von Theorem 4.1: <https://arxiv.org/pdf/math/0702114>. Die Darstellungsauswertung in (1)–(4) ist eine eigene äquivariante Ableitung, keine Umdeutung einer reinen Dimensionsformel.

## 2. Ein konkretes P²-Bündelmodell

Wir rechnen zunächst mit \(\psi^3=1/2\), \(\lambda^3=i\). Die anderen sechsten Wurzelwahlen werden durch Phasenänderungen der Koordinaten auf die gleiche Rechnung übertragen; alternativ ersetzt man i durch \(2\psi^3\lambda^3=\pm i\).

Die kleine Quadrikauflösung wird durch

\[
(x_0,x_1,x_2,x_3)=(ar,\lambda bs,br,as)
\]

beschrieben. Zur Auflösung der rationalen Abbildung \([x_4:x_5]\) bläst man das glatte Zentrum \(x_4=x_5=0\) auf. Der resultierende glatte Vierfaltraum ist

\[
P=\mathbf P_B\bigl(\mathcal O(-1,0)^{\oplus2}\oplus\mathcal O(0,-1)\bigr),
\qquad B=\mathbf P^1_{[a:b]}\times\mathbf P^1_{[w_0:w_1]}.
\tag{5}
\]

Die Abbildung nach \(\mathbf P^5\) lautet

\[
[ar:\lambda bs:br:as:w_0z:w_1z].
\]

Schreibe \(f,g\) für die beiden Basisklassen und \(h=\xi\) für die zurückgezogene Hyperflächenklasse. Die strikte Transformierte T von Y ist in P durch eine Sektion von \(\mathcal O_P(6\xi)\) gegeben.

Im Chart \(b=w_1=1\) setze

\[
A=a^6+1,\quad B_0=a^6-1,\quad C=w^6+1,
\quad L_0=2\psi\lambda a^2w.
\]

Dann lautet die Gleichung

\[
F=A r^6+B_0s^6+Cz^6-3L_0r^2s^2z^2.
\tag{6}
\]

Sie ist eine Hessekubik in den drei Quadraten \(r^2,s^2,z^2\).

## 3. Zwei Diskriminantenkurven und sechs explizite Flächen

Die Hesse-Diskriminante faktorisiert exakt:

\[
AB_0C-L_0^3
=(a^{12}-1)(w^6+1)-4ia^6w^3
=d_+d_-,
\tag{7}
\]

\[
d_+=Aw^3+iB_0,\qquad d_-=B_0w^3-iA.
\]

Die projektiven Kurven \(C_+=V(d_+)\) und \(C_-=V(d_-)\) in B haben jeweils Bidegrad (6,3). Beide sind glatt: An a=0, b=0, w₀=0 oder w₁=0 ist jeweils eine der anderen partiellen Ableitungen nichtnull; auf dem Torus folgt Glattheit unmittelbar aus den Gleichungen. Sie sind integral, da etwa die Gleichung für \((a/b)^6\) als rationale Funktion von \(w_0/w_1\) einfache Null- und Polstellen besitzt und deshalb keine echte Potenz ist.

Wähle unabhängig von λ eine primitive dritte Einheitswurzel \(\omega\), also \(\omega^2+\omega+1=0\). Aus \(\lambda^3=i\) allein würde die Primitivität von \(\lambda^4\) nicht folgen. Über den Funktionenkörpern der beiden Kurven definiere

\[
p_+=\lambda w,\quad q_+=\frac{2\psi a^2}{A},
\qquad
p_-=\lambda/w,\quad q_-=\frac{2\psi a^2w^2}{A}.
\tag{8}
\]

Auf \(C_\pm\) gilt \(p_\pm^3=B_0/A\), \(q_\pm^3=C/A\) und \(A p_\pm q_\pm=L_0\). Somit faktorisiert (6) dort als

\[
\boxed{F=A\prod_{j=0}^2
\bigl(r^2+\omega^j p_\pm s^2+\omega^{2j}q_\pm z^2\bigr).}
\tag{9}
\]

**Definition der Flächen.** \(S_{\pm,j}\) ist der Abschluss des entsprechenden generischen Quadrikfaktors in \(P|_{C_\pm}\), anschließend mit seiner eigentlichen Abbildung nach Y. Damit ist der Zyklus auch an den Nennerstellen in (8) eindeutig definiert. Auf der generischen Faser ist der Faktor ein nichtdegenerierter Kegelschnitt. Jede dieser sechs Flächen ist deshalb integral und dominiert ihre Basiskurve mit geometrisch integralem Kegelschnitt als generischer Faser.

Auf der glatten Dreifalt \(P|_{C_\pm}\) ist jeder Abschluss ein Cartierdivisor. Seine Klasse hat die Form \(2\xi+\pi^*M_j\). Es gibt keine zusätzlichen ganzen P²-Fasern in \(V(F)\), da die vier Koeffizienten von (6) nirgends gleichzeitig verschwinden. Daher summieren sich die drei Klassen zu \(6\xi\). Die K'-Symmetrie permutiert die drei Komponenten zyklisch und erhält den Grad von \(M_j\). Folglich

\[
\deg M_j=0\qquad(j=0,1,2).
\tag{10}
\]

Diese Aussage benötigt keine willkürliche Nennerbeseitigung in (8).

## 4. Die 432 Knoten und die acht Quellcharaktere

Setze \(u=(a/b)^6\), \(v=(w_0/w_1)^3\). Die Kurven schneiden sich bei

\[
u=\pm i,\qquad v=-iu=\pm1.
\tag{11}
\]

Das gibt genau \(2\cdot6\cdot3=36\) Punkte auf B. Der Jacobi-Determinant der beiden Gleichungen in u,v ist dort \(4iu\ne0\); die Kurven schneiden sich transversal.

Über jedem dieser Punkte bestehen die drei Faktoren in (9) aus drei glatten Kegelschnitten. Jedes Paar trifft sich in vier verschiedenen Punkten, alle mit rsz≠0; ein gemeinsamer Punkt aller drei Faktoren ist wegen der Vandermonde-Matrix ausgeschlossen. Die 12 Punkte pro Basisstelle ergeben genau die 432 Torusknoten aus R11. Insbesondere gehören zu jedem der drei Komponentenpaare genau 144 Knoten.

An einem solchen Knoten hat die Dreifalt die lokale Form xy=st. Die beiden anwesenden Komponenten über C₊ entsprechen den Weildivisoren (x=s=0) und (y=s=0); ihre strikten Transformierten schneiden die Ausnahmequadric in Linien der beiden verschiedenen Rulungen. Ihre lokalen Klassenzahlen sind daher +1 und −1, während die dritte Komponente die betreffende Knotenstelle nicht trifft.

Unter K' transformieren die Parameter auf dem Chart durch

\[
a\mapsto(\tau_0/\tau_1)a,\quad
w\mapsto(\tau_1\tau_2)^{-2}w,\quad
r\mapsto\tau_1r,\quad
s\mapsto(\tau_1\tau_2/\tau_0)s,\quad z\mapsto z.
\]

Einsetzen in die Faktoren (9) zeigt:

| System | Charaktere seines Komponenten-Differenzraums |
|---|---|
| C₊ | (2,2,0), (4,4,0) |
| C₋ | (4,2,4), (2,4,2) |
| C₊ nach x₂↔x₃ | (2,0,2), (4,0,4) |
| C₋ nach x₂↔x₃ | (4,4,2), (2,2,4) |

Jeder dieser Räume ist in H₄(Y) nichtnull. Denn eine Komponenten-Differenz besitzt an einem Knoten einen nichtnull Unterschied der beiden Rulungsgrade. Ein ausschließlich aus Ausnahmeflächen bestehender Divisor hat dagegen auf jeder Ausnahmequadric gleiche Rulungsgrade. Die Differenz kann also im Quotienten zur singulären H₄-Gruppe nicht verschwinden. Zyklische Symmetrie und komplexe Konjugation ergeben beide nichtnull Eigenlinien eines Dreiersystems. Die acht verschiedenen Charaktere liefern acht unabhängige Richtungen und erschöpfen damit den Defektteil aus (3).

## 5. Allgemeine Schnittformel für einen nodalen Divisor

Sei zunächst Y ein beliebiger nodaler Divisor der Klasse 2h in einer glatten projektiven Vierfalt X. Blase X an sämtlichen Knoten von Y auf:

\[
\pi:\widetilde X\to X,\qquad
i:\widehat Y\hookrightarrow\widetilde X.
\]

Die strikte Transformierte ist ein glatter Divisor mit Klasse \(2h-2\sum E_p\). Schreibe \(Q_p=E_p\cap\widehat Y\cong\mathbf P^1\times\mathbf P^1\). Für einen Divisor D auf \(\widehat Y\) setze

\[
D|_{Q_p}=a_pf_p+b_pg_p,\qquad q_p(D)=a_p-b_p.
\]

Dann gilt für \(\alpha=(\pi i)_*D\) und \(\alpha'=(\pi i)_*D'\)

\[
\boxed{\alpha\cdot\alpha'
=2\int_{\widehat Y}hDD'+\sum_pq_p(D)q_p(D').}
\tag{12}
\]

**Beweis mit allen Vorzeichen.** Setze \(\beta=i_*D\). Im Mittelgrad der Punktaufblasung ist

\[
\beta=\pi^*\alpha+\sum_p(a_p+b_p)E_p^2.
\]

Denn \(E_p^4=-1\) und
\(\beta E_p^2=\int_{Q_p}D|_{Q_p}(-f_p-g_p)=-(a_p+b_p)\).
Die gemischten Produkte zwischen \(\pi^*H^4(X)\) und \(E_p^2\) verschwinden. Daher

\[
\beta\beta'=\alpha\alpha'-\sum_p(a_p+b_p)(a'_p+b'_p).
\]

Die reguläre Selbstschnittformel für i liefert andererseits

\[
\beta\beta'=\int_{\widehat Y}DD'(2h-2\sum Q_p)
=2\int hDD'-2\sum_p(a_pb'_p+b_pa'_p).
\]

Gleichsetzen ergibt genau (12). Diese Herleitung wurde im Team unabhängig algebraisch geprüft. Als allgemeine Werkzeuge werden die Kohomologieformel der Punktaufblasung und die reguläre Selbstschnittformel benutzt; letztere ist Fulton, *Intersection Theory*, Corollary 6.3.

## 6. Warum die zusätzliche Kurvenaufblasung nichts unterschlägt

Das graphische Modell (5) ist gegenüber Z zusätzlich entlang der Kurve

\[
\Gamma=\{x_4=x_5=0\}\cap Z
\]

aufgeblasen. Diese Kurve ist glatt. Im P¹-Bündel der ersten beiden Faserkoordinaten ist ihre Gleichung \((a^6+b^6)r^6+(a^6-b^6)s^6=0\); bei r=0 oder s=0 ist die Ableitung in der Basisrichtung nichtnull, und auf dem Torus ist eine Faserableitung nichtnull. Sie ist integral, weil die rationale Funktion \(-(a^6-b^6)/(a^6+b^6)\) einfache Null- und Polstellen hat und keine echte Potenz ist.

Die Kurve ist von den 432 Torusknoten und den sechs Vertexpunkten disjunkt. An ihrem generischen Punkt sind a,A,B₀,r,s nichtnull. Für C₊ ergibt der j-te Faktor nach \(w=x_4/x_5\), \(z=x_5\) die lokale Form

\[
x_4=-\omega^{-j}\lambda^{-1}(r^2/s^2)x_5+O(x_5^3).
\tag{13}
\]

Insbesondere enthält **jede** Komponente \(S_{+,j}\) das Kurvenzentrum als Cartierdivisor mit generischem Verschwindungsgrad genau 1. Für C₋ erhält man entsprechend
\(x_4=-\omega^j\lambda(s^2/r^2)x_5+O(x_5^3)\), wiederum Grad 1.

Ist μ die Kurvenaufblasung und EΓ ihr Ausnahmedivisor, so ist daher für die jeweilige strikte Transformierte

\[
\widetilde S_j=\mu^*S_j-E_\Gamma.
\]

Für die hier ausschließlich betrachteten Differenzen D=S_j−S_k folgt exakt

\[
\widetilde D=\mu^*D.
\tag{14}
\]

Somit bleiben sowohl der Pushforward als auch \(\int hD^2\) nach der Projektionsformel unverändert. Es wird keine solche Unverändertheit für die einzelnen strikten Flächenklassen behauptet.

## 7. Warum die sechs Vertexknoten keinen weiteren Term beitragen

Die Untergruppe mit \(\tau_1=\tau_2=1\) hält jeden der sechs Vertexpunkte und die entsprechende kleine Ausnahmekurve mengenweise fest. Eine holomorphe Automorphie der Ausnahme-P¹ wirkt auf deren H₂ trivial. Dieselbe Untergruppe permutiert aber die drei Komponenten jedes Systems in (9) zyklisch.

Folglich haben die drei Divisoren denselben Schnittgrad mit jeder einzelnen kleinen Ausnahmekurve. Jede Differenz D besitzt Grad null auf diesen Kurven.

Der gemeinsame Vergleich zwischen kleiner und großer Knotenauflösung ist lokal die Aufblasung der kleinen Ausnahme-P¹; der neue Ausnahmeort ist P¹×P¹ und wird entlang einer Rulung auf diese P¹ abgebildet. Der Pullback von D hat darauf Grade (0,0), weil sein Grad auf der kleinen Ausnahmekurve null ist. Deshalb ist an jedem der sechs Vertexknoten

\[
q_p(D)=0.
\tag{15}
\]

Es wird kein ungeprüfter einzelner Gradwert für S_j benötigt. Das Symmetrieargument genügt für die Differenzen.

## 8. Die konkrete Normrechnung

Fixiere eines der beiden Systeme C₊ oder C₋ und zwei verschiedene Komponenten j,k. Alle Divisoren werden nötigenfalls auf der großen Knotenauflösung und der zusätzlichen Kurvenaufblasung verglichen; nach (14) ändern letztere die Rechnung für D=S_j−S_k nicht.

Auf B gilt

\[
C^2=(6f+3g)^2=36.
\]

Auf dem dreidimensionalen P²-Bündel \(P|_C\) ist

\[
\int_{P|_C}\xi^3
=\deg(\mathcal O(1,0)^2\oplus\mathcal O(0,1))|_C
=2\cdot3+6=12.
\]

Nach (10) haben alle drei Kegelschnittdivisoren Klasse \(2\xi\), bis auf Basislinienbündel vom Grad null. Für j≠k hat ihre gemeinsame Kurve deshalb Hyperflächengrad

\[
e:=\int hS_jS_k=4\int_{P|_C}\xi^3=48.
\tag{16}
\]

Diese Rechnung stimmt mit dem Divisorprodukt auf der aufgelösten Dreifalt überein: Am generischen Punkt jeder gemeinsamen Kurve ist die Dreifalt glatt; in lokalen Gleichungen lautet sie \(P_0P_1P_2+tR=0\), wobei t die Basisdiskriminante definiert und R dort eine Einheit ist. Die beiden Divisorideale liefern folglich genau denselben Kurvenschnitt wie die beiden Kegelschnittfaktoren auf t=0. Abweichungen liegen höchstens über den endlich vielen Knoten und bestehen aus Ausnahme-P¹, auf denen h Grad null hat.

Auf der nodalen Dreifalt T ist die Summe der drei Komponenten als Weildivisor die gesamte inverse Bildfläche der Basiskurve C. Nach der Knotenaufblasung können beim Vergleich mit dem Cartier-Pullback zusätzliche Ausnahmeflächen auftreten; alle Produkte mit h und einer solchen Ausnahmefläche verschwinden, da h dort trivial ist. Die folgende h-gewichtete Gleichung bleibt deshalb unverändert. Da ein generischer Komponentenfaser-Kegelschnitt Grad 2 hat,

\[
\int hS_j(S_0+S_1+S_2)=2C^2=72.
\]

Zyklische Symmetrie gibt für den Selbstterm t₀=∫hS_j² somit t₀+2e=72, also t₀=−24. Daher

\[
\int hD^2=2t_0-2e=-144.
\tag{17}
\]

Von den 432 Torusknoten liegen genau 144 auf dem Komponentenpaar (j,k). Dort ist q_p(D)=±2. Auf den beiden anderen Komponentenpaaren, je 144 Knoten, ist q_p(D)=±1. Nach (15) gibt es keine Vertexbeiträge. Somit

\[
\sum_pq_p(D)^2=144(4+1+1)=864.
\tag{18}
\]

Einsetzen in die unabhängig hergeleitete Formel (12) ergibt

\[
\boxed{(i_*D)^2=2(-144)+864=576>0.}
\tag{19}
\]

Der Grad von D ist null, weil die Symmetrie die drei Komponenten permutiert und die Hyperflächenklasse erhält. Sein Pushforward ist daher primitiv. Insbesondere ist er nichtnull.

Für jedes der vier Dreiersysteme in der Charaktertabelle ist der reelle Differenzraum ein irreduzibler zweidimensionaler rationaler C₃-Raum. Sein Pushforward kann nach (19) nicht null sein; äquivariant ist er deshalb injektiv. Die vier Systeme besitzen paarweise disjunkte komplexe K'-Charaktersupports. Ihre Bilder sind somit unabhängig. Da der gesamte zusätzliche Quellraum nur Dimension acht hat, folgt

\[
\boxed{\dim_{\mathbf Q}\operatorname{im}_{\mathrm{prim}}
\bigl(H_4(Y,\mathbf Q)\to H_4(X_\psi,\mathbf Q)\bigr)=8.}
\tag{20}
\]

Mit dem Hyperflächenanteil hat das gesamte Bild Dimension neun; die übrige triviale Quellrichtung ist bereits in R11 als Kernelrichtung erkannt worden.

Explizit kann man aus jedem Dreiersystem die beiden Klassen S₀−S₁ und S₁−S₂ wählen. Zyklische Symmetrie und ihre Dreierrelation geben den Kreuzschnitt −288. Die vier reellen Differenzräume sind wegen ihrer disjunkten K'-Charakterpaare orthogonal. Die acht gepushten Klassen besitzen somit eine Gram-Matrix aus vier diagonalen Blöcken

\[
\begin{pmatrix}576&-288\\-288&576\end{pmatrix},
\qquad\det(\text{gesamte Gram-Matrix})=2^{40}3^{20}\ne0.
\]

Dies macht den Unabhängigkeitsnachweis als konkrete Schnittmatrix sichtbar.

Als zusätzliche interne Konsistenzprüfung: Die Summe der drei gepushten Flächen eines Systems ist 12h². Deshalb hat jede Fläche Grad 24. Für \(\alpha_j=[S_j]-4h^2\) gilt Σα_j=0. Aus (19) und der zyklischen Symmetrie folgt α_j²=192 und α_jα_k=−96 für j≠k. Diese Folgerung wird nicht als unabhängige Begründung von (19) verwendet.

## 9. Die weiterhin offene Zielprojektion

Für einen G-Charakter a lautet die Einschränkung auf K'

\[
(a_0-a_1,\ a_1+a_2-2a_4,\ a_1+a_3-2a_4)\pmod6.
\]

Die acht Charaktere (4) sind mit Teilen der reinen Muster 002244, 001245, 001344 und mit acht G-Charakteren des gemischten Musters 000222 kompatibel. Jeder dieser letzten Eigenblöcke hat Dimension vier und Hodgezahlen (0,1,2,1,0).

Der tatsächliche Nichtnullbeweis (19) entscheidet **noch nicht**, auf welche dieser G-Blöcke sich eine Defektklasse projiziert. Insbesondere kann man aus ihm nicht schließen, dass eine nichtnull 000222-Komponente existiert. Eine solche Aussage benötigt eine zusätzliche G-Projektor-, Perioden- oder Schnittrechnung mit Diagonaltranslaten außerhalb des Quadrikenstabilisators.

Keine Permutation des Musters 001335 und kein primitiver G-invarianter Beitrag ist mit dem Quellmodul vereinbar; die beiden trivialen Richtungen liefern nur h². Dieser Ausschluss folgt aus (1)–(4), unabhängig von der Normrechnung.

## Reproduktion und allgemeine Quellen

Die Begleitdatei `r14_exceptional_pushforward.py` kontrolliert exakt die beiden Faktorisierungen, die Hessefaktoren, die Diskriminanten-Schnittzahlen, alle Quellcharaktere, die adjungierte Verschiebung und die numerische Auswertung der hergeleiteten Schnittformel. Geometrische Aussagen werden durch die obigen Argumente und nicht durch endliche Stichproben begründet.

Für Defektsequenzen: Rams, <https://arxiv.org/pdf/math/0702114>. Für reguläre Selbstschnitt- und Aufblasungsformeln: Fulton, *Intersection Theory*, insbesondere Kapitel 6 und Corollary 6.3, Verlagsnachweis <https://link.springer.com/book/10.1007/978-3-662-02421-8>.
