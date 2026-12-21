# R11 — Defekte der besonderen quadratischen Schnitte

Unabhängige Prüfung und Ableitung, 4. Dezember 2026. Grundlage sind die vollständig gelesene automatische Runde R10 sowie die Singularitätenklassifikation R09. Kein allgemeiner Beweis oder Gegenbeweis der Hodge-Vermutung.

## 1. Ergebnis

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

## 2. Die Primärquelle und alle Voraussetzungen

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

### Kanonisches Bündel und Linienbündel-Kohomologie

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

### Die differentialgeometrischen Verschwindungen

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

### \(h^{2,0}\) und der Übergang zur singulären Homologie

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

## 3. Exakte Knotenauswertung

### Ein Torusorbit: Rang 216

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

### Die 36 Randknoten: explizite Interpolation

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

### Zwei Torusorbits: Rang 424, Defekt acht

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

## 4. Warum Defekt null den gesamten primitiven Pushforward ausschließt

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

### Die beiden Grenzfasern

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

## 5. Unabhängige Rückkontrolle von R10 und Grenzen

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

## Reproduktion und Quellen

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
