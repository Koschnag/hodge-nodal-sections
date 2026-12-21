# Die gesuchte Hodge-Projektion einer Determinantenfläche aus ihren Gleichungen

6. Dezember 2026. Auf der glatten Dwork-Sextik \(X_k\) gibt es einen exakten Test für die zuvor betrachteten Flächen, die von einer Quadrik und den drei maximalen Minoren einer linearen \(2\times3\)-Matrix definiert werden. Der Test erreicht diese Flächen auch dann, wenn ihr Ideal kein vollständiger Durchschnitt ist. Er benötigt eine konkrete homogene Darstellung der Sextik. Eine neue positive Fläche bei \(k=10\) ist damit noch nicht gegeben. Geometrischer Suchansatz auf einer Segre-Dreifaltigkeit

## Die Garbe zur vorgegebenen Fläche

Schreibe \(F=\sum_{i=0}^5 x_i^6-kM=qA+\det D,\ M=\prod x_i\). Die Formen \(q,A\) haben Grad 2 und 4. Die ersten beiden Zeilen \(R\) von \(D\) sind linear, die dritte Zeile \(b\) ist quartisch. Auf \(X\) sei \(q\) ein Nichtnullteiler. Setze \(Y=V_X(q)\), \(Z=V_{\mathbf P^5}(q,I_2(R))\). Wir setzen die erwarteten Kodimensionen voraus, insbesondere keine Komponente von \(Y\) in \(Z\), und Rang eins von \(R\) an den generischen Punkten der Flächenkomponenten. Wenn die reduzierte Bildfläche getestet werden soll, ist ihre generische Reduziertheit zu prüfen. Bei mehreren Komponenten ergibt die Konstruktion ihren gesamten Fundamentalzyklus mit den generischen Längen.

Mit \(B=\operatorname{adj}D\) betrachte
\[
 U=\begin{pmatrix}D&-qI\\ AI&B\end{pmatrix},\qquad
 V=\begin{pmatrix}B&qI\\-AI&D\end{pmatrix}.
\]
Es gilt \(UV=VU=F I_6\). Für \(E=\mathcal O(-4)^3,\ G=\mathcal O(-3)^2\oplus\mathcal O\) ist
\(U:E\oplus G(-2)\to G\oplus E(4)\) und \(V:G\oplus E(4)\to E(6)\oplus G(4)\). Alle folgenden Cherncharaktere verwenden genau diese Verschiebungen. Schreibe \(N=\operatorname{coker}U,\ L=\operatorname{coker}(D|_Y),\ C=\operatorname{coker}(R|_Y)\), und \(j:Y\hookrightarrow X\). Es gibt exakte Folgen
\[
 0\longrightarrow\mathcal O_X^3\longrightarrow N\longrightarrow j_*L\longrightarrow0,\qquad
 0\longrightarrow\mathcal O_Y\longrightarrow L\longrightarrow C\longrightarrow0.
\]
Für die erste Folge projiziere auf den oberen Block modulo \(D,q\). Ist \((0,w)=U(s,t)\), dann \(Ds=qt\) und \(qw=qAs+Bqt=Fs=0\). Die Regularität von \(q\) auf \(X\) gibt die Injektivität. Für die zweite Folge verwende den dritten Zielvektor \(e_3\). Außerhalb von \(Z\) ist ein Minor der oberen beiden Zeilen eine Einheit. Dort erzeugt ihr Minorenvektor den Kern von \(R\), und seine Paarung mit \(b\) verschwindet wegen \(\det D=0\) auf \(Y\). Daher ist die Abbildung aus \(\mathcal O_Y\) dort injektiv. Ein weiterer Kern müsste auf \(Z\) unterstützt sein. Der Cartierdivisor \(Y\) ist Cohen–Macaulay und hat keine assoziierte Komponente dort.

An einem generischen Punkt von \(Z\) lässt sich \(R\) durch eine Einheitsstelle auf \(\left(\begin{smallmatrix}1&0&0\\0&u&v\end{smallmatrix}\right)\) bringen. Dann ist \(C\) der Quotient durch \((u,v)\). Das ergibt die richtige generische Länge für die Komponente. Der niedrigste nichtverschwindende Cherncharakter von \(j_*C\) ist hier sein Fundamentalzyklus in Kodimension zwei. Aus der Divisorfolge für \(j_*\mathcal O_Y\) folgt
\[
       \mathrm{ch}_2(N)=[Z]-2h^2,\qquad \mathrm{ch}_2^{\rm prim}(N)=[Z]_{\rm prim}.
\]

## Ein Test mit 28 Koeffizienten

Setze \(U_j=\partial_j U,\ V_j=\partial_j V\) und
\[
 P=\operatorname{tr}(U_0V_1U_2V_3U_4V_5-V_0U_1V_2U_3V_4U_5).
\]
Für den Kokern der konkreten Matrixfaktorisierung stellt \(P\) im Grad zwölf des Jacobirings den primitiven Cherncharakter bis auf einen festen nichtverschwindenden Faktor dar. Wir verwenden die Formel unmittelbar für diesen Kokern. Für den Nulltest wird keine Orientierung einer früheren Syzygie benötigt. [Favero und Kelly, Theorem 3.6 und Beweis für den Kokern, Preprint v2](https://arxiv.org/html/2609.12759v2#S3.Thmtheorem6)

Eine Diagonalmittelung erhält in Grad zwölf nur die 28 Monome \(M^2,Mx_i^6,x_i^6x_j^6\) für \(0\le i\le j\le5\). Im Jacobiring gilt \(x_i^6=(k/6)M\), und \(M^2\) überlebt. Mit \([m]P\) für den Koeffizienten des Monoms \(m\) gilt daher
\[
e_G[Z]_{\rm prim}\ne0
\quad\Longleftrightarrow\quad
  [M^2]P+\frac k6\sum_i[Mx_i^6]P+
    \left(\frac k6\right)^2\sum_{i\le j}[x_i^6x_j^6]P\ne0 .
\]
Das ist ein globaler Test für ein vorgelegtes Tupel \((q,A,D)\). Bei einer Segre-Matrix erzeugen ihre drei Minoren das Ideal der Dreifaltigkeit. Eine Faktorisierung \(F|_T=(q|_T)(A|_T)\) liefert durch die quartischen Multiplikatoren der Minoren gerade die erforderliche letzte Zeile \(b\). Der Test beweist die Existenz einer solchen Faktorisierung bei \(k=10\) erst zusammen mit einem tatsächlichen Zeugen. Jacobi- und Symmetriereduktion

## Positive und verschwindende Kontrollen auf derselben Fermatfaser

Auf \(X_0\) wähle für jedes der drei disjunkten Koordinatenpaare \((x,y)\) zwei verschiedene Faktoren von \(x^6+y^6\). Sei \(q\) ihr Produkt im ersten Paar, \(A\) die Restquartik. In den beiden anderen Paaren seien \(a,b\) bzw. \(c,d\) die Faktoren und \(v_2,v_3\) die Restquartiken. Dann funktioniert
\[
 D=\begin{pmatrix}a&c&0\\0&b&d\\v_3&0&v_2\end{pmatrix},\qquad
 I_2(R)=(ab,ad,cd)=(a,c)\cap(a,d)\cap(b,d).
\]
Die sechs gewählten Linearformen bilden eine lineare Koordinatenbasis. \(Z\) besteht aus sechs reduzierten Ebenen. Schreibe die Faktoren \(x-ry\), sei \(i^2=-1\) und \(\omega\) eine primitive dritte Einheitswurzel. Bei der Wahl \(r=i,i\omega\) in allen drei Paaren liegen die sechs Ebenen im selben Diagonalorbit wie die Ebene mit allen drei Verhältnissen \(i\). Dies folgt aus den geraden Exponenten der Quotienten in \(\mu_6\). Ihre projizierte Klasse ist deshalb sechsmal diejenige dieser Ebene, mit Selbstschnitt \(36\cdot(1/6)=6\). Wählt man im ersten Paar stattdessen \(i,-i\), annullieren sich die beiden Projektionen für jede der übrigen drei Ebenenwahlen. Der Vorzeichenwechsel einer einzelnen Koordinate vertauscht diese Ebenen und negiert die invariante Residuenrichtung auf \(X_0\). Orbit- und Schnittrechnung der Ausgangsebene

Das Prüfprogramm kontrolliert beide Matrixprodukte als vollständige Polynome über \(\mathbf F_{97}\) und \(\mathbf F_{193}\). Beim positiven Beispiel sind die zwei Spurkoeffizienten \(94,3\bmod97\) und \(185,8\bmod193\). Ihre Differenzen sind \(91,177\) und somit beide ungleich null. Beim ersten gegensinnigen Paar sowie bei drei gegensinnigen Paaren ergeben sich jeweils Nullen. Die Rechnung mit und ohne Monomabschneidung stimmt überein. Das Vorzeichenargument und die Orbitrechnung gelten in Charakteristik null. Zwei unabhängige mathematische Prüfungen bestätigten die Kokernidentifikation, die Gradverschiebungen und den Projektortest. Reproduzierbares Prüfprogramm
