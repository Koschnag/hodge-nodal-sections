# R19 — Unabhängiger Audit des automatisch abgeschlossenen Geometriezweigs

## 1. Prüfgegenstand und Ergebnis

Geprüft wurden der Forschungsbericht und das Prüfprogramm unter
`hodge_auto_r19/reproduktion/`. Das fremde Programm wurde ausschließlich mit diesem Unterordner als Arbeitsverzeichnis ausgeführt:

```text
python hodge_r19_pruefung.py
```

Der Lauf endete mit Exitcode null und `all assertions passed`. Die gleichnamigen Dateien des manuellen Zweigs wurden nicht aufgerufen oder verändert.

**Ergebnis:** In den vier tragenden Behauptungen — Rang 306, CI-Summen-Ausschluss, quadratische Obstruktion und Gradientenform — wurde keine mathematische Lücke gefunden. Die Einschränkungen bezüglich komplexer Klassen, Rationalität, analytischer Raumstruktur und reduziertem Hodgekeim sind im geprüften Bericht ausdrücklich und korrekt gesetzt. Eine konkrete Anwendung auf die inzwischen im manuellen Zweig bewiesene rationale Klasse ist möglich; §7 bestimmt sogar das zuvor unbekannte Koeffizientenverhältnis.

## 2. Rang 306 und Kern 120

Der Beweis benötigt keine globale Monombasis des gesamten Dwork-Jacobirings. Es genügt die tatsächlich nachgewiesene Basis in Grad sechs. Die 462 Monome von \(S_6\) werden durch die 36 unabhängigen linearen Vielfachen der sechs Jacobigeneratoren auf genau 426 Monome mit Exponenten höchstens vier reduziert. Die Hilbertreihe bestätigt die Dimension und damit die Unabhängigkeit dieser Erzeuger.

Der Charaktertest wurde geprüft. Für ein invariantes Monom vom Grad zwölf gilt tatsächlich

\[
x^a\equiv\psi^{2-r}M^2\pmod J,
\qquad r=a_i\bmod6\in\{0,1,2\}.
\]

Die nichtinvarianten Monome haben gegen eine invariante Klasse Periode null. Der Faktor \(A=L(M^2)\) ist nichtnull: Der invariante \((2,2)\)-Teil ist eindimensional und seine eingeschränkte Paarung ist nichtentartet. Die Aussage verwendet an dieser Stelle eine nichtnull **komplexe** Klasse und behauptet noch keine rationale Klasse.

Zusätzlich zum fremden Programm wurde unabhängig die vollständige \(426\times426\)-Monompaarung durchlaufen, ohne die dortige Modulo-Komplementroutine zu benutzen. Sie ergibt 306 nichtnull Zeilen, jeweils mit genau einem nichtnull Eintrag, und 120 Nullzeilen. Die Kernmonome sind genau die Permutationen von \((3,2,1,0,0,0)\). Da sämtliche verwendeten Einträge nichtnull Potenzen von \(\psi\) sind, gibt es bei endlichem \(\psi\ne0\) keine versteckten weiteren Rangabfälle.

Die 426 Parameter sind der volle lokale transversale Sextik-Modulischnitt. Die Zahl 120 ist nicht als Dimension eines bereits integrierten Hodgeorts anzusehen: Sie ist zunächst die Dimension des Zariski-Tangentialraums des durch die Periodengleichungen definierten analytischen Raums.

## 3. Der Ausschluss von höchstens zwei vollständigen Durchschnittsflächen

Die verwendeten CI-Residuen- und Periodenformeln wurden mit der Primärquelle abgeglichen: Villaflor Loyola, *Periods of complete intersection algebraic cycles*, arXiv:1812.03964v5, Theoreme 1.1–1.2. Die Voraussetzungen verlangen die Glattheit von \(X\), nicht zusätzlich die Glattheit des vollständigen Durchschnittszyklus. Die dortige Formel berücksichtigt den primitiven Anteil. [Primärtext](https://arxiv.org/pdf/1812.03964).

Die zusätzliche Rangschranke ist algebraisch korrekt. Für \(F=\sum f_ig_i\) gilt

\[
\nabla F=\operatorname{Jac}(H)^{\mathsf T}PH.
\]

Die Adjunktenidentität impliziert \(H_j\det\operatorname{Jac}(H)\in J\). Somit annihiliert das Ideal \((H)\) das betreffende Periodenfunktional, und dessen Grad-sechs-Rang ist durch \(\dim(S/(H))_6\) beschränkt. Haben alle Partner positiven Grad, so besitzen die sechs Formen wegen der Glattheit von \(X\) keinen gemeinsamen projektiven Nullpunkt und bilden eine reguläre Folge. Ein konstanter Partner ergibt einen vollständigen Schnitt innerhalb von \(X\) und damit primitiven Anteil null. Die möglichen Nullpartner rechtfertigen daher keine Umgehung der Rangschranke.

Die zehn Hilbertkoeffizienten des Berichts wurden geprüft; ihr Maximum ist 141. Rangsubadditivität ergibt für zwei primitive CI-Klassen höchstens 282. Dies widerspricht dem Rang 306 einer nichtnull invarianten primitiven Klasse.

Die Reichweite ist genau die behauptete: ausgeschlossen wird eine Darstellung der gesamten invarianten primitiven Klasse durch höchstens zwei CI-Klassen, auch mit komplexen Koeffizienten. Eine \(G\)-Mittelung einer einzelnen CI-Fläche kann viele Summanden enthalten und ist dadurch nicht ausgeschlossen. Ebenso bleibt eine Darstellung durch eine andere Fläche oder durch mehr Summanden möglich.

## 4. Zweite Ableitung und korrekte analytische Raumstruktur

Die gewählten Residuen \(\Omega/F_t\) und \(q\Omega/F_t^2\), mit \(q\) in der Grad-sechs-Basis, bilden lokal einen Rahmen von \(F^3\). Für einen flachen Transport der Ausgangsklasse und

\[
F_t=F+tv+\tfrac12t^2w+O(t^3)
\]

ist deshalb die zweite Ableitung der betreffenden Periodengleichung tatsächlich

\[
6\langle\alpha,\operatorname{Res}(qv^2\Omega/F^4)\rangle-2L(qw).
\]

Für \(q\in K\) verschwindet der zweite Term für jedes \(w\), auch vor der Quotientierung nach den Jacobirichtungen. Umgekehrt ist die lineare Gleichung nach \(w\) genau dann lösbar, wenn der übrige Vektor den Kern der symmetrischen IVHS-Matrix annihiliert. Die im Bericht genannten 120 Bedingungen sind somit die vollständige Bedingung für einen zweiten Jet in diesem Modulischnitt. Sie behaupten keine Integration zu höheren Jets oder zu einem analytischen Pfad.

Die Polreduktion wurde separat nachgerechnet. Der Faktor ist \(1/(3\cdot6)=1/18\), und die drei reduzierten Divergenzterme ergeben die Multiplikatoren eins, zwei und drei. Damit gilt einschließlich Vorzeichen

\[
D=\psi^3B+\frac{\psi^2}{3}A.
\]

Die beiden Testmonome der expliziten Richtung liefern \(2B\) und \(2D\); beide können wegen \(A\psi\ne0\) nicht zugleich verschwinden. Der zweite Jet ist damit tatsächlich unmöglich.

Für eine rationale Ausgangsklasse sind diese Periodengleichungen die Hodgebedingung. Für eine beliebige komplexe Ausgangsklasse ist die Annihilation von \(F^3\) allein hingegen keine vollständige reelle Hodgebedingung. Der automatische Bericht macht diese Unterscheidung ausdrücklich und verwendet die komplexe Version nur für die analytischen Gleichungen.

Auch die Aussage über Nichtglattheit ist richtig begrenzt. Villaflor Loyola, Definition 7.1 und Proposition 7.1, benutzt ausdrücklich die durch Periodengleichungen induzierte analytische Raumstruktur und weist auf mögliche Nichtreduziertheit hin. In einem glatten analytischen Raum lässt sich jeder Zariski-Tangentialvektor zu einem zweiten Jet heben. Die gefundene Richtung widerlegt deshalb die Glattheit dieser Raumstruktur. Sie entscheidet nicht, ob der darunterliegende reduzierte Keim glatt ist.

Nach analytischer Elimination der 306 unabhängigen linearen Gleichungen bleibt mindestens eine nichtnull quadratische Anfangsform in 120 Variablen. Deshalb ist die lokale Dimension höchstens 119. Eine nichtreduzierte Verdickung eines kleineren glatten Keims bleibt mit dieser Aussage vereinbar.

## 5. Vollständigkeit des kubischen Gradientenmodells

Die Aufzählung wurde unabhängig ohne Reduktion auf einen festgehaltenen ersten Faktor wiederholt: Es wurden sämtliche ungeordneten Dreiermengen aus den 120 Kernmonomen untersucht. Das Ergebnis ist

\[
240\text{ Tripel mit Exponentensumme }(3,3,3,3,3,3),
\]

\[
40\text{ Tripel mit Exponentensumme einer Permutation von }(6,6,6,0,0,0).
\]

Eine getrennte Prüfung sämtlicher Tripel mit wiederholtem Faktor ergab keine invarianten Produkte. Jedes Kernmonom gehört genau einem Tripel des zweiten Typs. Damit sind sowohl die Quadratfreiheit als auch die behauptete Partition in 40 Dreiergruppen bestätigt.

Der Faktor zwei in

\[
\langle\alpha,\operatorname{Res}(x^qv^2\Omega/F^4)\rangle
=2\partial_{y_q}(BC_3+DC_6)
\]

ist korrekt: Er stammt aus den beiden geordneten Kreuzprodukten in \(v^2\). Das vollständige System ist daher wirklich der Gradient der angegebenen Kubik. Im Fall \(B=0\) bestehen die Gleichungen pro disjunktem Dreierblock aus den drei paarweisen Produkten. Ihre Nullstellenmenge ist die Vereinigung der Koordinatenräume mit höchstens einer aktiven Koordinate je Block und hat Dimension 40. Für andere Koeffizientenverhältnisse behauptet der Bericht zu Recht keine daraus folgende Dimensionsbestimmung.

## 6. Konkrete Anwendung auf die manuell nachgewiesene rationale Klasse

Unter Verwendung des inzwischen getrennt bewiesenen manuellen R19-Ergebnisses kann nun

\[
\psi_0=\frac43e^{i\pi/6},\qquad
\alpha=v_{11}=23\alpha_{\mathrm{Fermat}}+5\beta_0+7\beta_1-2\beta_2+2\beta_3
\]

eingesetzt werden. Für diese konkrete nichtnull rationale Hodgeklasse gelten der Rang 306, der Tangentialraum der Dimension 120, die Nichtglattheit der natürlichen analytischen Raumstruktur im vollen Modulischnitt und der Ausschluss einer Darstellung durch höchstens zwei primitive CI-Klassen.

Die ursprüngliche Dworkkurve ist dabei von diesem vollen Modulischnitt zu unterscheiden. Ihre Richtung wird durch \(M\) dargestellt, und \(L(M^2)=A\ne0\); sie liegt daher nicht im berechneten Kern. Auf der Dworkkurve selbst ist der Hodgepunkt lokal isoliert und in der durch die Periodengleichungen gegebenen Raumstruktur reduziert. Dies steht mit dem nichtglatten Hodgekeim im 426-dimensionalen Modulischnitt im Einklang.

## 7. Unabhängige Bestimmung des konkreten Koeffizientenverhältnisses

Die bisher unbekannte Quote \(D/B\) lässt sich aus dem im manuellen R19 bewiesenen Spezialwertvektor und seiner Jet-Gram-Matrix bestimmen. Diese Rechnung wurde unabhängig durchgeführt; sie stimmt mit der parallel entstandenen Notiz `r19_spezialisierte_obstruktion.md` überein.

Schreibe am speziellen Punkt

\[
\eta=a\mathbf H+b\theta\mathbf H+c\theta^2\mathbf H,
\qquad b=\frac{549}{384},\quad c=\frac{1930}{384}.
\]

Aus \(R=24\pi^2\mathbf H^{\mathsf T}J\eta\), \(K=(1-z)^{-1}\), \(B_{31}=-K\), \(B_{32}=\theta K/2\) folgt

\[
\frac{\theta^3R}{\theta^2R}
=-\frac bc+\frac12\frac{z}{1-z}
=-\frac9{25},
\qquad z=-\frac{729}{4096}.
\tag{7.1}
\]

Hier ist \(\theta^2R\ne0\), da \(cK\ne0\). Für die markierte Periode \(W=\mathrm{const}\cdot\psi^{-1}R\) und \(R=\theta R=0\) ergibt die Kettenregel

\[
\frac{W'''}{W''}
=-\frac6\psi\left(1+\frac{\theta^3R}{\theta^2R}\right).
\]

Die Residuenableitungen der ursprünglichen Dworkform sind \(\nabla^2\omega=72\operatorname{Res}(M^2\Omega/F^3)\) und \(\nabla^3\omega=1296\operatorname{Res}(M^3\Omega/F^4)\). Der gemeinsame Periodennormierungsfaktor kürzt sich heraus. Somit

\[
\frac BA=\frac1{18}\frac{W'''}{W''}
=-\frac{16}{75\psi_0},\qquad
\frac DA=\frac{3\psi_0^2}{25},
\]

\[
\boxed{\frac DB=-\frac9{16}\psi_0^3=-\frac43i.}
\tag{7.2}
\]

Beide Koeffizienten sind nichtnull. Der konkrete zweite-Jet-Test für diese rationale Klasse lautet daher

\[
\boxed{\nabla\left(C_3-\frac43i\,C_6\right)=0.}
\]

Dieser Abschluss beseitigt die unbekannte Parameterquote des automatischen Zweigs für genau den manuell bewiesenen Hodgepunkt. Er bestimmt weiterhin weder sämtliche höheren Obstruktionen noch einen algebraischen Vertreter der Klasse. Eine Gegenbehauptung zur Hodgevermutung folgt daraus nicht.
