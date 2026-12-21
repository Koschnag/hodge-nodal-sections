# Die Projektor-Schnittzahl eines vollständigen Durchschnitts auf der Dwork-Sextik

Sei \(F=\sum_{i=0}^5 x_i^6-kM,\ M=\prod x_i,\ k^6\ne6^6\), über \(\mathbf C\). Für eine Fläche mit Ideal \((f_1,f_2,f_3)\) als vollständiger Durchschnitt in \(\mathbf P^5\) und einer nachgewiesenen Identität \(F=\sum f_i g_i\) setze
\[
H=\det\left(\frac{\partial(f_1,g_1,f_2,g_2,f_3,g_3)}{\partial(x_0,\dots,x_5)}\right),\quad c=k/6.
\]
Die Reihenfolge gilt für die Zeilen der Matrix. In Grad 12 genügen 28 Koeffizienten von \(H\). Ist \([N]H\) der Koeffizient des Monoms \(N\), so definiere
\[
\lambda=[M^2]H+c\sum_i[M x_i^6]H+c^2\sum_{i\le j}[x_i^6x_j^6]H.
\]
Für den in Notiz 8055 definierten Projektor \(e\) und die unnormierte Schnittzahl gilt
\[
 Q(e[Z],e[Z])=\frac{\lambda^2}{6(k^6-6^6)},\qquad
 D(Z)=6^4\,6!\,\frac{\lambda^2}{6(k^6-6^6)}.
\]
Für einen algebraischen Zyklus ist \(e[Z]\) rational und vom Typ (2,2). Die Hodge-Riemann-Relationen machen seine primitive Schnittform positiv definit. Damit entscheidet \(\lambda\ne0\) exakt die Frage \(D(Z)>0\). Der Ausdruck ist das gewöhnliche algebraische Quadrat, keine komplexe Betragsfunktion. Die Formel gilt auch für rationale Linearkombinationen erfasster Flächen, mit der entsprechenden Linearkombination der Determinanten.

## Herleitung

Im Jacobiring \(R=\mathbf C[x]/(\partial_iF)\) gilt \(x_i^6=cM\). Villaflor Loyolas Satz 1.1 beschreibt die primitive Klasse eines vollständigen Durchschnitts durch die Grad-12-Determinante \(H\) in der Griffiths-Darstellung. Die Volumenform transformiert unter Permutationen mit dem Vorzeichen und unter der Produkt-eins-Diagonalgruppe trivial. Somit wirkt die Projektion auf die Vorzeichendarstellung auf den Zähler durch gewöhnliche Mittelung. Für Pushforward und Pullback ergeben die inversen Gruppenelemente dieselbe Mittelung. Nach Diagonalmittelung bleiben genau die Monome mit sechs modulo 6 gleichen Exponenten. Diese reduzieren in Grad 12 auf \(\lambda M^2\), das auch permutationsinvariant ist.

In Grad 24 hat jedes diagonalinvariante Monom die Form \(M^r\prod x_i^{6b_i}\), \(0\le r\le4,\ \sum b_i=4-r\), und wird zu \(c^{4-r}M^4\). Der Hesse-Determinant ist diagonal- und permutationsinvariant. Seine Diagonaleinträge sind \(30x_i^4\), seine Nebendiagonaleinträge \(-6c\prod_{l\ne i,j}x_l\). Der Identitätsterm gibt \(30^6M^4\). Bewegt eine Permutation \(j\ge2\) Indizes, so hat ihr Monom an den bewegten Stellen Exponent \(j-2\), an den fixen Exponent \(j+4\). Die \(6-j\) Ersetzungen \(x_i^6=cM\) ergeben zusammen mit den \(j\) Nebendiagonaleinträgen den Faktor \(c^6\). Die Summe aller vorzeichenbehafteten numerischen Koeffizienten einschließlich des Identitätsterms bei \(c=1\) ist die Determinante der Matrix mit Diagonale 30 und Nebendiagonale −6. Ihre Zeilensummen sind null. Also
\[
 \det\mathrm{Hess}(F)=30^6(1-c^6)M^4\quad\text{in }R_{24}.
\]
Der Hesse-Determinant erzeugt den Sockel des artinschen Gorensteinrings der glatten Hyperfläche. Insbesondere sind \(M^4\) und \(M^2\) ungleich null. Jeder Gruppentranslat der Fläche bleibt vollständiger Durchschnitt, so dass Korollar 8.1(ii) bilinear auf \(eZ\) anwendbar ist. Sein Grad ist null. Aus \(P_{eZ}^2\equiv\lambda^2M^4\) folgt die Formel nach Multiplikation mit \(-5^6/6\).

## Anwendung auf die Existenzsuche

Bei \(k=10\) ist \(k^6-6^6=953344=19\cdot224^2\). Für einen parametrisierten Gradtyp, etwa \((2,2,3)\), lässt sich zur Koeffizientengleichung \(F=\sum f_i g_i\) unmittelbar die Gleichung \(w\lambda-1=0\) mit einer Hilfsvariablen hinzufügen. Eine komplexe Lösung mit geprüftem vollständigen Durchschnitt liefert dann direkt eine Trefferfläche. Für diese Gradtypen positiver Grade \(1\le \deg f_i\le5\) erzwingt die Glattheit von \(F\) bereits, dass die sechs \(f_i,g_i\) keine gemeinsame projektive Nullstelle haben. In der Polynomialalgebra von Dimension sechs bilden sie ein homogenes Parametersystem und eine reguläre Folge. Jede Teilfolge von drei \(f_i\) hat daher Höhe drei. Bei singulären oder nichtreduzierten Modellen ist der Schemazyklus mit seinen Multiplizitäten zu verwenden und bei Anwendung des publizierten Satzes dessen Idealvoraussetzungen zu prüfen. Für einen reduzierten irreduziblen Kandidaten sind sie unmittelbar nachprüfbar.

Bei den beiden Grad-12-Kontrollen aus Notiz 8135 ergibt die Koordinatenvertauschung bereits \(\lambda=0\). Als Positivkontrolle verwende man auf der Fermatfaser \(k=0\) die Ebene \(x_{2j}=i x_{2j+1}\) für \(j=0,1,2\). In jedem der drei binären Faktoren ist der Zentral-Koeffizient \(6i^3=-6i\). Somit \(\lambda=216i,\ Q=1/6,\ D=155520\). Die Positivkontrolle liegt auf der Fermatfaser. Eine Fläche mit \(\lambda\ne0\) für \(k=10\) steht aus.

Primärquelle für den verwendeten allgemeinen Satz und seine Normierung: Roberto Villaflor Loyola, *Periods of Complete Intersection Algebraic Cycles*, Satz 1.1 und Korollar 8.1(ii), [Manuscripta Mathematica](https://doi.org/10.1007/s00229-021-01290-x), [Volltext](https://arxiv.org/html/1812.03964). Projektdefinition und Kontrollen: Projektor, bekannte Flächen.
