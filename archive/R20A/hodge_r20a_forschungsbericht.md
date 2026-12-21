# R20-A — Chow-theoretischer Trägerausschluss auf der Dwork-Sextik

Datum: 5. Dezember 2026. R19-M und R19-A sind dort bereits zusammengeführt. Der R19-M-Nachweis der Hodge-Eigenschaft von v11 wird als Vorbefund übernommen, nicht erneut bewiesen oder ungeprüft auf andere Kandidaten übertragen. Der folgende Trägersatz gilt unabhängig von diesem Vorbefund.

## 1. Ziel und bewiesene Aussage

Über C sei

\[
X=X_\psi=\{\sum_{i=0}^5 x_i^6=6\psi\prod_{i=0}^5x_i\}\subset\mathbb P^5,\qquad \psi\ne0,\quad\psi^6\ne1.
\]

Sei \(h=c_1(\mathcal O_X(1))\), und \(G=\ker(\prod:\mu_6^6\to\mu_6)/\mu_6^{\mathrm{diag}}\) die effektive Diagonalgruppe (Ordnung 1296). Sei \(e_G=|G|^{-1}\sum_{g\in G} g_*\). Alle Chowgruppen mit Index Q sind mit rationalen Koeffizienten zu verstehen.

**Satz A (in dieser Runde hergeleitet und intern geprüft).** Ist S eine beliebige irreduzible algebraische Fläche in X, auf der für irgendeine nichtleere echte Teilmenge I der sechs Koordinaten

\[
\sum_{i\in I}x_i^6=0
\]

gilt, so gilt bereits modulo rationaler Äquivalenz, nicht nur in der Kohomologie,

\[
e_G[S]=\frac{\deg S}{6}h^2\quad\text{in }\mathrm{CH}^2(X)_{\mathbb Q}.
\]

Insbesondere verschwindet die invariante primitive Zyklusklasse jeder solchen Fläche. Die Aussage erfasst alle 56 nach Indexmenge bezeichneten Trägergleichungen mit 2 bis 5 Summanden, außerdem die sechs Koordinatengleichungen. Keine Grad-, Glattheits- oder vollständige-Durchschnitts-Annahme an S. Die Fälle mit zwei Summanden waren als spezielle lineare Schnitte bereits im kohomologischen Trägerprogramm R07–R09 berührt; neu ist hier der stärkere Chow-Schluss und die gemeinsame Behandlung der Fälle mit drei, vier und fünf Summanden. Die Zahl 56 zählt Gleichungen, nicht Flächen oder unabhängige Klassen.

**Satz B (in dieser Runde hergeleitet).** Setze \(k=6\psi\),

\[
M_k=\{(y_i)\in(\mathbb C^*)^6:\prod_i y_i=1,\ \sum_i y_i=k\},\qquad
M_k^\circ=M_k\setminus\bigcup_{2\le |I|\le5}\{\sum_{i\in I}y_i=0\}.
\]

Dann besteht eine natürliche Isomorphie rationaler Vektorräume

\[
\mathrm{CH}^2(X)_{\mathbb Q}^G/\mathbb Qh^2\ \simeq\ \mathrm{CH}_2(M_k^\circ)_{\mathbb Q}.
\]

Dies reduziert die Suche nach der invarianten primitiven algebraischen Klasse auf einen kleineren expliziten offenen Quotienten. Die Isomorphie betrifft Chowgruppen, nicht automatisch die gesamte Hodgegruppe. Insbesondere wäre das Verschwinden der rechten Seite hinreichend für die Nichtalgebraizität einer nichtnull invarianten primitiven Hodgeklasse; dieses Verschwinden ist NICHT bewiesen.

## 2. Der offene Quotient und der Rand

Sei T der projektive Koordinatentorus und U=X∩T. Auf T sind

\[
y_i=\frac{x_i^6}{\prod_{j=0}^5 x_j}
\]

wohldefinierte invertierbare Funktionen, deren Produkt 1 ist. Mit x0=1 ergibt sich für die unabhängigen y1,...,y5 aus den x1,...,x5 die Exponentenmatrix 6I5−J5. Ihre Determinante ist 6^4 und ihr Kern auf dem Torus ist G: alle xi sind sechste Einheitswurzeln und ihr Produkt ist 1. Das ist eine endliche étale G-Überlagerung; die Einschränkung q:U→M_k ist ihr Basiswechsel, denn die Dworkgleichung wird genau zu Σy_i=k. Insbesondere ist M_k glatt und vierdimensional. Die endlichen Gruppenwirkungen sind auf den Tori frei; keine Aussage über freie Wirkung am projektiven Rand wird verwendet.

Jeder Randbestandteil X∩{xi=0} ist eine glatte Fermat-Sextik-Dreifalt in P4. Nach schwachem Lefschetz und der Exponentialfolge ist ihre Picardgruppe Z·h: H^1(O)=0 und H²(Z)=Z·h, wobei h bereits algebraisch ist. Folglich ist der Pushforward ihrer gesamten CH_2 in X von h² erzeugt. Eine irreduzible Fläche im Rand liegt in mindestens einem solchen Bestandteil, also ist das Bild der CH_2 des ganzen Randes genau Qh². Dass h² nicht null ist, folgt aus ∫_X h⁴=6.

Die Chow-Lokalisierungsfolge liefert deshalb

\[
0\to\mathbb Q h^2\to \mathrm{CH}^2(X)_{\mathbb Q}\to\mathrm{CH}^2(U)_{\mathbb Q}\to0.
\]

Invariantenbildung einer endlichen Gruppe ist über Q exakt. Für einen endlichen étalen G-Torsor gelten auf Zyklen und Chowgruppen q_*q^*=|G| und q^*q_*=Σ_g g_*. Somit ist q^* eine Isomorphie von CH_2(M_k)_Q auf CH^2(U)_Q^G. Dies liefert Satz B zunächst mit M_k statt M_k^∘.

## 3. Kernlemma: die Divisor-Chowgruppe aller Nullteilsummen-Träger verschwindet

Sei 2≤m≤5, nach Koordinatenpermutation I={0,...,m−1}. Definiere die geschlossene Teilvarietät

\[
V_m=\{y\in M_k:\sum_{i=0}^{m-1}y_i=0\}.
\]

Wir beweisen **CH_2(V_m)_Q=0** für jedes m und k≠0. Der Beweis verwendet Fermat-Hypersurfaces als Hilfsüberlagerungen niedriger Dimension, nicht den bekannten Fermat-Hodge-Fall.

### 3.1 Explizite endliche étale Produktüberlagerung

Setze

\[
A_m=\{[z_0:\cdots:z_{m-1}]\in\mathbb P^{m-1}:\sum z_i^m=0,\ z_i\ne0\},
\quad B_m=\{(s_m,\ldots,s_5)\in(\mathbb C^*)^{6-m}:\sum s_j^m=k\}.
\]

Die Dimensionen sind m−2 und 5−m. Ihre natürlichen projektiven Abschlüsse sind glatte Hypersurfaces: für B_m mit zusätzlicher Homogenisierungskoordinate s_* lautet die Gleichung Σs_j^m=k s_*^m. Da k≠0 und die Charakteristik null ist, verschwinden alle partiellen Ableitungen nur am ausgeschlossenen Nullvektor. A2 und B5 sind endliche disjunkte Vereinigungen von Punkten; alle positivdimensionalen Faktoren sind zusammenhängend und integral (glatte projektive Hypersurface in projektivem Raum der Dimension mindestens zwei; verschiedene Komponenten würden sich schneiden).

Mit Z=∏_{i<m}z_i und S_0=∏_{j≥m}s_j definiert

\[
y_i=z_i^m/(ZS_0)\ (i<m),\qquad y_j=s_j^m\ (j\ge m)
\]

eine Abbildung f:A_m×B_m→V_m. Die erste Formel ist homogen vom Grad null in den z_i. Das Produkt aller y_i ist 1, und die Teilsummen sind 0 und k.

Auf den ambienten Tori (z0=1) ist die Exponentenmatrix

\[
E_m=\begin{pmatrix}mI_{m-1}-J_{m-1}&-J_{(m-1)\times(6-m)}\\0&mI_{6-m}\end{pmatrix}.
\]

Hier bezeichnet J jeweils die Einsenmatrix. Die Eigenwerte des linken oberen Blocks sind 1 und m mit Vielfachheit m−2. Daher det E_m=m^4. Ihr Kern ist

\[
D_m=\{(\zeta_1,\ldots,\zeta_{m-1},\eta_m,\ldots,\eta_5)\in\mu_m^5:\prod\zeta_i\prod\eta_j=1\}.
\]

Dies folgt aus y0=1/(ZS_0) und y_i/y0=z_i^m. Die beiden Projektionen D_m→P_m=μ_m^{m−1} und D_m→Q_m=μ_m^{6−m} sind surjektiv, weil beide Blöcke nichtleer sind. Die Abbildung f ist der Basiswechsel dieser Torusisogenie: die Gleichungen des Urbildes sind genau Σz_i^m=0 und Σs_j^m=k, da ZS_0 invertierbar ist. Daher ist f ein endlicher étaler D_m-Torsor vom Grad m⁴, auch in den Randfällen mit nichtzusammenhängender Quelle. Insbesondere ist V_m glatt von Dimension drei. Für m=3,4 ist die Quelle integral; in den beiden Randfällen wird die Integrität von V_m nicht benötigt.

### 3.2 Die Fälle m=2 und m=5

Einer der Faktoren ist eine endliche Menge, der andere eine offene glatte projektive Dreifalt (Quadrik bei m=2, Quintik bei m=5). Die Picardgruppe der Dreifalt ist durch schwachen Lefschetz und die Exponentialfolge von der Hyperplane erzeugt. Beim Übergang zum angegebenen Koordinatentorus wird diese Klasse trivial, weil eine Koordinatensektion nirgends verschwindet. Die Restriktion der Picardgruppe auf das offene Teilstück ist surjektiv, denn auf einer glatten Varietät können Divisoren durch Abschluss erweitert werden. Also ist Pic(A_m×B_m)=0 in diesen beiden Fällen. Die Injektivität von f^* auf rationalen Picardgruppen folgt aus der Norm, Norm_f f^*=m⁴. Somit Pic(V_m)_Q=0.

### 3.3 Die Fälle m=3 und m=4

Die beiden projektiven Faktoren sind eine glatte Kurve und eine glatte Fläche (kubische Fläche bzw. quartische Fläche). Der Flächenfaktor hat H¹(Z)=0 und H¹(O)=0 durch schwachen Lefschetz/Hodge-Zerlegung. Für die projektiven Abschlüsse folgt daraus, dass die Picardgruppe mit rationalen Koeffizienten durch die beiden Faktor-Pullbacks erzeugt wird. Ausgeschriebener Grund: für eine Linie auf dem Produkt ziehe die beiden Einschränkungen an festen Punkten der jeweils anderen Komponente ab. Die verbleibende erste Chernklasse ist rational null, da die Künneth-Zerlegung von H² keinen H¹⊗H¹-Term besitzt. Nach Beseitigung eventueller Torsion gehört die Linie zu Pic^0. Die Exponentialfolge und Künneth in H¹(O) und H¹(Z) identifizieren Pic^0 des Produkts mit dem Produkt der beiden Pic^0. Daher ist die verbleibende Linie ebenfalls eine Summe von Faktor-Pullbacks. Die algebraische Aussage folgt aus GAGA.

Die Restriktion auf A_m×B_m ist surjektiv (glatter projektiver Abschluss, Divisorabschluss). Damit erhalten wir eine surjektive D_m-äquivariante Abbildung

\[
\mathrm{Pic}(A_m)_\mathbb Q\oplus\mathrm{Pic}(B_m)_\mathbb Q\longrightarrow\mathrm{Pic}(A_m\times B_m)_\mathbb Q.
\]

Für die erste Faktorgruppe P_m ist A_m/P_m die projektive Hyperplane Σa_i=0 in P^{m−1} ohne Koordinatenhyperflächen, mittels a_i=z_i^m. In der Karte a0=1 ist der Koordinatenring eine Lokalisierung eines Polynomrings in m−2 Variablen (eliminiere einen der a_i). Für den zweiten Faktor ist B_m/Q_m die affine Hyperplane Σb_j=k ohne Koordinatenhyperflächen mittels b_j=s_j^m; analog ein lokalisierter Polynomring in 5−m Variablen. Beide sind faktoriell, daher Pic=0. Die beiden Faktorabbildungen sind endliche étale Torsoren. Für einen endlichen étalen H-Torsor p gilt p^*Norm_p(L)=Σ_{h∈H}h^*L in additiver Schreibweise, und Norm_p p^*=|H|. Insbesondere ist die rationale invariante Picardgruppe beider Faktoren null. Die Projektionen D_m auf P_m und Q_m sind surjektiv, daher sind die D_m-Invarianten der Quellgruppe der obigen Surjektion null. Exaktheit der Invariantenbildung gibt Pic(A_m×B_m)_Q^{D_m}=0. Schließlich injiziert f^*:Pic(V_m)_Q in genau diese Invarianten; also Pic(V_m)_Q=0.

In allen Fällen ist V_m glatt rein dreidimensional. CH_2(V_m)=Pic(V_m) (Weil-Divisoren modulo Hauptdivisoren, komponentenweise). Damit ist das Kernlemma vollständig bewiesen.

### 3.4 Schluss für Satz A und B

Sei S in Satz A. Liegt S im Rand, erledigt Abschnitt 2 die Aussage. Andernfalls liegt S∩U im Urbild von V_m (für m=1 ist ein Toruspunkt unmöglich). Weil q endlich ist, hat q_*(S∩U) Dimension zwei und ist eine Klasse in CH_2(V_m)_Q. Ihr Verschwinden nach dem Kernlemma bleibt unter der geschlossenen Einbettung in M_k erhalten. Über q^*q_* = Σ_g g_* verschwindet damit die Einschränkung von e_G[S] auf U. Nach Abschnitt 2 ist e_G[S] ein rationales Vielfaches von h². Der Grad bestimmt den Faktor als deg(S)/6, da die Gruppe h erhält. Das gilt auch für singuläre oder beliebig hochgradige irreduzible S und für rationale Kombinationen.

Alle irreduziblen zweidimensionalen Zyklen in der endlichen Vereinigung der V_I liegen in mindestens einem V_I. Ihre Bilder in CH_2(M_k)_Q verschwinden deshalb einzeln. Die Chow-Lokalisierung liefert CH_2(M_k)_Q≅CH_2(M_k^∘)_Q. Satz B folgt.

## 4. Zweiter konkreter Versuch: drei beliebig vorgegebene Paarteilsummen

**Satz C.** Für eine beliebige Partition in drei Koordinatenpaare und Konstanten a,b,c∈C mit a+b+c=k≠0 ist die Teilvarietät von M_k, auf der die drei Paarsummen a,b,c sind, eine integrale Fläche mit Chowklasse null in CH_2(M_k). Auch wenn alle Teilsummen von null verschieden sind, erzeugt dieses Konstruktionsschema also keine invariante primitive Flächenklasse auf X. Jeder einzelne irreduzible Bestandteil ihres endlichen Urbildes in U hat verschwindende G-Mittelung in CH^2(U)_Q, weil sein Pushforward ein Vielfaches der integralen Fläche ist. Der projektive Abschluss erfüllt daher wiederum Satz A's Chowgleichung, obwohl hier nicht unbedingt eine Nullteilsumme vorliegt.

**Beweis.** Permutiere die drei Paare so, dass a≠0. Setze y0=u, y1=a−u, y2=v, y3=b−v, y4=w, y5=c−w. Die Torusbedingung ist dann

\[
u(a-u)v(b-v)w(c-w)=1.
\]

Über dem faktoriellen Ring R=C[u,v,(u(a-u)v(b-v))^{-1}] ist dies eine monische quadratische Gleichung für w (bis Multiplikation mit Einheiten), wobei w und c−w automatisch Einheiten sind. Ihre Diskriminante in C(u,v) lautet

\[
\Delta=c^2-\frac4{u(a-u)v(b-v)}.
\]

Bei u=0 hat sie in C(v)(u) einen Pol exakt erster Ordnung, weil a≠0 und die verbleibenden Faktoren in C(v) nicht null sind. Das schließt ein Quadrat aus. Die monische Gleichung ist über dem Quotientenkörper irreduzibel und R[w]/(monisches Polynom) injiziert in den Körperquotienten (freie R-Modulbasis 1,w). Daher ist die Fläche integral, reduziert und von Dimension zwei. Singularitäten wären für diese Aussage unschädlich.

Für die Rationaläquivalenz betrachte zunächst den dreidimensionalen Träger D_a={y0+y1=a} in M_k. Setze zusätzlich y2=v, y3=w und y4=z. Dann ist y5=k−a−v−w−z, und die quadratische Gleichung für z hat die Diskriminante

\[
(k-a-v-w)^2-\frac4{u(a-u)vw}.
\]

Diese hat einen einfachen Pol bei v=0 im Körper C(u,w)(v), unabhängig von a. Der gleiche monische Argumentationsgang zeigt D_a integral. Auf D_a ist die betrachtete Fläche der Nullort der regulären Funktion y2+y3−b, ein integraler reduzierter Cartierdivisor. Sie ist daher als Hauptdivisor rational äquivalent null; Pushforward in M_k ergibt die behauptete Klasse null. Der Schluss gilt für alle a,b,c mit Summe k≠0; die notwendige Umordnung erfolgt vor dem ersten Diskriminantentest. □

## 5. Prüfungen, Abgleich und Quellen

- `hodge_r20a_pruefung.py`: exakte Rechnungen über ganzen Zahlen und rationalen Funktionenkörpern. Für m=2,3,4,5 und den ursprünglichen Quotienten m=6 wurden Determinante und Smith-Normalform (1,m,m,m,m) sowie sämtliche m⁵ möglichen Wurzelexponenten mit unabhängiger Kernelzählung geprüft. Für m=2..5 wurden die surjektiven Blockprojektionen exakt gezählt (Überlagerungsgrade 16,81,256,625). Außerdem die formalen Produkt- und Summenidentitäten sowie vier Diskriminanten-Residuen (einschließlich b=0 und a=0). Der erste Lauf scheiterte ausschließlich beim Serialisieren der SymPy-Ganzzahlen nach JSON; nach expliziter int-Konversion war der vollständige Lauf erfolgreich (Exitcode 0). Zertifikat `hodge_r20a_zertifikat.json`.
- Interner logischer Gegencheck: keine Invariantenbildung über Z; keine Divisor-Picard-Identifikation auf singulären projektiven Trägern; keine Annahme der Integrität einer nichtzusammenhängenden Produktquelle; keine unzulässige algebraische Folgerung aus einer Hodge-Klasse. Die Picard-Splitting-Aussage wird ausschließlich bei glatten projektiven Faktoren mit H¹=0 auf mindestens einem Faktor benutzt; sie gilt NICHT für beliebige Produkte zweier Kurven. Der offene Rand wird über Divisorabschluss und Lokalisierung behandelt, nicht über eine angeblich injektive Restriktion. Der Poltest arbeitet im Funktionenkörper, auch wenn b=0. Der genaue G-Grad wird nur auf dem Koordinatentorus verwendet. Der Chow-Schluss ist stärker als ein bloßes Scheitern einer endlichen Suche.
- Es war kein separater KI-Agent in den verfügbaren Werkzeugen auffindbar. Die symbolischen Kontrollrechnungen sind tatsächlich ausgeführt, der übrige Beweis ist ausgeschrieben und intern auditiert, jedoch nicht formalisiert oder extern begutachtet.
- Primärquelle zur Dworkgruppe und zum motivischen Kontext: André Chatzistamatiou, *First coniveau notch of the Dwork family and its mirror*, arXiv:0804.2472, veröffentlichte Fassung Math. Res. Lett. 16 (2009), 563–575; https://arxiv.org/abs/0804.2472 . Originaltext (Einleitung, Projektor und Motivsatz) gelesen. Der vorliegende Trägersatz wird nicht aus dem Motivsatz abgeleitet, und dessen nichtinvariantes Komplement wird nicht erneut berechnet.
- Standardgrundlagen geprüft: Stacks Project, Chow-Lokalisierung, Lemma 42.19.3 (vgl. exakte Sequenz in https://stacks.math.columbia.edu/tag/0AYB ); Normen für endliche lokal freie Morphismen, Lemmata 31.18.2 und 31.18.6 in https://stacks.math.columbia.edu/tag/0BCX . Die Normidentität für den Torsor folgt direkt nach étalem Trivialisieren aus dem Produkt der Konjugierten. Schwacher Lefschetz, Künneth, Exponentialfolge und GAGA sind klassische Standardresultate; die jeweilige Anwendung ist oben explizit angegeben.
- Vergleich mit Hauptstand v15: R07–R09 betreffen binomiale lineare Schnitte und ihre nichttrivialen Charaktere; R18/R19 andere spezielle P³- bzw. Segre-Lagen. Der neue Beweis schließt beliebige Flächen auf den Teilnullsummen-Trägern rational-chowtheoretisch aus. Eine Neuheit gegenüber der gesamten Forschungsliteratur wird nicht behauptet. Keine vollständige Literaturklassifikation dieser Träger gefunden.

## 6. Grenzen und genau der nächste Test

Die allgemeine rationale Hodge-Vermutung bleibt ungelöst. Insbesondere fehlt nach wie vor ein algebraischer Flächenvertreter für v11 auf der speziellen Faser ψ=(4/3)e^{iπ/6}. Die neue Reduktion lässt völlig offen, ob CH_2(M_k^∘)_Q nichtnull ist oder ob seine Klassen eine nichtnull invariante primitive Betti-Klasse liefern. Die bisher bewiesenen Trägerausschlüsse implizieren keine Nichtalgebraizität sämtlicher Zyklen. Auch ein Träger, der die ausgeschlossenen Divisoren lediglich schneidet, ist NICHT ausgeschlossen.

**Nächster konkreter Test:** Auf dem Quotienten M_k, insbesondere k=8e^{iπ/6}, untersuche die dreipaarige Produktparametrisierung y0y1=a, y2y3=b, y4y5=(ab)^{-1} für a,b∈C*. Schreibe die Gleichung in u,v,w als u+a/u+v+b/v+w+(ab)^{-1}/w=k. Bestimme exakt, wann der quadratische Ausdruck in w über C(u,v) zerfällt, einschließlich aller Spezialparameter und der Randfälle in der Torus-Lokalisierung. Bei Integrität prüfe die Hauptdivisorkette analog Satz C; bei Zerfall berechne die primitive G-Projektion der einzelnen projektiven Urbildkomponenten. Falls konstante Paarprodukte ebenso ausscheiden, gehe gezielt zu nichtkonstanten Beziehungen zwischen Paarsummen und Paarprodukten über, bei denen die Diskriminante ein Quadrat werden kann. Kein neuer endlicher Periodenscan als Ersatz für den Zyklusbeweis.

Daher wird ein vollständiger R20-A-Zweig samt unveränderter Basis in einem Reproduktionspaket gesichert.
