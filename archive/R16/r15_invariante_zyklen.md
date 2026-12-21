# R15-Arbeitsnotiz: vollständiger Ebenenausschluss und ein Ausschluss dominanter Zyklusfamilien

Diese Arbeitsnotiz gehört zum manuellen Abschluss R16; der Dateiname `r15_*` bleibt zur Zuordnung der begonnenen Rechnung erhalten. Die Aussagen werden unten bewiesen, ohne einen Neuheitsanspruch gegenüber der Literatur zu erheben.

## 1. Ergebnis und genaue Reichweite

Für die Dwork-Sextik

\[
X_\psi:\quad F_\psi=\sum_{i=0}^{5}x_i^6-6\psi x_0x_1x_2x_3x_4x_5=0
\quad\subset\mathbf P^5_\mathbf C
\tag{1}
\]

gelten die folgenden abgeschlossenen Aussagen.

**Satz A.** Ist \(\psi\ne0\), so enthält \(X_\psi\) keine linear eingebettete Ebene \(\mathbf P^2\). Der Beweis setzt keine Glattheit von \(X_\psi\) voraus. Er erfasst sämtliche linearen Ebenen, nicht nur einen gewählten Graphansatz.

**Satz B.** Die geometrischen Ebenen auf \(X_0\) sind genau die gepaarten Fermat-Ebenen

\[
x_{i_1}=\rho_1x_{j_1},\qquad
x_{i_2}=\rho_2x_{j_2},\qquad
x_{i_3}=\rho_3x_{j_3},\qquad \rho_\nu^6=-1,
\tag{2}
\]

wobei die drei Paare eine Zerlegung der sechs Koordinatenindizes bilden. Es gibt genau \(15\cdot6^3=3240\) solche geometrischen Ebenen. Eine Aussage über die Reduziertheit des Ebenen-Hilbertschemas wird hier nicht gebraucht oder behauptet.

**Satz C.** Über der glatten Basis \(B=\mathbf A^1_\mathbf C\setminus\mu_6\) kann eine nichtverschwindende flache Sektion des primitiven \(G\)-invarianten lokalen Systems nicht auf einer nichtleeren analytisch offenen Menge überall vom Typ \((2,2)\) sein. Deshalb hat jede flache algebraische Flächenfamilie auf einem dominanten glatten Kurvencover von \(B\) identisch verschwindende primitive \(G\)-gemittelte Klasse. Das gilt auch für ihre flachen Spezialfasern innerhalb der glatten Dworkfamilie.

Satz A schließt den gesamten linearen Flächenansatz für neue spezielle Parameter aus. Satz C schließt die Suche nach einer nichtverschwindenden invarianten Klasse mittels einer über ein dominantes Parametercover transportierten **Gesamtzyklusfamilie** aus. Er schließt weder isolierte höhergradige Flächen noch einzelne neu auftretende Komponenten einer zerfallenden Spezialfaser aus. Eine solche Komponente muss nicht selbst Teil einer dominanten flachen Familie sein; nur die spezialisierte Gesamtsumme mit ihren Vielfachheiten wird durch Satz C kontrolliert.

## 2. Unabhängigkeit von höchstens sieben sechsten Potenzen

**Lemma 2.1.** Seien \(L_1,\ldots,L_k\) paarweise nichtproportionale, nichtnull lineare Formen über \(\mathbf C\). Für \(k\le d+1\) sind \(L_1^d,\ldots,L_k^d\) linear unabhängig.

**Beweis mit generischer Restriktion und Vandermonde.** Wähle zunächst einen Vektor \(v\), auf dem keine Form verschwindet. Schreibe \(a_i=L_i(v)\ne0\). Für \(i\ne j\) ist

\[
a_iL_j-a_jL_i
\]

eine nichtnull lineare Form, weil \(L_i,L_j\) nicht proportional sind. Wähle \(w\) außerhalb der endlich vielen Kerne dieser Formen. Dann sind die Zahlen

\[
t_i=\frac{L_i(w)}{L_i(v)}
\]

paarweise verschieden. Auf den Vektoren \(sv+tw\) nimmt \(L_i\) die Form \(a_i(s+t_it)\) an. Eine globale Relation zwischen den \(L_i^d\) würde daher eine Relation zwischen diesen binären Potenzen ergeben. Die ersten \(k\) Koeffizienten, zu \(s^{d-r}t^r\) für \(0\le r\le k-1\), haben Determinante

\[
\left(\prod_{i=1}^{k}a_i^d\right)
\left(\prod_{r=0}^{k-1}\binom dr\right)
\prod_{1\le i<j\le k}(t_j-t_i)\ne0.
\tag{3}
\]

Damit verschwinden sämtliche Koeffizienten der angenommenen Relation. Der Fall \(k=1\) ist unmittelbar; falls der ursprüngliche Vektorraum eindimensional ist, ist dies ohnehin der einzige mögliche Fall. \(\square\)

Das Lemma gilt ausdrücklich auch für eine globale Summe null und nach einer Restriktion auf eine projektive Gerade. Bei \(d=6\) dürfen bis zu sieben verschiedene Richtungen auftreten. Proportionale Formen müssen vor seiner Anwendung gruppiert werden; innerhalb einer solchen Gruppe können die sechsten Potenzen ihrer Skalare tatsächlich zu null summieren.

## 3. Ein elementares Geradenlemma über \(\mathbf C\)

**Lemma 3.1.** Eine Anordnung von höchstens sechs verschiedenen projektiven Geraden, die keinen gewöhnlichen Doppelpunkt besitzt, ist ein Geradenbüschel. Bei null oder einer Geraden ist die zugehörige Aussage, dass ihre definierenden Formen höchstens einen zweidimensionalen Raum aufspannen, unmittelbar.

Hier bedeutet gewöhnlicher Doppelpunkt: ein Punkt, durch den **genau zwei der betrachteten Geraden** gehen. Die Aussage verwendet keinen reellen Sylvester–Gallai-Satz.

**Beweis.** Zwei verschiedene Geraden allein hätten einen gewöhnlichen Doppelpunkt. Wir können daher mindestens drei Geraden annehmen. Gäbe es keinen gemeinsamen Punkt aller Geraden, wähle einen Schnittpunkt \(P\), durch den genau \(m\) der insgesamt \(n\) Geraden gehen. Wegen der vorausgesetzten Abwesenheit gewöhnlicher Doppelpunkte ist \(m\ge3\). Es gibt eine Gerade \(L\), die nicht durch \(P\) geht.

Die \(m\) Geraden durch \(P\) treffen \(L\) in \(m\) verschiedenen Punkten. An jedem dieser Punkte muss mindestens eine weitere Gerade liegen, die weder \(L\) ist noch durch \(P\) geht. Eine einzelne solche weitere Gerade kann nur einen dieser Punkte abdecken, da sie \(L\) nur einmal trifft. Somit

\[
n-m-1\ge m,\qquad n\ge2m+1\ge7,
\tag{4}
\]

im Widerspruch zu \(n\le6\). Also gehen alle Geraden durch einen gemeinsamen Punkt. Ihre definierenden Formen liegen im zweidimensionalen Raum der Formen, die auf dem entsprechenden Punktvektor verschwinden. \(\square\)

## 4. Beweis des vollständigen Ebenenausschlusses

Eine linear eingebettete Ebene \(P\subset\mathbf P^5\) wird auf einem dreidimensionalen Vektorraum \(U\) durch sechs lineare Formen \(l_0,\ldots,l_5\in U^*\) parametrisiert. Die Einbettungseigenschaft ist genau

\[
\dim\langle l_0,\ldots,l_5\rangle=3.
\tag{5}
\]

Die Bedingung \(P\subset X_\psi\) lautet als Polynomidentität

\[
\sum_{i=0}^{5}l_i^6=6\psi\prod_{i=0}^{5}l_i.
\tag{6}
\]

### 4.1 Nullformen sind unmöglich

Angenommen, mindestens eine Form \(l_i\) sei null. Dann verschwindet die rechte Seite von (6), und höchstens fünf Formen bleiben übrig. Gruppiere die nichtnull Formen nach Proportionalität:

\[
l_i=c_iL_j,\qquad c_i\ne0,
\]

wobei die \(L_j\) paarweise nichtproportional sind. Lemma 2.1 liefert aus der globalen Summe null

\[
A_j:=\sum_{i\text{ in Gruppe }j}c_i^6=0
\quad\text{für jede Gruppe }j.
\tag{7}
\]

Eine Gruppe aus nur einer nichtnull Form kann (7) nicht erfüllen. Jede Gruppe hat deshalb mindestens zwei Elemente. Bei höchstens fünf nichtnull Formen gibt es somit höchstens zwei Richtungen. Das widerspricht (5). Folglich sind bei jeder möglichen Ebene alle sechs \(l_i\) nichtnull.

### 4.2 Aktive und inaktive Richtungen

Sei nun \(\psi\ne0\). Gruppiere wiederum alle sechs Formen nach Proportionalität. Bezeichne die verschiedenen Richtungen mit \(L_1,\ldots,L_k\), ihre Multiplizitäten mit \(m_1,\ldots,m_k\) und die Summen ihrer Skalare mit \(A_j\) wie in (7). Dann

\[
\sum_{j=1}^{k}A_jL_j^6
=C\prod_{j=1}^{k}L_j^{m_j},
\quad C=6\psi\prod_i c_i\ne0,
\quad \sum_jm_j=6.
\tag{8}
\]

Die rechte Seite ist ein nichtnull Polynom. Also existiert mindestens eine **aktive** Richtung, d. h. ein \(j\) mit \(A_j\ne0\). Richtungen mit \(A_j=0\) heißen hier inaktiv; ihre Faktoren bleiben auf der rechten Seite vorhanden.

Betrachte eine aktive Gerade \(\ell_j=V(L_j)\subset\mathbf P(U)\) und schränke (8) darauf ein. Die rechte Seite und der Summand \(A_jL_j^6\) verschwinden. Jede andere aktive Form schränkt sich zu einer nichtnull binären Form ein. Gruppiere diese eingeschränkten Formen wiederum nach Proportionalität. Es treten höchstens fünf verschiedene Richtungen auf. Lemma 2.1 besagt daher, dass innerhalb jeder solchen Restriktionsgruppe die skalierten Koeffizienten zu null summieren müssen.

Wenn \(\ell_i\cap\ell_j\) ein gewöhnlicher Doppelpunkt der **aktiven** Geradenanordnung wäre, dann gehörte die Einschränkung von \(L_i\) auf \(\ell_j\) zu einer Gruppe aus genau einem aktiven Summanden. Tatsächlich sind zwei nichtnull lineare Formen auf \(\ell_j\simeq\mathbf P^1\) genau dann proportional, wenn sie denselben Nullpunkt haben. Der Einzelkoeffizient wäre ein nichtnull Vielfaches von \(A_i\), könnte also nicht verschwinden. Das ist ein Widerspruch.

Somit hat die aktive Anordnung keinen gewöhnlichen Doppelpunkt. Inaktive Geraden durch denselben Punkt spielen dabei keine Rolle, weil ihr Summand auf der linken Seite null ist. Dies ist der Grund, das Geradenlemma auf die aktive Anordnung anzuwenden und nicht auf alle Faktoren zugleich.

Für eine aktive Gerade ist ihre Form bereits in einem eindimensionalen Raum. Zwei aktive Geraden wären durch den eben bewiesenen Doppelpunktwiderspruch unmöglich. Für mindestens drei aktive Geraden liefert Lemma 3.1 einen gemeinsamen Punkt. In allen Fällen liegen sämtliche aktiven Formen in einem linearen Unterraum

\[
V\subset U^*,\qquad \dim V\le2.
\tag{9}
\]

### 4.3 Die inaktiven Faktoren folgen durch eindeutige Faktorisierung

Die linke Seite von (8) ist ein nichtnull homogenes Polynom aus \(\operatorname{Sym}^6 V\). Nach Wahl einer Basis von \(V\) ist es ein homogenes Polynom in höchstens zwei Variablen. Über \(\mathbf C\) zerfällt ein solches Polynom vollständig in lineare Faktoren, die sämtlich in \(V\) liegen.

Andererseits ist seine Faktorisierung auf der rechten Seite von (8) bereits in nichtnull lineare Faktoren zerlegt. Eindeutigkeit der Faktorisierung in \(\mathbf C[U]\) zeigt, dass **jede** Richtung \(L_j\), einschließlich der inaktiven Richtungen, zu \(V\) gehört. Daher

\[
\dim\langle l_0,\ldots,l_5\rangle\le2,
\]

im Widerspruch zu (5). Das beweist Satz A. \(\square\)

## 5. Klassifikation in der Fermatfaser und die bekannte invariante Klasse

Bei \(\psi=0\) sind Nullformen durch Abschnitt 4.1 ausgeschlossen. Gruppiere die sechs nichtnull Formen nach ihren verschiedenen Richtungen. Lemma 2.1 auf die globale Relation \(\sum l_i^6=0\) ergibt wieder \(A_j=0\) in jeder Gruppe. Also hat jede Gruppe mindestens zwei Elemente. Rang drei verlangt mindestens drei Gruppen. Bei sechs Formen bleibt nur die Multiplizitätspartition

\[
6=2+2+2.
\]

Die drei Richtungen sind linear unabhängig. Jede Zweiergruppe liefert eine Gleichung \(x_i=\rho x_j\) mit \(\rho^6=-1\). Damit folgt (2), und umgekehrt liegt jede dort beschriebene Ebene auf \(X_0\). Die Paarung ist durch die drei Proportionalitätsgruppen eindeutig bestimmt; nach Fixierung einer Orientierung jedes Paars gibt es genau sechs Quotienten. Die Anzahl ist deshalb \(15\cdot216=3240\). Das beweist Satz B.

Zur Einordnung in den bisherigen Stand: Bereits R05 konstruierte aus einer festen Paarung und den beiden \(G\)-Orbits von je 108 Ebenen die rationale primitive invariante Klasse

\[
\alpha=\frac{[Z]}{108}-\frac{h^2}{6}
=\frac{[Z]-[Z']}{216},\qquad \alpha^2=\frac16.
\tag{10}
\]

Diese Ausgangsklasse ist kein neues Ergebnis dieser Notiz. Das beigefügte Skript prüft ihre endlichen Orbit- und Schnittzahlen nochmals: relativ zu einer festen Ebene sind die Anzahlen der Ebenen mit 3, 2, 1, 0 übereinstimmenden Paarquotienten gleich 1, 6, 39, 62; die Schnittzahlen sind 21, −4, 1, 0. Daraus folgen \(P\cdot Z=36\), \(Z^2=3888\) und (10). Der neue abgeschlossene Ausschluss innerhalb des Arbeitsstands lautet, dass außerhalb \(\psi=0\) überhaupt keine Ebene zur Verfügung steht.

## 6. Fünf Jets schließen jede durchgehend invariante Hodgeklasse aus

Über \(B=\mathbf A^1\setminus\mu_6\) sei \(\pi:\mathcal X\to B\) die glatte Familie und

\[
G=\ker\bigl(\mu_6^6\xrightarrow{\prod}\mu_6\bigr)/\mu_6,
\qquad |G|=6^4=1296,
\]

\[
\mathbb V=\bigl((R^4\pi_*\mathbf Q)_{\mathrm{prim}}\bigr)^G.
\tag{11}
\]

Der Mittelungsoperator \(e_G=|G|^{-1}\sum_{g\in G}g^*\) ist ein rationaler flacher Projektor, erhält die Hodgezerlegung und ist selbstadjungiert für die Schnittpaarung. Die Paarung auf \(\mathbb V\) ist nichtentartet: Ist \(v\in\mathbb V\) orthogonal zu \(\mathbb V\), so gilt für jede primitive Klasse \(w\)

\[
Q(v,w)=Q(v,e_Gw)=0,
\]

also \(v=0\).

Setze \(M=x_0\cdots x_5\) und verwende die homogene Standardform \(\Omega\) auf \(\mathbf P^5\). Die holomorphe Volumenklasse lautet

\[
\omega_\psi=\operatorname{Res}\frac{\Omega}{F_\psi}.
\]

Differenzieren der rationalen Form berechnet ihre Gauß–Manin-Ableitungen:

\[
\left.\nabla_{\partial_\psi}^{k}\omega_\psi\right|_{\psi=0}
=6^kk!\operatorname{Res}\frac{M^k\Omega}{F_0^{k+1}},
\qquad 0\le k\le4.
\tag{12}
\]

Am Fermatpunkt ist der Jacobiring

\[
R_0=\mathbf C[x_0,\ldots,x_5]/(x_0^5,\ldots,x_5^5).
\]

Die Monome \(M^k\), \(0\le k\le4\), sind darin nichtnull. Nach der Residuenbeschreibung der primitiven Hodgefiltration hat der \(k\)-te Ausdruck in (12) nichtnull Bild in Hodgegrad \((4-k,k)\). Die fünf Ausdrücke sind deshalb unabhängig: Bei einer Relation kann man den Summanden mit größtem \(k\) durch Projektion auf \(F^{4-k}/F^{5-k}\) isolieren.

Diese Klassen sind \(G\)-invariant. Umgekehrt sind die \(G\)-invarianten Fermat-Residuenmonome genau \(M^0,\ldots,M^4\): Für einen Monomexponenten \(\beta\in\{0,\ldots,4\}^6\) ist der Residuencharakter \(\beta+\mathbf1\); seine Einschränkung auf \(G\) ist trivial genau dann, wenn alle sechs Koordinaten modulo 6 gleich sind. Im angegebenen Exponentenbereich heißt dies, dass sie tatsächlich gleich sind. Daher hat \(\mathbb V\) Rang fünf, und (12) ist eine Basis von \(\mathbb V_{0,\mathbf C}\).

**Lemma 6.1.** Eine lokal flache Sektion \(v\) von \(\mathbb V_\mathbf C\), die auf einer nichtleeren analytisch offenen Menge vom Typ \((2,2)\) ist, verschwindet.

**Beweis.** Dort gilt aus Hodgegründen \(Q(v,\omega_\psi)=0\). Auf der zusammenhängenden universellen Überlagerung von \(B\) lassen sich \(v\) flach und diese Periodenfunktion holomorph fortsetzen. Der Identitätssatz macht die Funktion überall null. An einem Lift des Fermatpunkts sind somit auch die Ableitungen der Ordnungen null bis vier null. Weil \(v\) flach und \(Q\) parallel ist, folgt aus (12)

\[
Q\!\left(v_0,\left.\nabla^k\omega\right|_0\right)=0
\quad(0\le k\le4).
\]

Die fünf Jets spannen \(\mathbb V_{0,\mathbf C}\), dessen Paarung nichtentartet ist. Also ist \(v_0=0\), mithin \(v=0\). \(\square\)

Das Argument benötigt weder die absolute Irreduzibilität eines Monodromiemoduls noch eine rationale Identifikation einzelner komplexer Residuenkoordinaten. Es behandelt bereits komplexe flache Sektionen und ist damit stärker als die hier benötigte rationale Aussage.

## 7. Dominante Familien, Hilbertkomponenten und flache Spezialisierung

Sei \(f:C\to B\) eine nichtkonstante Abbildung einer glatten zusammenhängenden komplexen algebraischen Kurve. Sei \(\mathcal S\subset\mathcal X_C\) eine projektive flache Familie reiner Flächen. Auch endliche rationale Linearkombinationen solcher Familien mit festen Koeffizienten sind zugelassen.

Die Fundamentalzyklen der Fasern bilden eine flache Betti-Sektion. Der präzise Grund wurde bereits in `r12_ci223_rest360_geometry.md`, Abschnitt 4, bewiesen und unabhängig geprüft: Der glatte totale Raum \(\mathcal X_C\) trägt die globale Kohomologieklasse des Fundamentalzyklus von \(\mathcal S\) über Borel–Moore-Homologie und Poincaré-Dualität. Durch Flachheit ist der lokale Basisparameter ein Nichtnullteiler auf \(\mathcal O_{\mathcal S}\); der reguläre Gysin-Pullback ergibt deshalb den schematischen Faserzyklus mit seinen Vielfachheiten. Die Kompatibilität der Zyklusklasse mit diesem Pullback identifiziert die Faserklassen mit den Einschränkungen einer globalen Klasse. Unter einer lokalen Ehresmann-Trivialisierung sind diese Einschränkungen konstant. Die Flächenfasern selbst dürfen singulär sein.

Für den konstanten Grad \(d=\int_{X_{f(c)}}[\mathcal S_c]h^2\) ist

\[
v_c=e_G[\mathcal S_c]-\frac d6h^2
\tag{13}
\]

eine flache Sektion von \(f^*\mathbb V\), überall vom Typ \((2,2)\). Weil \(f\) nichtkonstant ist, ist es auf einer nichtleeren offenen Teilmenge lokal biholomorph. Dort liefert (13) eine lokale Sektion auf \(B\), auf die Lemma 6.1 anwendbar ist. Also verschwindet (13) dort und durch Flachheit auf ganz \(C\). Dies beweist Satz C, einschließlich Verzweigungspunkten des Covers und singulären Flächenfasern.

**Hilbertkorollar.** Sei \(T\) eine irreduzible Komponente eines relativen Hilbertschemas von Flächen in \(\mathcal X/B\), deren Abbildung nach \(B\) dominant ist. Für jeden Punkt von \(T\), dessen schematische Faser eine reine Fläche ist, verschwindet die primitive \(G\)-Mittelung des Fundamentalzyklus.

Man kann durch den gegebenen Punkt eine integrale algebraische Kurve in \(T\) wählen, deren Abbildung nach \(B\) nichtkonstant ist, und dann normalisieren. Die universelle Hilbertfamilie bleibt nach Basiswechsel flach. Der vorstehende Beweis gilt für ihren topdimensionalen Fundamentalzyklus; eventuelle eingebettete oder niederdimensionale Bestandteile ändern die Kodimension-zwei-Klasse nicht. Äquivalent kann man die lokale Konstanz der Klasse auf der zusammenhängenden Hilbertkomponente verwenden. Für eine Chowfamilie gilt derselbe Schluss, sobald sie auf einem dominanten Kurvencover durch eine solche flache Zyklusfamilie mit festen Vielfachheiten repräsentiert wird.

Insbesondere kann ein nichtnull invarianter primitiver Zyklus einer glatten speziellen Faser nicht als Gesamtzyklus einer dominanten flachen Familie erhalten werden. Ein möglicher neuer konstruktiver Weg muss eine tatsächlich spezielle Komponente des relativen Zyklusparameters oder eine einzelne Komponente einer speziellen Zerlegung treffen. Das Nichtnullsein ihrer invarianten Projektion wäre dann gesondert nachzuweisen.

## 8. Exakte Kontrollen und verbleibende Frage

`r15_invariante_zyklen.py` verwendet nur Python-Standardbibliotheken und schreibt `r15_invariante_zyklen_output.json`. Es prüft exakt:

- die Vandermonde-Determinanten bei rationalen Testwerten für alle Größen 1 bis 7;
- die notwendigen endlichen Multiplizitäts- und Geraden-Zählbedingungen;
- die 15 Paarungen und die daraus folgenden 3240 Fermat-Ebenen;
- die vollständige Wirkung der 1296 Elemente von \(G\) auf die 216 Ebenen einer festen Paarung sowie die beiden 108er-Orbits;
- die bereits in R05 verwendeten Orbit-Schnittzahlen und \(\alpha^2=1/6\);
- sämtliche Fermat-Monome mit Exponenten 0 bis 4, die triviale \(G\)-Charakterbedingung, die genau fünf invarianten Residuenmonome und die nichtnull Jetkoeffizienten in (12).

Die endlichen Tests sind Reproduktionskontrollen. Der allgemeine Vandermonde-Beweis, das Geradenlemma, die eindeutige Faktorisierung und der Betti-Transport werden durch die mathematischen Argumente oben bewiesen, nicht durch eine endliche Stichprobe oder eine behauptete Formalisierung.

Es wurde in diesem Lauf keine neue Fläche außerhalb der Fermatfaser mit nachweislich nichtnull primitiver \(G\)-Mittelung gefunden. Ob und wie solche Klassen auf anderen speziellen glatten Dwork-Sextiken konstruiert werden können, bleibt offen. Ebenso wird hier weder die allgemeine Hodge-Vermutung noch ihr Gegenbeweis behauptet.

## Quellen und Anschluss an die geprüften Vorarbeiten

1. Phillip A. Griffiths, *The Residue Calculus and Some Transcendental Results in Algebraic Geometry, I*, PNAS 55 (1966), Abschnitte 1–2: Residuenbeschreibung der Hodgefiltration und Differentiation von Perioden. Original-PDF: <https://publications.ias.edu/sites/default/files/residuecalci.pdf>.
2. Andreas P. Braun, Hugo Fortin, Daniel Lopez Garcia, Roberto Villaflor Loyola, *More on G-flux and General Hodge Cycles on the Fermat Sextic*, arXiv:2401.00470v2 (2024), Abschnitt 2.1: explizite Fermat-Residuenbasis und Jacobiring; Abschnitt 2.2: lineare Fermatzyklen. <https://arxiv.org/html/2401.00470v2>.
3. William Fulton, *Intersection Theory*, Lemma 19.1.3, Theorem 19.2 und Corollary 19.2(b): Zyklusklasse und regulärer Gysin-Pullback. Verlagsnachweis: <https://link.springer.com/book/10.1007/978-3-662-02421-8>. Die genauen Buchstellen wurden in R13 geprüft und in `r12_ci223_rest360_geometry.md` dokumentiert.
4. Projektinterne geprüfte Vorarbeiten: `hodge_r05_dwork_beweis.md`, Abschnitt 4, für (10); `r12_ci223_rest360_geometry.md`, Abschnitt 4, und `r12_ci223_rest360_audit.md` für den Flachheits-/Betti-Übergang; `r14_allgemeines_dwork_jetlemma.md` für die allgemeinere Jetfassung.
