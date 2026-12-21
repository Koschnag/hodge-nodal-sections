# Ein Büschel erkennt alle rationalen (2,2)-Klassen auf bestimmten K3-Quadraten

Sei \(S\) eine glatte komplexe projektive K3-Fläche, \(N=\operatorname{NS}(S)_{\mathbf Q}\) und \(T=N^\perp\subset H^2(S,\mathbf Q)\). Unter der Voraussetzung \(\operatorname{End}_{\rm Hdg}(T)=\mathbf Q\) lässt sich **ein einziger integraler ampler Divisor** \(D\subset S\times S\) angeben, so dass für eine projektive Auflösung \(f:\widetilde D\to D\hookrightarrow S^2\) die Einschränkung
\[
  f^*:\operatorname{Hdg}^{4}(S^2)\longrightarrow H^4(\widetilde D,\mathbf Q)
\]
injektiv ist. Hier bezeichnet \(\operatorname{Hdg}^{4}\) den rationalen Teil vom Typ \((2,2)\). Die Konstruktion gilt für jeden Picardrang unter der angegebenen Endomorphismenbedingung. Die Algebraizität der Hodge-Klassen auf diesen Quadraten ergibt sich bereits aus der Künneth-Zerlegung. Die zusätzliche Aussage des Belegs ist die Angabe eines gemeinsamen geometrischen Schnitts samt einer vollständigen Liste messender Flächen. [Hodge-Theorie der K3-Flächen und ihrer Endomorphismen](https://doi.org/10.1007/s00209-023-03390-8)

## Konstruktion vor Wahl der zu messenden Klasse

Schreibe \(\rho=\dim N\). Beginne mit einer sehr amplen Klasse und ergänze sie zu einer rationalen Basis aus ganzzahligen Divisorklassen. Addiert man zu den ergänzten Klassen genügend große Vielfache der ersten, sind alle Basisglieder sehr ample. Wähle darin allgemeine glatte irreduzible Kurven \(C_1,\ldots,C_\rho\), die sich transversal ohne Dreifachpunkte schneiden. Für \(L=\mathcal O_S(\sum_i C_i)\) sei \(s_0\) das Produkt ihrer definierenden Schnitte. Wähle \(s_1\) allgemein in \(H^0(S,L)\). Die Basis \(B=Z(s_0,s_1)\) ist endlich, reduziert, nichtleer und vermeidet die Kreuzungen. Ein allgemeines Glied des Büschels ist geometrisch integral und glatt. Die Faser zu \(s_0\) ist gezielt als Vereinigung der gewählten Kurven konstruiert.

Setze
\[
 D=\{(x,y): s_0(x)s_1(y)=s_1(x)s_0(y)\}.
\]
Der Divisor hat die ample Klasse \(L_1+L_2\). Auf dem offenen Gebiet außerhalb beider Basispunktränder ist er das Selbstfaserprodukt der Büschelabbildung nach \(\mathbf P^1\). Dessen geometrisch integrale generische Faser hat Dimension zwei. Jede spezielle Faser sowie \(B\times S\) und \(S\times B\) haben höchstens Dimension zwei. Der Cartierdivisor hat folglich eine einzige dreidimensionale Komponente und ist durch generische Glattheit und Cohen–Macaulay-Eigenschaft reduziert.

Für ein beliebiges \(o\in B\) liegen in \(D\) alle folgenden Flächen:
\[
 A=o\times S,\quad B'=S\times o,\quad C_i\times C_j\ (1\le i,j\le\rho),\quad\Delta_S.
\]
Bei einem Basispunkt des einen und einem allgemeinen Punkt des anderen Faktors hat die Gleichung ein nichtverschwindendes Differential. Auf dem allgemeinen Punkt von \(C_i\times C_j\) hat \(s_0\) in beiden Faktoren eine einfache Nullstelle und \(s_1\) verschwindet in keinem. Am allgemeinen Punkt der Diagonalen ist die Büschelabbildung eine Submersion. Jede Testfläche liegt daher generisch im glatten Teil. Auf einer Auflösung, die über diesem Teil unverändert bleibt, schiebt sich ihre strikte Transformierte mit Multiplizität eins auf die jeweilige Fläche vor.

## Warum der Schnitt jede Klasse erkennt

Sei \(G_{ij}=C_i\cdot C_j\); die Matrix ist nach dem Indexsatz nichtsingulär. In \(H^4(S^2)\) ist
\[
  \tau=[\Delta_S]-[A]-[B']-\sum_{i,j}(G^{-1})_{ij}[C_i\times C_j]
\]
die Identität auf dem transzendenten Teil. Die ungerade Kohomologie von \(S\) verschwindet. Es gibt keine rationalen \((1,1)\)-Klassen in \(T\). Die rationalen Hodge-Tensoren in \(T\otimes T\) entsprechen den Hodge-Endomorphismen von \(T\), über die Schnittform und die zugehörige Tate-Drehung. Unter der Voraussetzung des Satzes werden sie von \(\tau\) erzeugt. Die \(\rho^2+3\) Klassen \([A],[B'],[C_i\times C_j],\tau\) bilden daher eine Basis. Ihre Gram-Matrix ist blockdiagonal mit Blöcken
\[
 \begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad G\otimes G,\qquad(22-\rho).
\]
Beim letzten Eintrag wird die Identität auf einem Raum der Dimension \(22-\rho\) mit sich selbst gepaart. Alle Blöcke sind invertierbar.

Verschwindet \(f^*\alpha\), so verschwindet durch die Projektionsformel die Paarung von \(\alpha\) mit jeder nachgewiesenen Testfläche. Die Gram-Matrix erzwingt \(\alpha=0\). Umgekehrt liefern die Divisoren der strikten Transformierten auf \(\widetilde D\) durch Vorschub ausdrücklich Erzeuger aller rationalen \((2,2)\)-Klassen auf \(S^2\). Bei Picardrang eins und einer Quartik kann das Büschel im zuvor untersuchten Beispiel mit 52 Knoten gewählt werden. Quartik-Beispiel und Auflösungsrechnung

Für einen größeren Endomorphismenkörper misst die Diagonale auf dem transzendenten Block die Spur. Die aufgeführten Testflächen allein unterscheiden dann nicht alle spurfreien Operatoren. Für eine beliebige glatte projektive Varietät ist die entsprechende Existenz eines detektierenden Schnitts weiterhin offen. Allgemeine Reduktion
