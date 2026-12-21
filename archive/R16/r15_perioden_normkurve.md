# R16 — Eine transzendente Hodgekurve, endliche algebraische Schnitte und exakte Normgeometrie

Historischer Arbeitspräfix `r15_`; der manuelle Abschluss heißt nach dem Abgleich mit der automatischen R15 **R16**. Grundlage ist die tatsächliche rationale Betti-Markierung aus R11–R14. Die automatische Normsuche bis 1000 wird hier nicht wiederholt.

## 1. Neue Ergebnisse und genaue Grenzen

Auf \(I=(0,1)\) sei die einzige reelle Hodge-Linie des invarianten primitiven Rang-fünf-Systems normiert durch
\[
H(\psi)=A(\psi)\alpha+C(\psi)\beta_0+\beta_3.
\]
R11/R13 liefern \(C:I\to(-\infty,-1)\) streng fallend und bijektiv. Die Klassen \(\alpha,\beta_0,\beta_3\) sind geometrisch festgelegt, nicht nachträglich anhand der Perioden gewählt.

Definiere die **rationalen projektiven Koordinaten**
\[
p=\frac{-C-1}{1-C},\qquad
z=\frac{A-\frac{29}{3}(C+1)}{1-C}.
\tag{1}
\]
Dann ist \(p:I\to(0,1)\) streng wachsend und bijektiv. Die inverse Koordinatentransformation lautet
\[
C=-\frac{1+p}{1-p},\qquad
A=\frac{2z-\frac{58}{3}p}{1-p}.
\tag{2}
\]
Insbesondere gilt \(A,C\in\mathbf Q\) genau dann, wenn \(p,z\in\mathbf Q\).

**Satz A — Keine algebraische Gleichung über \(\overline{\mathbf Q}\).**
Der meromorphe Keim \(z(p)\) bei \(p=0\) ist nicht algebraisch über \(\overline{\mathbf Q}(p)\). Äquivalent erfüllt die markierte Kurve \((A,C)\) keine nichttriviale Polynomrelation
\[
R(A,C)=0,\qquad R\in\overline{\mathbf Q}[U,V].
\]
Das schließt eine algebraische Parametrisierung der Kurve über \(\overline{\mathbf Q}\) aus. Es behauptet weder Nichtalgebraizität über \(\mathbf C(p)\) noch die Irrationalität einzelner Werte \(z(p_0)\).

**Satz B — Endliche Schnitte mit jeder festen algebraischen Bedingung.**
Für jedes feste \(R\in\overline{\mathbf Q}[U,V]\setminus\{0\}\) ist die Menge
\[
\{\psi\in(0,1):R(A(\psi),C(\psi))=0\}
\]
endlich. Damit können aus jeder festen algebraisch beschriebenen Klasse rationaler Richtungen nur endlich viele auf diesem Intervall Hodge werden, auch wenn ihre primitiven Gitterrepräsentanten unbeschränkte Norm besitzen. Der Beweis bestimmt diese endlich vielen Punkte nicht und zeigt nicht, ob sie rationalen Richtungen entsprechen.

Für jeden festen Gesamtgrad \(D\) existiert darüber hinaus eine endliche Schranke \(N(D)\), die für **alle** nichtnull Polynome \(R\in\overline{\mathbf Q}[U,V]\) vom Grad höchstens \(D\) gleichzeitig gilt, unabhängig von ihren Koeffizientenhöhen. Diese Gradschranke wird hier nicht effektiv bestimmt.

**Satz C — Norm in einer natürlichen projektiven Normierung.**
Die exakte Funktion
\[
F(p)=\frac{Q(H,H)}{(1-C)^2}
=\frac{z(p)^2}{6}+\frac{16}{27}p^2-16
\tag{3}
\]
ist strikt fallend und strikt konvex auf \((0,1)\), mit
\[
F(0^+)=+\infty,\qquad F(1^-)=\frac{32}{9}.
\]
Die ursprüngliche Norm \(q(C)=Q(A(C)\alpha+C\beta_0+\beta_3)\) geht dagegen an beiden Enden ihres Definitionsintervalls gegen \(+\infty\). Sie ist daher nicht global monoton. Eine eindeutige Minimalstelle dieser unnormalisierten Norm wird hier nicht behauptet.

## 2. Die Eingaben aus den vorherigen Runden

Alle Perioden besitzen weiterhin denselben einzigen festen Normierungsskalar:
\[
P=f_2,\qquad B=P-2D,\qquad N=B(-\psi),
\qquad D=\sum_{m=0}^4(-1)^m d_m f_m.
\]
Dabei
\[
f_m(\psi)=\psi^m H_m(\psi^6),\qquad
H_m(t)=\sum_{n\ge0}c_{m,n}t^n,
\]
\[
c_{m,n}=
\frac{((m+1)/6)_n^5}
{\prod_{j=1}^5((m+1+j)/6)_n},\qquad d_2=\frac{16}{3}.
\tag{4}
\]
Die \(d_m\) sind die positiven, geometrisch festgelegten Gamma-Koeffizienten aus R11. Es gibt keine freie Wahl ihrer relativen Phasen.

R13 liefert \(P>0\), \(PB'-P'B>0\), \(C'<0\), die endlichen Grenzwerte der Perioden und ihrer ersten Ableitungen bei \(\psi=1\), sowie
\[
D/P=\eta(1-\psi)^{3/2}(1+O(1-\psi)),\qquad \eta>0.
\tag{5}
\]
Ferner fällt \((d_1f_1+d_3f_3)/P\) strikt, mit strikt negativer endlicher Ableitung bei eins. Die tatsächliche Konifoldmonodromie \(T_0\) erfüllt \(T_0^2=1\); siehe insbesondere `r06m_proof_monodromie_ausschluss.md` und R14, Gleichungen (17)–(19).

## 3. Gamma-Reduktion auf eine einzige feste Konstante

Setze \(\tau=d_1>0\). Reflexion und Duplikation der Gammafunktion ergeben
\[
\boxed{
d_0=\frac{\tau^2}{18},\quad
d_1=\tau,\quad d_2=\frac{16}{3},\quad
d_3=\frac8{\tau},\quad
d_4=\frac4{3\tau^2},\qquad
\tau=\frac{3\Gamma(1/3)^6}{4\pi^3}.}
\tag{6}
\]

Zur vollständigen Kontrolle reichen die Identitäten
\[
\Gamma(1/3)\Gamma(2/3)=2\pi/\sqrt3,\quad
\Gamma(1/6)\Gamma(5/6)=2\pi,
\]
\[
\Gamma(1/6)\Gamma(2/3)
=2^{2/3}\sqrt\pi\,\Gamma(1/3),\qquad
\Gamma(1/2)=\sqrt\pi.
\]
Einsetzen in die ausgeschriebenen R14-Formeln (9) liefert (6). Das Programm prüft diese Substitution mit formalen Symbolen für \(\pi\) und \(\Gamma(1/3)\). Es benutzt keine numerische Erkennung von Gammaidentitäten.

Im Folgenden ist
\[
\kappa=\tau^6
=\left(\frac34\right)^6\frac{\Gamma(1/3)^{36}}{\pi^{18}}.
\tag{7}
\]

**Primärsatz.** Nesterenko, *Modular functions and transcendence questions*, Sbornik: Mathematics **187**:9 (1996), 1319–1348, **Corollary 5, S. 1321**, beweist die algebraische Unabhängigkeit von
\[
\pi,\quad e^{\pi\sqrt3},\quad\Gamma(1/3).
\]
Insbesondere sind \(\pi\) und \(\Gamma(1/3)\) algebraisch unabhängig. Daher ist \(\kappa\) transzendent: Wäre (7) algebraisch, entstünde eine nichttriviale Polynomrelation zwischen diesen beiden Zahlen über \(\overline{\mathbf Q}\), und damit auch über \(\mathbf Q\).

Der Satz wurde im Original einschließlich der abgebildeten Formel auf PDF-Seite 3 nachgelesen. Stabile Quellen:
[DOI 10.1070/SM1996v187n09ABEH000158](https://doi.org/10.1070/SM1996v187n09ABEH000158);
[Original-PDF über Math-Net](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=158&what=fullteng).
Die bekannte Gamma-Reflexion und -Duplikation stehen auch in [DLMF §5.5](https://dlmf.nist.gov/5.5).

## 4. Herleitung der Koordinaten und ihrer Laurentreihe

### 4.1 Gerade und ungerade Perioden

Schreibe
\[
u=\frac{d_0f_0+d_4f_4}{P},\qquad
v=\frac{d_1f_1+d_3f_3}{P}.
\tag{8}
\]
Dann
\[
\frac BP=-\frac{29}{3}-2u+2v,\qquad
\frac NP=-\frac{29}{3}-2u-2v.
\]
Die beiden Hodgebedingungen für \(H\), nach Division durch \(P\), sind
\[
A-\frac{29}{3}(C+1)-2(C+1)u+2(C-1)v=0,
\]
\[
-2(C+1)u'+2(C-1)v'=0.
\]
Folglich
\[
\boxed{p=\frac{v'}{u'},\qquad z=2(v-pu).}
\tag{9}
\]
Die Nenner sind auf \(I\) nicht null: Aus \(r=B/P\), \(r'>0\) und \(v'<0\) folgt \(u'=v'-r'/2<0\).

### 4.2 Hilfsvariable für die exakte Rechnung

Nur zur Berechnung setzen wir
\[
x=\psi/\tau.
\]
Diese transzendente Änderung der **Hilfsvariable** wird nicht als rationale Änderung des Dworkparameters ausgegeben. Die arithmetischen Koordinaten bleiben die rationalen Ausdrücke (1) in der fest markierten Betti-Linie.

Mit (6) gilt
\[
u=\frac{H_0(\kappa x^6)/(18x^2)
             +(4/3)x^2H_4(\kappa x^6)}
            {H_2(\kappa x^6)},
\quad
v=\frac{H_1(\kappa x^6)/x
             +8xH_3(\kappa x^6)}
            {H_2(\kappa x^6)}.
\tag{10}
\]
Der gemeinsame Faktor \(dx/d\psi\) kürzt sich in \(v'/u'\).

Die ersten Koeffizienten der fünf Reihen sind
\[
(c_{0,1},c_{1,1},c_{2,1},c_{3,1},c_{4,1})
=\left(\frac1{720},\frac4{315},\frac{81}{2240},
       \frac{64}{945},\frac{625}{6048}\right).
\]
Daraus folgen
\[
\begin{aligned}
u&=\frac1{18x^2}+\frac43x^2
       -\frac{701\kappa}{362880}x^4+O(x^8),\\
v&=\frac1x+8x-\frac{473\kappa}{20160}x^5+O(x^7),\\
p&=9x-72x^3+216x^5+
       \left(\frac{963\kappa}{2240}-1728\right)x^7+O(x^9),\\
z&=\frac1x+24x-48x^3+
       \left(384-\frac{151\kappa}{2520}\right)x^5+O(x^7).
\end{aligned}
\tag{11}
\]

Insbesondere ist \(p\) bei \(\psi=0\) holomorph mit
\(p(0)=0\), \(p'(0)=9/\tau\ne0\). Der inverse Funktionensatz liefert eine holomorphe lokale Umkehrung. Hier ist \(p=0\) der Fermat-Randpunkt des betrachteten offenen Intervalls; die Dworkfaser selbst ist dort glatt.

Die Reiheninversion ergibt
\[
x=\frac p9+\frac8{729}p^3+\frac{56}{19683}p^5+
\left(\frac{1600}{1594323}
-\frac{107\kappa}{10713850560}\right)p^7+O(p^9).
\]
Einsetzen liefert die entscheidende Reihe:
\[
\boxed{
z(p)=\frac9p+\frac{16}{9}p+\frac{40}{729}p^3+
\frac{368640-7\kappa}{34012224}p^5+O(p^7).}
\tag{12}
\]
Alle Funktionen haben die entsprechende gerade beziehungsweise ungerade Parität; es fehlt kein gerader Zwischenterm. Die nicht berücksichtigten Koeffizienten \(c_{m,n}\), \(n\ge2\), beginnen in (10) erst spät genug, um keinen der ausgeschriebenen Terme zu verändern.

Das Programm leitet (12) in exakter rationaler Symbolrechnung her. Zusätzlich berechnet es \(A,C\) unmittelbar über die beiden Periodendeterminanten und prüft, dass daraus exakt dieselben \(p,z\) wie in (9) entstehen.

## 5. Beweis des arithmetischen Hindernisses

Der Keim
\[
w(p)=\frac{z(p)-9/p-(16/9)p-(40/729)p^3}{p^5}
\]
ist bei null holomorph und besitzt den transzendenten Wert
\[
w(0)=\frac{368640-7\kappa}{34012224}.
\]

Angenommen, \(z\) wäre algebraisch über \(\overline{\mathbf Q}(p)\). Dann wäre auch \(w\) algebraisch darüber. Nach Beseitigung der Nenner gäbe es eine nichtnull Relation
\[
P(p,w(p))=0,\qquad P\in\overline{\mathbf Q}[p,Y].
\]
Teile aus \(P\) die maximale gemeinsame Potenz von \(p\) aus. Dann ist \(P(0,Y)\) ein nichtnull Polynom. Stetige Auswertung bei null liefert
\[
P(0,w(0))=0.
\]
Dies würde \(w(0)\) algebraisch machen, ein Widerspruch. Das beweist Satz A ohne eine zusätzliche Annahme über Puiseuxreihen.

Wegen der birationalen Transformation (1)–(2) gilt derselbe Ausschluss für jede nichttriviale Polynomrelation über \(\overline{\mathbf Q}\) zwischen \(A\) und \(C\). Eine Relation auf irgendeinem offenen Teilintervall würde durch analytische Fortsetzung die gerade ausgeschlossene Keimrelation ergeben.

## 6. Endlich viele Schnittpunkte mit jeder festen algebraischen Kurve

Sei \(R\in\overline{\mathbf Q}[U,V]\setminus\{0\}\). Die Funktion
\[
g(\psi)=R(A(\psi),C(\psi))
\]
ist reell analytisch auf \(I\) und nach Satz A nicht identisch null. Sie besitzt dort zunächst nur isolierte Nullstellen. Für Endlichkeit müssen mögliche Häufungen an den beiden Rändern ausgeschlossen werden.

Bei \(\psi=0\) sind die Fermatperioden holomorph; \(A,C\) sind Quotienten ihrer Wronskianausdrücke und somit meromorph. Auch \(g\) ist daher meromorph bei null.

Bei \(\psi=1\) lautet die aus (4) unmittelbar folgende Differentialgleichung
\[
\left(\partial_\psi^5-\psi(\psi\partial_\psi+1)^5\right)f=0.
\tag{13}
\]
Ausgeschrieben:
\[
(1-\psi^6)f^{(5)}-15\psi^5f^{(4)}
-65\psi^4f^{(3)}-90\psi^3f''
-31\psi^2f'-\psi f=0.
\]
Dies ist regulär singulär. Bei \(t=1-\psi\) ist das Indizialpolynom
\[
-3\rho(\rho-1)(\rho-2)(\rho-3)(2\rho-3),
\]
also mit Exponenten \(0,1,2,3,3/2\).

Die **tatsächliche** lokale Monodromie ist die involutorische Picard–Lefschetz-Spiegelung \(T_0\), nicht nur eine numerisch erkannte Matrix. Auf der Doppelüberdeckung \(\xi=\sqrt{1-\psi}\) ist die Monodromie trivial. Reguläre Singularität gibt moderates Wachstum; eine einwertige holomorphe Lösung auf der punktierten \(\xi\)-Scheibe mit diesem Wachstum ist meromorph bei null. Hier sind wegen der nichtnegativen Exponenten die Perioden sogar holomorph, aber Meromorphie genügt. Ableitungen nach \(\psi\) bleiben meromorph in \(\xi\). Deshalb sind \(A,C\), und damit \(g\), meromorph in \(\xi\).

Ein nichtnull meromorpher Keim hat keine gegen seinen Mittelpunkt häufenden Nullstellen. Somit können die Nullstellen von \(g\) weder bei \(\psi=0\) noch bei \(\psi=1\) häufen. Auf jedem kompakten inneren Teilintervall sind sie ebenfalls endlich. Zusammen beweist dies Satz B.

**Reichweite.** Für jede feste algebraische Bedingung gibt es somit nur endlich viele mögliche Hodge-Richtungen auf diesem Segment. Die Aussage ist nicht gleichbedeutend mit Endlichkeit aller rationalen Punkte: Es gibt abzählbar viele verschiedene algebraische Bedingungen, und die endliche Schnittmenge hängt von \(R\) ab. Es werden kein expliziter Grad-/Höhenbound und kein effektiver Algorithmus zur Entscheidung der Rationalität dieser Schnittpunkte behauptet. Die folgende Ergänzung gibt jedoch eine nicht effektive Schranke allein in Abhängigkeit vom Grad.

### 6.1 Eine uniforme Schranke für jeden festen algebraischen Grad

Verwende auf der gesamten reellen Strecke die Koordinate \(\xi=\sqrt{1-\psi}\). Der Fermatpunkt entspricht \(\xi=1\), der Konifoldpunkt \(\xi=0\). Die zuvor gewählten analytischen Zweige von \(A(1-\xi^2),C(1-\xi^2)\) sind auf einer komplexen Umgebung von \([0,1]\) meromorph. Auf dem offenen reellen Intervall haben sie keine Pole. Nach Verkleinerung der Umgebung bleiben nur mögliche Randpole. Wähle eine ganze Zahl \(m\), die deren Ordnungen für beide Funktionen beschränkt, und setze \(h(\xi)=\xi^m(1-\xi)^m\).

Für festen Grad \(D\) ist der tatsächliche **Bildraum**
\[
W_D=\left\{h(\xi)^D R\bigl(A(1-\xi^2),C(1-\xi^2)\bigr):
R\in\mathbf C[U,V],\ \deg R\le D\right\}
\]
ein endlichdimensionaler komplexer Raum holomorpher Funktionen auf einer gemeinsamen Umgebung von \([0,1]\). Ein möglicher komplexer Kern der Einsetzungsabbildung ist bereits herausquotientiert. Insbesondere wird keine Nichtalgebraizität der Kurve über \(\mathbf C\) vorausgesetzt.

Versehen wir \(W_D\) mit einer beliebigen Norm, so ist seine Einheitssphäre kompakt. Für jedes Element \(f\) dieser Sphäre ist \(f\) nicht die Nullfunktion. Man kann innerhalb der gemeinsamen Umgebung ein relativ kompaktes Gebiet mit stückweise glattem Rand wählen, das \([0,1]\) enthält, auf dessen Rand \(f\) nicht verschwindet. Dort besitzt \(f\) endlich viele Nullstellen. Wegen der Endlichdimensionalität impliziert Normnähe die gleichmäßige Nähe auf diesem festen Rand. Für alle hinreichend nahen Elemente \(g\in W_D\) ist deshalb \(g-f\) dort kleiner als \(|f|\); Rouchés Satz beschränkt die Zahl ihrer Nullstellen im Gebiet durch dieselbe endliche Zahl. Die Nullstellenzahl auf \([0,1]\), einschließlich Vielfachheiten, ist folglich auf einer Umgebung von \(f\) gleichmäßig beschränkt.

Eine endliche Überdeckung der kompakten Einheitssphäre ergibt eine gemeinsame Schranke \(N(D)\) für alle nichtnull Funktionen aus \(W_D\). Für jedes nichtnull \(R\) mit algebraischen Koeffizienten sichert Satz A, dass seine Bildfunktion tatsächlich nicht null ist. Der Polausgleich \(h^D\) hat auf \((0,1)\) keine Nullstellen und verändert dort die betrachtete Nullstellenmenge nicht. Damit gilt die behauptete Graduniformität.

Dieser Existenzbeweis liefert keinen berechneten Wert für \(N(D)\) und keine uniforme Schranke für alle Grade zugleich.

## 7. Ergänzung: die exakte monotone und konvexe Norm

Die tatsächliche Gramform auf \(\operatorname{span}(\alpha,\beta_0,\beta_3)\) ist
\[
G_S=\frac1{18}
\begin{pmatrix}3&-29&-29\\-29&3&579\\-29&579&3\end{pmatrix}.
\]
Daher
\[
54Q(H,H)
=(3A-29(C+1))^2+32(C+1)^2-864(C-1)^2.
\]
Einsetzen von (1) ergibt (3).

Aus (9) und \(p'>0\), \(u'<0\) folgen
\[
z_p=-2u<0,\qquad z_{pp}=-2u'/p'>0.
\]
Bei \(\psi\uparrow1\) ist \(D/P=u+16/3-v\to0\) und \(p\to1\), also
\[
z(1^-)=2(v(1)-u(1))=32/3.
\]
Somit ist \(z>32/3>0\) auf \((0,1)\). Für die Norm folgt
\[
F_p=\frac{zz_p}{3}+\frac{32p}{27},\qquad
\boxed{F_{pp}=\frac{z_p^2+zz_{pp}}{3}+\frac{32}{27}>0.}
\]

Zur strikten Negativität von \(F_p\) genügt eine einfache bereits verfügbare Schranke. R13 beweist \(d_1/d_3>6\). Mit (6) folgt \(d_1^2>48\), also \(d_0>8/3\). Die dortige positive Reihenmajorante ergibt \(H_2(1)<2\). Da \(H_0(1)\ge1\),
\[
u(1)\ge d_0\,H_0(1)/H_2(1)>4/3.
\]
Daher
\[
F_p(1^-)
=-\frac{64}{9}u(1)+\frac{32}{27}
<-\frac{224}{27}<0.
\]
Wegen \(F_{pp}>0\) gilt sogar \(F_p(p)<F_p(1^-)<0\) für jedes \(p<1\). Dies beweist Satz C.

Die genaue Anfangsentwicklung lautet
\[
F(p)=\frac{27}{2p^2}-\frac{32}{3}
+\frac{104}{81}p^2+O(p^4).
\]
Für die ursprüngliche Norm \(q(C)\) erhält man
\[
q(C)\sim\frac{216}{(C+1)^2}\quad(C\to-1^-),\qquad
q(C)\sim\frac{32}{9}C^2\quad(C\to-\infty).
\]
Sie ist deshalb koerziv und besitzt mindestens ein globales Minimum im Inneren. Ihr exakter minimaler Wert oder seine Eindeutigkeit wird nicht aus der Konvexität von \(F\) abgeleitet: Die Normalisierungen sind verschieden.

Für einen tatsächlichen rationalen Hodgevektor \(a\alpha+b\beta_0+d\beta_3\), \(d\ne0\), lautet die skalierungsinvariante Folgerung
\[
\frac{Q(a\alpha+b\beta_0+d\beta_3)}{(b-d)^2}>\frac{32}{9}.
\]
Diese ist eine strukturelle Normbedingung, kein neuer endlicher Suchlauf und keine Ersatzbehauptung für die automatische Normsperre bis 1000.

## 8. Nachprüfbarkeit und offener Rest

`r15_perioden_normkurve.py` prüft die Gamma-Reduktion, rationale Koordinatentransformation, Gramidentität, beide Herleitungen von \(p,z\), Reiheninversion, den ersten transzendenten Laurentkoeffizienten, das Indizialpolynom und die Normformeln exakt. Die Ausgabe steht in `r15_perioden_normkurve_zertifikat.json`. Es werden keine Gleitkommawerte zur Rationalitätserkennung verwendet.

Die neuen Schlüsse betreffen die Struktur der offenen Kurve und ihre endlichen Schnitte mit fest gewählten algebraischen Bedingungen. Sie entscheiden weiterhin nicht, ob es irgendein \(p\in\mathbf Q\cap(0,1)\) mit \(z(p)\in\mathbf Q\) gibt. Selbst eine solche rationale Hodge-Linie müsste anschließend durch einen algebraischen Zyklus realisiert werden, um den verbleibenden Hodge-Vermutungsrest dieser Faser zu schließen.
