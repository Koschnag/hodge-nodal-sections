# R18 — Geometrische Ansätze nach Literaturprüfung

**Stand: 5. Dezember 2026.** Arbeitsnotiz zur Dwork-Sextik

\[
X_\psi:\quad \sum_{i=0}^5x_i^6-6\psi\prod_{i=0}^5x_i=0
\subset\mathbf P^5_{\mathbf C}.
\]

Sie dokumentiert Literaturentscheidungen und zwei vollständig bewiesene Ausschlüsse für ausdrücklich begrenzte geometrische Klassen. Sie beansprucht keine Literaturpriorität. Es wurde weder ein neuer nichtnull primitiver invarianter Flächenzyklus bei \(\psi\ne0\) konstruiert noch eine konkrete rationale Hodgeklasse als nichtalgebraisch nachgewiesen.

## 1. Was aus der Literatur übernommen werden kann

Die Suche wurde zuerst auf bestehende Konstruktionen und ihre tatsächlichen Voraussetzungen gerichtet. Sie umfasst Primärquellen zu Spin-Lifts, Shioda-Abbildungen, Dwork-Quotienten und Geradenkonstruktionen. Das ist keine erschöpfende Klassifikation aller Publikationen über Flächen in Sextiken.

| Ansatz | Geprüfte Grundlage | Entscheidung für unser Ziel |
|---|---|---|
| Motivischer Spin-Lift des invarianten Rang-fünf-Teils | Patrikis, Theorem 1.4 und Example 3.5, behandeln genau die Sextikfamilie [1] | Als vorhandene Konstruktion übernehmen; der Übergang zu algebraischen Flächenkorrespondenzen ist ein zusätzlicher Schritt. Die detaillierte Prüfung übernimmt die R18-Periodennotiz. |
| Shioda-Abbildungen von Fermat- und Delsarte-Hypersurflächen | Bini–van Geemen–Kelly, §§2.2–2.6 [2] | Den undeformierten und den deformierten Fall auseinanderhalten. Die Standardkonstruktion liefert bei nichtnull Parameter eine deformierte Überlagerung, nicht unmittelbar eine reine Fermat-Hypersurfläche. |
| Quotienten und ihre Auflösungen | Bini–Garbagnati, insbesondere §§3.1–3.3 [3] | Quotientenmodelle sind bekannt. Zusätzliche Kohomologie einer Auflösung muss durch eine konkrete Korrespondenz und einen nichtnull invarianten Projektionswert auf \(X_\psi\) geprüft werden. |
| Geraden und daraus aufgebaute Regelflächen | Zagier, *Lines on the Dwork quintic pencil and its higher degree analogues* [4] | Die dortige Verallgemeinerung gilt ausdrücklich für ungerade Grade \(n\ge5\). Sie ist kein Satz über unsere Sextik. |
| Quadriken in beliebigen linearen \(\mathbf P^3\), determinantal beschriebene Flächen, beliebig transformierte Scrolls | In den genannten geprüften Quellen kein einschlägiger allgemeiner Ausschluss und kein verwendbares Beispiel für den gesuchten invarianten Zyklus gefunden | Keine allgemeine Quadrikenfreiheit behaupten. Unten werden zwei weitere präzise Unterklassen abgeschlossen. |

### 1.1 Die Shioda-Konstruktion spart Arbeit, beseitigt aber die Deformation nicht

Für eine invertierbare Exponentenmatrix \(A\) benutzt die klassische Konstruktion \(B=dA^{-1}\) und eine monomiale Abbildung. Im undeformierten Fall ist der Urbildpolynom eine Fermatform. Für die verallgemeinerte Dworkfamilie lautet die entsprechende Quelle hingegen

\[
Y_{d,\psi}:\quad
\sum_{j=0}^5 y_j^d-6\psi\Bigl(\prod_{j=0}^5y_j\Bigr)^m=0,
\qquad d=6m.
\]

Der zusätzliche Term bleibt also bei \(\psi\ne0\) vorhanden. Genau dieser Unterschied steht in §§2.2 und 2.4 von [2]. Daraus folgt kein Ausschluss anderer Fermat-Dominierungen bei speziellen Parametern; eine solche Dominierung müsste separat angegeben und geprüft werden.

Eine Übertragung allein durch projektiven Koordinatenwechsel ist bereits ausgeschlossen: Die Fermat-Sextik enthält Ebenen, während der vollständige Ebenenausschluss aus R16 für jedes \(\psi\ne0\) gilt. Eine projektive Isomorphie würde eine Fermat-Ebene auf eine Ebene in \(X_\psi\) abbilden. Das ist ein unmittelbares Korollar von `r15_invariante_zyklen.md`, kein neuer allgemeiner Klassifikationssatz über Überlagerungen.

### 1.2 Nicht jede geometrische Konstruktion erzeugt den gesuchten Summanden

Bereits R16 schließt nichtnull primitive \(G\)-Mittelwerte dominanter flacher **Gesamtzyklusfamilien** aus. Deshalb werden hier die bekannten Familien aus R13 und R14 nicht nochmals konstruiert. Einzelne neu auftretende Komponenten einer zerfallenden Spezialfaser bleiben zulässig: Der Satz kontrolliert die spezialisierte Gesamtsumme, nicht automatisch jede einzelne Komponente.

Ein direkt nutzbares Korollar betrifft die Koordinatenrandfläche. Für jede Fläche

\[
S\subset X_\psi\cap\{x_i=0\}
\]

ist die Einbettung in alle glatten Dworkfasern dieselbe, weil der Produktterm dort verschwindet. Die konstante Familie \(S\times B\), \(B=\mathbf A^1\setminus\mu_6\), ist flach. Ihr primitiver \(G\)-Mittelwert ist daher null. Das gilt ebenso für rationale Kombinationen von Flächen, deren Träger in der Vereinigung der Koordinatenhyperflächen liegt. Ein gesuchter neuer Vertreter muss somit zumindest eine Komponente besitzen, die den großen Koordinatentorus trifft.

## 2. Ein weiterer vollständiger Quadrikenausschluss

### 2.1 Präzise Aussage und Grenze

**Satz A.** Sei \(Q\subset\mathbf P^5\) eine glatte Quadrikfläche. Angenommen, jeder nicht identisch verschwindende Koordinatenschnitt

\[
Q\cap\{x_i=0\}
\]

zerfällt in zwei Erzeugendengeraden, je eine aus jeder Regelschar. Dann gilt

\[
Q\not\subset X_\psi
\quad\text{für jedes endliche }\psi\in\mathbf C.
\]

Äquivalent: Auf \(Q\simeq\mathbf P^1\times\mathbf P^1\) mit \(\mathcal O_Q(1)=\mathcal O(1,1)\) haben alle nichtnull Koordinaten die Form

\[
x_i|_Q=c_i\,a_i(s_0,s_1)\,b_i(t_0,t_1),
\tag{2.1}
\]

mit \(c_i\ne0\) und nichtnull linearen binären Formen \(a_i,b_i\). Im spannenden \(\mathbf P^3\) bedeutet dies, dass die betreffenden Koordinatenhyperflächen Tangentialebenen an \(Q\) ausschneiden.

**Die Einschränkung ist wesentlich.** Allgemeine Koordinatenschnitte einer glatten Quadrik sind irreduzible Koniken. Diese werden hier nicht behandelt. Auch Quadrikkegel sind durch Satz A nicht klassifiziert. Zusammen mit R16 sind lediglich reduzible Quadriken aus Ebenen bereits vollständig ausgeschlossen, wenn \(\psi\ne0\).

Der Satz geht in einer anderen Richtung über R17 hinaus: Dort mussten die sechs Koordinatenformen auf dem spannenden \(\mathbf P^3\) auf vier unabhängige Richtungen verteilt sein. Hier dürfen sechs verschiedene Richtungen auftreten. Ein Beispiel für eine zulässige Lage der Koordinatenformen ist

\[
s_0t_0,\ s_0t_1,\ s_1t_0,\ s_1t_1,
\ (s_0+s_1)(t_0+t_1),\
\ (s_0+2s_1)(t_0+3t_1).
\tag{2.2}
\]

Diese sechs Formen sind paarweise nichtproportional und spannen den vierdimensionalen Raum der \((1,1)\)-Formen. Sie parametrisieren eine glatte Quadrik in einem \(\mathbf P^3\subset\mathbf P^5\). Satz A schließt ihre Lage in einer Dworkfaser aus; (2.2) ist ausdrücklich kein Flächenkandidat auf \(X_\psi\).

### 2.2 Zwei elementare Lemmas

**Lemma 2.2.** Die sechsten Potenzen von höchstens sieben paarweise nichtproportionalen binären linearen Formen sind linear unabhängig.

Nach einem generischen Koordinatenwechsel können die Formen als \(c_j(s_0+z_js_1)\), mit paarweise verschiedenen \(z_j\), geschrieben werden. Die ersten \(k\) Koeffizienten ihrer sechsten Potenzen bilden eine Vandermonde-Matrix, multipliziert mit nichtnull Spalten- und Zeilenfaktoren. Das beweist die Behauptung. In der Anwendung kommen höchstens sechs Richtungen vor.

**Lemma 2.3.** Sei

\[
A=\prod_{i=0}^5a_i\ne0
\]

ein Produkt nichtnull binärer linearer Formen. Bezeichne \(a_1',\ldots,a_r'\) die verschiedenen Richtungen dieser Faktoren. Falls

\[
A=\sum_{j=1}^r\alpha_j(a_j')^6
\tag{2.3}
\]

gilt und \(r\ge2\), dann hat der Koeffizientenvektor \(\alpha\) mindestens vier nichtnull Einträge.

**Beweis.** Ein einziger nichtnull Eintrag würde \(A=\alpha(a')^6\) ergeben. Eindeutige Faktorisierung machte dann sämtliche Faktoren proportional, im Widerspruch zu \(r\ge2\).

Für zwei oder drei aktive Einträge werte (2.3) jeweils an den Nullstellen der aktiven Formen aus. Da jede aktive Form ein Faktor von \(A\) ist, erhält man ein homogenes lineares Gleichungssystem. Schreibe \([ij]\) für die Determinante der Koeffizientenvektoren der Formen \(a_i',a_j'\). Sie ist bei verschiedenen Richtungen nichtnull. Wegen des geraden Exponenten sechs ist die Auswertungsmatrix symmetrisch. Für zwei aktive Einträge ist ihre Determinante

\[
\det\begin{pmatrix}0&[12]^6\\[12]^6&0\end{pmatrix}
=-[12]^{12}\ne0.
\]

Für drei aktive Einträge lautet die Matrix

\[
K=\begin{pmatrix}
0&[12]^6&[13]^6\\
[12]^6&0&[23]^6\\
[13]^6&[23]^6&0
\end{pmatrix},
\qquad
\det K=2[12]^6[13]^6[23]^6\ne0.
\tag{2.4}
\]

Beide Fälle erzwingen das Verschwinden aller aktiven Koeffizienten und sind widersprüchlich. Also bleiben mindestens vier. \(\square\)

### 2.3 Beweis von Satz A: eine dünn besetzte Matrix kann nicht die nötige Produktform haben

Die sechs eingeschränkten Koordinaten einer Quadrikeinbettung spannen einen vierdimensionalen Raum in \(H^0(Q,\mathcal O(1,1))\). Gruppiere die nichtnull \(a_i\) nach ihren verschiedenen Richtungen \(a_r'\) und die \(b_i\) entsprechend nach \(b_s'\); absorbierte Skalare werden in \(c_i\) aufgenommen. Für jede Koordinate ist damit ein Paar \((r(i),s(i))\) festgelegt.

Nach Lemma 2.2 sind die Familien \((a_r')^6\) und \((b_s')^6\) jeweils unabhängig. Daher sind auch ihre Tensorprodukte unabhängig. In dieser Tensorproduktbasis besitzt die linke Seite der Dworkidentität die Koeffizientenmatrix

\[
M_{rs}=\sum_{i:\,r(i)=r,\ s(i)=s}c_i^6.
\tag{2.5}
\]

Es gibt höchstens sechs besetzte Paare und somit höchstens sechs nichtnull Einträge von \(M\).

**Fall 1: Eine Koordinate ist null oder \(\psi=0\).** Die rechte Seite der Dworkidentität ist null. Also ist \(M=0\). Jede besetzte Zelle in (2.5) enthält mindestens zwei Koordinaten, da ein einzelnes \(c_i^6\ne0\) nicht verschwinden kann. Bei sechs nichtnull Koordinaten bleiben höchstens drei verschiedene Produkte \(a_r'b_s'\), bei einer Nullkoordinate sogar höchstens zwei. Die eingeschränkten Koordinaten spannen deshalb einen Raum der Dimension höchstens drei. Das widerspricht der erforderlichen Dimension vier.

**Fall 2: Alle Koordinaten sind nichtnull und \(\psi\ne0\).** Setze

\[
A=\prod_i a_{r(i)}',\qquad B=\prod_i b_{s(i)}',\qquad
C=6\psi\prod_i c_i\ne0.
\]

Die Dworkidentität wird

\[
\sum_{r,s}M_{rs}(a_r')^6(b_s')^6=C\,A\,B.
\tag{2.6}
\]

Aus (2.6) folgt \(A\in U:=\langle(a_r')^6\rangle\) und \(B\in W:=\langle(b_s')^6\rangle\): Das nichtnull reine Tensorprodukt \(A\otimes B\) liegt in \(U\otimes W\). Anwenden der Projektion auf den Quotienten nach \(U\), beziehungsweise nach \(W\), beweist die beiden Inklusionen. Die Expansionen in diesen Basen sind eindeutig; schreibe

\[
A=\sum_r\alpha_r(a_r')^6,\qquad
B=\sum_s\beta_s(b_s')^6.
\]

Es gilt damit exakt

\[
M=C\alpha\beta^{\mathsf T}.
\tag{2.7}
\]

Es muss in beiden Faktoren mehr als eine Richtung geben: Andernfalls würden sämtliche \((1,1)\)-Formen denselben linearen Faktor in einer Variablen besitzen und insgesamt höchstens einen zweidimensionalen Raum aufspannen. Lemma 2.3 liefert folglich

\[
|\operatorname{supp}\alpha|\ge4,\qquad
|\operatorname{supp}\beta|\ge4.
\]

Die rechte Seite von (2.7) hat mindestens \(4\cdot4=16\) nichtnull Einträge. Die linke Seite hat höchstens sechs. Dieser Widerspruch beendet den Beweis. \(\square\)

## 3. Alle monomialen Torusflächen in den festen Dworkkoordinaten sind ausgeschlossen

**Satz B.** Sei \(\psi\ne0\). Eine rationale monomiale Abbildung eines algebraischen Torus

\[
\phi:(\mathbf C^*)^r\longrightarrow\mathbf P^5,
\qquad
z\longmapsto[c_0z^{a_0}:\ldots:c_5z^{a_5}],
\tag{3.1}
\]

mit \(a_i\in\mathbf Z^r\), Konstanten \(c_i\) und mindestens einer nichtnull Koordinate, kann nur dann ein Bild in \(X_\psi\) haben, wenn ihre Bildabschließung Dimension höchstens eins besitzt. Einzelne \(c_i=0\) sind zugelassen.

Dies schließt insbesondere Torusorbit-Abschließungen von Dimension mindestens zwei unter Untertori des **festen diagonalen Koordinatentorus** aus. Es erfasst standardmäßige monomiale Einbettungen von Quadriken, rationalen Scrolls und Veronese-Flächen, auch ohne eine Gradschranke.

Es schließt ausdrücklich **nicht** alle nach beliebigen \(\mathrm{GL}_6\)-Koordinatenwechseln eingebetteten torischen Flächen aus. Ebenso sagt es nichts gegen monomiale Abbildungen von einer Fermat-Hypersurfläche: Auf einer solchen Quelle bestehen zusätzliche Gleichungen, während (3.1) auf einem ganzen Torus definiert ist.

**Beweis.** Gruppiere die nichtnull Koordinaten nach ihren verschiedenen Exponenten \(b_1,\ldots,b_k\), mit Multiplizitäten \(m_j\). Verschiedene Laurentmonome sind linear unabhängig.

Wenn eine Koordinate null ist, verschwindet der Produktterm. In jeder Gruppe muss die Summe der sechsten Potenzen ihrer Koeffizienten null sein. Deshalb enthält jede Gruppe mindestens zwei Koordinaten. Es bleiben bei höchstens fünf nichtnull Koordinaten höchstens zwei verschiedene Exponenten. Die affine Spannweite der Exponenten hat Dimension höchstens eins; dies ist die Dimension der projektiven Bildabschließung.

Seien nun alle sechs Koordinaten nichtnull. Die eingeschränkte Gleichung lautet

\[
\sum_{j=1}^k A_j z^{6b_j}
=Cz^{\sum_jm_jb_j},
\qquad
A_j=\sum_{i:\,a_i=b_j}c_i^6,
\quad C=6\psi\prod_i c_i\ne0.
\tag{3.2}
\]

Der Exponent auf der rechten Seite muss einem der linken Exponenten gleichen, etwa dem zu \(b_s\). Sonst wäre eine nichtnull Laurentmonomkoeffiziente ohne Gegenstück vorhanden. Daher

\[
6b_s=\sum_jm_jb_j,\qquad A_s=C,
\qquad A_j=0\quad(j\ne s).
\tag{3.3}
\]

Jede nichtzentrale Gruppe \(j\ne s\) benötigt mindestens zwei Koordinaten, während die zentrale mindestens eine benötigt. Folglich

\[
1+2(k-1)\le6,\qquad k\le3.
\]

Bei \(k=1\) ist das Bild ein Punkt. Bei \(k\ge2\) ist (3.3) eine nichttriviale affine Relation, denn \(\sum_jm_j=6\) und mindestens ein nichtzentraler Koeffizient ist positiv. Somit hat die affine Spannweite der \(k\) Exponenten Dimension höchstens \(k-2\le1\). Die Bilddimension einer monomialen projektiven Abbildung ist der Rang der von den Differenzen \(b_i-b_j\) erzeugten Exponentenuntergruppe; sie stimmt mit dieser affinen Dimension überein. Das beweist den Satz. \(\square\)

## 4. Ein exakter Maßstab für einen künftigen echten Flächenkandidaten

Für eine glatte Dworkfaser und eine algebraische Fläche \(S\) vom Grad \(d\) muss nach Konstruktion die Klasse

\[
v=e_G[S]-\frac d6h^2,
\qquad e_G=\frac1{1296}\sum_{g\in G}g^*
\tag{4.1}
\]

geprüft werden. Es genügt nicht, dass \([S]\) selbst nicht proportional zu \(h^2\) ist: Sein nichtinvarianter Teil kann die gesamte Abweichung tragen.

Da \(e_G\) ein selbstadjungierter Projektor ist, \(\int_Xh^4=6\) und \([S]\cdot h^2=d\), gilt

\[
v^2=\frac1{1296}\sum_{g\in G}[S]\cdot g^*[S]-\frac{d^2}{6}.
\tag{4.2}
\]

Für primitive reelle \((2,2)\)-Klassen auf einer glatten Vierfalt ist die Schnittform positiv definit. Daher ist \(v\ne0\) äquivalent zu

\[
\sum_{g\in G}[S]\cdot g^*[S]>216d^2.
\tag{4.3}
\]

Die Schnittprodukte sind im Chow-/Kohomologiesinn zu berechnen; auch bei nichttransversalen oder überdimensionalen Schnitten dürfen keine bloßen Punktzählungen eingesetzt werden. (4.2) ist ein klarer Abnahmetest für einen künftigen Kandidaten, keine bereits erfolgte Berechnung für eine unbekannte Fläche.

## 5. Forschungsentscheidung nach diesem Lauf

Die gesuchten nichtnull primitiven invarianten Klassen bei \(\psi\ne0\) bleiben unkonstruierte Zielklassen. Die Literaturprüfung verhindert konkrete Doppelarbeit: Der motivische Spin-Lift ist bereits vorhanden, die Shioda-Konstruktion muss mit ihrem verbleibenden Deformationsterm verwendet werden, und die bekannten ungeradgradigen Geradenformeln können nicht als Sextiksatz eingesetzt werden.

Geometrisch sind zusätzlich zwei vollständige Teilklassen erledigt: Quadriken mit ausschließlich zerfallenden Koordinatenschnitten und monomiale Torusflächen in den festen Koordinaten. Für eine allgemeine Quadrik bleiben die irreduziblen Koordinatenschnitte der nächste notwendige Fall. Für Scrolls oder determinantal konstruierte Flächen muss eine Suche die ausgeschlossenen Lagen verlassen und eine tatsächlich spezielle Komponente liefern. Ein weiterer Erfolg ist erst mit einem konkreten Spezialparameter, einer überprüften Flächengleichung und einem strikt positiven Wert in (4.2) belegt.

## 6. Exakte Begleitrechnung

`r18_zyklen_entscheidungen.py` überprüft über den rationalen Zahlen beziehungsweise symbolischen Polynomringen die Determinanten in (2.4), die sechs verschiedenen Richtungen und den Rang vier des Beispiels (2.2) sowie die vollständigen notwendigen Multiplizitätspatterns in (3.3). Es schreibt `r18_zyklen_zertifikat.json`. Die Rechnungen kontrollieren die endlichen algebraischen Schritte; die universellen Aussagen folgen aus den ausgeschriebenen Beweisen. Es werden keine endlichen Stichproben als Ersatz für Aussagen über sämtliche komplexen Parameter verwendet.

## Primärquellen

[1] Stefan Patrikis, *Generalized Kuga–Satake theory and rigid local systems I: the middle convolution*, 2014; publiziert in *Recent Advances in Hodge Theory* (2016), S.368–392. Theorem 1.4, Proposition 2.5 und Example 3.5. [ArXiv](https://arxiv.org/abs/1407.1942), [Primärtext](https://arxiv.org/html/1407.1942v1), [Autorenbibliografie](https://people.math.osu.edu/patrikis.1/papers.html).

[2] Gilberto Bini, Bert van Geemen und Tyler L. Kelly, *Mirror Quintics, discrete symmetries and Shioda Maps*, *Journal of Algebraic Geometry* 21 (2012), 401–412. §§2.2–2.6. [ArXiv](https://arxiv.org/abs/0809.1791), [Autoren-PDF](https://sites.unimi.it/vangeemen/0809.1791.pdf).

[3] Gilberto Bini und Alice Garbagnati, *Quotients of the Dwork Pencil*, arXiv:1207.7175. §§3.1–3.3. [Primär-PDF](https://arxiv.org/pdf/1207.7175). Diese Quelle wird für Quotientenmodelle verwendet, nicht als Behauptung eines gelösten invarianten Hodgeproblems auf der Sextik.

[4] Don Zagier, *Lines on the Dwork quintic pencil and its higher degree analogues*, *Journal of Differential Geometry* 97 (2014), 177–189. Der Abstract benennt die Einschränkung auf ungerade Grade ausdrücklich. [Autoren-PDF](https://people.mpim-bonn.mpg.de/zagier/files/jdg/97/1404912108.pdf).

Interne Voraussetzungen: `r15_invariante_zyklen.md` (vollständiger Ebenenausschluss und dominante Familien), `r17_spezielle_flaechen.md` (P³-Schnitte mit vier unabhängigen Koordinatenrichtungen), `r17_literatureinordnung.md` (bereits bekannte motivische und Fermat-Ergebnisse).
