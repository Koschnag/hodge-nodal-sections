# R12 — Exakte Spin-Struktur und eine konkrete Blockade des modularen Ansatzes

4. Dezember 2026. Unabhängige Strukturprüfung zum primitiven invarianten Rang-fünf-System der Dwork-Sextik. Diese Notiz ändert keinen früheren Hauptstatus. Die Rechnungen sind eine zusätzliche Überprüfung bekannter Methoden; ein Neuheitsanspruch wird nicht erhoben.

## 1. Ergebnis und Reichweite

Für die glatte Familie

\[
X_\psi:\quad \sum_{i=0}^5x_i^6-6\psi\prod_{i=0}^5x_i=0,
\qquad B=\mathbf A^1_\mathbf C\setminus\mu_6,
\]

sei \(V\) das primitive, unter der fasererhaltenden Diagonalgruppe \(G\) invariante rationale lokale System. R05 liefert Rang fünf, Hodgezahlen \((1,1,1,1,1)\), Signatur \((3,2)\), volle zusammenhängende Monodromie \(\mathrm{SO}_5\) und nichtverschwindende aufeinanderfolgende Higgsabbildungen an jeder glatten endlichen Faser.

Hier werden folgende zusätzliche Aussagen konkret bewiesen:

1. Die rationale quadratische Form von \(V\) ist gespalten. Ihr Wittindex ist zwei; ihre gerade Clifford-Algebra ist eine volle rationale \(4\times4\)-Matrixalgebra. Damit existiert die rationale vierdimensionale Spin-Darstellung.
2. Punktweise erhält man daraus eine polarisierte rationale Hodge-Struktur \(S\) vom Gewicht drei mit Hodgezahlen \((1,1,1,1)\) und \(V\simeq\Lambda^2_0S(1)\). Nach einer endlichen étalen Überlagerung von \(B\) lässt sich auch die Monodromie rational heben, sodass diese Konstruktion eine rationale polarisierte VHS ergibt. Ein algebraischer Dreifaltigkeits- oder Korrespondenzursprung von \(S\) wird nicht behauptet.
3. Ein nichtnull rationaler Hodgevektor von \(V\) entspricht exakt einem spurfreien, für die symplektische Polarisation selbstadjungierten rationalen Hodge-Endomorphismus \(J\) von \(S\), der \(J^2=dI\) mit \(d>0\) erfüllt. Dies ist reelle quadratische Multiplikation, im quadratischen Fall mit einem rationalen Quadrat ein gespaltenes Produkt.
4. Der natürliche Versuch, die Spin-Struktur zu einer holomorphen Siegelperiodenabbildung zu machen, scheitert konkret: \(F^2S\) hat hermitesche Signatur \((1,1)\). Die stattdessen positive Weil-Lagrangeebene \(S^{3,0}\oplus S^{1,2}\) hat entlang dieser Familie an jedem glatten endlichen Punkt eine nichtnull antiholomorphe Ableitung. Damit ist die benötigte holomorphe modulare Abbildung gerade nicht vorhanden.

Die offene R11-Frage, wann die zwei reellen Funktionen \(A(\psi),C(\psi)\) gleichzeitig rational sind, wird dadurch strukturell neu formuliert, nicht entschieden. Insbesondere folgt keine Algebraizität sämtlicher Hodgeparameter, kein neuer Hodgepunkt bei \(\psi^6=1/4\) und kein Beweis oder Gegenbeweis der allgemeinen Hodge-Vermutung.

## 2. Die rationale Form ist wirklich gespalten

Verwendet wird die in R05 geometrisch mit der rationalen Bettistruktur verglichene Companionbasis. Ihre erhaltene Form ist

\[
Q=\begin{pmatrix}
265&151&-119&-329&-119\\
151&265&151&-119&-329\\
-119&151&265&151&-119\\
-329&-119&151&265&151\\
-119&-329&-119&151&265
\end{pmatrix}.
\]

Die geometrische Polarisation entspricht \(Q/486\). Der positive rationale Faktor ändert weder Orthogonalgruppe, Wittindex noch die Hodgebedingung. Für die folgenden expliziten Cliffordformeln wird \(Q\) benutzt.

Sei \(B_0=\operatorname{Comp}((X-1)^5)\), wobei der Index hier eine Matrix benennt und nicht die Periodenfunktion aus R11. Setze \(N_0=B_0-I\). Die beiden rationalen Vektoren

\[
v_1=(-1,3,-3,1,0)^t,\qquad
v_2=(0,-1,3,-3,1)^t
\]

spannen \(\operatorname{im}N_0^3\), und

\[
Q(v_i,v_j)=0\quad(1\le i,j\le2).
\]

Eine totale isotrope rationale Ebene ist also ausdrücklich gegeben. Da die Signatur \((3,2)\) den Wittindex auf höchstens zwei beschränkt, ist der Wittindex genau zwei.

Mehr noch: Der folgende rationale Basiswechsel \(T\) erfüllt exakt
\(T^tQT=H\oplus H\oplus\langle1\rangle\), mit der Reihenfolge \((x_1,x_2,y_1,y_2,z)\):

\[
T=\begin{pmatrix}
-1&0&97/2592&-101/5184&5/18\\
3&-1&-593/5184&715/10368&-65/72\\
-3&3&223/1728&-275/3456&9/8\\
1&-3&-389/5184&493/10368&-47/72\\
0&1&83/5184&-109/10368&11/72
\end{pmatrix}.
\]

Somit lautet die Norm in diesen Koordinaten

\[
q(v)=z^2+2x_1y_1+2x_2y_2. \tag{1}
\]

Dies entscheidet die rationale Frage; die bloße reelle Isomorphie \(\operatorname{Spin}(3,2)\simeq\operatorname{Sp}_4(\mathbf R)\) hätte dafür nicht genügt.

## 3. Explizites Cliffordmodell und der Endomorphismensatz

Auf \(S_\mathbf Q=\mathbf Q^4\) sei

\[
\Omega=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix}.
\]

Setze für \(v=(x_1,x_2,y_1,y_2,z)\)

\[
P=\begin{pmatrix}z&x_1\\2y_1&-z\end{pmatrix},\quad
D=\begin{pmatrix}0&x_2\\-x_2&0\end{pmatrix},\quad
E=\begin{pmatrix}0&-2y_2\\2y_2&0\end{pmatrix},
\]

\[
J_v=\begin{pmatrix}P&D\\E&P^t\end{pmatrix}. \tag{2}
\]

Direktes Ausmultiplizieren ergibt

\[
\operatorname{tr}J_v=0,\qquad
J_v^t\Omega=\Omega J_v,\qquad
J_v^2=q(v)I_4. \tag{3}
\]

Durch Polarisieren folgt

\[
J_vJ_w+J_wJ_v=2Q(v,w)I_4. \tag{4}
\]

Die fünf Koeffizientenmatrizen in (2) bilden genau den fünf-dimensionalen Raum aller spurfreien symplektisch selbstadjungierten Endomorphismen. Die Produkte gerader Länge null, zwei und vier spannen in der Rechnung einen Raum der Dimension 16. Weil die gerade Clifford-Algebra in Dimension fünf selbst Dimension 16 hat, wird sie isomorph auf \(M_4(\mathbf Q)\) abgebildet. Insbesondere ist sie gespalten.

Die Konjugationswirkung von \(\operatorname{Sp}_4\) erhält (2) und (3). Ihr Kern ist \(\{\pm I\}\): Wer alle \(J_v\) zentralisiert, zentralisiert die von ihren geraden Produkten erzeugte volle Matrixalgebra und ist skalar. Die Wirkung identifiziert daher die rationale zentrale Doppelüberlagerung

\[
\operatorname{Spin}(q)\simeq\operatorname{Sp}_4
\longrightarrow\operatorname{SO}(q).
\]

Die Hodgeverträglichkeit der gleichen Konstruktion ist

\[
V(2)\simeq\Lambda^2_0S(3)
\simeq\{J\in\operatorname{End}(S):J^t\Omega=\Omega J,
\ \operatorname{tr}J=0\}. \tag{5}
\]

Der letzte Isomorphismus benutzt die Gewicht-drei-Polarisation \(S\otimes S\to\mathbf Q(-3)\). Er ist ein Isomorphismus von Hodge-Strukturen, sobald die Spin-Hodge-Struktur wie im nächsten Abschnitt gewählt ist.

**Endomorphismensatz.** Für \(0\ne v\in V_\mathbf Q\) gilt

\[
v\in V^{2,2}
\iff J_v\in\operatorname{End}_{\mathrm{HS}}(S).
\tag{6}
\]

Das ist exakt die Typ-\((0,0)\)-Bedingung in (5). In diesem Fall ist \(d=q(v)>0\), weil die primitive Polarisation auf der reellen mittleren Hodge-Linie positiv ist. Folglich ist \(\mathbf Q[J_v]\) eine reelle quadratische Algebra. Ist \(d\) kein rationales Quadrat, ist dies der reelle quadratische Körper \(\mathbf Q(\sqrt d)\). Ist \(d\) ein rationales Quadrat, sind

\[
\frac12\left(I\pm\frac{J_v}{\sqrt d}\right)
\]

rationale Hodgeprojektoren vom Rang zwei; dann ist die Algebra \(\mathbf Q\times\mathbf Q\). Die beiden reellen Eigenräume tragen die jeweils konjugierten Hodgepaarungen \((3,0)+(0,3)\) und \((2,1)+(1,2)\), bis auf Vertauschung.

Die Selbstadjungiertheit und Spurfreiheit sind Bestandteil der Aussage. Eine beliebige quadratische Unteralgebra beliebiger Endomorphismen genügt nicht. Ebenso wird aus einem Hodge-Endomorphismus hier keine algebraische Korrespondenz gefolgert.

## 4. Punktweise Spin-Hodge-Struktur und globale Hebung

Auf dem Hodgekreis wirkt \(V\) mit Gewichten

\[
4,2,0,-2,-4.
\]

Die vier Spin-Gewichte sind

\[
3,1,-1,-3.
\]

Diese sind ganzzahlig; der Kreis hebt sich also geschlossen. Mit Gewicht drei ergibt sich genau

\[
S_\mathbf C=S^{3,0}\oplus S^{2,1}\oplus S^{1,2}\oplus S^{0,3},
\quad\dim S^{p,3-p}=1. \tag{7}
\]

Die sechs Hodgegrade der zweiten äußeren Potenz sind \((5,1),(4,2),(3,3),(3,3),(2,4),(1,5)\). Nach Entfernen der Polarisationslinie und dem Twist \((1)\) ergeben sie genau die fünf Hodgegrade von \(V\).

Damit ist zunächst nur eine rationale Hodge-Struktur an einer markierten Faser konstruiert. Für eine VHS ist zusätzlich die Hebung der gesamten Monodromie nötig. Sie kann hier nach endlicher Überlagerung folgendermaßen ausgeführt werden:

- Zuerst wird zur endlich indizierten Untergruppe mit Determinante eins übergegangen.
- Die zentrale Überlagerung liefert das Spinornormhindernis in \(H^1(\mathbf Q,\mu_2)=\mathbf Q^\times/\mathbf Q^{\times2}\). Die Monodromiegruppe ist endlich erzeugt; ihre Spinornorm hat deshalb endliches Bild. Eine weitere endliche Überlagerung tötet dieses Bild. Danach hat jedes Monodromieelement eine rationale Spinhebung.
- Die Fundamentalgruppe einer glatten, nichtkompakten komplexen algebraischen Kurve ist frei. Dies gilt auch für die betrachteten endlichen étalen Überlagerungen von \(B\). Man hebt eine freie Erzeugermenge einzeln nach \(\operatorname{Sp}_4(\mathbf Q)\). Mangels Relationen gibt es danach kein zusätzliches zentrales Hindernis für eine Gruppenhomomorphismushebung.

Auf der universellen Überlagerung hebt die Hodgefiltration zum entsprechenden Spinflag. Die Flaggenräume und ihre horizontalen Tangentialräume sind durch die Isomorphie der adjungierten Lie-Algebren identifiziert. Daher bleibt die Filtration holomorph und horizontal. Die so gewählte Filtration ist für die gehobene Monodromie äquivariant; das zentrale Vorzeichen wirkt nicht auf die Flagge. Die symplektische Form polarisiert die Struktur nach Wahl des passenden Gesamtvorzeichens. Dies konstruiert eine rationale polarisierte Gewicht-drei-VHS nach endlicher Überlagerung.

Dieser Schritt benutzt die Topologie der konkreten offenen Basiskurve. Er ist kein allgemeiner Satz, dass jede beliebige punktweise Spin-Konstruktion automatisch eine globale VHS ergibt. Eine integrale Markierung, eine Familie algebraischer Dreifaltigkeiten und algebraische Korrespondenzen zu \(X_\psi\) werden hier nicht konstruiert.

Die allgemeine Beziehung zwischen Gewicht-drei-Strukturen mit Hodgezahlen \((1,1,1,1)\) und reduzierten äußeren Quadraten vom Rang fünf wird auch in Filip, §2.1, explizit beschrieben. Die dortigen weiteren globalen Sätze haben zusätzliche Hypothesen an die Erweiterungen an den Randpunkten; diese werden hier nicht als geprüft vorausgesetzt.

## 5. Warum die R06-Modularmethode hier konkret scheitert

### 5.1 Die holomorphe Lagrangeebene ist nicht positiv

Die Ebene

\[
F^2S=S^{3,0}\oplus S^{2,1}
\]

ist holomorph und für \(\Omega\) isotrop. Die Hodge-Riemann-Vorzeichen erzwingen jedoch für die zugehörige hermitesche Form die Signatur \((1,1)\). Damit ist sie kein Punkt des Siegelraums \(\mathfrak H_2\), der positive Lagrangeebenen parametrisiert.

Dieses Vorzeichenproblem lässt sich beispielsweise mit einer reellen symplektischen Basis \(e_1,e_2,f_1,f_2\) und

\[
s_3=e_1+i f_1,\quad s_2=e_2-i f_2,\quad
s_1=\overline{s_2},\quad s_0=\overline{s_3}
\]

direkt prüfen: \(i\Omega\) ist auf \(\langle s_3,s_2\rangle\) von Signatur \((1,1)\). Die allgemeine Unterscheidung zwischen diesem indefiniten Lagrangebereich und Siegelraum wird auch in Filip, S. 555–556, ausdrücklich erläutert.

### 5.2 Die positive Lagrangeebene ist nirgends holomorph

Die alternative Ebene

\[
L=S^{3,0}\oplus S^{1,2} \tag{8}
\]

ist isotrop und für \(i\Omega\) positiv. Punktweise entsteht also eine polarisierte Gewicht-eins-Struktur. Daraus folgt aber noch keine holomorphe Familie abelscher Varietäten.

Schreibe die flache Verbindung relativ zur orthogonalen Hodgezerlegung als

\[
\nabla=D+\theta+\theta^\dagger,
\]

wobei \(D\) die Hodgegrade erhält, \(\theta\) vom Typ \((1,0)\) einen Hodgegrad senkt und \(\theta^\dagger\) vom Typ \((0,1)\) einen Hodgegrad hebt. Für lokale Hodgevektoren sei

\[
\theta s_3=a\,s_2\,d\psi,\qquad
\theta s_2=b\,s_1\,d\psi.
\]

Der oberste Vektor von \(V\simeq\Lambda^2_0S(1)\) wird durch \(s_3\wedge s_2\) repräsentiert. Die Derivationsregel ergibt exakt

\[
\theta_V(s_3\wedge s_2)
=a\,s_2\wedge s_2\,d\psi
 +b\,s_3\wedge s_1\,d\psi
=b\,s_3\wedge s_1\,d\psi. \tag{9}
\]

R05 beweist \(\theta_V:V^{4,0}\to V^{3,1}\otimes\Omega^1_B\) an jeder glatten endlichen Faser ungleich null: In der Residuenbeschreibung ist dies die nichtnull Multiplikation \(1\mapsto M\). Deshalb ist \(b\ne0\) an jedem solchen Punkt.

Die antiholomorphe Ableitung von (8) modulo \(L\) besitzt folglich den nichtnull Anteil

\[
\theta^\dagger:S^{1,2}\longrightarrow S^{2,1}\otimes\Omega^{0,1}_B.
\tag{10}
\]

Da \(S^{2,1}\) nicht in \(L\) liegt, verschwindet \(\bar\partial L\bmod L\) an keinem glatten endlichen Punkt. Dies beweist die behauptete konkrete Holomorphieblockade, auch nach jedem unverzweigten Basiswechsel. Es handelt sich nicht lediglich um einen Dimensionsvergleich von Periodenräumen.

Damit fehlt in dieser natürlichen Konstruktion genau die holomorphe Abbildung in einen arithmetischen Siegelquotienten, auf die ein Borel-Algebraizitätssatz angewandt werden könnte. R06 hatte im dortigen Rang-vier-K3-Typ eine holomorphe Abbildung in einen Produktmodularraum. Die hier bewiesene rationale Gruppenisomorphie liefert diese entscheidende Eigenschaft nicht.

### 5.3 Die adjungierten Hodgegrade bestätigen das Hindernis

Es gilt

\[
\mathfrak{so}(V)=\Lambda^2V(4).
\]

Die Multiplikationen der Hodgegrade \((r,-r)\) für \(r=-3,-2,-1,0,1,2,3\) sind

\[
(1,1,2,2,2,1,1).
\]

Die Grade \((\pm3,\mp3)\) und \((\pm2,\mp2)\) sind insbesondere nicht null. Das ist keine Hodge-Kocharakterstruktur einer Shimuradatum-Abbildung, deren adjungierte Grade auf \((-1,1),(0,0),(1,-1)\) beschränkt wären. Der volle Griffithsbereich hat komplexe Dimension vier und horizontale Dimension zwei; der Siegelraum hat komplexe Dimension drei. Die Rechnung (10) identifiziert innerhalb dieser allgemeinen Diskrepanz das tatsächliche Problem auf unserer eindimensionalen Kurve.

Auch ein anderes Gewicht-eins-Hodgefiltrationsmodell auf demselben irreduziblen Spinlokalsystem kann die Schwierigkeit nicht durch freie Umwahl beseitigen: Die Eindeutigkeit einer polarisierbaren komplexen VHS auf einem irreduziblen lokalen System über einer glatten quasiprojektiven Basis, bis auf Filtrationsverschiebung, erlaubt nicht zugleich die vier nichtnull Gradstücke \((1,1,1,1)\) und zwei Gradstücke \((2,2)\). Hier ist die Irreduzibilität durch die volle zusammenhängende Spinmonodromie \(\operatorname{Sp}_4\) gegeben. Für den verwendeten Eindeutigkeitssatz siehe Dettweiler–Sabbah, Proposition 2.4.2, mit Verweis auf Deligne, Proposition 1.13. Diese Aussage betrifft dieses lokale System; sie schließt keine völlig andere geometrische Konstruktion aus.

## 6. Konsequenz für die R11-Rationalitätskurve

R11 beschreibt auf \(0<\psi<1\) die einzige reelle Hodge-Linie durch

\[
h(\psi)=A(\psi)\alpha+C(\psi)\beta_0+\beta_3.
\]

Eine rationale Hodgeklasse existiert dort genau dann, wenn beide Koeffizienten rational sind. Die vorliegende Konstruktion liefert die äquivalente Aussage: Der entsprechende \(J_{h(\psi)}\) muss ein rationaler selbstadjungierter Hodge-Endomorphismus der Spin-Gewicht-drei-Struktur sein.

Dies ist eine exakte Reduktion auf besondere Endomorphismen, aber noch keine algebraische Gleichung in \(\psi\). Eine Gegenbeispielsuche müsste weiterhin einen tatsächlichen rationalen Hodgevektor nachweisen und anschließend seine Nichtalgebraizität. Ein Beweis in diesem Teilfall müsste für vorhandene rationale Hodgevektoren algebraische Zyklen erzeugen. Die Spinreformulierung erledigt keinen dieser zwei Schritte automatisch.

## 7. Reproduktion und geprüfte Quellen

`python r12_rank5_struktur.py` führt ausschließlich exakte rationale beziehungsweise symbolische Rechnungen aus und erzeugt `r12_rank5_struktur_output.json`. Geprüft werden der erhaltene Formraum, die totale isotrope Ebene, der vollständige Wittbasiswechsel, alle Cliffordidentitäten, die Dimension 16 der geraden Cliffordabbildung, die Monodromie-Liedimension zehn, die Hodgegradrechnungen und die äußere Ableitungsformel (9). Alle Assertions sind bestanden. Die Aussagen über Hodgefiltration, Monodromiehebung und Holomorphie sind die vorstehenden mathematischen Beweise; sie sind nicht als maschinenformalisiert bezeichnet.

Bereits vorhandene lokale Grundlagen: `r05_proof_notiz.md`, `r05_monodromy_ergebnisse.json`, `r10_periods_viererausschluss.md` und der unabhängige R11-Periodenaudit.

Geöffnete Primärquellen:

- Simion Filip, *Global properties of some weight 3 variations of Hodge structure*, EMS Press, 2023, DOI 10.4171/8ECM/38. Verwendet werden die Beschreibung des indefiniten Lagrangebereichs auf S. 555–556 und die Tensor-/Higgsbeziehung in §2.1, S. 559. Die zusätzlichen Uniformisierungs- und Anosovtheoreme werden nicht auf die vorliegende Familie übertragen. https://ems.press/content/book-chapter-files/28288
- Michael Dettweiler und Claude Sabbah, *Hodge Theory of the Middle Convolution*, Publ. RIMS 49 (2013), 761–800, DOI 10.4171/PRIMS/119, insbesondere Proposition 2.4.2 und §4.2 zur reduzierten äußeren Potenz. https://ems.press/content/serial-article-files/41214

Die rationale Splitrechnung, das konkrete Matrixmodell, das Freie-Gruppe-Hebungsargument und die Anwendung der mittleren Higgsabbildung auf (10) sind hier explizit ausgeführt. Ein im Dezember 2026 neu erschienenes, noch ungeprüftes Preprintkapitel zur Spinfrage wurde nicht als Beweisgrundlage verwendet.
