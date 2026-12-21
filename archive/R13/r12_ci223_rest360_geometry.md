# R12: Geometrie und Betti-Transport der zweiten (2,2,3)-Familie

## Ergebnis

Die vom Periodenagenten vorgeschlagene zweite Flächenfamilie ist über dem unten angegebenen endlichen étalen Cover der gesamten glatten Dwork-Parameterbasis ein flacher, reiner relativer vollständiger Durchschnitt. Jede Faser ist integral. Ihre primitiven Klassen sind echte flache integrale Betti-Klassen, auch an den Parametern, an denen die Flächen zusätzliche oder schwerere Singularitäten bekommen.

Der Transport erfordert hier **keine simultane Auflösung**. Er folgt aus der globalen Zyklusklasse der totalen Flächenfamilie und deren Verträglichkeit mit dem regulären Gysin-Pullback auf eine Faser. Zusammen mit einer unabhängig geprüften Fermat-Residuen- und Charakterrechnung kann dieser Satz einen dort berechneten Rang auf jede glatte Dwork-Faser übertragen. Die Rangrechnung selbst ist nicht Bestandteil dieser Geometrienotiz.

## 1. Parametercover und Gleichungen

Wir arbeiten über

\[
\mathcal B=\mathbf A^1_\psi\setminus\{\psi^6=1\},
\qquad
X_\psi=V\left(\sum_{j=0}^5x_j^6-6\psi\prod_{j=0}^5x_j\right)\subset\mathbf P^5.
\]

Definiere das Cover \(\mathcal C\to\mathcal B\) durch

\[
P(c,\psi)=c^3-3\psi^2c-2=0.
\tag{1}
\]

Es ist endlich und flach vom Grad 3, da das Polynom monisch in \(c\) ist. Seine Diskriminante ist

\[
\operatorname{disc}_cP=108(\psi^6-1).
\tag{2}
\]

Deshalb ist es auf \(\mathcal B\) étale, und \(\mathcal C\) ist eine glatte algebraische Kurve. Über jedem endlichen \(\psi\) ist \(c\ne0\), denn \(P(0,\psi)=-2\).

Setze \(\epsilon=i\sqrt3\), also \(\epsilon^2=-3\), und

\[
\begin{aligned}
Q_0&=x_0^2-cx_1x_2,\\
Q_1&=x_3^2+x_4^2+x_5^2,\\
U&=x_1^3+x_2^3,\quad T=x_0x_1x_2,\quad V=x_3x_4x_5,\\
Q_2&=U+\epsilon(V-\psi T).
\end{aligned}
\tag{3}
\]

Mit

\[
\begin{aligned}
G_0&=x_0^4+cx_0^2x_1x_2+c^2x_1^2x_2^2,\\
G_1&=x_3^4+x_4^4+x_5^4-x_3^2x_4^2-x_3^2x_5^2-x_4^2x_5^2,\\
R_0&=G_0-3\psi^2x_1^2x_2^2,\\
R_2&=U-\epsilon(V-\psi T)
\end{aligned}
\]

gilt exakt, modulo (1),

\[
\boxed{F_\psi=Q_0R_0+Q_1G_1+Q_2R_2.}
\tag{4}
\]

Genauer ist die Differenz der linken und rechten Seite vor Verwendung von (1)

\[
P(c,\psi)x_1^3x_2^3.
\]

Die Fläche

\[
S_{c,\psi}=V(Q_0,Q_1,Q_2)\subset\mathbf P^5
\tag{5}
\]

liegt daher in \(X_\psi\).

## 2. Vollständiger Durchschnitt, Integrität und relative Flachheit

### 2.1 Faserweise reguläre Folge

Für \(c\ne0\) sind beide ebenen Kegelschnitte

\[
C_0=V(x_0^2-cx_1x_2)\subset\mathbf P^2,
\qquad C_1=V(x_3^2+x_4^2+x_5^2)\subset\mathbf P^2
\]

glatt und geometrisch integral. Deshalb ist der gemeinsame homogene Ring nach Quotientieren durch \(Q_0,Q_1\) ein Integritätsbereich. Die zugehörige projektive Dreifalt ist ihr Join.

Die kubische Gleichung \(Q_2\) ist in diesem Ring nichtnull. Ihr Anteil \(\epsilon V\) hat Bigrad \((0,3)\), während \(U-\epsilon\psi T\) Bigrad \((3,0)\) hat. Beide können einander also nicht aufheben. Somit ist \(Q_2\) ein Nichtnullteiler.

Die drei Gleichungen bilden in jeder Faser eine reguläre Folge. Jede Faser ist ein reiner Cohen–Macaulay-Durchschnitt vom Typ (2,2,3) und vom Grad 12. Ihre Hilbertreihe ist

\[
\frac{(1-z^2)^2(1-z^3)}{(1-z)^6}.
\tag{6}
\]

### 2.2 Alle Fasern sind integral

Abseits der beiden Kegelschnitte ist der Join ein \(\mathbf G_m\)-Bündel über \(C_0\times C_1\). Dort lautet die Flächengleichung in lokalen Rahmen

\[
r^3H(p)+\epsilon V(q)=0,
\qquad H=U-\epsilon\psi T.
\tag{7}
\]

Auf \(C_0\) ist \(H\) nicht identisch null. Nach Wahl von \(\rho^2=c\) parametrisiert

\[
[s:t]\longmapsto[\rho st:s^2:t^2]
\]

den Kegelschnitt, und der Rückzug von \(H\) ist

\[
s^6-\epsilon\psi\rho s^3t^3+t^6.
\tag{8}
\]

Insbesondere sind seine führenden Koeffizienten beide 1. Der zweite Faktor \(V\) hat auf \(C_1\) immer sechs verschiedene einfache Nullstellen. Deshalb ist die rationale Größe \(-\epsilon V/H\) im Funktionenkörper von \(C_0\times C_1\) kein Kubus: An einem horizontalen Nullstellendivisor von \(V\) hat sie eine Bewertung, die modulo 3 gleich 1 ist. Daher ist das kubische Polynom für \(r\) in (7) irreduzibel.

Es folgt Integrität auf einem dichten offenen Teil. Über \(H=0\) oder \(V=0\) erzwingt (7) das gleichzeitige Verschwinden beider Faktoren, sodass der übrige Teil im \(\mathbf G_m\)-Bündel höchstens eindimensional ist. An den beiden Endkegelschnitten bleiben nur endlich viele Punkte. Es kann somit keinen weiteren Flächenbestandteil geben. Die reine Cohen–Macaulay-Eigenschaft und die generische Reduziertheit schließen eingebettete oder nichtreduzierte Restbestandteile aus. Also ist jede \(S_{c,\psi}\) integral.

Dieser Beweis benutzt die einfachen Nullstellen von \(V\); er bleibt gültig, wenn die Nullstellen von \(H\) zusammenfallen.

### 2.3 Flachheit der gesamten Familie

Die drei Gleichungen (3) definieren eine projektive Familie

\[
\mathcal S\subset\mathbf P^5\times\mathcal C.
\]

Sie sind faserweise eine reguläre Folge der konstanten Länge 3 in einer glatten relativen Fünffalt. Das Kriterium für relative vollständige Durchschnitte liefert Flachheit über \(\mathcal C\). Hier kann man die Voraussetzung auch unmittelbar lokal prüfen: Über dem diskreten Bewertungsring eines Punktes der glatten Kurve haben alle Fasern Dimension 2; im regulären Umgebungsring hat das von drei Elementen erzeugte Ideal Höhe 3. Sein Quotient ist Cohen–Macaulay. Keine seiner dreidimensionalen Komponenten liegt in einer zweidimensionalen Faser. Der lokale Basisparameter ist daher ein Nichtnullteiler, und der Quotient ist über dem diskreten Bewertungsring torsionsfrei, also flach.

Damit ist \(\mathcal S\to\mathcal C\) eine flache projektive Familie reiner Flächen. Es gibt keine verborgenen vertikalen Komponenten oder nur mengen-theoretisch definierten Spezialfasern.

## 3. Warum die Flächen nicht überall gleichzeitig glatt auflösbar angenommen werden dürfen

Die Diskriminante von (8), zunächst als quadratisches Polynom in \(s^3/t^3\), ist

\[
(-\epsilon\psi\rho)^2-4=-3\psi^2c-4=-(c^3+2),
\tag{9}
\]

wobei im letzten Schritt (1) verwendet wurde. Sie verschwindet bei \(c^3=-2\). Zusammen mit (1) ergibt das

\[
\psi^6=\frac{32}{27}.
\tag{10}
\]

Diese Werte liegen auf der glatten Dwork-Basis. Auf dem betreffenden Zweig hat (8) drei doppelte anstelle von sechs einfachen Nullstellen. Eine ungeprüfte Übertragung der zwölf konstanten A1-Auflösungen aus der ersten Familie wäre deshalb falsch.

Für den nun folgenden Zyklusklassentransport spielt diese Änderung keine Rolle: Die Flächenfasern bleiben integral, rein und flach, und die umgebenden Dwork-Fasern bleiben glatt. Es wird kein simultaner Auflösungssatz für die zweite Flächenfamilie vorausgesetzt.

## 4. Lemma: Flache algebraische Zyklusfamilien liefern flache Betti-Klassen

**Lemma.** Sei \(p:\mathcal X\to C\) ein glatter projektiver Morphismus über einer glatten komplexen Kurve und sei \(\mathcal S\subset\mathcal X\) eine geschlossene flache Familie reiner Kodimension \(r\). Dann bilden die Klassen

\[
[\mathcal S_c]\in H^{2r}(X_c,\mathbf Z)
\]

eine flache Sektion von \(R^{2r}p_*\mathbf Z\). Dafür müssen die Fasern von \(\mathcal S\) nicht glatt sein.

**Beweis.** Der totale Raum \(\mathcal X\) ist glatt. Der algebraische Fundamentalzyklus von \(\mathcal S\) hat eine Borel–Moore-Homologieklasse. Mit Poincaré-Dualität auf der möglicherweise nichtkompakten glatten Mannigfaltigkeit \(\mathcal X\) entsteht eine globale gewöhnliche Kohomologieklasse

\[
\beta=\operatorname{cl}_{\mathcal X}(\mathcal S)\in H^{2r}(\mathcal X,\mathbf Z).
\]

Für die Fasereinbettung \(i_c:X_c\hookrightarrow\mathcal X\) gilt

\[
i_c^![\mathcal S]=[\mathcal S_c].
\tag{11}
\]

Denn der lokale Parameter \(t-c\) ist durch Flachheit ein Nichtnullteiler auf \(\mathcal O_{\mathcal S}\); der reguläre Gysin-Pullback ist somit der gewöhnliche Cartier-Schnitt mit seiner schematischen Faser und deren algebraischen Vielfachheiten. Die Zyklusklasse ist mit diesem regulären Gysin-Pullback verträglich. Nach Poincaré-Dualität folgt

\[
i_c^*\beta=\operatorname{cl}_{X_c}(\mathcal S_c).
\tag{12}
\]

Auf einer kleinen kontrahierbaren analytischen Umgebung in \(C\) ist \(p\) differentiell trivial, weil es glatt und eigentlich ist. Unter einer solchen Trivialisierung sind die Fasereinbettungen homotop. Die Einschränkungen einer festen globalen Kohomologieklasse stimmen deshalb unter Paralleltransport überein. Das beweist die Behauptung, einschließlich der integralen und damit der rationalen Struktur. \(\square\)

Die eingesetzte Verträglichkeit ist ausdrücklich in Fulton, *Intersection Theory*, Theorem 19.2 (S. 380) und Corollary 19.2(b) (S. 381) formuliert. Für den hier ausreichenden Schnitt mit einer Kurvenfaser liefert auch Lemma 19.1.3 (S. 373) direkt die relevante Spezialaussage. Das Quellschema des Zyklus darf dabei singulär sein.

## 5. Anwendung, Selbstschnitt und Diagonaltwists

Wende das Lemma auf

\[
\mathcal X_{\mathcal C}\to\mathcal C,
\qquad\mathcal S\subset\mathcal X_{\mathcal C}
\]

aus (4)–(5) an. Die Hypothesen sind durch Abschnitte 1–2 bewiesen. Also sind \([S_{c,\psi}]\) und ihr primitiver Anteil

\[
\alpha_{c,\psi}=[S_{c,\psi}]-2h^2
\tag{13}
\]

flache integrale Klassen auf dem Cover.

Wie bei der ersten Familie ist \(S_{c,\psi}\hookrightarrow X_\psi\) sogar eine reguläre Einbettung von Kodimension 2. In (4) können die drei Koeffizienten \(R_0,G_1,R_2\) an einem Punkt der Fläche nicht gleichzeitig null sein, sonst wäre dort \(d_xF_\psi=0\), im Widerspruch zur Glattheit der Dwork-Faser. Daher lässt sich lokal einer der drei regulären Erzeuger durch \(F_\psi\) ersetzen. Folglich gilt erneut

\[
c(N_{S/X})=\frac{(1+2h)^2(1+3h)}{1+6h},
\quad [S]^2=120,
\quad\alpha_{c,\psi}^2=96.
\tag{14}
\]

Dies gilt insbesondere auch für die Zyklusfasern über (10); ihre zusätzlichen Singularitäten ändern den Selbstschnitt nicht.

Für \(g=\operatorname{diag}(\zeta_0,\ldots,\zeta_5)\), \(\zeta_j^6=1\), und \(\eta=\prod_j\zeta_j\), gilt

\[
F_\psi(gx)=F_{\eta\psi}(x).
\]

Man konstruiert daher die zweite Familie zunächst mit dem Parameter \(\eta\psi\), also auf

\[
c^3-3\eta^2\psi^2c-2=0,
\tag{15}
\]

und bildet sie mit \(g\) nach \(X_\psi\) ab. Die Diskriminante des Covers ist

\[
108(\eta^6\psi^6-1)=108(\psi^6-1),
\]

also bleibt (15) endlich étale auf \(\mathcal B\). Die gleiche Flachheits- und Betti-Argumentation gilt für alle diese Twists und für sämtliche Koordinatenpermutationen.

Für eine endliche Menge solcher Zyklusfamilien bildet man ein gemeinsames endliches étales Cover und wählt die Zusammenhangskomponente durch die gewünschten Zweige über \(\psi=0\). Jede dort über \(\mathbf Q\) nachgewiesene lineare Unabhängigkeit bleibt bei Transport längs eines Weges zu **jeder** glatten Faser erhalten. Die außergewöhnlichen Singularitäten der Zyklusfasern bei \(\psi^6=32/27\) bilden keine Ausnahme von dieser Aussage.

## Quellen und Reproduktion

- William Fulton, *Intersection Theory*, Lemma 19.1.3, Theorem 19.2, Corollary 19.2; für den Selbstschnitt Corollary 6.3. Verlagsnachweis: <https://link.springer.com/book/10.1007/978-3-662-02421-8>.
- The Stacks Project, relative vollständige Durchschnitte und Flachheit: <https://stacks.math.columbia.edu/tag/00SK> und <https://stacks.math.columbia.edu/tag/01UB>.
- Exakte symbolische Prüfungen der Identität, der beiden Diskriminanten, des außergewöhnlichen Parameterwerts und der Normalbündelrechnung: `r12_ci223_rest360_geometry.py`.

Diese Notiz ist eine geometrische Absicherung konkreter Flächenfamilien. Sie behauptet weder die allgemeine Hodge-Vermutung noch eine Literatur-Neuheit der Konstruktion.
