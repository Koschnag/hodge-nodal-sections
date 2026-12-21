# Hodge-Vermutung — Forschungsrunde R11

4. Dezember 2026. Manuelle Fortsetzung nach R09 und Abgleich mit der inzwischen ausgeführten automatischen R10.

## Ergebnis

Die allgemeine rationale Hodge-Vermutung ist durch diese Runde nicht bewiesen oder widerlegt. Innerhalb der untersuchten Dwork-Familie sind zwei neue Schritte abgeschlossen:

1. **Der gesamte bisherige quadratische Trägeransatz ist außerhalb eines Ausnahmeparameters ausgeschlossen.** Für \(\psi^6\notin\{0,1,1/4\}\) und jeden \(\lambda\in\mathbf P^1\) haben die Schnitte \(x_0x_1=\lambda x_2x_3\) in der vierten Homologie der Dwork-Sextik ausschließlich die Hyperflächenrichtung als Bild. Dies umfasst die allgemeinen, die besonderen nodalen und die beiden zerfallenden Grenzfasern sowie alle Koordinatenpermutationen dieser Bauart. Es ist keine Aussage über beliebige Quadrikgleichungen.
2. **Die gesamte rationale Hodgefrage des invarianten Rang-fünf-Blocks ist auf dem reellen Intervall auf zwei explizite Rationalitätsbedingungen reduziert.** Ein vierdimensionaler rationaler Unterraum enthält dort keine nichtnull Hodgeklasse. Alle verbleibenden Kandidaten liegen in einem genau bestimmten rationalen Dreierraum. Ein nichtnull rationaler Hodgevektor existiert genau dann, wenn die beiden unten angegebenen Funktionen \(A(\psi)\) und \(C(\psi)\) gleichzeitig rationale Werte haben.

Im Ausnahmefall \(\psi^6=1/4,\lambda^6=-1\) haben die quadratischen Schnitte einen Defekt von genau acht. Ihre vierte Homologie besitzt Dimension zehn und ist algebraisch erzeugt. Welches Bild die acht zusätzlichen Richtungen auf der Dwork-Sextik haben, ist noch offen.

Außerdem wurde der ältere modulare Ausschluss aus R06 unabhängig geprüft: Im dort untersuchten, anderen Rang-vier-Block können rationale Hodgeklassen nur bei algebraischen Parametern auftreten. Dieser Satz liefert keine algebraischen Zyklusrepräsentanten und wird nicht auf den invarianten Rang-fünf-Block übertragen.

## Gemeinsame Begriffe und bisheriger Stand

Die Familie lautet

\[
X_\psi=\left\{\sum_{i=0}^5x_i^6-6\psi\prod_{i=0}^5x_i=0\right\}
\subset\mathbf P^5,\qquad \psi^6\ne1.
\]

Mit \(h\) ist die Hyperflächenklasse gemeint. Der primitive Teil der vierten Kohomologie enthält die von \(h^2\) verschiedene offene Zyklusfrage. Die Diagonalgruppe
\[
G=\ker(\mu_6^6\xrightarrow{\prod}\mu_6)/\mu_6
\]
wirkt auf der Familie. Ihr primitiver invarianter Raum \(V\) hat Rang fünf und Hodgezahlen \((1,1,1,1,1)\).

Davon verschieden ist der große durchgehend reine \((2,2)\)-Teil von Rang 1170. Der in R09 auditierte lineare Trägerbeweis erzeugt davon 720 Dimensionen algebraisch; die übrigen 450 Dimensionen sind dadurch nicht erledigt. R11 beweist ihre Nichtalgebraizität ebenfalls nicht. Es beweist, dass die jetzt untersuchte quadratische Bauart bei den angegebenen Parametern keine primitiven Klassen erzeugen kann.

Die automatische Runde R10 wurde am 4. Dezember nach dem manuellen R09-Bericht tatsächlich ausgeführt und separat gespeichert. Sie konstruierte die kleine Auflösung allgemeiner quadratischer Schnitte und berechnete deren Kohomologie. R11 übernimmt diese Arbeit nicht ungeprüft: Die Betti-Zahlen werden unten über einen zweiten, adjungierten Defektsatz rückkontrolliert. Der entscheidende neue Schritt untersucht sämtliche zusätzlichen Knotenkonfigurationen, einschließlich des doppelten Torusorbits.

## Die neue geometrische Rechnung in Zahlen

Die kleine Auflösung beseitigt die sechs festen Vertexknoten jeder endlichen, von null verschiedenen Schnittfaser. Für die danach verbleibenden \(N\) Knoten ist die Auswertung globaler adjungierter Sektionen vom Grad acht entscheidend:

\[
\delta=N-\operatorname{rank}(\mathrm{ev}_8).
\]

| Zusätzliche Knoten | \(N\) | Exakter Rang | Defekt \(\delta\) | \(b_4(Y_\lambda)\) |
|---|---:|---:|---:|---:|
| Keine | 0 | 0 | 0 | 2 |
| Randgitter bei \(\lambda^6=1\) | 36 | 36 | 0 | 2 |
| Einfacher Torusorbit | 216 | 216 | 0 | 2 |
| Zwei Torusorbits bei \(\psi^6=1/4,\lambda^6=-1\) | 432 | 424 | 8 | 10 |

Die Formel wird auf einem glatten Projektivbündel angewandt. Ihr Geltungsgrund ist Rams, Theorem 4.1, mit den unten einzeln bewiesenen Kohomologieverschwindungen. Eine Formel für Hypersurfaces in \(\mathbf P^4\) wurde nicht ungeprüft übertragen.

Die Ränge werden über endliche Charakterbasen exakt berechnet. Für den Zwei-Orbit-Fall ist außerdem bewiesen, dass alle globalen adjungierten Sektionen von den enumerierten Grad-8-Polynomen erfasst werden. Das sichert auch die obere Schranke 424.

## Die neue analytische Reduktion

Sei \(\alpha\) die ausdrücklich aus Fermatebenen konstruierte rationale Klasse aus R05. Für \(\zeta=e^{2\pi i/6}\) seien \(\beta_j\) ihre Monodromietransporte um \(\zeta^j\), mit geometrisch rotierten radialen Zugängen. Alle Perioden verwenden denselben festen Vergleichsfaktor:

\[
P=Q(\alpha,\omega_\psi)/c,\qquad
B_j=Q(\beta_j,\omega_\psi)/c,\qquad c\ne0.
\]

Auf \(0<\psi<1\) gilt

\[
\operatorname{Hdg}_{\mathbf Q}(V_\psi)
\subset
\operatorname{span}_{\mathbf Q}
(\alpha_\psi,\beta_{0,\psi},\beta_{3,\psi}).
\]

Setze \(W=PB_0'-P'B_0>0\). Dann ist

\[
h_\psi=A(\psi)\alpha_\psi+
C(\psi)\beta_{0,\psi}+\beta_{3,\psi}
\]

der eindeutig so normierte reelle Hodgegenerator, mit

\[
A=\frac{B_0B_3'-B_0'B_3}{W},
\qquad
C=\frac{B_3P'-B_3'P}{W}.
\]

Die Restfrage lautet exakt

\[
\boxed{
\operatorname{Hdg}_{\mathbf Q}(V_\psi)\ne0
\iff A(\psi),C(\psi)\in\mathbf Q
}\qquad(0<\psi<1).
\]

Es wurde nicht behauptet, dass diese beiden Funktionen niemals zugleich rational sind. Für jedes reelle \(\psi\) existiert eine reelle Hodge-Linie; offen ist, ob sie eine rationale Klasse enthält. Für die angestrebte arithmetische Gegenbeweisroute wäre zusätzlich die Transzendenz des Parameters \(\psi\) nachzuweisen.

## Prüfungsumfang

Die beiden neuen Beweise stehen in den folgenden Teilen vollständig. Die geometrische Defektformel wurde an einer Primärquelle überprüft; ihre Voraussetzungen wurden für das konkrete Modell hergeleitet. Die endlichen Knotenauswertungen wurden von Root und einem weiteren Agenten unabhängig berechnet. Die Gammaidentitäten, Koeffizientenquotienten, Phasen und Wronskians wurden ebenfalls unabhängig hergeleitet und symbolisch kontrolliert.

Die Arbeit enthält keine formale Verifikation durch einen Beweisassistenten, keine externe Begutachtung und keinen Anspruch auf erstmalige Entdeckung. Modellübereinstimmung allein wird nicht als Beweisgrund verwendet; maßgeblich sind die ausgeschriebenen Argumente, Primärsätze und exakten Rechnungen.

---

## Teil A — Vollständiger Beweis für die quadratischen Träger

Unabhängige Prüfung und Ableitung, 4. Dezember 2026. Grundlage sind die vollständig gelesene automatische Runde R10 sowie die Singularitätenklassifikation R09. Kein allgemeiner Beweis oder Gegenbeweis der Hodge-Vermutung.

### 1. Ergebnis

Sei \(X_\psi\) die glatte Dwork-Sextik, \(\psi\ne0\), \(\psi^6\ne1\), und
\[
Y_\lambda=X_\psi\cap\{x_0x_1=\lambda x_2x_3\}.
\]
Die kleine Auflösung der sechs festen Vertexknoten liegt als Hypersurface
\(Z_\lambda\in|6\xi|\) im glatten projektiven Vierfalt
\[
W=\mathbf P_{\mathbf P^1}
\bigl(\mathcal O(-1)^{\oplus2}\oplus\mathcal O^{\oplus2}\bigr),
\]
mit Geradenkonvention, \(\xi=c_1(\mathcal O_W(1))\) und
\(f=\pi^*c_1(\mathcal O_{\mathbf P^1}(1))\).

**Die Grad-8-Defektformel ist auf diesem nichtamplen Modell gültig.**
Für die Menge \(\Sigma\) der zusätzlichen Knoten und \(N=|\Sigma|\) gilt
\[
\delta=N-\operatorname{rank}
\bigl(H^0(W,\mathcal O_W(8\xi))\longrightarrow
\mathcal O_W(8\xi)|_\Sigma\bigr).
\]
Eine große Auflösung \(\widehat Z\) erfüllt
\[
h^{2,0}(\widehat Z)=0,\qquad
h^{1,1}(\widehat Z)=2+N+\delta,\qquad
b_4(Z)=b_4(Y_\lambda)=2+\delta.
\]

Die exakte Auswertung ergibt:

| Zusätzliche Knoten nach kleiner Auflösung | \(N\) | Auswertungsrang | \(\delta\) |
|---|---:|---:|---:|
| Keine | 0 | 0 | 0 |
| Randgitter, \(\lambda^6=1\) | 36 | 36 | 0 |
| Einfacher Torusorbit | 216 | 216 | 0 |
| Zwei Torusorbits, \(\psi^6=1/4,\lambda^6=-1\) | 432 | 424 | 8 |

Für \(\psi^6\ne0,1,1/4\) gilt deshalb für **sämtliche** \(\lambda\in\mathbf P^1\):
\[
\boxed{
\operatorname{im}\bigl(H_4(Y_\lambda,\mathbf Q)
\longrightarrow H_4(X_\psi,\mathbf Q)\bigr)
=\mathbf Q\,\mathrm{PD}(h^2).
}
\]
Dies schließt beliebige algebraische Flächen auf diesen quadratischen Trägern als Erzeuger primitiver Klassen aus. Für den Sonderfall mit Defekt acht ist der Pushforward der acht zusätzlichen Richtungen separat zu bestimmen.

### 2. Die Primärquelle und alle Voraussetzungen

Verwendet wird Sławomir Rams, *Defect and Hodge numbers of hypersurfaces*,
Theorem 4.1, arXiv:math/0702114:
https://arxiv.org/pdf/math/0702114 .
Die im Original geprüfte Stelle steht auf PDF-Seite 10, gedruckte Manuskriptseite 9. Der Satz verlangt keine Ample-Hypothese. Stattdessen fordert er:
\[
\begin{aligned}
&H^i(\mathcal O_W(-Z))=0\quad(i\le3),\qquad
H^j(\mathcal O_W(-2Z))=0\quad(j\le2),\\
&H^2(\Omega_W^1)=0,\qquad
H^i(\Omega_W^1(-Z))=0\quad(i=1,2,3).
\end{aligned}
\]
Er gibt \(h^{1,1}(\widehat Z)=h^1(\Omega_W^1)+N+\delta+
h^3(\mathcal O_W(-2Z))\). Für gewöhnliche Doppelpunkte ist das verwendete Ideal das gewöhnliche reduzierte Knotenideal.

Die folgende Prüfung ist eine eigene Berechnung für unser konkretes Projektivbündel.

#### Kanonisches Bündel und Linienbündel-Kohomologie

Setze \(E=\mathcal O(-1)^{\oplus2}\oplus\mathcal O^{\oplus2}\).
Die relative Eulerfolge in Geradenkonvention ist
\[
0\longrightarrow\mathcal O_W
\longrightarrow \pi^*E\otimes\mathcal O_W(\xi)
\longrightarrow T_{W/\mathbf P^1}\longrightarrow0.
\]
Ihre Determinante und die Tangentialfolge über \(\mathbf P^1\) liefern
\[
K_W=-4\xi,
\]
weil \(\det E=\mathcal O(-2)\) und \(K_{\mathbf P^1}=\mathcal O(-2)\)
sich in der kanonischen Formel aufheben. Insbesondere
\[
K_W+Z=2\xi,\qquad K_W+2Z=8\xi.
\]

Für \(k\ge0\) gilt
\[
R^q\pi_*\mathcal O_W(k\xi)=0\quad(q>0),\qquad
\pi_*\mathcal O_W(k\xi)=\operatorname{Sym}^k E^*.
\]
Die rechte Seite ist eine direkte Summe von \(\mathcal O_{\mathbf P^1}(i)\)
mit \(0\le i\le k\). Daher besitzt \(\mathcal O_W(2\xi)\) ebenso wie
\(\mathcal O_W(8\xi)\) keine höhere Kohomologie. Serre-Dualität ergibt
\[
H^i(\mathcal O_W(-6\xi))=
H^i(\mathcal O_W(-12\xi))=0\quad(i<4).
\]
Das prüft die erste Voraussetzungsgruppe und zugleich das Verschwinden des
zusätzlichen Terms \(h^3(\mathcal O_W(-2Z))\).

#### Die differentialgeometrischen Verschwindungen

Das Projektivbündel besitzt ausschließlich diagonale Hodgezahlen. Das folgt
direkt aus der Projektivbündelformel über \(\mathbf P^1\). Somit
\[
H^2(\Omega_W^1)=H^{1,2}(W)=0,\qquad h^1(\Omega_W^1)=2.
\]

Durch Serre-Dualität genügt für die übrige Voraussetzung
\[
H^j(T_W(2\xi))=0\quad(j=1,2,3).
\]
Twisten der Eulerfolge liefert
\[
0\longrightarrow\mathcal O_W(2\xi)
\longrightarrow\pi^*E\otimes\mathcal O_W(3\xi)
\longrightarrow T_{W/\mathbf P^1}(2\xi)\longrightarrow0.
\]
Nach Pushforward sind die Summanden des mittleren Terms
\(\mathcal O_{\mathbf P^1}(i)\) oder
\(\mathcal O_{\mathbf P^1}(i-1)\), \(0\le i\le3\).
Selbst der kleinste Grad ist \(-1\), dessen erste Kohomologie auf
\(\mathbf P^1\) verschwindet. Höhere direkte Bilder verschwinden ebenfalls.
Die beiden linken Terme haben also keine höhere Kohomologie; dasselbe gilt
für \(T_{W/\mathbf P^1}(2\xi)\).

Schließlich gilt
\[
0\longrightarrow T_{W/\mathbf P^1}(2\xi)
\longrightarrow T_W(2\xi)
\longrightarrow\mathcal O_W(2\xi+2f)\longrightarrow0.
\]
Auch der rechte Term hat keine höhere Kohomologie, da sein Pushforward
eine Summe von \(\mathcal O(i+2)\) ist. Somit sind alle geforderten
Verschwindungen bewiesen. Hier wird die Semiampleness von \(\xi\) nicht
mit Ampleness verwechselt.

#### \(h^{2,0}\) und der Übergang zur singulären Homologie

Blase die Knoten im glatten \(W\) auf. Bei einem Knoten ist
\(\widehat Z=p^*Z-2E\); auf der vierdimensionalen Aufblasung ist
der neue Ausnahmeort \(\mathbf P^3\). Für \(\mathcal O(2E)\) verschwinden
die höheren direkten Bilder, da auf \(\mathbf P^3\) die relevanten
negativen Twists \(-1,-2\) keine Kohomologie besitzen. Deshalb bleibt
\(H^3(\mathcal O(-Z))=0\) beim Übergang zur Aufblasung erhalten.
Aus
\[
0\to\mathcal O_{\widehat W}(-\widehat Z)
\to\mathcal O_{\widehat W}\to\mathcal O_{\widehat Z}\to0
\]
und \(H^2(\mathcal O_{\widehat W})=0\) folgt
\(H^2(\mathcal O_{\widehat Z})=0\). Damit ist die gesamte zweite
Kohomologie vom Typ \((1,1)\).

Jede Ausnahmefläche in \(\widehat Z\) ist
\(E_p\simeq\mathbf P^1\times\mathbf P^1\), mit Normalbündel
\(\mathcal O(-1,-1)\). Ihre Divisorklassen sind unabhängig: Jede
schneidet eine Linie in genau dieser Ausnahmefläche mit \(-1\),
während die anderen Ausnahmeflächen disjunkt sind.
Die Homologiesequenz des Auflösungsquadrats gibt
\[
H_4\Bigl(\coprod E_p\Bigr)\longrightarrow H_4(\widehat Z)
\longrightarrow H_4(Z)\longrightarrow H_3\Bigl(\coprod E_p\Bigr)=0.
\]
Die erste Abbildung ist nach der eben genannten Unabhängigkeit injektiv.
Also ist \(b_4(Z)=2+\delta\). Die vorherige kleine Auflösung der sechs
Vertexknoten verändert \(H_4\) nicht, da ihre Ausnahmefasern \(\mathbf P^1\)
sowohl \(H_4\) als auch \(H_3\) gleich null haben. Daher gilt
\(H_4(Z)\cong H_4(Y_\lambda)\).

### 3. Exakte Knotenauswertung

#### Ein Torusorbit: Rang 216

Im Chart \(x_5=1\) lassen sich am Knoten
\[
x_1=\lambda x_2x_3/x_0,\qquad
x_4=(\psi\lambda x_2^2x_3^2)^{-1}
\]
einsetzen. Die sechsten Potenzen der verbleibenden Koordinaten sind
\(x_0^6=a\), \(x_2^6=x_3^6=b\), mit \(a,b\ne0\). Die
sechsten Wurzelwahlen von \(x_0,x_2,x_3\) parametrisieren den
216-elementigen Knotenorbit.

Ein homogenes Monom \(x^m\) vom Grad acht besitzt auf diesem Orbit,
bis auf einen nichtnull konstanten Faktor, den Charakter
\[
r(m)=
\bigl(m_0-m_1,\ m_1+m_2-2m_4,\ m_1+m_3-2m_4\bigr)\pmod6.
\]
Die endliche exakte Enumeration trifft alle \(216\) Charaktere.
Verschiedene Charaktere der endlichen Gruppe sind linear unabhängig;
der Auswertungsrang ist also \(216\). Jede verwendete Monomauswertung
ist eine wirkliche globale Sektion von \(\mathcal O_W(8\xi)\), als Pullback
eines Polynoms aus \(\mathbf P^5\). Es genügt diese explizite surjektive
Teilmenge; eine zusätzliche Gleichheit aller globalen Sektionen wird
für die Surjektivität nicht vorausgesetzt.

Das unabhängige Skript zählt außerdem die Ränge \(188,210,216\)
in den Graden \(6,7,8\).

#### Die 36 Randknoten: explizite Interpolation

Bei \(\lambda^6=1\) liegen die Knoten im Chart \(x_0=1\), mit
\(x_4=x_5=0\), \(x_2^6=x_3^6=-1\) und
\(x_1=\lambda x_2x_3\). Für \(0\le i,j\le5\) setze \(k=\min(i,j)\).
Das Grad-8-Monom
\[
x_0^{8-\max(i,j)}x_1^k x_2^{i-k}x_3^{j-k}
\]
wertet sich dort zu \(\lambda^k x_2^i x_3^j\) aus.
Diese 36 Funktionen sind die vollständige Charakterbasis des
\(6\times6\)-Gitters, bis auf nichtnull Skalare. Also hat die
Auswertung Rang 36 und der Defekt ist null.

#### Zwei Torusorbits: Rang 424, Defekt acht

Für den exakten Rang, einschließlich seiner oberen Schranke, muss hier
zusätzlich feststehen, dass alle globalen Sektionen durch Polynome erfasst
werden. Die Restriktionsfolge der Quadrik in \(\mathbf P^5\) liefert
\[
h^0(Q_\lambda,\mathcal O(8))
=\binom{13}{5}-\binom{11}{5}=825.
\]
Der Pullback nach \(W\) ist injektiv, da \(W\to Q_\lambda\) surjektiv ist.
Andererseits ergibt die Projektivbündelformel
\[
h^0(W,\mathcal O_W(8\xi))
=\sum_{j=0}^8(j+1)^2(9-j)=825.
\]
Folglich ist der Pullback ein Isomorphismus. Die Enumeration aller
Grad-8-Monome berechnet also den vollständigen Auswertungsrang; weitere
Sektionen können ihn nicht erhöhen.

Für \(\psi^6=1/4,\lambda^6=-1\) lauten die beiden Paare
\[
(a_+,b_+)=(1+i,1-i),\qquad
(a_-,b_-)=(1-i,1+i).
\]
Schreibe die drei ganzzahligen Exponenten des Monoms als \(E=6q+r\),
mit \(0\le r_\nu<6\). Innerhalb eines festen Charakters können die
Basiswerte beider Orbitzeilen getrennt durch nichtnull Skalare
normiert werden. Der Quotient der verbleibenden Monomwerte ist
\[
\left(\frac{a_+}{a_-}\right)^{q_0}
\left(\frac{b_+}{b_-}\right)^{q_1+q_2}
=i^{q_0-q_1-q_2}.
\]
Somit hat die Zweizeilenmatrix für diesen Charakter genau dann Rang
zwei, wenn mindestens zwei verschiedene Exponenten modulo vier auftreten.
Die unabhängige Enumeration aller Grad-8-Monome ergibt 208 Charaktere
mit Rang zwei und acht mit Rang eins. Gesamt:
\[
\operatorname{rank}(\mathrm{ev}_8)=208\cdot2+8=424,\qquad\delta=8.
\]

Die acht rohen Monomsignaturen sind
\[
\begin{gathered}
(2,1,3),(2,3,1),(2,3,5),(2,5,3),\\
(4,1,5),(4,3,5),(4,5,1),(4,5,3).
\end{gathered}
\]
Für eine äquivariante Identifikation mit einem Hodge-Defektmodul muss
die kanonische Linearisierung berücksichtigt werden: Die Quadrik
\(q=x_0x_1-\lambda x_2x_3\) hat unter
\((a,b,c)\mapsto(a,b+c-a,b,c,-2(b+c),0)\)
den Charakter \((0,1,1)\). Die adjungierte kanonische Form hat daher
gegenüber dem gewöhnlichen Polynom \(\mathcal O(8)\) den Twist
\((0,-1,-1)\), da die Determinante der ursprünglichen Diagonalwirkung
eins ist. Die entsprechend verschobene Achtermenge ist inversionsstabil.
Die Dimension acht und der Rang 424 hängen von dieser Konvention nicht
ab; eine Zuordnung zu Zielcharakteren darf den Twist nicht übergehen.

### 4. Warum Defekt null den gesamten primitiven Pushforward ausschließt

Auf \(W\) gilt
\[
f^2=0,\qquad \int_Wf\xi^3=1,\qquad \int_W\xi^4=2.
\]
Weil \([Z]=6\xi\), haben die zwei Divisorenklassen \(\xi,f\) auf \(Z\)
gegen die Kurvenklassen \(\xi^2,f\xi\) die Schnittmatrix
\[
\begin{pmatrix}12&6\\6&0\end{pmatrix},
\]
deren Determinante \(-36\) ist. Ihre Pullbacks bleiben auf
\(\widehat Z\) unabhängig. Sie sind außerdem unabhängig von den
Ausnahmeflächen, da sie sich trivial auf deren Kurven einschränken.

Bei \(\delta=0\) sind die \(N\) Ausnahmeflächen und diese zwei Pullbacks
also eine Basis von \(H^2(\widehat Z,\mathbf Q)\). Lefschetz \((1,1)\)
und Poincaré-Dualität liefern die entsprechenden Flächenklassen in \(H_4\).
Unter dem Morphismus nach \(X_\psi\):

- werden die Ausnahmeflächen auf Punkte kontrahiert und haben Bild null in \(H_4\);
- hat der Hyperflächendivisor Bild \(2h^2\), da \(Y_\lambda\) ein quadratischer Schnitt ist;
- ist eine allgemeine \(\mathbf P^1\)-Basisfaser eine Sextikfläche in einem linearen \(\mathbf P^3\), also hat sie Bild \(h^2\).

Die Surjektion \(H_4(\widehat Z)\to H_4(Y_\lambda)\) beweist damit die
behauptete Gleichheit des Bildes mit der ambienten Richtung.

#### Die beiden Grenzfasern

Für \(\lambda=0\) ist \(Y_0=D_0\cup D_1\), mit
\(D_i=X_\psi\cap\{x_i=0\}\). Die beiden Komponenten sind glatte
Fermat-Sextikdreifalten und ihr Schnitt eine glatte Fermat-Sextikfläche.
Die Fläche besitzt \(H_3=0\), durch schwachen Lefschetz und Dualität.
Mayer–Vietoris gibt folglich
\[
H_4(D_0)\oplus H_4(D_1)\twoheadrightarrow H_4(Y_0).
\]
Jeder der beiden Räume links bildet nur auf \(\mathbf Qh^2\) ab.
Für \(\lambda=\infty\), mit \(D_2\cup D_3\), gilt dasselbe.

### 5. Unabhängige Rückkontrolle von R10 und Grenzen

Die Inzidenzauflösung von R10 stimmt mit dem beschriebenen
Projektivbündelmodell überein. Alle Voraussetzungen ihrer Glattheit an
den sechs Vertexfasern sind korrekt. Die hier bewiesene Anwendung von
Rams liefert mit \(N=0\) unabhängig \(h^{1,1}(Z)=2\).

Weiter ist
\[
h^0(2\xi)=20,\quad h^0(8\xi)=825,\quad
h^0(T_W(2\xi))=180.
\]
Die letzten Werte ergeben sich direkt aus den beiden oben verwendeten
Euler-/Tangentialfolgen. Rams' zweite Formel liefert
\(h^{2,1}(Z)=825-20-180=625\); Adjunktion gibt \(h^{3,0}(Z)=20\).
Somit \(b_3(Z)=2(625+20)=1290\), in Übereinstimmung mit R10.
Diese Prüfung bestätigt die Betti-Zahlen unabhängig von der dortigen
äquivarianten Eulercharakteristik.

Für den Sonderfall mit 432 Knoten ist die gesamte \(H_4\) weiterhin
algebraisch erzeugt, weil die große Auflösung \(h^{2,0}=0\) hat.
Ihr Bild in \(X_\psi\) kann aber zusätzliche primitive Richtungen
enthalten oder verlieren. Der Defekt allein bestimmt dieses Bild nicht.
Die vorliegende Notiz beansprucht keine Lösung dieser letzten
Pushforwardfrage und keine allgemeine Lösung der Hodge-Vermutung.

### Reproduktion und Quellen

Das unabhängige Standardbibliothek-Skript
r11_quadratic_defect_check.py prüft die Knotenränge, die
Zwei-Orbit-Phasen, die Randinterpolation und die drei
Projektivbündel-Sektionsdimensionen exakt.

- S. Rams, *Defect and Hodge numbers of hypersurfaces*, Theorem 4.1,
  https://arxiv.org/pdf/math/0702114 .
- Als zusätzliche Kontrolle der nichtamplen Situation:
  S. Cynk, S. Rams, *Defect via differential forms with logarithmic poles*,
  Theorem 2.2, https://arxiv.org/pdf/0909.4655 .
- Die R09-Singularitätenklassifikation und das R10-Inzidenzmodell sind
  lokale eigene Arbeitsgrundlagen; die hier verwendeten
  Kohomologieverschwindungen wurden ausdrücklich neu hergeleitet.

---

## Teil B — Vollständiger Periodenbeweis

4. Dezember 2026. Manuelle Fortsetzung von R09; der Dateipräfix r10_periods entstand vor dem Abgleich mit der bereits vorhandenen automatischen R10.

### Ergebnis

Sei \(V\) der primitive \(G\)-invariante rationale Rang-fünf-Raum der glatten Dwork-Sextik. Wir verwenden die in der manuellen R05 konstruierte rationale Fermatklasse \(\alpha\), ihren flachen Transport auf

\[
U=\{\psi:\psi^6\notin[1,\infty)\}
\]

und sechs **geometrisch festgelegte** Konifoldtransporte. Setze \(\zeta=e^{2\pi i/6}\). Die bei null basierte Schleife \(\gamma_0\) läuft radial zum Punkt \(1\), umkreist diesen einmal ohne andere Singularitäten und kehrt auf demselben Zugang zurück. Für \(j=0,\ldots,5\) sei \(\gamma_j=\zeta^j\gamma_0\), und

\[
\beta_j=T_{\gamma_j}\alpha.
\]

Diese Definition stimmt mit den rotierten Schleifen aus R09 überein. Sie setzt keine ungeprüfte Gleichsetzung mit Indizes einer Companionmatrix voraus.

**Satz 1.** Für jedes \(0<\psi<1\) enthält

\[
W_\psi=\operatorname{span}_{\mathbf Q}
(\alpha_\psi,\beta_{0,\psi},\beta_{1,\psi},\beta_{2,\psi})
\]

keine nichtnull Hodgeklasse. Der Ausschluss gilt sogar für den reellen Spann dieser vier rationalen Klassen.

**Satz 2.** Die fünf Klassen

\[
(\alpha,\beta_0,\beta_1,\beta_2,\beta_3)
\]

bilden eine rationale Basis von \(V\). Auf dem gesamten Intervall \(0<\psi<1\) liegt jede rationale Hodgeklasse im festen rationalen Dreierraum

\[
\boxed{S_\psi=\operatorname{span}_{\mathbf Q}
(\alpha_\psi,\beta_{0,\psi},\beta_{3,\psi}).}
\]

Dies ist eine Reduktion der gesamten reellen Parameterfrage dieses Rang-fünf-Blocks, nicht nur der Ausschluss einer weiteren endlichen Kandidatenliste. Der verbleibende Dreierraum wird nicht ausgeschlossen: Sein reeller Spann enthält für jedes solche \(\psi\) genau die reelle Hodge-Linie. Die Rationalität dieser Linie bleibt die offene Frage.

### 1. Gemeinsame Periodennormierung und rationale Markierung

Schreibe

\[
P(\psi)=Q(\alpha,\omega_\psi)/c
=\psi^2\,{}_5F_4\!\left(
\begin{matrix}1/2,1/2,1/2,1/2,1/2\\2/3,5/6,7/6,4/3\end{matrix};\psi^6\right),
\qquad c\ne0,
\]

mit demselben tatsächlichen Skalar aus R05, und

\[
B_j(\psi)=Q(\beta_j,\omega_\psi)/c.
\]

Es wird kein individueller Faktor für einzelne Perioden gewählt. Der Skalar \(c\) darf komplex sein; alle Nullstellenbedingungen werden gemeinsam durch ihn dividiert. Koeffizienten rationaler Klassen bleiben dabei rational und insbesondere reell.

Die natürliche Symmetrie
\[
R_j:X_\psi\longrightarrow X_{\zeta^j\psi},\quad
x_0\longmapsto\zeta^{-j}x_0
\]
hat \(R_j^*\omega_{\zeta^j\psi}=\zeta^{-j}\omega_\psi\) und
\(R_j^*\alpha_{\zeta^j\psi}=(-1)^j\alpha_\psi\). Natürlichkeit des Transports auf den rotierten Schleifen liefert wie in R09

\[
\boxed{B_j(\psi)=\zeta^{2j}B_0(\zeta^{-j}\psi).}
\tag{1}
\]

Die Gleichung gilt zunächst für Keime bei null und dann auf dem rotationsinvarianten Gebiet \(U\). Die rationale Basis wird unten durch diese tatsächlichen Perioden unabhängig nachgewiesen.

Für eine reelle, insbesondere rationale flache Klasse \(v\in V\) gilt aus der Hodgefiltration und der in R05 geprüften Higgsabbildung

\[
v_\psi\in H^{2,2}
\quad\Longleftrightarrow\quad
Q(v,\omega_\psi)=\frac{d}{d\psi}Q(v,\omega_\psi)=0.
\tag{2}
\]

Die Realität der Klasse ist hier wesentlich; für beliebige komplexe Klassen ist dies nicht ohne weitere Bedingungen eine Charakterisierung des mittleren Hodgegrades.

### 2. Exakte Fermatkoeffizienten des Konifoldtransports

Für \(m=0,\ldots,4\) setze \(a_m=(m+1)/6\) und

\[
f_m(\psi)=\psi^m\sum_{n\ge0}c_{m,n}\psi^{6n},\qquad
c_{m,n}=
\frac{(a_m)_n^5}{\prod_{\ell=1}^5(a_m+\ell/6)_n}.
\tag{3}
\]

Unter den fünf Nennerparametern ist immer einer gleich eins; (3) enthält daher den üblichen Faktor \(n!\). Alle \(c_{m,n}\) sind positiv, \(c_{m,0}=1\), und

\[
\frac{c_{m,n+1}}{c_{m,n}}
={\cal R}_m(n)
=\frac{(n+a_m)^5}{\prod_{\ell=1}^5(n+a_m+\ell/6)}.
\tag{4}
\]

Diese fünf Funktionen sind die Taylorlösungen der R05-Picard–Fuchs-Gleichung mit Anfangstermen \(\psi^m\). Insbesondere \(P=f_2\).

R09 beweist auf \((0,1)\) exakt

\[
B_0=P-2D,
\quad
D(e^{-x/6})=
\frac1{18\pi^2}(*_{b=1/6,1/3,1/2,2/3,5/6}k_b)(x),
\quad
k_b(x)=e^{-(5/6-b)x}(1-e^{-x})^{b-1}.
\tag{5}
\]

Da \(P\) und \(B_0\) bei \(\psi=0\) holomorphe Periodenlösungen sind, ist es auch \(D=(P-B_0)/2\).

Definiere die positive Konstante

\[
{\cal C}=\frac1{18\pi^2}\prod_{b=1/6,1/3,1/2,2/3,5/6}\Gamma(b).
\]

Für \({\rm Re}\,s>0\) ergibt die Laplacetransform der positiven Faltung

\[
{\cal L}[D(e^{-x/6})](s)
={\cal C}\,
\frac{\prod_{k=0}^4\Gamma(s+k/6)}{\Gamma(s+5/6)^5}.
\tag{6}
\]

Denn \({\cal L}[k_b](s)=B(s+5/6-b,b)\); die Faltungstransformation ist durch absolute Konvergenz gerechtfertigt.

Der Koeffizient von \(\psi^m\) in \(D\) ist das Residuum von (6) bei \(s=-m/6\). Dies benötigt keine unkontrollierte Mellin-Inversion: Man teilt das Laplaceintegral bei einem großen \(A\). Der Anteil \(0\le x\le A\) ist ganz in \(s\). Für \(x\ge A\) setzt man die konvergente Taylorreihe \(D(e^{-x/6})=\sum_{n\ge0}d_n^{\rm Tay}e^{-nx/6}\) ein. Die meromorphe Fortsetzung des Schwanzes hat bei \(s=-m/6\) genau das Residuum \(d_m^{\rm Tay}\).

Nur der Faktor \(\Gamma(s+m/6)\) hat dort einen Pol. Deshalb

\[
D=\sum_{m=0}^4(-1)^m d_m f_m,\qquad
d_m=(-1)^m{\cal C}\,
\frac{\prod_{\substack{0\le k\le4\\k\ne m}}\Gamma((k-m)/6)}
{\Gamma((5-m)/6)^5}>0.
\tag{7}
\]

Genau \(m\) Gammafaktoren im Zähler haben Argument in \((-1,0)\), sodass das Vorzeichen \((-1)^m\) exakt ist.

Für die vier benötigten Konstanten liefert die Gamma-Rekursion:

\[
\begin{aligned}
d_0&={\cal C}
\frac{\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)}
{\Gamma(5/6)^5},\\
d_1&=6{\cal C}
\frac{\Gamma(5/6)\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)}
{\Gamma(2/3)^5},\\
d_3&=36{\cal C}
\frac{\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)\Gamma(1/6)}
{\Gamma(1/3)^5},\\
d_4&=54{\cal C}
\frac{\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)}
{\Gamma(1/6)^5}.
\end{aligned}
\tag{8}
\]

Die mittlere Konstante ist \(d_2=16/3\), wie bereits in R09 gegen die geometrische Gram-Matrix kontrolliert. Für den neuen Imaginärteilbeweis wird ihr genauer Wert nicht benötigt.

Somit hat \(B_0\) in der \(f_m\)-Basis die reellen Koeffizienten

\[
(-2d_0,\ 2d_1,\ 1-2d_2,\ 2d_3,\ -2d_4).
\tag{9}
\]

### 3. Zwei entscheidende positive Funktionen

Für \(0<\psi<1\) definiere

\[
U=d_0f_0-d_4f_4,\qquad
V=d_1f_1-d_3f_3.
\tag{10}
\]

Wir beweisen vollständig

\[
\boxed{U>0,\quad U'<0,\quad V>0,\quad V'>0.}
\tag{11}
\]

#### 3.1 Exakte gemeinsame Grenzwerte der Koeffizienten

Die Gammaquotienten-Asymptotik \(\Gamma(n+a)/\Gamma(n+b)\sim n^{a-b}\) gibt

\[
c_{m,n}\sim C_m n^{-5/2},\qquad
C_m=\frac{\prod_{\ell=1}^5\Gamma(a_m+\ell/6)}
{\Gamma(a_m)^5}.
\tag{12}
\]

Sie folgt aus Stirling und ist beispielsweise in DLMF 5.11.12 dokumentiert. Die verwendeten Konstanten sind

\[
\begin{aligned}
C_0&=
\frac{\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)}
{\Gamma(1/6)^5},\\
C_1&=
\frac{\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)\Gamma(1/6)}
{6\Gamma(1/3)^5},\\
C_3&=
\frac{\Gamma(5/6)\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)}
{36\Gamma(2/3)^5},\\
C_4&=
\frac{\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)}
{54\Gamma(5/6)^5}.
\end{aligned}
\tag{13}
\]

Vergleich mit (8) ergibt exakt, ohne numerische Gammaapproximation,

\[
\boxed{d_0C_0=d_4C_4,\qquad d_1C_1=d_3C_3.}
\tag{14}
\]

#### 3.2 Positivität von \(U\) und \(V\)

Für festes \(n\ge0\) ist

\[
a\longmapsto \frac{(n+a)^5}{\prod_{\ell=1}^5(n+a+\ell/6)}
=\prod_{\ell=1}^5\frac{n+a}{n+a+\ell/6}
\]

strikt wachsend für \(a>0\). Daher sind die beiden positiven Folgen

\[
q_n=\frac{d_0c_{0,n}}{d_4c_{4,n}},
\qquad
p_n=\frac{d_1c_{1,n}}{d_3c_{3,n}}
\]

strikt fallend. Nach (12)–(14) gehen beide gegen eins. Somit gilt \(q_n>1\) und \(p_n>1\) für jedes \(n\).

Termweiser Vergleich der absolut konvergenten Reihen liefert

\[
U=\sum_{n\ge0}d_4c_{4,n}\psi^{6n}(q_n-\psi^4)>0,
\]

\[
V=\sum_{n\ge0}d_3c_{3,n}\psi^{6n+1}(p_n-\psi^2)>0.
\tag{15}
\]

#### 3.3 Striktes Fallen von \(U\)

Setze

\[
u_n=\frac{d_0\,6(n+1)c_{0,n+1}}
{d_4(6n+4)c_{4,n}}.
\]

Aus (4) folgt exakt

\[
\frac{u_{n+1}}{u_n}
=\frac{(3n+2)(6n+7)^6}
{(3n+5)(6n+5)^5(6n+11)}.
\tag{16}
\]

Dieser Quotient ist größer als eins. Nach Subtraktion von eins ist der Zähler über dem positiven Nenner

\[
9(7776n^5+39600n^4+78960n^3+
77304n^2+37214n+7047),
\]

also strikt positiv. Zugleich folgt aus (12)–(14) \(\lim u_n=1\). Daher gilt \(0<u_n<1\) für alle \(n\).

Nach Reindexierung der Ableitung von \(f_0\) ergibt sich

\[
U'=
\sum_{n\ge0}d_4(6n+4)c_{4,n}\psi^{6n+3}
(u_n\psi^2-1)<0.
\tag{17}
\]

Alle Differentiationen und Reindexierungen sind im Konvergenzkreis \(|\psi|<1\) erlaubt.

#### 3.4 Striktes Wachsen von \(V\)

Setze

\[
v_n=\frac{d_1(6n+1)c_{1,n}}
{d_3(6n+3)c_{3,n}}.
\]

Wieder liefert (4)

\[
\frac{v_{n+1}}{v_n}
=\frac{(3n+1)^5(3n+4)(6n+7)}
{(3n+2)^6(6n+1)}<1.
\tag{18}
\]

Der Zähler von eins minus diesem Quotienten ist über dem positiven Nenner

\[
9(243n^5+630n^4+600n^3+267n^2+55n+4)>0.
\]

Nach (12)–(14) geht \(v_n\) gegen eins; also ist \(v_n>1\) für jedes \(n\). Folglich

\[
V'=
\sum_{n\ge0}d_3(6n+3)c_{3,n}\psi^{6n}
(v_n-\psi^2)>0.
\tag{19}
\]

Damit ist (11) bewiesen.

### 4. Zwei komplexe Perioden geben eine invertierbare reelle Imaginärteilmatrix

Wegen \(f_m(\zeta^{-j}\psi)=\zeta^{-mj}f_m(\psi)\) folgt aus (1) und (9), für reelles \(\psi\),

\[
\boxed{
\operatorname{Im}B_1=\sqrt3(V-U),\qquad
\operatorname{Im}B_2=\sqrt3(V+U).
}
\tag{20}
\]

Die \(f_2\)-Komponente trägt in beiden Fällen nichts zum Imaginärteil bei.

Schreibe \(I_1=\operatorname{Im}B_1\) und \(I_2=\operatorname{Im}B_2\). Dann

\[
\begin{aligned}
\det\begin{pmatrix}I_1&I_2\\I_1'&I_2'\end{pmatrix}
&=I_1I_2'-I_1'I_2\\
&=-6(UV'-U'V)<0.
\end{aligned}
\tag{21}
\]

Das Vorzeichen folgt aus den vier strikten Ungleichungen (11).

Insbesondere sind \(I_1\) und \(I_2\) als reelle Periodenbedingungen an jedem Punkt des Intervalls unabhängig. \(I_1\) darf durchaus eine Nullstelle haben; entscheidend ist die gemeinsame Kontrolle von Funktion und Ableitung. Eine bloße Behauptung, alle Monodromieperioden seien reell, wäre falsch.

### 5. Vierer-Ausschluss

Sei

\[
w=a\alpha+b\beta_0+c_1\beta_1+c_2\beta_2,
\qquad a,b,c_1,c_2\in\mathbf R.
\]

Nach gemeinsamer Division durch den geometrischen Skalar \(c\) ist seine Periode
\(f=aP+bB_0+c_1B_1+c_2B_2\). \(P\) und \(B_0\) sind auf \((0,1)\) reell. Aus \(f=f'=0\) folgen daher

\[
\begin{pmatrix}I_1&I_2\\I_1'&I_2'\end{pmatrix}
\binom{c_1}{c_2}=0.
\]

Nach (21) sind \(c_1=c_2=0\). Die beiden verbleibenden Gleichungen haben gemäß R09 die Determinante

\[
W=P B_0'-P'B_0
=2(P'D-PD')>0.
\tag{22}
\]

Also sind auch \(a=b=0\). Mit (2) beweist dies Satz 1.

Die vier Klassen sind tatsächlich unabhängig: Alternativ zum eben bewiesenen injektiven reellen Perioden-Jet kann man die Fermatkoeffizienten verwenden. In den Graden \(m=0,1,3\) besitzen \(B_0,B_1,B_2\) eine nichtsinguläre Vandermondematrix in den verschiedenen Zahlen \(\zeta^2,\zeta,\zeta^{-1}\), multipliziert mit den nichtnull Faktoren aus (9). \(P=f_2\) liegt nur in der fehlenden Anfangsrichtung \(m=2\).

### 6. Rationale Fünferbasis und vollständige Dreierraumreduktion

Für \(B_0,B_1,B_2,B_3\) betrachten wir die vier Tayloranfangsgrade \(m=0,1,3,4\). Die entsprechende Matrix ist

\[
\operatorname{diag}(-2d_0,2d_1,2d_3,-2d_4)
\begin{pmatrix}
1&\zeta^2&\zeta^4&\zeta^6\\
1&\zeta&\zeta^2&\zeta^3\\
1&\zeta^{-1}&\zeta^{-2}&\zeta^{-3}\\
1&\zeta^{-2}&\zeta^{-4}&\zeta^{-6}
\end{pmatrix}.
\tag{23}
\]

Die vier Vandermondebasen \(\zeta^2,\zeta,\zeta^{-1},\zeta^{-2}\) sind verschieden; alle \(d_m\) sind positiv. Daher ist die Matrix invertierbar. Weil \(P=f_2\) in diesen vier Anfangsgraden verschwindet und im Grad zwei den Koeffizienten eins hat, sind \(P,B_0,B_1,B_2,B_3\) komplex linear unabhängig.

Alle zugrunde liegenden Klassen sind tatsächliche rationale Betti-Klassen. Ihre fünf unabhängigen Perioden beweisen daher ohne weitere Vergleichsmatrix, dass \((\alpha,\beta_0,\beta_1,\beta_2,\beta_3)\) eine rationale Basis von \(V\) ist.

Nach (1) gilt

\[
B_3(\psi)=B_0(-\psi),
\tag{24}
\]

also ist auch \(B_3\) auf \((0,1)\) reell. Eine beliebige rationale Klasse hat in der Basis (23) rationale Koeffizienten. Ihre Hodgegleichungen erzwingen durch (21) exakt das Verschwinden der Koeffizienten von \(\beta_1,\beta_2\). Somit bleibt

\[
v=a\alpha+b\beta_0+d\beta_3,\qquad a,b,d\in\mathbf Q,
\]

mit den beiden reellen Gleichungen

\[
aP+bB_0+dB_3=0,\qquad
aP'+bB_0'+dB_3'=0.
\tag{25}
\]

Dies beweist Satz 2. Ist \(d=0\), ergibt (22) bereits \(a=b=0\). Jede nichtnull rationale Hodgeklasse in diesem Intervall muss daher einen von null verschiedenen \(\beta_3\)-Koeffizienten besitzen.

#### Exakte verbleibende Rationalitätsfrage

Normiere \(d=1\). Die eindeutige Lösung von (25) lautet

\[
\boxed{
A(\psi)=\frac{B_0B_3'-B_0'B_3}{W},
\qquad
C(\psi)=\frac{B_3P'-B_3'P}{W},
\quad W>0.
}
\tag{26}
\]

Der reelle Hodgegenerator ist somit

\[
h_\psi=A(\psi)\alpha_\psi+C(\psi)\beta_{0,\psi}+\beta_{3,\psi}.
\tag{27}
\]

Die Koeffizienten sind reell analytisch auf \((0,1)\), und (2), (25) zeigen, dass (27) tatsächlich die reelle Hodge-Linie erzeugt. Insbesondere wäre ein Ausschluss sämtlicher reeller Kombinationen dieses Dreierraums falsch.

Weil die drei Klassen Teil einer rationalen Basis sind, gilt exakt

\[
\boxed{
V_\psi\cap H^{2,2}(X_\psi)\cap H^4(X_\psi,\mathbf Q)\ne0
\quad\Longleftrightarrow\quad
A(\psi)\in\mathbf Q\ \text{und}\ C(\psi)\in\mathbf Q
}
\quad (0<\psi<1).
\tag{28}
\]

Für einen Gegenbeweis nach dem arithmetischen Kriterium wäre zusätzlich \(\psi\notin\overline{\mathbf Q}\) nachzuweisen. Es wurde weder ein solches Paar rationaler Werte bei einem transzendenten Parameter gefunden noch dessen Nichtexistenz bewiesen.

### 7. Symmetrien und präzise Reichweite

Aus (1) und reellen Taylorwerten von \(B_0\) folgt auf \((0,1)\)
\[
B_5=\overline{B_1},\qquad B_4=\overline{B_2}.
\]
Daher gilt der Vierer-Ausschluss auch für
\[
\operatorname{span}_{\mathbf Q}(\alpha,\beta_0,\beta_j,\beta_k),
\quad j\in\{1,5\},\quad k\in\{2,4\}.
\]

Rotation um \(\zeta^\ell\) überträgt die Aussagen auf die sechs offenen radialen Segmente \(\psi=\zeta^\ell r\), \(0<r<1\). Die Viererräume werden entsprechend durch \(\alpha,\beta_\ell,\beta_{\ell+1},\beta_{\ell+2}\) ersetzt; die vollständige Dreierraumreduktion lautet dort
\[
\operatorname{span}_{\mathbf Q}(\alpha,\beta_\ell,\beta_{\ell+3}),
\]
mit Indizes modulo sechs.

Andere komplexe Parameter, andere Monodromiezugänge, andere Charakterblöcke und allgemeine projektive Varietäten sind durch diese Aussagen nicht erledigt. Die rationale Hodge-Vermutung bleibt offen. Es wird keine mathematische Neuheit gegenüber der Literatur und keine formale Beweisassistentenprüfung behauptet.

### Kontrolle und Primärquellen

Die exakten Quotienten (16), (18), ihre positiven Differenzzähler, die Gamma-Rekursionsidentitäten (14) und die Phase-/Vandermonderechnung wurden unabhängig gegengeprüft. Das beigefügte Skript r10_periods_pruefung.py kontrolliert die endlichen Identitäten symbolisch. Die globale Aussage folgt aus dem ausgeschriebenen Reihenargument, nicht aus numerischen Stichproben.

- Vorarbeit: hodge_r05_dwork_beweis.md, geometrische rationale Ausgangsklasse, Picard–Fuchs-Gleichung und gemeinsame Periodennormierung.
- Vorarbeit: r06m_proof_monodromie_ausschluss.md, vollständige R09-Faltungsdarstellung, Wronskian (22) und geometrische Rotationskonvention.
- NIST Digital Library of Mathematical Functions, §5.11(iii), insbesondere 5.11.12 zur Gammaquotienten-Asymptotik: https://dlmf.nist.gov/5.11
- F. Beukers, G. Heckman, Monodromy for the hypergeometric function nFn−1, Invent. Math. 95 (1989), 325–354, lokale Reflexionsmonodromie: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf

---

## Teil C — Audit des gesonderten modularen Ausschlusses

4. Dezember 2026. Geprüft wurden hodge_auto_abgleich/hodge_r06_modularer_ausschluss.md und dessen exaktes Prüfprogramm. Dieser Text ändert den historischen Bericht nicht.

### Urteil

Der Ausschluss trägt: Für den rationalen Rang-vier-Block des selbstinversen Diagonalcharakters \((0,0,0,0,3,3)\) der glatten Dwork-Sextik ist jeder Parameter mit einer nichtnull rationalen Hodgeklasse algebraisch über \(\mathbf Q\).

Es wurde keine Lücke gefunden, die diesen Schluss verhindert. Insbesondere sind die zwei häufigen Fehlschlüsse hier vermieden:

- Aus Borels Algebraizität über \(\mathbf C\) wird nicht unmittelbar Algebraizität über \(\overline{\mathbf Q}\) gefolgert. Der zusätzliche Starrheitsschritt nach einer Modulkurve vom Geschlecht drei ist vorhanden und gültig.
- Zariski-Dichtheit wird nicht mit arithmetischem endlichem Index der tatsächlichen Monodromie verwechselt. Die Periodenabbildung wird in einen größeren, tatsächlich arithmetischen Quotienten aufgenommen; ihre eigene Monodromie darf darin dünn sein.

Der Ausschluss beweist keine Algebraizität der Hodgeklassen auf der Dwork-Sextik. Eine rationale Hodge-Isomorphie mit elliptischen Tensorfaktoren wird nicht als algebraische Korrespondenz ausgegeben.

### 1. Geometrischer Block und Differentialgleichung

Der Charakter ist selbstinvers und hat Werte in \(\{\pm1\}\). Sein Gruppenprojektor ist deshalb rational. Am Fermatpunkt sind die vier Residuenmonome

\[
x_4^3x_5^3,\quad
x_0x_1x_2x_3x_4^4x_5^4,\quad
x_0^3x_1^3x_2^3x_3^3,\quad
x_0^4x_1^4x_2^4x_3^4x_4x_5
\]

vom Hodge-Typ \((3,1),(2,2),(2,2),(1,3)\). Die faserweise Gruppenwirkung macht ihren Gesamtblock zu einer rationalen polarisierten Variation mit Hodgezahlen \((0,1,2,1,0)\). Nach Tate-Twist hat sie Gewicht zwei und Hodgezahlen \((1,2,1)\).

Die Periode von \(\operatorname{Res}(x_4^3x_5^3\Omega/F_\psi^2)\) erfüllt

\[
D(D-1)(D-3)(D-4)W=\psi^6(D+1)^3(D+4)W.
\]

Die zugrunde liegende Rekursion wurde unabhängig unmittelbar aus sechs Griffiths-Reduktionen kontrolliert. Für den Koeffizientensprung \(k-6\to k\) ergibt sich vor Kürzung

\[
\frac{k+1}{k-5}
\frac{(k-5)^4(k-2)^2}{(k+1)k(k-1)(k-2)(k-3)(k-4)}
=
\frac{(k-5)^3(k-2)}{k(k-1)(k-3)(k-4)}.
\]

Die vier anfänglichen nichtverschwindenden Residuen liefern die volle Ordnung vier. Mit \(t=\psi^6\), \(y=\psi W\) und \(\theta=t\,d/dt\) erhält man exakt die Operatoren in R06.

Die Abstammung auf die punktierte \(t\)-Basis ist tatsächlich rational auf Betti-Kohomologie: Die Decktransformationen werden durch die algebraischen Faserisomorphismen \(x_0\mapsto\zeta x_0\) realisiert, erfüllen die Gruppenregel und kommutieren mit dem Projektor. Der Faktor \(\psi\) kompensiert den Determinantenfaktor der Residuenform. Hier wird die rationale Struktur geometrisch gewonnen, nicht aus rationalen ODE-Koeffizienten erfunden.

### 2. Companiondarstellung und rationale Form

Beukers–Heckman, Propositionen 3.2, 3.3 und Theorem 3.5, sind anwendbar: Die beiden Spektren sind disjunkt. Sie identifizieren die komplexe Monodromie mit den Companionmatrizen der Polynome

\[
(X-1)^3(X+1),\qquad X^4+X^2+1.
\]

Der Übergang von komplexer zu rationaler Konjugation ist korrekt. Der Intertwinerraum zwischen zwei rationalen Darstellungen ist über \(\mathbf Q\) definiert. Seine komplexen Punkte enthalten eine invertierbare Matrix. Folglich ist das Determinantenpolynom dort nicht identisch null und besitzt auch einen rationalen Punkt, an dem es nicht verschwindet.

Das ursprüngliche Programm wurde erfolgreich ausgeführt. Es bestätigt:

\[
Q=\begin{pmatrix}
2&2&-1&-4\\2&2&2&-1\\-1&2&2&2\\-4&-1&2&2
\end{pmatrix},\qquad
\det Q=81,\qquad A^TQA=B^TQB=Q.
\]

Die Invarianzgleichungen haben einen eindimensionalen Lösungsraum. Die Vektoren \((1,-1,0,0)\) und \((0,0,1,-1)\) bilden eine total isotrope rationale Ebene. Die Form ist daher über \(\mathbf Q\) gespalten. Ihre Proportionalität zur geometrischen rationalen Polarisation folgt aus der Eindeutigkeit.

Die Matrix \(A^2\) ist unipotent. Für \(N=\log A^2\) spannen die sechs \(B\)-Konjugierten zusammen mit ihren Kommutatoren die sechsdimensionale Lie-Algebra \(\mathfrak{so}(Q)\). Der im Bericht angegebene Nichtnullminor hat tatsächlich Determinante \(-1296\). Weil die ganzzahligen Potenzen einer nichttrivialen unipotenten Matrix die zugehörige Einparametergruppe Zariski-dicht erzeugen, gehört \(N\) zum Lie-Algebraabschluss. Der Schluss auf den vollen zusammenhängenden Abschluss \(\operatorname{SO}(Q)\) ist gültig.

### 3. Warum ein modularer Quotient zulässig ist

Im gespaltenen rationalen Raum kann \(Q\), bis auf einen rationalen Skalar, als Determinante auf \(\operatorname{Mat}_2(\mathbf Q)\) geschrieben werden. Die projektive isotrope Quadrik ist die rationale Segre-Fläche. Eine Komponente des Periodengebiets ist nach passender rationaler Koordinatenwahl \(\mathfrak H\times\mathfrak H\).

Die tatsächliche Monodromie erhält ein Gitter \(\Lambda\). Dieses ist mit \(\operatorname{Mat}_2(\mathbf Z)\) kommensurabel. Nach Übergang zu einer Untergruppe endlichen Index erhält die Monodromie beide Gitter: Sie permutiert nur endlich viele Zwischenlattices zwischen \(d\Lambda\) und \(d^{-1}\Lambda\).

Nach einem weiteren endlichen Übergang werden die beiden Segre-Scharen einzeln erhalten. Ein entsprechender rationaler linearer Automorphismus ist von der Form \(cP\otimes R\), mit \(P,R\in\operatorname{GL}_2(\mathbf Q)\). Wähle beide Faktoren primitiv ganzzahlig. Dann ist der ggT sämtlicher Einträge von \(P\otimes R\) gleich eins. Die Ganzzahligkeit des vierdimensionalen Automorphismus erzwingt \(c\in\mathbf Z\). Seine Unimodularität gibt

\[
c^4\det(P)^2\det(R)^2=1.
\]

Also sind \(c=\pm1\) und \(\det(P),\det(R)=\pm1\). Die Erhaltung der gewählten Halbebenenkomponente macht beide Determinanten positiv. Die projektiven Faktoren liegen somit in \(\operatorname{PSL}_2(\mathbf Z)\).

Reduktion modulo sieben hat endliches Bild. Ihr Kern liefert eine weitere endliche Überlagerung mit zwei holomorphen Periodenabbildungen nach \(Y(7)\). Die Gruppe, auf die Borel angewandt wird, ist die Hauptkongruenzgruppe der Stufe sieben; sie ist arithmetisch und torsionsfrei. Die tatsächliche Monodromie selbst braucht keinen endlichen Index darin zu haben.

### 4. Die beiden Definitionskörperfragen sind geschlossen

#### 4.1 Die endliche Überlagerung samt Basismorphismus

Die punktierte \(\psi\)-Basis ist über \(\overline{\mathbf Q}\) definiert. Riemanns Existenzsatz macht die endliche analytische Überlagerung zu einer endlichen étalen algebraischen Überlagerung über \(\mathbf C\).

Die Kategorie endlicher étaler Überlagerungen bleibt bei Erweiterung algebraisch abgeschlossener Körper in Charakteristik null unverändert. Damit stammen sowohl die Überlagerung als auch ihre Abbildung auf die \(\psi\)-Basis von \(\overline{\mathbf Q}\). Die im R06-Bericht genannte SGA-Grundlage ist sachlich richtig; für eine direkt lesbare explizite moderne Primärdarstellung kann Shurui Liu, Theorem 1.1 und Theorem 2.5, ergänzt werden. Es genügt nicht, nur die abstrakte Kurve als Belyi-Kurve zu erkennen; der verwendete Kategorienabstieg liefert ausdrücklich den Morphismus.

#### 4.2 Die Periodenmorphismen

Borels Theorem A erstreckt die holomorphen Abbildungen \(C^\circ\to Y(7)\) über die endlich vielen fehlenden Punkte zu Morphismen

\[
f_i:C\longrightarrow X(7)
\]

der glatten projektiven Kompaktifizierungen. Algebraizität über \(\mathbf C\) folgt aus GAGA. Der Erweiterungssatz verlangt die arithmetische torsionsfreie Zielgruppe; diese Voraussetzung wurde im vorherigen Abschnitt hergestellt.

Die beiden Morphismen sind nichtkonstant. Sonst wäre eine der Halbebenenkoordinaten auf der universellen Überlagerung konstant und die entsprechende Monodromieprojektion läge in einem echten Punktstabilisator. Das widerspricht dem vollen Lie-Algebraabschluss.

Da \(X(7)\) Geschlecht drei hat, besitzt ein nichtkonstanter Morphismus \(f:C_\mathbf C\to X(7)_\mathbf C\) keinen infinitesimalen Deformationsraum:

\[
H^0(C,f^*T_{X(7)})=0,\qquad
\deg f^*T_{X(7)}=\deg(f)(2-2g(X(7)))<0.
\]

Der entsprechende Punkt des über \(\overline{\mathbf Q}\) definierten Hom-Schemas ist isoliert. Da dieses lokal von endlichem Typ ist, stammt ein solcher isolierter komplexer Punkt von einem algebraischen Punkt über \(\overline{\mathbf Q}\). Folglich sind beide \(f_i\) und damit beide \(j_i\) über \(\overline{\mathbf Q}\) definiert.

Dies ist der entscheidende zusätzliche arithmetische Schritt. Die Aussage wäre ohne ihn unvollständig; in R06 ist er jedoch vorhanden und korrekt.

### 5. Hodgeklasse, Isogenierelation und Nichtidentität

Ein nichtnull rationaler Hodgevektor führt im Segremodell auf

\[
a\tau_1\tau_2+b\tau_1+c\tau_2+d=0,\qquad a,b,c,d\in\mathbf Q.
\]

Eine Koeffizientenmatrix vom Rang eins würde diese Gleichung in reelle lineare Faktoren zerlegen. Solche Faktoren können in der oberen Halbebene nicht verschwinden. Also ist die Matrix invertierbar und liefert
\(\tau_2=m\tau_1\) mit \(m\in\operatorname{PGL}_2^+(\mathbf Q)\).

Nach primitiver ganzzahliger Normierung besitzt \(m\) positive ganzzahlige Determinante \(n\). Seine Smith-Normalform hat Elementarteiler \(1,n\). Die beiden elliptischen Kurven sind damit zyklisch \(n\)-isogen, und

\[
\Phi_n(j_1,j_2)=0.
\]

Für kein \(n\) kann diese Beziehung identisch auf \(C\) gelten. Eine identische Beziehung würde auf der universellen Überlagerung eine identische Beziehung \(\tau_2=m\tau_1\) für ein festes rationales \(m\) erzwingen. Hier ist das Abzählbarkeitsargument im Bericht zulässig: Der Überlagerungsraum ist eine zweit abzählbare Riemannsche Fläche; die Nullstellen einer nichtidentischen holomorphen Funktion sind diskret und abzählbar. Abzählbar viele solche Nullstellenmengen können nicht den ganzen Überlagerungsraum überdecken.

Die Monodromieäquivarianz und Nichtkonstanz von \(\tau_1\) würden dann

\[
\rho_2(\gamma)=m\rho_1(\gamma)m^{-1}
\]

für jede Schleife geben. Der Abschluss läge in einem dreidimensionalen Diagonalgraphen, im Widerspruch zur nachgewiesenen sechsdimensionalen Lie-Algebra.

Also ist \(\Phi_n(j_1,j_2)\) eine nichtnull rationale Funktion über \(\overline{\mathbf Q}\). Ihre Nullstellen sind algebraische Punkte von \(C\). Ihr Bild unter dem ebenfalls über \(\overline{\mathbf Q}\) definierten Basismorphismus ist algebraisch. Der ausgesparte Parameter \(\psi=0\) ist bereits algebraisch.

### 6. Präzise Konsequenz

Die transzendente Hodgeparameterroute ist für diesen Rang-vier-Block ausgeschlossen. Die Existenz dichter algebraischer Hodgeparameter ist damit vereinbar; Dichtheit liefert keine Transzendenz.

Nicht gefolgert werden:

- die Algebraizität sämtlicher Hodgeklassen dieses Blocks;
- eine algebraische Korrespondenz zur Konstruktion der elliptischen Tensorfaktoren;
- ein entsprechender Ausschluss für den primitiven \(G\)-invarianten Rang-fünf-Block;
- eine Lösung der allgemeinen rationalen Hodge-Vermutung.

Der Audit ist eine unabhängige mathematische Gegenprüfung mit exakt ausgeführten Rechnungen, keine formale Beweisassistentenprüfung oder externe Begutachtung.

### Primärquellen und Abrufhinweise

- Beukers–Heckman, Monodromy for the hypergeometric function nFn−1, Propositionen 3.2/3.3 und Theorem 3.5. Original-PDF geöffnet und die genannten Stellen gelesen: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
- Borel, Some metric properties of arithmetic quotients of symmetric spaces and an extension theorem, Theorem A. Der Primärtext des Theorems war im Suchindex vollständig zugänglich; der direkte PDF-Abruf führte in dieser Runde auf eine Zugriffszwischenseite. Die Voraussetzungen sind oben ausdrücklich abgeglichen: https://projecteuclid.org/journals/journal-of-differential-geometry/volume-6/issue-4/Some-metric-properties-of-arithmetic-quotients-of-symmetric-spaces-and/10.4310/jdg/1214430642.pdf
- Shurui Liu, Künneth formula for étale fundamental groups in characteristic 0, Theorem 1.1 und 2.5. Direkter Primärbeweis des benötigten Kategorienabstiegs: https://shurui.people.stanford.edu/sites/g/files/sbiybj24951/files/media/file/kunneth_pi1-2.pdf
- Baker–González-Jiménez–González–Poonen, Finiteness results for modular curves of genus at least 2, Abschnitt 5.3, Theorem 5.7. Ergänzende de-Franchis-Grundlage; der für den Abstieg benötigte Starrheitsbeweis ist oben direkt ausgeschrieben: https://math.mit.edu/~poonen/papers/finiteness.pdf
- Andrew Sutherland, Classical modular polynomials. Primärdarstellung der modularen Polynome als Gleichungen für zyklische Isogenien: https://math.mit.edu/~drew/ClassicalModPolys.html

---

## Nächste konkrete Forschungsaufgaben

### 1. Das Bild der acht besonderen algebraischen Richtungen bestimmen

Bei \(\psi^6=1/4,\lambda^6=-1\) sind die acht zusätzlichen Homologierichtungen des quadratischen Schnitts algebraisch erzeugt. Das beweist noch nicht, dass ihr Pushforward nichtnull oder primitiv ist.

Der nächste geometrische Test muss daher den eigentlichen Homologie-Pushforward bestimmen, beispielsweise über eine geometrische Divisorbeschreibung, Schnittpaarungen oder eine begründete äquivariante Spezialisierung. Dabei ist die kanonische Charakterverschiebung um \((0,-1,-1)\) zu berücksichtigen. Aus dem Auswertungsdefekt allein darf keine Zielrangbehauptung abgeleitet werden.

Außerhalb dieses Ausnahmeparameters ist der untersuchte binomiale Quadrikweg abgeschlossen. Weitere Permutationen oder Gradschranken desselben Weges ändern den bewiesenen Ausschluss nicht. Eine andere Quadrikbauart oder kubische Träger wären gesonderte neue Ansätze.

### 2. Die exakte Rationalitätskurve untersuchen

Der nächste analytische Test betrifft die Kurve
\[
\psi\longmapsto(A(\psi),C(\psi))\in\mathbf R^2,
\qquad0<\psi<1.
\]

Benötigt wird eine Aussage über ihre rationalen Punkte oder über die Parameter solcher Punkte. Eine hohe numerische Präzision, ein angenäherter rationaler Wert oder eine endliche Suche ersetzt den Nachweis \(A,C\in\mathbf Q\) nicht.

Die Darstellung besitzt nun eine festgelegte geometrische Betti-Basis und einen nie verschwindenden Nenner \(W\) auf dem gesamten Intervall. Diese beiden früher möglichen Unklarheiten sind erledigt. Ein Ausschluss aller reellen Lösungen wäre dagegen falsch, weil der dargestellte Hodgegenerator für jeden reellen Parameter existiert.

Der modulare Satz des anderen Rang-vier-Blocks liefert hier keinen automatischen Transfer: Der Rang-fünf-Block hat eine andere Hodgevariation und andere Monodromie.

### 3. Zusammenhang mit dem allgemeinen Ziel

Ein nachgewiesener transzendenter Parameter mit einer nichtnull rationalen Hodgeklasse im isolierten Rang-fünf-System würde über das bereits geprüfte arithmetische Kriterium eine Gegenbeweisroute eröffnen. R11 liefert keinen solchen Parameter.

Ein vollständiger Algebraizitätsbeweis für alle Dwork-Klassen wäre ebenfalls nur ein Spezialfall der allgemeinen rationalen Hodge-Vermutung. Die Fortschritte dieser Runde messen daher den Abbau konkreter offener Schritte, nicht einen Prozentsatz oder eine erwartbare Zeit bis zur allgemeinen Lösung.

## Reproduktion

Im Archiv befinden sich die vollständigen Beweisnotizen, die unabhängig geschriebenen Kontrollprogramme und die tatsächlichen Ausgaben. Die Skripte wurden mit Python 3 und, soweit benötigt, SymPy 1.14.0 ausgeführt.

Das Hauptprogramm hodge_r11_pruefung.py erzeugt optional ein ausführliches JSON-Zertifikat. Es enthält für sämtliche 216 Charaktere konkrete Grad-8-Monomzeugen und für den Zwei-Orbit-Fall die Phasenzeugen der jeweiligen Ränge. Zusätzlich kontrolliert es die positive Koeffizientenstruktur, die imaginäre Jet-Determinante, die cyclotomische Basisdeterminante und die zwei verbleibenden Hodgegleichungen.

Die unabhängigen Programme r11_quadratic_defect_check.py, r10_periods_pruefung.py und r10_modular_perioden_audit.py überprüfen die Rechnungen auf getrennten Wegen. Der historische Präfix r10_periods entstand vor dem Abgleich mit der automatischen Runde; die darin dokumentierten neuen Ergebnisse gehören zu R11.

Die automatische R10 und die benötigten R05/R06/R09-Grundlagen sind als historische Quellen enthalten.
