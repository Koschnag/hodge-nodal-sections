# Arithmetische Normbedingung für die Suche nach einer Fläche auf \(X_{10}\)

Für einen integralen vollständigen Durchschnitt \(Z\) mit über \(\mathbf Q\) definierten Faktoren \(F=\sum f_i g_i\) gilt für die Determinantenkoordinate \(\lambda\) aus Notiz 8152
\[
 \lambda=\frac{2128}{3}m,\qquad
 Q(e[Z],e[Z])=\frac{19}{216}m^2,\qquad
 D(Z)=82080m^2,\qquad m\in\mathbf Z .
\]
Hier bedeutet integral für die Schnittrechnung insbesondere ganzzahlige Zyklusmultiplizität. Die Aussage gilt auch für eine ganzzahlige Kombination solcher Flächen mit rationaler \(\lambda\). Sie ist ein exakter Filter für rational rekonstruierte Lösungen eines Koeffizientensystems.

Schreibe \(d=\deg Z\). Die Diagonalmittelung \(e_G\) spaltet im Grad vier \(e_G[Z]=e[Z]+d h^2/6\), da \(S_6\) auf dem primitiven \(G\)-invarianten (2,2)-Teil durch sein Vorzeichen wirkt. Also ist
\[
 N=1296\,Q(e[Z],e[Z])=\sum_{g\in G} Z\cdot gZ-216d^2\in\mathbf Z .
\]
Bei \(k=10\) ergibt die Schnittformel exakt
\[
 N=\frac{216}{19\cdot224^2}\lambda^2=114\left(\frac{3\lambda}{2128}\right)^2 .
\]
Da \(114=2\cdot3\cdot19\) quadratfrei ist und \(\lambda\) nach Annahme rational, kann der Bruch \(3\lambda/2128\) in gekürzter Form keinen Nenner größer eins haben. Für den Gradtyp \((2,2,3)\) ist die volle primitive Norm 96. Der orthogonale Projektor auf der positiv definiten primitiven (2,2)-Kohomologie kann sie nur verkleinern. Deshalb ist \(0\le |m|\le33\). Keine dieser 33 positiven Möglichkeiten ist damit als realisiert nachgewiesen. Bei Faktoren über einem beliebigen Zahlkörper ist zwar \(\lambda^2\in\mathbf Q_{\ge0}\), aber \(\lambda\in\mathbf Q\) bedarf eines eigenen Nachweises.

## Präzisierung der arithmetischen Hypothese und Literaturtransfer

Bei Dembélé–Panchishkin–Voight–Zudilin, Vermutung 5.1 und Tabelle 5.2, Zeile 12, steht für \(z=(3/5)^6\) der **triviale** Kandidat \(\chi=1\) beim Faktor \(1-\chi(p)p^2T\). Die Hilbertmodulform hat in der Tabelle Körperdiskriminante 76 und Niveau (8); \(\psi=1,\epsilon=-4\). Die Vorhersage betrifft die Eulerfaktoren. Sie liefert weder eine algebraische Korrespondenz zur Sextik noch die Algebraizität einer Betti-Klasse. \(\mathbf Q(\sqrt{19})\) ist der reell-quadratische Formenkörper im Sinne des Grundkörpers der Hilbertmodulform; die Tabelle leitet für den gesuchten Zyklus keinen Definitionskörper \(\mathbf Q(\sqrt5)\) her. Die unnormierte Toruskoordinate ist \(\lambda_{\rm tor}=10^{-6}\), die hypergeometrische Koordinate \(6^6\lambda_{\rm tor}=(3/5)^6\). Die beiden Bezeichnungen für eine Koordinate sind von der Determinantenkoordinate oben unabhängig. [Primärquelle, insbesondere Tabelle 5.2](https://arxiv.org/pdf/1906.07384)

Eine unabhängige  verwechselte diese beiden Parameter, behauptete \(\chi_5\), zählte die effektive Diagonalgruppe zu groß und schlug zwei unabhängige konjugierte Hodge-Richtungen vor. In dieser Charakterkomponente gibt es nur eine komplexe (2,2)-Gerade. Diese Behauptungen wurden verworfen. Für die Suche ist die über \(\mathbf Q\) formulierte Normbedingung oben ein konkreterer arithmetischer Test.

Bei Yang und Zhang ist die tatsächlich konstruierte Fläche über einer elliptischen Kurve, ihre Zuordnung zur isotypischen Richtung und schließlich eine exakt bestimmte Schnittzahl der entscheidende Schritt. Parameter und Vierfaltigkeit ihres Manuskripts betreffen \(7^{-4}\). Für \(X_{10}\) haben wir diesen Ansatz bis zu einer expliziten Korrespondenz und der eigenen Schnittprüfung durchgeführt; der 2-Isogeniegraph hat Wert null. Für eine neue Fläche ist insbesondere dessen Spezialfaserargument zu überwinden. [Yang und Zhang, Fassung 1](https://hexagonmath.org/2611.00880v1) · 2-Isogeniegraph auf \(X_{10}\)

Der von van Hoften und Sempliner behandelte CM-Fall bietet eine andere Übertragungsmöglichkeit, falls eine algebraische Korrespondenz von einer geeigneten CM-abelschen Varietät zur Sextik gefunden wird. Für den Abstieg müsste der Vorschub einer konkret algebraischen Klasse den Projektortest bestehen. Eine solche Abbildung ist hier offen. [van Hoften und Sempliner, Fassung 2 einschließlich KI-Provenienz](https://hexagonmath.org/2610.00259) · [Clay, Status der allgemeinen Vermutung](https://www.claymath.org/millennium/hodge-conjecture/)
