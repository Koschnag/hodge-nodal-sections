# Welche Fixflächen tragen zur gesuchten Klasse bei?

6. Dezember 2026. Für \(X:\sum x_i^6=10\prod x_i\) in \(\mathbf P^5_{\mathbf C}\) sei \(h\) die Hyperplanenklasse. Jede Fläche, die eine nichttriviale projektive monomiale Symmetrie aus der unten definierten Gruppe punktweise festhält, hat in \(H^4(X,\mathbf Q)\) eine Klasse in \(\mathbf Qh^2\). Der folgende Beweis erfasst auch Flächen innerhalb dreidimensionaler Fixorte.

## Fixräume

Die Gruppe ist \(\Gamma=G\rtimes S_6\), mit \(G=\ker(\mu_6^6\xrightarrow{\prod}\mu_6)/\mu_6\) für die diagonale Skalierung. Ein projektiver Vertreter hat die Form \(g=d\sigma\), wobei alle \(d_i^6=1\) und \(\prod d_i=1\). Die glatte Sextik ist invariant. Ein Fixpunkt liegt in einem projektivierten Eigenraum \(\mathbf P(E_\lambda)\). Pro unterstütztem Zyklus der Permutation gibt es einen freien Parameter. Ein Zyklus der Länge \(l\) unterstützt \(\lambda\) genau dann, wenn das Produkt seiner Phasen \(\lambda^l\) ist.

Für \(m=\dim E_\lambda\ge3\) gilt \(\lambda^6=1\). Andernfalls kann jeder unterstützte Zyklus nur Länge mindestens zwei haben. Drei davon verbrauchen alle sechs Koordinaten und müssen drei Zweierzyklen sein. Dann ist \(\lambda^6=\prod d_i=1\), ein Widerspruch. Auf jedem unterstützten Zyklus unterscheiden sich die Koordinaten daher um sechste Einheitswurzeln. Lässt man nur den Parameter eines Zyklus der Länge \(l\) stehen, schränkt sich die Sextikform zu \(l u^6\) ein. Die Einschränkung auf \(E_\lambda\) verschwindet also nicht identisch.

Der Schnitt mit \(\mathbf P(E_\lambda)\) ist glatt. Aus \(F(gx)=F(x)\) sowie \(gx=\lambda x\) folgt \(dF_x\,g=\lambda\,dF_x\). Das Differential verschwindet auf den anderen Eigenräumen, und auf dem affinen Kegel über \(X\) außerhalb des Ursprungs ist es nicht null. Es bleibt auf \(E_\lambda\) also nicht null. Für \(m=3\) erhält man eine Kurve. Für \(m=4\) ist der Schnitt eine glatte irreduzible sextische Fläche in \(\mathbf P^3\), mit Klasse \(h^2\) in \(X\). Für \(m=5\) ist er eine glatte Dreifaltigkeit \(Y\) in \(\mathbf P^4\). Schwacher Lefschetz gibt \(H^2(Y,\mathbf Q)=\mathbf Qh|_Y\). Jede Fläche in \(Y\) ist ein Divisor, dessen Klasse durch den Gysin-Homomorphismus in \(\mathbf Qh^2\) landet. \(m=6\) tritt nur bei der projektiven Identität auf. [Schwacher Lefschetz, Satz 1](https://www.math.purdue.edu/~patel471/inltv21Feb.pdf)

## Exakte Anzahl der linearen Räume

Bei \(m\ge3\) ist genau ein nicht unterstützter Zyklus unmöglich. Die Produktbedingung für die übrigen und \(\lambda^6=1\) erzwingen sie auch für den letzten Zyklus. Damit gibt es die folgenden verschiedenen projektiven Eigenräume. Gezählt wird jeder Raum einmal, auch wenn ihn mehrere Elemente fixieren.

| Eigenraum | Koordinatenbedingungen | Anzahl |
| --- | --- | ---: |
| \(\mathbf P^3\) | zwei Koordinaten null | 15 |
| \(\mathbf P^3\) | zwei disjunkte Paare proportional, Phasen in \(\mu_6\) | 45 · 36 = 1 620 |
| \(\mathbf P^3\) | drei Koordinaten proportional, zwei Phasen in \(\mu_6\) | 20 · 36 = 720 |
| \(\mathbf P^4\) | ein proportionales Paar, Phase in \(\mu_6\) | 15 · 6 = 90 |

Eine exakte Enumeration in Python bestätigte die **2 355** Dreiräume und **90** Hyper­ebenen. Die Dreiräume aus projektiven Involutionen bilden darin eine Teilmenge von **1 635**. Der ältere Projektverweis auf „425 Involutionsfixorte“ enthält in den hier geprüften Quellen keine individuelle Zuordnung. Die Tabelle gilt für die ausdrücklich angegebene Gruppe und Gleichung.

## Beliebige Proportionalitätsfaktoren

Auch für beliebige komplexe Faktoren ist jeder Schnitt mit einem \(\mathbf P^3\), der durch zwei unabhängige lineare Null- oder Proportionalitätsbedingungen zwischen Koordinaten gegeben ist, geometrisch integral. Seine einzige Flächenkomponente hat Klasse \(h^2\).

Wenn keine Koordinate verschwindet, bilden die sechs Koordinaten vier Blöcke mit Größen \(n=(2,2,1,1)\) oder \((3,1,1,1)\). Der Schnitt hat eine Gleichung
\[
\sum_{j=1}^4 A_j u_j^6-D\prod_{j=1}^4 u_j^{n_j}=0,\qquad D\ne0 .
\]
Alle Koeffizienten von Einzelblöcken sind ungleich null. Sind alle \(A_j\ne0\), gibt es auf dem Rand keine Singularität. Im Torus müssen bei einer Singularität alle \(6A_j u_j^6/n_j\) übereinstimmen. Das lässt projektiv nur endlich viele Punkte zu. Zwei echte Flächenkomponenten in \(\mathbf P^3\) würden sich längs einer Kurve schneiden, und eine mehrfache Komponente wäre entlang der ganzen Komponente singulär.

Falls \(A_i=0\), hat der Block Größe 2 oder 3. Über dem rationalen Funktionenkörper der übrigen Variablen ist die Gleichung \(u_i^{n_i}=P/Q\). An einer Einzelblockvariablen hat \(P/Q\) Bewertung \(-1\): im Zähler bleibt mindestens der sechste Potenzterm eines anderen Einzelblocks. Das schließt eine Quadrat- bzw. Kubikpotenz aus und beweist Irreduzibilität über dem Funktionenkörper. Die Koeffizienten sind teilerfremd, weil mindestens zwei verschiedene Einzelblockterme vorhanden sind. Das Gauß-Lemma liefert Irreduzibilität im Polynomring. Gibt es Nullkoordinaten, ist der Produktterm null. Mindestens drei reine sechste Potenzen mit verschiedenen Variablen und nichtverschwindenden Koeffizienten bleiben übrig. Das gibt eine glatte diagonale Hypersurface in den beteiligten Variablen oder einen integralen Kegel über ihr.

## Wie eine andere Fläche geprüft werden kann

Am Fermatpunkt liefert der Jacobiring die diagonalinvarianten primitiven Residuen \((x_0\cdots x_5)^j\Omega/F^{j+1}\) für \(0\le j\le4\), je eines pro Hodgetyp. Die Permutationen lassen den Zählerfaktor invariant und wirken auf \(\Omega\) mit ihrer Signatur. Equivarianter Paralleltransport in der glatten Dwork-Familie erhält diese Darstellung. Der Signaturprojektor
\[
 e=|\Gamma|^{-1}\sum_{d\sigma\in\Gamma}\operatorname{sgn}(\sigma)(d\sigma)_*
\]
selektiert in \(H^4\) genau den diagonalinvarianten primitiven Teil. Die ambiente \(G\)-invariante Klasse \(h^2\) trägt die triviale Wirkung von \(S_6\). [Griffiths, Perioden und Residuen](https://www.jstor.org/stable/1970746) · [Katz, The Dwork family](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf)

Für einen rationalen algebraischen Flächenzyklus \(Z\) ist ein exaktes positives Zertifikat
\[
 D(Z)=\sum_{d\sigma\in\Gamma}\operatorname{sgn}(\sigma)\deg\!\left(Z\cdot(d\sigma)_*Z\right)>0 .
\]
Schnittprodukte sind auf dem glatten \(X\) auch bei nicht-eigentlichem Schnitt definiert. Der Projektor ist selbstadjungiert. Es gilt \(D(Z)=|\Gamma|\langle e[Z],e[Z]\rangle\), und Hodge-Riemann ist positiv auf reellen primitiven Klassen vom Typ \((2,2)\) in Dimension vier. Daher ist \(D(Z)>0\) genau dann, wenn \(e[Z]\ne0\). Schon ein einziger solcher Zyklus würde die komplex eindimensionale invariante \((2,2)\)-Richtung algebraisch erzeugen. Das wäre ein Resultat für diesen Summanden von \(X\). Die hier ausgeschlossenen Flächen haben sämtlich \(D(Z)=0\).
