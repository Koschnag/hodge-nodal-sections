# R38: Unabhängige geometrische Prüfung der Wronski-Kartenabdeckung

**Datum:** 6. Dezember 2026

**Ergebnis:** Das vorgeschlagene Wronski-Argument ist gültig. Nach Umbenennung und einem projektiven Koordinatenwechsel genügt die bereits gespeicherte Koeffizientenkarte mit Zeilen \(0,1,2\).
**Maschinelle Kontrolle:** `verify_wronskian_geometry.py`, 36 bestandene exakte Assertions; Ergebnisdatei `wronskian_geometry_audit.json`.

## 1. Präzise Aussage und minimale Voraussetzungen

Sei \(K\) algebraisch abgeschlossen und von Charakteristik null. Seien
\(f_0,\ldots,f_4\in K[x,y]_2\) nichtnullige quadratische Formen mit

\[
P=\prod_{i=0}^4f_i
\]

und zehn verschiedenen projektiven Nullstellen. Vorausgesetzt sei

\[
\dim_K V=4,\qquad
V=\operatorname{span}_K(f_0^5,\ldots,f_4^5)\subset H^0(\mathbf P^1,\mathcal O(10)).
\]

**Erste Behauptung.** Unter den zehn Nullstellen von \(P\) gibt es mindestens zwei Punkte \(p\), an denen die Abbildung auf Taylorentwicklungen bis einschließlich Ordnung zwei

\[
j_p^2:V\longrightarrow\mathcal O(10)_p/\mathfrak m_p^3\mathcal O(10)_p
\]

Rang drei besitzt.

**Zweite Behauptung.** Hat zusätzlich die eindeutige Potenzrelation

\[
\sum_{i=0}^4r_if_i^5=0
\]

volle Unterstützung, kann man die Formen umbenennen, die Variablen projektiv wechseln und die einzelnen Formen mit Nichtnullskalaren multiplizieren, sodass

\[
f_0=xy,\quad f_1=(x-y)(x-\ell y),\quad
f_j=x^2+b_jxy+d_jy^2\quad(j=2,3,4)
\]

und der gespeicherte Pivot mit Koeffizientenzeilen \(0,1,2\), Spalten \(1,2,3\), ungleich null ist. Tatsächlich sind dann alle vier Dreispaltenminoren der \(3\times4\)-Jetmatrix der Formen \(f_1^5,\ldots,f_4^5\) ungleich null.

**Nicht benötigt werden** die Produktzugehörigkeit \(P\in V\), der Formenrang drei oder die dreißig R37-Invarianten. Diese zusätzlichen Bedingungen bleiben unter den verwendeten Transformationen erhalten, sofern sie ursprünglich gelten.

## 2. Die Wronski-Sektion ist nicht null und hat Grad 28

Wähle eine Basis \(s_0,\ldots,s_3\) von \(V\). In einem lokalen Parameter \(t\), nach Trivialisierung von \(\mathcal O(10)\), sei

\[
W_t=\det\left(\frac{d^i s_j}{dt^i}\right)_{0\le i,j\le3}.
\]

Ein Basiswechsel multipliziert \(W_t\) mit einer von null verschiedenen Konstanten. Wird jede lokale Funktion mit einer Einheit \(g\) multipliziert, ist die neue Ableitungsmatrix das Produkt mit einer unteren Dreiecksmatrix mit Diagonale \(g,g,g,g\). Unter einem Parameterwechsel \(t=t(u)\) hat die entsprechende Dreiecksmatrix Diagonale

\[
1,\ t'(u),\ t'(u)^2,\ t'(u)^3.
\]

Deshalb transformiert sich die Determinante mit \(g^4t'(u)^6\). Sie ist global eine Sektion von

\[
\mathcal O(10)^{\otimes4}\otimes\omega_{\mathbf P^1}^{\otimes6}
=\mathcal O(40-12)=\mathcal O(28).
\]

Die Nichtnullheit kann hier ohne zusätzlichen Satz bewiesen werden. Dehomogenisiere in einer affinen Karte. Durch Gaußelimination besitzt der vierdimensionale Polynomraum eine Basis mit vier verschiedenen Graden
\(n_0<n_1<n_2<n_3\le10\).
Sind die jeweiligen Leitkoeffizienten \(c_j\ne0\), ist der höchste Wronski-Koeffizient

\[
\left(\prod_jc_j\right)
\det((n_j)_i)_{0\le i,j\le3}
=
\left(\prod_jc_j\right)
\prod_{j>i}(n_j-n_i)\ne0.
\]

Hier bezeichnet \((n)_i=n(n-1)\cdots(n-i+1)\) das fallende Produkt. Die letzte Nichtnullheit verwendet Charakteristik null.

Auch der Punkt im Unendlichen ist ausdrücklich enthalten. Für \(u=1/t\) lauten die lokalen Funktionen in der anderen Standardtrivialisierung
\(s_j^u=u^{10}s_j(1/u)\). Daher

\[
W_u(u)=u^{40}(-u^{-2})^6W_t(1/u)
      =u^{28}W_t(1/u).
\]

Die maximale mögliche affine Wronski-Polynomgradzahl ist
\(7+8+9+10-(0+1+2+3)=28\). Somit ist die dargestellte Sektion überall regulär. Ihr Nullstellendivisor hat einschließlich Unendlich genau Grad 28.

## 3. Lokale Verschwindungsfolge und die zehn Wurzelpunkte

Die Bewertung an einem Punkt \(p\) besitzt auf \(V\) eine angepasste Basis mit strikt wachsenden Verschwindungsordnungen

\[
0\le a_0<a_1<a_2<a_3\le10.
\]

Dies folgt elementar aus der Filtration durch Verschwindungsordnung: Der Quotient zwischen zwei aufeinanderfolgenden Filtrationsstufen hat Dimension höchstens eins, weil er in die eindimensionale Faser
\(\mathfrak m_p^n\mathcal O(10)_p/\mathfrak m_p^{n+1}\mathcal O(10)_p\)
einbettet. Da \(V\) Dimension vier hat, gibt es genau vier Sprünge.

Die führenden Terme dieser Basis und dieselbe Vandermonde-Identität ergeben

\[
\operatorname{ord}_pW=\sum_{\nu=0}^3a_\nu-6
=\sum_{\nu=0}^3(a_\nu-\nu).
\tag{1}
\]

Die zehn verschiedenen Nullstellen von \(P\) haben folgende Konsequenzen:

- Jede Form hat zwei einfache Nullstellen.
- Je zwei Formen haben disjunkte Nullstellenmengen.
- An jedem Punkt ist wenigstens eine der fünf Potenzen ungleich null. Daher besitzt \(V\) keine Basispunkte und stets \(a_0=0\).
- Ist \(p\) eine Nullstelle von \(f_i\), hat die Sektion \(f_i^5\) dort **genau** Verschwindungsordnung fünf. Insbesondere gehört fünf zur Verschwindungsfolge; jedenfalls \(a_3\ge5\).

Folglich trägt jeder der zehn Wurzelpunkte mindestens

\[
0+1+2+5-6=2
\]

zum Wronski-Divisor bei.

Die Jetabbildung \(j_p^2\) hat Rang gleich der Anzahl der \(a_\nu<3\). Hat sie Rang höchstens zwei, gilt \(a_2\ge3\), und somit

\[
\operatorname{ord}_pW\ge0+1+3+5-6=3.
\]

Sind \(m\) der zehn Wurzelpunkte in diesem Sinn schlecht, folgt

\[
28=\deg\operatorname{div}(W)\ge 2(10-m)+3m=20+m.
\]

Also \(m\le8\). Mindestens zwei der zehn Wurzelpunkte sind gut.

## 4. Exakte Äquivalenz mit der Residualoktikenbedingung

An einer Wurzel \(p\) von \(f_i\) mit Jet-Rang drei ist

\[
\dim_K\ker j_p^2=4-3=1.
\]

Da \(f_i^5\ne0\) und \(j_p^2(f_i^5)=0\), folgt ausdrücklich

\[
\ker j_p^2=Kf_i^5.
\tag{2}
\]

Jede nichtnullige Sektion in diesem Kern hat dann Verschwindungsordnung genau fünf. Die drei übrigen Verschwindungsordnungen sind \(0,1,2\), also lautet die ganze Folge

\[
(a_0,a_1,a_2,a_3)=(0,1,2,5).
\]

Nach (1) gilt \(\operatorname{ord}_pW=2\).

Umgekehrt impliziert \(\operatorname{ord}_pW=2\), unter \(a_0=0\), strikter Zunahme und \(a_3\ge5\), notwendig diese gleiche Verschwindungsfolge. Der Jet-Rang ist dann drei. Damit gilt die vollständige Äquivalenz

\[
\boxed{\operatorname{rank}j_p^2=3
\iff \operatorname{ord}_pW=2.}
\tag{3}
\]

Weil alle zehn Wurzeln mindestens zweimal im Wronski-Divisor liegen, ist global

\[
W=P^2Q
\]

mit einer nichtnulligen binären Form \(Q\) vom Grad acht. Diese Aussage über Sektionen verlangt keine affine Annahme über den Punkt im Unendlichen. Skalare Normalisierungen ändern \(Q\) nur um eine Nichtnullkonstante. Gleichung (3) besagt nun

\[
\boxed{\operatorname{rank}j_p^2=3\iff Q(p)\ne0
\quad\text{für }P(p)=0.}
\tag{4}
\]

Die schlechten Wurzeln sind genau die gemeinsamen Nullstellen von \(P,Q\). Da \(Q\) Grad acht hat und nicht null ist, liefert auch dies unmittelbar mindestens zwei gute Wurzeln.

## 5. Exakte lokale Verbindung zwischen Oktik und Pivot

Sei \(t(p)=0\), \(f_i(t)=vt+O(t^2)\) mit \(v\ne0\). Für eine geordnete Basis
\((f_i^5,s_1,s_2,s_3)\) von \(V\) schreibe

\[
s_k(t)=z_{k0}+z_{k1}t+z_{k2}t^2+O(t^3).
\]

In der ersten Spalte der Wronski-Matrix besitzt nur die dritte Ableitung einen Term der Ordnung zwei:

\[
(f_i^5)'''=60v^5t^2+O(t^3).
\]

Die Entwicklung nach der ersten Spalte gibt daher, bei der genannten Reihenfolge,

\[
[t^2]W=-60v^5
\det\begin{pmatrix}
z_{10}&z_{20}&z_{30}\\
z_{11}&z_{21}&z_{31}\\
2z_{12}&2z_{22}&2z_{32}
\end{pmatrix}
=-120v^5
\det\begin{pmatrix}
z_{10}&z_{20}&z_{30}\\
z_{11}&z_{21}&z_{31}\\
z_{12}&z_{22}&z_{32}
\end{pmatrix}.
\tag{5}
\]

Der Faktor \(120\) verwendet Taylor-Koeffizienten, nicht rohe zweite Ableitungen. Ein anderer Basis-/Spaltenwechsel kann das Vorzeichen oder einen konstanten Nichtnullfaktor ändern. Die Nichtnulläquivalenz bleibt unverändert. Identität (5) wird im Auditprogramm exakt kontrolliert.

## 6. Warum jeder Dreispaltenminor ungleich null ist

Wähle eine gute Wurzel und benenne ihre Form als \(f_0\).
Da \(j_p^2(f_0^5)=0\), besitzt die \(3\times4\)-Matrix

\[
J=(j_p^2(f_1^5),\ldots,j_p^2(f_4^5))
\]

Rang drei. Die reine Potenzrelation liefert

\[
J(r_1,r_2,r_3,r_4)^\top=0.
\]

Wegen voller Unterstützung sind diese vier Koeffizienten ungleich null. Der Kern von \(J\) ist eindimensional. Wäre irgendein Dreispaltenminor null, gäbe es eine nichtnullige Kernelrelation, deren Koeffizient bei der weggelassenen Spalte null ist. Diese wäre kein skalares Vielfaches des vorhandenen Kernelvektors voller Unterstützung. Das widerspricht der Kerndimension eins.

Dieser Schritt ist ein exakter Rangschluss. Er setzt nicht voraus, dass ein vorab gewählter Minor generisch nicht null sei.

## 7. Zulässige Normalisierung zur vorhandenen Standardkarte

Bringe die gute Wurzel auf \([1:0]\), die andere Wurzel derselben Form auf
\([0:1]\). Weil die beiden Wurzeln verschieden sind, ist dies durch einen
invertierbaren projektiven Variablenwechsel möglich. Skaliere die entsprechende
Form auf \(f_0=xy\).

Die vier anderen Formen verschwinden an keinem dieser beiden Punkte. Ihr
\(x^2\)- und ihr \(y^2\)-Koeffizient sind daher jeweils ungleich null. Durch
Einzelskalierung werden sie monisch:

\[
f_j=x^2+b_jxy+d_jy^2,\qquad d_j\ne0.
\]

Wähle eine von ihnen als \(f_1\). Ihre zwei Wurzeln in \(x/y\) sind nichtnullig,
endlich und verschieden. Der verbleibende diagonale Variablenwechsel,
der \([1:0]\) und \([0:1]\) fixiert, kann eine dieser Wurzeln auf eins bringen.
Danach hat die monische Form die Gestalt

\[
f_1=(x-y)(x-\ell y),\qquad \ell\ne0,1.
\]

Ein Parameterwechsel und ein Trivialisierungswechsel wirken auf die ersten
drei lokalen Koeffizienten durch eine invertierbare Dreiecksmatrix. Ihre
Determinante ist \(g(p)^3t'(p)^3\ne0\). Nichtnullige Einzelskalierungen der
Formen skalieren die entsprechenden Potenzspalten ebenfalls nichtnullig.
Somit bleibt der volle Jet-Rang während der gesamten Normalisierung erhalten.

Im Parameter \(t=y/x\) an \([1:0]\) ist der Jet einer monischen fünften Potenz

\[
\left([t^0],[t^1],[t^2]\right)(1+bt+dt^2)^5
=(1,5b,10b^2+5d).
\]

Dies sind genau die Koeffizientenzeilen \(0,1,2\) der bestehenden Datei
`../inputs/r37_general_system.json` (byteidentische Kopie der R37-Eingabe).
Der dort gewählte Pivot benutzt Spalten \(1,2,3\). Er ist einer der vier gerade
bewiesenen Nichtnullminoren und stimmt mit dem gespeicherten Polynom
`delta` überein; diese Übereinstimmung wurde symbolisch geprüft.

Damit ist die Abdeckung durch die Standardkarte bewiesen. Die Aussage erlaubt
Umbenennung und Koordinatenwechsel; sie behauptet nicht, dass der Pivot in
einer beliebig festgehaltenen Koordinatisierung ungleich null ist.

## 8. Primärquelle und tatsächliche Kontrollen

**Bekanntes Resultat:** Die allgemeine Wronski-/Plücker-Theorie, insbesondere
die lokale Ordnung als Summe der Verschwindungsordnungen minus \(0+1+2+3\),
ist in folgender Primärquelle geprüft:

Dan Laksov, *Wronskians and Plücker formulas for linear systems on curves*,
Annales scientifiques de l'École Normale Supérieure, 4e série, 17 (1984),
45–66; §6, Theorem 15, Seiten 61–63. DOI:
[10.24033/asens.1465](https://doi.org/10.24033/asens.1465).
[Originalartikel](https://www.numdam.org/article/ASENS_1984_4_17_1_45_0.pdf).

Theorem 15 nimmt Charakteristik null oder Charakteristik größer als den
Grad an. Teil (ii) nennt die lokale Wronski-Ordnung, Teil (iv) die
Plückerformeln. Der hier benötigte Fall auf \(\mathbf P^1\) wurde in
Abschnitten 2 und 3 zusätzlich vollständig aus Ableitungen und der
Vandermonde-Determinante hergeleitet.

**Eigenständig überprüfte Anwendung:** die Grenze acht für schlechte
Wurzelpunkte, die Äquivalenz mit der Residualoktikenbedingung, die
Nichtnullheit sämtlicher Dreispaltenminoren und die Normalisierung auf den
gespeicherten Pivot.

**Tatsächlich ausgeführt:** `verify_wronskian_geometry.py` lief mit Exitstatus
null und 36 bestandenen exakten Assertions. Das Programm prüft die
Vandermonde-Identität, beide Transformationsdeterminanten, den Übergang bei
Unendlich, die lokale Identität (5), die Kofaktor-Kernelidentität und die
Übereinstimmung mit den gespeicherten Pivotkoeffizienten. Eine kleine
Enumeration der möglichen Verschwindungsfolgen kontrolliert ausschließlich
die ganzzahlige Gewichtrechnung; sie ersetzt nicht den im Text gegebenen
Existenzbeweis.

## 9. Verbleibende Frage und nächster Test

Die offene Existenzfrage für die allgemeinen sieben Parameter wird durch
diese Abdeckung nicht entschieden. Ebenso wird der zuvor erwogene Fall
proportionaler Auswertungen an beiden Endpunkten nicht klassifiziert; eine
solche Klassifikation wird für die jetzt bewiesene Kartenabdeckung nicht
benötigt.

**Genau nächster Test:** Das bestehende Vierzehngleichungssystem auf seiner
Karte \((0,1,2)\), mit allen ursprünglichen Offenbedingungen und den dreißig
R37-Invarianten, exakt untersuchen. Für einen allgemeinen Ausschluss muss
nun die Leere dieser einen normalisierten Karte nachgewiesen werden; ein
zusätzlicher Schluss über die übrigen 119 Koeffizientenkarten ist dank des
vorliegenden Satzes nicht mehr erforderlich.

Keine allgemeine Hodge-Aussage wird behauptet oder verwendet.
