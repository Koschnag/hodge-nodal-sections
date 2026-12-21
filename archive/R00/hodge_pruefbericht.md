# Hodge-Vermutung: KI-gestützte Beweis- und Gegenbeispielprüfung

Stand: 4. Dezember 2026

## Ergebnis und Reichweite

Ein allgemeiner Beweis oder Gegenbeweis der rationalen Hodge-Vermutung ist in dieser Untersuchung nicht entstanden. Das Clay Mathematics Institute führt die allgemeine Vermutung weiterhin als ungelöst [1].

Tatsächlich erarbeitet wurden:

1. Eine reproduzierbare rechnergestützte Herleitung der rationalen Hodge-Vermutung für die Fermat-Kubik in komplexer Dimension vier. Dies ist ein bekannter Spezialfall, der hier erneut berechnet wurde.
2. Ein exaktes Zertifikat mit 21 algebraischen Ebenen und einer Schnittmatrix der Determinante 27.
3. Eine Analyse der verbleibenden primitiven Kohomologie bei einem allgemeinen Beweisansatz.
4. Die Prüfung eines wirklichen Gegenbeispiels zur integralen Variante und der Nachweis, warum es die rationale Variante nicht widerlegt.

Der Python-Code verwendet ausschließlich exakte ganze Zahlen, Brüche und endliche Körper. Er formalisiert weder die gesamte algebraische Geometrie noch einen Beweis in Lean. Die mathematischen Eingangsresultate sind unten ausdrücklich benannt.

## 1. Die genaue Zielaussage

Sei \(X\) eine glatte projektive Varietät über \(\mathbb C\). Eine rationale Hodgeklasse der Kodimension \(p\) ist ein Element

\[
\operatorname{Hdg}^{p}(X)
=H^{2p}(X,\mathbb Q)\cap H^{p,p}(X).
\]

Die Hodge-Vermutung fordert für jede solche Klasse eine Darstellung

\[
\alpha=\sum_{i=1}^{r}q_i\,\operatorname{cl}(Z_i),
\qquad q_i\in\mathbb Q,
\qquad \operatorname{codim}_X Z_i=p,
\]

wobei \(r\) endlich ist und die \(Z_i\) algebraische Untervarietäten sind. Negative Koeffizienten sind erlaubt. Die Zyklen dürfen über \(\mathbb C\) definiert sein; eine Definition über \(\mathbb Q\) ist nicht gefordert. Rationalität bezeichnet hier die Kohomologiekoeffizienten [2].

## 2. Rechnergestützter Beweis für eine konkrete Vierfalt

### 2.1 Der Raum und seine Glattheit

Wir betrachten

\[
X=\{x_0^3+x_1^3+x_2^3+x_3^3+x_4^3+x_5^3=0\}
\subset\mathbb P^5_{\mathbb C}.
\]

Dies ist eine projektive Hyperfläche von komplexer Dimension vier. Ihre partiellen Ableitungen sind \(3x_i^2\). Ein singulärer Punkt müsste sämtliche \(x_i=0\) erfüllen, was im projektiven Raum unmöglich ist. Also ist \(X\) glatt.

### 2.2 Konstruktion von 405 Ebenen

Fixiere eine primitive dritte Einheitswurzel \(\omega\). Zerlege die sechs Indizes in drei ungeordnete Paare. Es gibt

\[
\frac{6!}{2^3\,3!}=15
\]

solche Zerlegungen. Für jedes Paar \((a,b)\) wähle \(k\in\{0,1,2\}\) und setze

\[
x_a+\omega^k x_b=0.
\]

Die drei Gleichungen betreffen disjunkte Koordinatenpaare und sind unabhängig. Sie definieren daher eine projektive Ebene.

Für jedes Paar gilt auf dieser Ebene

\[
x_a^3+x_b^3=(-\omega^k x_b)^3+x_b^3=0.
\]

Die Ebene liegt somit in \(X\). Die Konstruktion liefert \(15\cdot3^3=405\) Ebenen. Die Koordinatenpaare und ihre Verhältnisse sind aus der Ebene rekonstruierbar, daher sind die Ebenen verschieden.

Jede dieser Ebenen ist eine algebraische Fläche in \(X\). Ihre fundamentale Kohomologieklasse ist integral und hat Hodge-Typ \((2,2)\).

### 2.3 Exakte Bestimmung der Schnitte

Als geometrisches Eingangsresultat verwenden wir die Schnittzahlen zweier Ebenen in einer glatten kubischen Vierfalt [3]:

| Lage der Ebenen | Schnittzahl |
|---|---:|
| disjunkt | 0 |
| Schnitt in einem Punkt | 1 |
| Schnitt entlang einer Geraden | −1 |
| identische Ebene, Selbstschnitt | 3 |

Der Selbstschnitt ist auch direkt aus der Normalbündelsequenz berechenbar:

\[
0\longrightarrow N_{P/X}
\longrightarrow\mathcal O_P(1)^{\oplus3}
\longrightarrow\mathcal O_P(3)
\longrightarrow0.
\]

Daraus folgt

\[
c(N_{P/X})=\frac{(1+t)^3}{1+3t}=1+3t^2
\quad\text{in }H^*(\mathbb P^2,\mathbb Z),
\]

also \(\int_P c_2(N_{P/X})=3\).

Für zwei ausgewählte Ebenen wird die Dimension ihres Schnitts ohne numerische Näherung bestimmt. Schreibe

\[
x_a=-\omega^k x_b=\zeta_6^{3+2k}x_b,
\]

wobei \(\zeta_6\) eine primitive sechste Einheitswurzel ist. Die Gleichungen beider Ebenen bilden einen Graphen auf den sechs Koordinaten.

In jeder Zusammenhangskomponente sind alle Koordinaten durch eine einzige Koordinate und Potenzen von \(\zeta_6\) bestimmt. Sind sämtliche Phasengleichungen modulo 6 konsistent, bleibt ein freier Parameter. Bei einem Widerspruch muss dieser Parameter null sein. Die Zahl der konsistenten Komponenten ist daher exakt die Vektorraumdimension des Schnitts der affinen Kegel. Die projektive Dimension ist um eins kleiner.

Diese Argumentation erklärt, warum eine Rechnung mit Exponenten modulo 6 die komplexen linearen Gleichungen exakt entscheidet.

### 2.4 Das berechnete Zertifikat

Aus den 405 Ebenen bildet der Code eine ganzzahlige Schnittmatrix der Größe \(405\times405\). Eine Gauß-Elimination über \(\mathbb F_{101}\) findet 21 Pivotspalten. Die entsprechenden 21 Ebenen liefern eine Hauptuntermatrix \(G\).

Die tatsächliche Rechnung ergab:

\[
\boxed{\det G=27\ne0.}
\]

Der Wert wurde auf zwei Arten berechnet: durch den ganzzahligen Bareiss-Algorithmus und unabhängig durch Gauß-Elimination mit rationalen Brüchen. Zusätzlich wurden alle \(21^2=441\) Schnittdimensionen des Zertifikats durch einen zweiten Algorithmus auf den Koordinatengleichungen überprüft.

Dieser zweite Algorithmus arbeitet über \(\mathbb F_7\) mit \(\omega=2\). Die sechs komplexen sechsten Einheitswurzeln entsprechen dort sechs verschiedenen Elementen von \(\mathbb F_7^\times\). Für die beschriebenen Graphgleichungen bleiben deshalb die Konsistenzbedingungen erhalten. Eine solche Rangübertragung würde für beliebige Matrizen nicht ohne diese besondere Begründung gelten.

Die 21 ausgewählten Kohomologieklassen sind über \(\mathbb C\) linear unabhängig: Eine lineare Relation würde nach Paarung mit diesen Klassen einen Vektor im Kern von \(G\) liefern.

Eine Rangberechnung modulo einer Primzahl liefert für sich genommen nur eine untere Schranke für den rationalen Rang. Der verwendete Beweis stützt sich deshalb zusätzlich auf die exakte Determinante und auf die folgende geometrische Dimensionsschranke.

### 2.5 Die obere Schranke beträgt genau 21

Als zweites geometrisches Eingangsresultat verwenden wir Griffiths' Beschreibung der primitiven Hodge-Kohomologie einer glatten projektiven Hyperfläche durch ihren Jacobi-Ring [4].

Für unser Polynom gilt

\[
R=\mathbb C[x_0,\ldots,x_5]/(x_0^2,\ldots,x_5^2),
\qquad
H^{2,2}_{\mathrm{prim}}(X)\cong R_3.
\]

Im Grad drei überleben genau die quadratfreien Monome aus drei verschiedenen Variablen. Deshalb

\[
\dim_{\mathbb C}R_3=\binom63=20.
\]

Der nichtprimitive Summand wird durch das Quadrat \(h^2\) der Hyperflächenklasse erzeugt und hat Dimension eins. Folglich

\[
\dim_{\mathbb C}H^{2,2}(X)=21.
\]

Damit bilden die 21 ausgewählten Ebenenklassen eine komplexe Basis von \(H^{2,2}(X)\).

### 2.6 Der entscheidende Übergang zu rationalen Koeffizienten

Sei nun

\[
\alpha\in H^4(X,\mathbb Q)\cap H^{2,2}(X)
\]

beliebig. Bezeichne die ausgewählten Ebenenklassen mit \(v_1,\ldots,v_{21}\).

Weil sie eine komplexe Basis des Hodge-Summanden bilden, gilt zunächst

\[
\alpha=\sum_i c_i v_i,\qquad c_i\in\mathbb C.
\]

Definiere

\[
b_j=\int_X\alpha\smile v_j.
\]

Die Klasse \(\alpha\) ist rational, die \(v_j\) sind integral, und die Schnittpaarung ist rational. Daher ist jeder Eintrag \(b_j\) rational. Paarung der Darstellung von \(\alpha\) mit den \(v_j\) liefert, wegen der Symmetrie von \(G\),

\[
Gc=b.
\]

Also

\[
c=G^{-1}b\in\mathbb Q^{21}.
\]

Somit ist jede rationale \((2,2)\)-Klasse eine rationale Linearkombination algebraischer Ebenenklassen. Dies beweist die rationale Hodge-Vermutung in Kodimension zwei für genau dieses \(X\).

Die verbleibenden Kodimensionen \(0,1,3,4\) folgen aus den Klassen von \(X\) und Punkten sowie dem Lefschetz-Satz über \((1,1)\)-Klassen und hard Lefschetz. Damit gilt die rationale Hodge-Vermutung in allen Kodimensionen auf dieser Fermat-Kubik.

Die über \(\mathbb Q(\omega)\) definierten Gleichungen der Ebenen sind kein Rationalitätsproblem: Die Hodge-Vermutung verlangt algebraische Zyklen über \(\mathbb C\), deren fundamentale Betti-Klassen integral sind.

### 2.7 Einordnung

Der Spezialfall ist bereits bekannt. Yang und Yu geben in Proposition 6.3 eine Beschreibung mittels 21 Ebenen [3]. Hier wurde die Ebenenauswahl eigenständig algorithmisch erzeugt und das endliche Zertifikat erneut berechnet. Das ist eine nachvollziehbare Reproduktion, keine Behauptung eines neuen Forschungssatzes.

## 3. Prüfung eines allgemeinen Beweisansatzes

### 3.1 Was Lefschetz bereits liefert

Der Satz über \((1,1)\)-Klassen garantiert die Algebraizität rationaler Hodgeklassen in \(H^2\) [2]. Sei \(n=\dim X\) und \(h\) eine sehr ample Klasse. Hard Lefschetz gibt

\[
L^{n-2}:H^2(X,\mathbb Q)\xrightarrow{\sim}H^{2n-2}(X,\mathbb Q),
\qquad \beta\longmapsto h^{n-2}\smile\beta.
\]

Für eine Klasse vom Typ \((n-1,n-1)\) hat das eindeutige Urbild Typ \((1,1)\). Es ist deshalb eine rationale Divisorklasse. Ihr Produkt mit \(h^{n-2}\) ist ein algebraischer Kurvenzyklus.

Damit sind die Kodimensionen \(p=1\) und \(p=n-1\) behandelt. Zusammen mit \(p=0,n\) erfasst dies alle Kodimensionen bis zur komplexen Dimension drei. Die Aussagen über hard und weak Lefschetz sowie die Gysinabbildung sind beispielsweise in [5] formuliert.

### 3.2 Die präzise Lücke auf einer Vierfalt

Für \(n=4\) setze

\[
P^4(X,\mathbb Q)=\ker\bigl(L:H^4(X,\mathbb Q)\to H^6(X,\mathbb Q)\bigr).
\]

Hard Lefschetz macht \(L^2:H^2\to H^6\) zu einem Isomorphismus. Für eine Hodgeklasse \(\alpha\in H^4\) definieren wir

\[
\beta=(L^2)^{-1}(L\alpha),\qquad \alpha_0=\alpha-L\beta.
\]

Dann gilt \(L\alpha_0=0\). Außerdem hat \(\beta\) Typ \((1,1)\), und \(\alpha_0\) hat Typ \((2,2)\). Der Anteil \(L\beta\) ist ein Produkt rationaler Divisorklassen, also algebraisch.

Die Summe ist direkt: Wenn \(L\gamma\) primitiv ist, dann \(L^2\gamma=0\), woraus \(\gamma=0\) folgt. Somit

\[
H^4(X,\mathbb Q)=L H^2(X,\mathbb Q)\oplus P^4(X,\mathbb Q).
\]

Für eine gegebene Vierfalt bleibt exakt die Frage:

\[
P^4(X,\mathbb Q)\cap H^{2,2}(X)
\stackrel{?}{\subseteq}
\operatorname{im}(\operatorname{cl}).
\]

Die Zerlegung selbst liefert keinen algebraischen Zyklus für \(\alpha_0\).

### 3.3 Weshalb die unmittelbare Induktion über einen Hyperschnitt nicht genügt

Für einen glatten sehr amplen Hyperschnitt \(i:Y\hookrightarrow X\) ist \(Y\) dreidimensional. Weak Lefschetz liefert \(H^2(X,\mathbb Q)\cong H^2(Y,\mathbb Q)\), und die Projektionsformel gibt

\[
i_*i^*(\beta)=h\smile\beta.
\]

Daher ist

\[
\operatorname{im}(i_*:H^2(Y,\mathbb Q)\to H^4(X,\mathbb Q))
=hH^2(X,\mathbb Q).
\]

Die direkte Induktion durch diesen fest gewählten glatten Hyperschnitt erreicht also genau den bereits behandelten Summanden. Sie liefert keine nichtverschwindende primitive Klasse.

Diese Aussage betrifft den fest gewählten Polarisationsstrahl. Sie behauptet nicht, dass andere Polarisationen, singuläre Hyperschnitte oder aufwendigere Korrespondenzen generell nutzlos wären.

### 3.4 Ein vollständig expliziter Kontrollfall

Für \(X=\mathbb P^2\times\mathbb P^2\) gilt

\[
H^*(X,\mathbb Q)=\mathbb Q[a,b]/(a^3,b^3).
\]

Mit \(h=a+b\) ist

\[
\alpha_0=a^2-ab+b^2\ne0,\qquad h\alpha_0=a^3+b^3=0.
\]

Zugleich liegt \(\alpha_0\) nicht in \(hH^2\): Ein Produkt

\[
h(ua+vb)=u a^2+(u+v)ab+v b^2
\]

könnte nur bei \(u=v=1\) die äußeren Koeffizienten von \(\alpha_0\) treffen; der mittlere Koeffizient wäre dann \(2\) statt \(-1\).

Die Klasse ist dennoch ausdrücklich algebraisch:

\[
\alpha_0=
[\{\mathrm{pt}\}\times\mathbb P^2]
-[\mathbb P^1\times\mathbb P^1]
+[\mathbb P^2\times\{\mathrm{pt}\}].
\]

Dies widerlegt die vereinfachte Behauptung, alle Hodgeklassen müssten im Bild des einen Hyperschnitts liegen. Es widerlegt nicht die Hodge-Vermutung. Auch diese lineare Rechnung wurde im Programm exakt überprüft.

## 4. Gegenbeispielprüfung

### 4.1 Ein bekanntes integrales Gegenbeispiel

Betrachte eine sehr allgemeine glatte Hyperfläche \(Y\subset\mathbb P^4_{\mathbb C}\) vom Grad \(125\). Mit \(h=c_1(\mathcal O_Y(1))\) gilt

\[
H^4(Y,\mathbb Z)=\mathbb Z\alpha,\qquad
\int_Y\alpha\smile h=1,\qquad h^2=125\alpha.
\]

Kollárs Satz besagt hier, dass jede algebraische Kurve einen durch \(5\) teilbaren Grad besitzt [6, Theorem 14]. Somit ist \(\alpha\) keine ganzzahlige Linearkombination von Kurvenklassen: Eine solche Kombination hätte durch \(5\) teilbaren Grad, \(\alpha\) aber Grad \(1\).

Gleichzeitig gilt

\[
\alpha=\frac1{125}h^2.
\]

Die Klasse ist also rational algebraisch. Dieses wirkliche integrale Gegenbeispiel bestätigt für dieselbe Klasse die rationale Aussage.

„Sehr allgemein“ bedeutet hier außerhalb einer bestimmten abzählbaren Vereinigung echter Zariski-abgeschlossener Teilmengen des Parameterraums. Der Satz darf nicht auf ein beliebig hingeschriebenes Polynom übertragen werden.

### 4.2 Was ein rationales Gegenbeispiel leisten müsste

Sei \(B\) die Gruppe der integralen Hodgeklassen und \(A\subseteq B\) die Untergruppe der ganzzahligen algebraischen Zyklusklassen. Dann gilt

\[
\mathrm{HC}_{\mathbb Q}(X,p)
\iff(B/A)\otimes_{\mathbb Z}\mathbb Q=0
\iff B/A\text{ ist Torsion}.
\]

Begründung: Rationale Koeffizienten lassen sich durch einen gemeinsamen Nenner beseitigen. Falls die Gleichheit zunächst nur nach Rationalisierung gilt, beseitigt ein weiterer Faktor auch den verbleibenden Torsionsunterschied.

Ein rationales Gegenbeispiel benötigt damit eine Klasse \(\beta\), für die

\[
\forall m\ge1:\quad m\beta\notin A.
\]

Die Klasse muss im Quotienten \(B/A\) unendliche Ordnung haben. Eine nichtalgebraische Klasse unendlicher Ordnung in der Kohomologie selbst genügt nicht.

Im Grad-125-Beispiel gilt

\[
125\mathbb Z\alpha\subseteq A\subseteq5\mathbb Z\alpha.
\]

Der Quotient ist nicht null, aber endlich. Daraus darf insbesondere nicht die Gleichheit \(A=5\mathbb Z\alpha\) abgeleitet werden.

### 4.3 Ein geprüfter Verstärkungsversuch

Angenommen, für ein festes \(X\) könnte ein fester ganzzahliger Funktional \(\lambda:B\to\mathbb Z\) zeigen, dass \(\lambda(A)\) durch unendlich viele verschiedene Primzahlen teilbar ist. Dann wäre \(\lambda(A)=0\). Eine Klasse mit \(\lambda(\beta)\ne0\) wäre ein rationales Gegenbeispiel.

Die Kollár-Konstruktion erreicht dies nicht: Bei festem Grad \(d\) gilt bereits \(d\alpha=h^2\in A\). Mit \(\lambda(\alpha)=1\) müssen alle obstruierenden Primzahlen \(d\) teilen. Ein festes \(d\) hat nur endlich viele Primteiler.

Verschiedene Beispiele \(X_\ell\) für verschiedene Primzahlen lösen dieses Problem nicht. Die Quantoren \(\forall\ell\,\exists X_\ell\) dürfen nicht zu \(\exists X\,\forall\ell\) vertauscht werden.

## 5. KI, formale Prüfung und aktueller Forschungsstand

Für diese Untersuchung wurden parallele KI-Analysen von Beweiswegen, Gegenbeispielen und aktueller Literatur eingesetzt. Der endliche Fermat-Nachweis wurde anschließend tatsächlich ausgeführt und separat auf seinen mathematischen Beweisschluss geprüft.

Es wurden keine Lean-Builds ausgeführt. Die mitgelieferten Programme prüfen die Arithmetik des Zertifikats. Die verwendeten Sätze über Hodge-Typen, Schnittzahlen, Griffiths-Residuen und Lefschetz bleiben mathematische Eingangsresultate.

Aktuelle Primärquellen dokumentieren weitergehende KI-Arbeit: OpenAI beschreibt eine Lean-Formalisierung der rationalen Hodge-Vermutung für CM-abelsche Varietäten in allen Dimensionen und Kodimensionen [7]. Van Hoften und Sempliner legen eine eigene Beweisvariante mit ausdrücklich dokumentierter ChatGPT-Unterstützung vor [8]. Die zusätzliche CM-Voraussetzung begrenzt diese Resultate auf eine besondere Familie.

Ein anderer KI-Beweisanspruch für Produkte von K3-Flächen wurde am 6. Oktober 2026 wegen eines Vorzeichenfehlers zurückgezogen [9]. Das ist ein Rückzug eines Arguments, kein Gegenbeweis zur zugrunde liegenden Vermutung.

Ein formaler Beweis muss außerdem die tatsächlich gemeinte Aussage formalisieren. Das gesonderte Repository LeanMillenniumPrizeProblems markiert seine eigene Hodge-Formulierung als unvollständig [10]. Dieser Befund ist nicht mit der CM-Formalisierung in [7] gleichzusetzen.

## 6. Reproduzierbarkeit

Die Datei hodge_pruefung.py benötigt nur Python 3 mit Standardbibliothek. Ein normaler Aufruf erzeugt hodge_zertifikat.json erneut. Die Datei enthält die 21 Ebenen, die gesamte ganzzahlige Schnittmatrix, die exakte Determinante und die ausdrücklich nicht formalisierten geometrischen Voraussetzungen.

Die berechneten Kennzahlen sind:

| Größe | Ergebnis |
|---|---:|
| konstruierte Ebenen | 405 |
| Rang der vollen Schnittmatrix modulo 101 | 21 |
| Größe der ausgewählten Schnittmatrix | 21 × 21 |
| exakte Determinante | 27 |
| primitive Hodge-Dimension \(h^{2,2}_{\mathrm{prim}}\) | 20 |
| gesamte Hodge-Dimension \(h^{2,2}\) | 21 |
| zusätzliche Incidenzprüfungen im Zertifikat | 441 |
| allgemeine Hodge-Vermutung bewiesen | nein |

Die Rechnungen sind ein Beweiszertifikat für den angegebenen bekannten Spezialfall. Sie geben weder einen allgemeinen Fortschrittsprozentsatz noch eine Erfolgsgarantie für weitere Beweissuche.

## Quellen

1. [Clay Mathematics Institute: Hodge Conjecture](https://www.claymath.org/millennium/hodge-conjecture/) — aktueller Status.

3. [Song Yang und Xun Yu: On lattice polarizable cubic fourfolds](https://cam.tju.edu.cn/research/downAchiev.php?id=706) — Lemma 6.2, Proposition 6.3.
4. [Christian Schnell: Complex Manifolds, Class 19](https://www.math.stonybrook.edu/~cschnell/mat545/class19.pdf) — Griffiths-Formel (19.9).
5. [Chao Li, Notizen zur Vorlesung von Carl Mautner: Perverse sheaves in representation theory](https://www.math.columbia.edu/~chaoli/docs/PerverseSheaves.html) — Lefschetz, Zerlegung, Gysin.
6. [Claire Voisin: Some aspects of the Hodge conjecture](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/takagifinal.pdf) — §2.2, Theorem 14.
7. [OpenAI: Umfang der CM-Hodge-Formalisierung](https://github.com/openai/math/blob/main/lean/docs/032.md).
8. [Pol van Hoften und Jack Sempliner: The Hodge Conjecture for CM abelian varieties](https://hexagonmath.org/2610.00259).
9. [OpenAI: Rückzugsmitteilung zu Produkten von K3-Flächen](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-products-of-K3-surfaces-October-4-2026/README.md).
10. [LeanMillenniumPrizeProblems: Status der Formulierungen](https://github.com/lean-dojo/LeanMillenniumPrizeProblems).

Alle verlinkten Quellen wurden am 4. Dezember 2026 abgerufen. Aktuelle Manuskript- und Repository-Angaben sind hier als Angaben ihrer Autor*innen wiedergegeben; ein vollständiges unabhängiges Audit dieser externen Beweise wurde nicht durchgeführt.

## Anhang: das vollständige endliche Zertifikat

Jede Zeile bezeichnet eine Ebene durch drei Gleichungen. In der Schreibweise (a,b,k) lautet die Gleichung x_a + omega^k x_b = 0. Die Matrixreihenfolge entspricht der Tabellennummerierung.

| Ebene | Drei Gleichungstripel |
|---|---|
| 1 | (0,1,0), (2,3,0), (4,5,0) |
| 2 | (0,1,0), (2,3,0), (4,5,1) |
| 3 | (0,1,0), (2,3,0), (4,5,2) |
| 4 | (0,1,0), (2,3,1), (4,5,0) |
| 5 | (0,1,0), (2,3,1), (4,5,1) |
| 6 | (0,1,1), (2,3,0), (4,5,0) |
| 7 | (0,1,1), (2,3,0), (4,5,1) |
| 8 | (0,1,1), (2,3,1), (4,5,0) |
| 9 | (0,1,1), (2,3,1), (4,5,1) |
| 10 | (0,1,0), (2,4,0), (3,5,0) |
| 11 | (0,1,0), (2,4,0), (3,5,1) |
| 12 | (0,1,1), (2,4,0), (3,5,0) |
| 13 | (0,1,1), (2,4,0), (3,5,1) |
| 14 | (0,2,0), (1,3,0), (4,5,0) |
| 15 | (0,2,0), (1,3,0), (4,5,1) |
| 16 | (0,2,0), (1,3,1), (4,5,0) |
| 17 | (0,2,0), (1,3,1), (4,5,1) |
| 18 | (0,2,0), (1,4,0), (3,5,0) |
| 19 | (0,2,0), (1,4,0), (3,5,1) |
| 20 | (0,3,0), (1,4,0), (2,5,0) |
| 21 | (0,3,0), (1,4,0), (2,5,1) |

Die folgende ganzzahlige Matrix hat die exakt berechnete Determinante 27:

```text
 3 -1 -1 -1  1 -1  1  1  0 -1  1  1  0 -1  1  1  0  1  0  1  0
-1  3 -1  1 -1  1 -1  0  1  1 -1  0  1  1 -1  0  1  0  1  0  1
-1 -1  3  1  1  1  1  0  0  1  1  0  0  1  1  0  0  0  0  0  0
-1  1  1  3 -1  1  0 -1  1  1  1  0  0  1  0 -1  1  0  0  0  1
 1 -1  1 -1  3  0  1  1 -1 -1  1  1  0  0  1  1 -1  1  0  0  0
-1  1  1  1  0  3 -1 -1  1  1  0 -1  1  1  0  1  0  0  1  0  1
 1 -1  1  0  1 -1  3  1 -1  0  1  1 -1  0  1  0  1  0  0  0  0
 1  0  0 -1  1 -1  1  3 -1  0  0  1  1 -1  1  1  0  1  0  0  0
 0  1  0  1 -1  1 -1 -1  3  1  0 -1  1  1 -1  0  1  0  1  1  0
-1  1  1  1 -1  1  0  0  1  3 -1 -1  1  1  0  0  1 -1  1  1  0
 1 -1  1  1  1  0  1  0  0 -1  3  1 -1  0  1  0  0  1 -1  0  1
 1  0  0  0  1 -1  1  1 -1 -1  1  3 -1  0  1  0  0  1  0  0  0
 0  1  0  0  0  1 -1  1  1  1 -1 -1  3  0  0  1  0  0  1  1  0
-1  1  1  1  0  1  0 -1  1  1  0  0  0  3 -1 -1  1 -1  1  1  0
 1 -1  1  0  1  0  1  1 -1  0  1  1  0 -1  3  1 -1  1 -1  0  1
 1  0  0 -1  1  1  0  1  0  0  0  0  1 -1  1  3 -1  1  1  0  0
 0  1  0  1 -1  0  1  0  1  1  0  0  0  1 -1 -1  3 -1  1  1  0
 1  0  0  0  1  0  0  1  0 -1  1  1  0 -1  1  1 -1  3 -1 -1  1
 0  1  0  0  0  1  0  0  1  1 -1  0  1  1 -1  1  1 -1  3  1 -1
 1  0  0  0  0  0  0  0  1  1  0  0  1  1  0  0  1 -1  1  3 -1
 0  1  0  1  0  1  0  0  0  0  1  0  0  0  1  0  0  1 -1 -1  3
```

Der Quellcode erzeugt diese Daten aus den Ebenengleichungen neu und verifiziert die Determinante mit zwei unterschiedlichen exakten Eliminationsverfahren.
