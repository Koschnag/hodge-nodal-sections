# R18 — Literaturabgleich und ein exaktes nächstes Hodgeproblem

**Stand: 5. Dezember 2026.**

**Ergebnis:** Die bisherige Untersuchung ist jetzt an konkrete ältere Forschung angeschlossen. Drei besondere Parameter waren bereits aus Ramanujan- und Asai-Rechnungen bekannt. Für einen davon, \(\psi=5/3\), haben wir den in unserer rationalen Betti-Basis rekonstruierten Kandidaten durch eine ausgeschriebene Barnes-Fortsetzung exakt auf zwei bestimmte Reihenidentitäten zurückgeführt. Eine stärkere alte Vermutung würde diese beiden Identitäten implizieren; auch dieser bedingte Schluss ist nun hergeleitet. Die besonderen Identitäten selbst sind weiterhin unbewiesen. Es gibt keinen neuen nachgewiesenen Hodgepunkt, keinen algebraischen Flächenvertreter, kein Gegenbeispiel und keine Lösung der allgemeinen Hodgevermutung.

Dieser Bericht unterscheidet literaturbekannte Ergebnisse, in R18 nachvollzogene Beweise, numerische Evidenz und offene Ziele. Die hier ausgearbeiteten Anwendungen werden nicht als wissenschaftlich neue Sätze ausgegeben. Die ausgeschriebenen analytischen und geometrischen Beweise wurden intern unabhängig geprüft; sie sind nicht in einem Beweisassistenten formalisiert und nicht extern begutachtet.

## 1. Was der Literaturvergleich tatsächlich erspart

Wir untersuchen weiterhin die glatten Dwork-Sextiken

\[
X_\psi:\quad x_0^6+\cdots+x_5^6-6\psi x_0x_1x_2x_3x_4x_5=0
\subset\mathbf P^5,\qquad \psi^6\ne1.
\]

Der bisher offene Teil unserer Familienuntersuchung liegt im primitiven invarianten Rang-fünf-System \(V\) mit Hodgezahlen \((1,1,1,1,1)\). Die früheren Reduktionen und ihre Quellen bleiben im vollständigen R17-Archiv erhalten. Selbst eine vollständige Entscheidung für diese Familie wäre ein Spezialfall der allgemeinen rationalen Hodgevermutung.

Die Quellen liefern jetzt eine klare Arbeitsteilung:

| Quelle | Bereits vorhandenes Ergebnis | Entscheidung für die Fortsetzung |
|---|---|---|
| Movasati, Autorenfassung 2020, §7.4 | Zwei rationale Wronskianquotienten als Suchproblem für isolierte Hodgezyklen genau dieser Vierfaltigkeit | Das Grundprinzip der bisherigen Periodenkurve nicht als neue Idee behandeln |
| Almkvist–Guillera, 2012, §2–3 und Anhang 1 | Drei spezielle Sextikparameter, numerisch rationale Invarianten und eine stärkere verschobene Reihenvermutung | Diese Parameter und Formeln übernehmen; keine erneute ungerichtete Parametersuche |
| Dembélé–Panchishkin–Voight–Zudilin, 2020/2022, Vermutung 5.1 | Präzise vermutete Tate-plus-Asai-Faktorisierungen für dieselben Parameter | Als arithmetischen Vergleich verwenden; keinen bewiesenen motivischen oder Betti-Split daraus machen |
| Patrikis, 2014/2016, Satz 1.4 und Beispiel 3.5 | Motivische Spin-Lifts ausdrücklich für die Dwork-Sextik, nach Erweiterungen in der Kategorie motivierter Motive | Die bloße Existenz einer Spinhebung nicht erneut als offene Hauptaufgabe verfolgen |
| Bogner–Reiter sowie Doran–Malmendier | Bekannter Rang-vier-Operator und geometrische Konstruktionen | Den konkreten Operator übernehmen, seine Normierung prüfen und die Frage algebraischer Korrespondenzen getrennt halten |

Primärquellen: [Movasati](https://w3.impa.br/~hossein/myarticles/ModularFormsBeyond.pdf), [Almkvist–Guillera](https://arxiv.org/pdf/1009.5202), [DPVZ](https://jvoight.github.io/articles/hgm-asai-061920.pdf), [Patrikis](https://arxiv.org/pdf/1407.1942), [Bogner–Reiter](https://arxiv.org/pdf/1105.1136), [Doran–Malmendier](https://arxiv.org/pdf/1503.07500).

Die ausführliche Quellenentscheidung steht in `r18_literatur_entscheidungen.md`; allgemeine vermeintliche Abkürzungen behandelt `r18_globale_abkuerzungen.md`.

## 2. Drei bekannte Parameter, jetzt in unserer festen Markierung

### 2.1 Die drei Parameterkoordinaten

Die Umrechnung lautet

\[
z=\psi^{-6},\qquad \lambda=(6\psi)^{-6}=z/6^6.
\]

Die Reihe am unendlichen Punkt ist

\[
\sum_{n\ge0}\frac{(6n)!}{(n!)^6}\lambda^n
={}_5F_4\!\left(\frac16,\frac13,\frac12,\frac23,\frac56;
1,1,1,1;z\right).
\]

Die Literaturkoordinate \(z\), die faktorielle Koordinate \(\lambda\) und unser Familienparameter \(\psi\) dürfen deshalb nicht gleichgesetzt werden. DPVZ, Beispiel 3.15, behandelt ausdrücklich diese Sextik und diesen Wechsel.

In der bisherigen rationalen Basis \((\alpha,\beta_0,\beta_1,\beta_2,\beta_3)\) ergeben sich folgende Kandidaten. Ihre Koordinaten hängen vom angegebenen Transportweg ab.

| DPVZ-Zeile | Gewählte Faser und Weg | \(\lambda\) | Primitiver Koordinatenvektor \(v\) | Exakte Norm \(Q(v,v)\) |
|---|---|---|---|---:|
| 11 | \(\psi=\frac43e^{i\pi/6}\), radial von 0 | \(-8^{-6}\) | \((23,5,7,-2,2)\) | \(579/2\) |
| 12 | \(\psi=5/3\), oberhalb von \(\psi=1\) fortgesetzt | \(10^{-6}\) | \((157,28,20,-7,10)\) | \(1824\) |
| 13 | \(\psi=4i\sqrt5\), auf der imaginären Achse | \(-2880^{-3}\) | \((109,7,-9,-9,7)\) | \(1075/18\) |

„Primitiv“ bedeutet hier größter gemeinsamer Teiler der fünf Koordinaten gleich eins. Das Koordinatengitter ist weiterhin nicht als das gesättigte integrale Betti-Gitter identifiziert. Alle drei Fasern sind glatt und liegen außerhalb der in R15–R17 untersuchten offenen radialen Segmente \(\zeta_6^j(0,1)\). Die dortigen Normsperren gelten deshalb nicht für diese Punkte.

Die verwendete Gram-Matrix ist exakt

\[
Q=\frac1{18}
\begin{pmatrix}
3&-29&-29&-29&-29\\
-29&3&131&419&579\\
-29&131&3&131&419\\
-29&419&131&3&131\\
-29&579&419&131&3
\end{pmatrix}.
\]

Damit erhält man im R13-Cliffordmodell

\[
486Q(v_{11})=27^2\cdot193,\quad
486Q(v_{12})=216^2\cdot19,\quad
486Q(v_{13})=15^2\cdot129.
\]

Die Quadratklassen passen zu den reellen quadratischen Hilbert-Basisfeldern in den älteren Asai-Daten. **Falls** der jeweilige Vektor eine Hodgeklasse ist, liefert diese Rechnung die zugehörige quadratische Hodge-Endomorphismenstruktur des Spinsystems. Die Norm allein beweist diese Voraussetzung nicht.

### 2.2 Was tatsächlich numerisch gerechnet wurde

`r18_betti_kandidaten.py` wurde erfolgreich ausgeführt. Bei 80 und 120 Dezimalstellen rekonstruiert es dieselben drei rationalen Richtungen. Bei 120 Dezimalstellen ergaben sich in unserer Normierung:

| Zeile | Berechneter Betrag \(|W_v|\) | Berechneter Betrag \(|W'_v|\) |
|---|---:|---:|
| 11 | \(1.76\cdot10^{-119}\) | \(7.23\cdot10^{-119}\) |
| 12 | \(2.34\cdot10^{-118}\) | \(3.56\cdot10^{-118}\) |
| 13 | \(3.37\cdot10^{-118}\) | \(2.27\cdot10^{-118}\) |

Für Zeile 12 wurde zusätzlich die ursprüngliche fünfte Differentialgleichung mit Taylorreihen entlang eines Weges oberhalb von \(\psi=1\) integriert. Bei 90 Dezimalstellen, Taylorgrad 180 und 21 Schritten ergeben sich ungefähr \(2.37\cdot10^{-88}\) und \(2.14\cdot10^{-88}\). Dieser Weg verwendet keine hypergeometrische Fortsetzung über den Schnitt.

Das sind Gleitkommarechnungen ohne zertifizierte Intervallumhüllung. Auch 120 passende Dezimalstellen beweisen kein exaktes Verschwinden. Die alten AG-Daten enthalten bereits ungefähr 50-stellige numerische Treffer für dieselben drei Parameter; der bloße Genauigkeitsgewinn ist kein neuer Existenzsatz. Unser zusätzlicher Nutzen liegt in der expliziten Betti-Markierung, dem unabhängigen Fortsetzungsverfahren und den exakten Normkontrollen. Der mathematische Audit dazu steht in `r18_betti_audit.md`.

## 3. Der genaue neue Anschluss: zwei Reihenidentitäten für \(\psi=5/3\)

### 3.1 Welche Bedingung eine Hodgeklasse erfüllen muss

Für einen festen rationalen, somit reellen Vektor \(v\) setze in unserer Normalisierung

\[
W_v(\psi)=Q(v,\omega_\psi)/c.
\]

Hier ist \(c\ne0\) die in R11 festgelegte konstante Normierung. Das Hodgefiltrationsstück \(F^3\) wird in diesem System von \(\omega_\psi\) und seiner Gauß–Manin-Ableitung aufgespannt. Daher gilt

\[
v\in H^{2,2}\quad\Longleftrightarrow\quad W_v(\psi)=W'_v(\psi)=0.
\]

Die Realitätsbedingung liefert zugleich die konjugierten Nullbedingungen. Man muss also beide komplexen Gleichungen exakt nachweisen.

### 3.2 Eine funktionale Identität mit kontrollierter rationaler Basis

Für \(x\) nahe null und \(0<6^6\lambda<1\) definiere

\[
G(x,\lambda)=\sum_{n\ge0}
\frac{\Gamma(6(n+x)+1)}{\Gamma(n+x+1)^6}\lambda^{n+x},
\qquad G_j(\lambda)=[x^j]G(x,\lambda),
\]

mit reellem \(\log\lambda\). \([x^j]\) bezeichnet einen Taylorkoeffizienten, nicht die ungeteilte \(j\)-te Ableitung. Die Reihe und die benötigten Ableitungen konvergieren lokal gleichmäßig. Setze

\[
R(\lambda)=3G_4(\lambda)-19\pi^2G_2(\lambda)+56\pi^4G_0(\lambda),
\qquad\theta=\lambda\frac{d}{d\lambda}.
\]

Für

\[
v=157\alpha+28\beta_0+20\beta_1-7\beta_2+10\beta_3
\]

ergibt der ausgeschriebene Barnesvergleich **funktional**, für alle reellen \(\psi>1\) auf unserem oberen Fortsetzungszweig,

\[
\boxed{W_v(\psi)=-\frac{i}{3\pi^2\psi}
R\big((6\psi)^{-6}\big).}
\tag{A}
\]

Die Ableitung ist entsprechend

\[
W'_v(\psi)=\frac{i}{3\pi^2\psi^2}(R+6\theta R).
\]

Damit ist der Hodgepunktnachweis für diesen konkreten rationalen Vektor **äquivalent** zu

\[
\boxed{R(10^{-6})=(\theta R)(10^{-6})=0.}
\tag{B}
\]

Dies ist eine exakte Reduktion der offenen Aufgabe, keine Lösung von (B).

### 3.3 Warum der Basisvergleich nicht nur numerisch ist

Die vollständige Rechnung steht in `r18_perioden_entscheidungen.md`, §§5.1–5.3. Ausgangspunkt sind die bei \(\psi=0\) normierten fünf hypergeometrischen Lösungen \(f_m=\psi^m+O(\psi^{m+6})\). In ihrer Barnesdarstellung haben die links liegenden Pole Ordnung fünf. Für den oberen Randwert gilt

\[
\log(-\psi^6)=6\log\psi-i\pi.
\]

Die Residuenrechnung, Gamma-Reflexion und Gamma-Multiplikation führen auf \(G(-\epsilon,\lambda)\) und den Faktor

\[
B(\epsilon)=
\frac{\Gamma(1+\epsilon)^6\Gamma(1-\epsilon)^6}
{\Gamma(1+6\epsilon)\Gamma(1-6\epsilon)}
=1-5\pi^2\epsilon^2+\frac{16}{3}\pi^4\epsilon^4+O(\epsilon^6).
\]

Setzt man die tatsächlichen markierten Koeffizienten von \(v\) ein, lauten die fünf verbleibenden Koeffizienten

\[
(-18i,\ 0,\ 114i\pi^2,\ 0,\ -336i\pi^4).
\]

Zusammen mit dem exakt berechneten Vorfaktor \(1/(18\pi^2\psi)\) ergibt sich (A). Die algebraischen Gamma- und Kotangensvereinfachungen werden in `r18_barnes_bruecke.py` separat geprüft. Der analytische Konturschluss benutzt die klassische [Barnesdarstellung DLMF 16.5.1](https://dlmf.nist.gov/16.5.E1); er ist im Beweistext begründet und nicht maschinenformalisiert.

Eine ergänzende Auswertung bei \(\psi=2\), wo \(W_v\ne0\), bestätigt Vorzeichen und Normierung numerisch. Sie ist eine Kontrolle der Herleitung, nicht deren Beweisgrundlage. Der unabhängige Gegenaudit steht in `r18_barnes_audit.md`.

## 4. Welche alte Vermutung die noch offene Lücke schließen würde

Almkvist–Guillera betrachten bereits eine stärkere Entwicklung einer verschobenen Reihe. Für ihre Sextikwerte \(k=8/3,j=160\) und

\[
P=\frac{36+504\theta+2128\theta^2}{375}
\]

lautet die betreffende Behauptung

\[
(PG)(x,10^{-6})\stackrel?=
\pi^{-2}-\frac43x^2+\frac{20}{3}\pi^2x^4+O(x^5).
\tag{C}
\]

Der konstante Term ist die vermutete Ramanujan-Auswertung

\[
\sum_{n\ge0}\frac{(6n)!}{(n!)^6}
(532n^2+126n+9)10^{-6n}
\stackrel?=\frac{375}{4\pi^2}.
\]

Der Faktor 4 im Nenner ist erforderlich. Die vier weiteren Koeffizienten von (C) sind zusätzliche Aussagen. Die gezielte Recherche hat keinen übernehmbaren Beweis gerade dieser Entwicklung ergeben; das ist keine erschöpfende Negativbibliographie. [AG, §2 und Tabelle 3](https://arxiv.org/pdf/1009.5202) formuliert den Ansatz als Vermutung; auch [Guilleras Autorenseite](https://anamat.unizar.es/jguillera/samples.html), Abschnitt 2010, bezeichnet die einzelne Formel als vermutet.

### Der bedingte Schluss (C) ⇒ (B) ist nun ausgeschrieben

Für \(\mathbf G=(G_0,\ldots,G_4)^t\) ist die konstante symmetrische Form

\[
J=\begin{pmatrix}
\frac{16}{3}\pi^4&0&-5\pi^2&0&1\\
0&5\pi^2&0&-1&0\\
-5\pi^2&0&1&0&0\\
0&-1&0&0&0\\
1&0&0&0&0
\end{pmatrix}.
\]

Die Wronskiandarstellung durch den überprüften Rang-vier-Operator und die Plückerrelation liefern

\[
\mathbf G^tJ\mathbf G=(\theta\mathbf G)^tJ(\theta\mathbf G)=0.
\]

Differenzieren dieser funktionalen Identitäten ergibt die benötigten orthogonalen Paarungen mit \(\mathbf G,\theta\mathbf G,\theta^2\mathbf G\). Deshalb sind \(\mathbf G\) und \(\theta\mathbf G\) beide orthogonal zu \(P\mathbf G\). Die Behauptung (C) setzt am einzelnen Punkt

\[
P\mathbf G=\eta=(\pi^{-2},0,-4/3,0,(20/3)\pi^2)^t.
\]

Da

\[
J\eta=((56/3)\pi^2,0,-19/3,0,\pi^{-2})^t,
\]

folgt genau \(R=\theta R=0\). Die besondere Gleichung (C) wird hierbei **nicht** nach \(\lambda\) differenziert; sie ist nur am einen Punkt vorausgesetzt. Das vermeidet einen möglichen Zirkelschluss. Der volle Beweis und der Gamma-Basiswechsel stehen in `r18_perioden_entscheidungen.md`, §§6.1–6.2.

Damit ist geklärt, was übernommen werden könnte: Ein Beweis der ganzen Entwicklung (C) würde den konkreten Hodgepunkt liefern. Ein isolierter Beweis nur des konstanten Terms liefert den hier verwendeten Eingang nicht. Selbst der Hodgepunktnachweis würde anschließend noch keinen algebraischen Zyklus produzieren.

## 5. Konkrete Fehlerkontrolle am bekannten Rang-vier-Operator

Mit \(\theta=z\partial_z\) lautet der passende Operator

\[
\begin{aligned}
L_4={}&\theta^4-z\left(2\theta^4+4\theta^3+
\frac{337}{72}\theta^2+\frac{193}{72}\theta+\frac{755}{1296}\right)\\
&+z^2(\theta+3/4)(\theta+5/4)(\theta+11/12)(\theta+13/12).
\end{aligned}
\]

Für beliebige lokale Lösungen \(y,u\) gilt

\[
L_5\left((1-z)^{3/2}(y\theta u-u\theta y)\right)=0,
\qquad L_5=\theta^5-z\prod_{j=1}^5(\theta+j/6).
\]

In der gelesenen [Doran–Malmendier-Fassung](https://arxiv.org/pdf/1503.07500), Formeln (3.21) und (8.26), ergibt das abgedruckte Vorzeichen des Terms \(p^2q^2\) dagegen \(757/1296\). Für diese Spezialisierung muss der Wert \(755/1296\) sein. Dies wird unabhängig bestätigt durch [Bogner–Reiter, Satz 6.2](https://arxiv.org/pdf/1105.1136), den AG-Maplecode und die vollständige Operatorrechnung.

`r18_yy_operator.py` prüft alle sechs Koeffizienten des äußeren Systems als rationale Funktionen; sämtliche Reste sind identisch null. Der Bildrang ist fünf. Ein unabhängig bestimmter \(5\times5\)-Minor bei \(z=2\) hat Determinante 4. Bereits der erste Frobeniuskoeffizient unterscheidet den richtigen Wert \(491/324\) vom mit der abgedruckten Konstante erhaltenen \(490/324\). Details stehen in `r18_yy_audit.md`.

Diese lokale Formelkorrektur ist kein Urteil über die übrigen Sätze der Arbeiten. Die bewiesene Differentialmodul-Identität liefert außerdem nicht automatisch einen Vergleich rationaler Betti-Gitter oder eine algebraische Korrespondenz.

## 6. Zwei begrenzte geometrische Ansätze vollständig ausgeschlossen

Die Beweise stehen in `r18_zyklen_entscheidungen.md`; `r18_zyklen_audit.md` bestätigt sie unter ihren angegebenen Voraussetzungen.

### 6.1 Glatte Quadriken mit zerfallenden Koordinatenschnitten

Es gibt keine glatte Quadrikfläche \(Q\subset X_\psi\), wenn jede nichtnull eingeschränkte Koordinate auf \(Q\simeq\mathbf P^1\times\mathbf P^1\) als

\[
x_i|_Q=c_i a_i(s)b_i(t)
\]

zerfällt. Geometrisch heißt dies, dass die betreffenden Koordinatenhyperflächen im Spannraum Tangentialebenen der Quadrik sind. Der Ausschluss gilt für alle endlichen \(\psi\).

Der Beweis benötigt keinen endlichen Parameterscan: Die sechsten Potenzen der höchstens sechs verschiedenen linearen Formen sind unabhängig. Entwickelt man das Produkt der sechs Formen in diesen sechsten Potenzen, müssen bei mindestens zwei Richtungen mindestens vier Koeffizienten aktiv sein. Die Fälle mit zwei und drei aktiven Koeffizienten scheitern an den nichtnull Determinanten

\[
-[12]^{12},\qquad2[12]^6[13]^6[23]^6.
\]

Für die beiden Regelscharen der Quadrik verlangt die resultierende äußere Produktmatrix deshalb mindestens \(4\cdot4=16\) nichtnull Einträge. Die sechs Koordinaten können höchstens sechs Zellen besetzen. Nullkoordinaten und \(\psi=0\) sind separat behandelt: Dann erlauben die nötigen Auslöschungen höchstens drei verschiedene Produktformen, während eine eingebettete glatte Quadrik Spannraumdimension vier benötigt.

Dies erfasst ausdrücklich nicht allgemeine Quadriken mit irreduziblen Koordinatenschnitten und nicht Quadrikkegel.

### 6.2 Monomiale Bilder ganzer Tori in den festen Dworkkoordinaten

Für \(\psi\ne0\) kann die Abschließung eines Bildes

\[
t\longmapsto[c_0t^{a_0}:\cdots:c_5t^{a_5}]
\]

eines ganzen algebraischen Torus innerhalb \(X_\psi\) höchstens Dimension eins haben.

Bei sechs nichtnull Koordinaten muss der Exponent des Produktterms mit einem Exponenten \(6b_s\) der linken Seite übereinstimmen. Jede andere Exponentengruppe benötigt mindestens zwei Koordinaten für eine Auslöschung. Es bleiben höchstens drei Gruppen. Die nichttriviale affine Relation \(\sum m_jb_j=6b_s\) senkt ihre affine Spannweite auf höchstens eins. Bei Nullkoordinaten bleiben höchstens zwei Gruppen. Das schließt Flächen dieses Ansatzes universell aus.

Der Satz betrifft die festen Dworkkoordinaten. Er schließt weder beliebige projektive Transformationen torischer Flächen noch monomiale Abbildungen von Quellen aus, deren Koordinaten selbst zusätzliche Gleichungen erfüllen.

### 6.3 Ein genauer Erfolgstest für eine künftige Fläche

Für eine tatsächlich konstruierte algebraische Fläche \(S\subset X_\psi\) vom Grad \(d\), \(h=c_1(\mathcal O_X(1))\) und die effektive Diagonalgruppe \(|G|=1296\), setze

\[
v_S=e_G[S]-\frac d6h^2,\qquad e_G=\frac1{1296}\sum_{g\in G}g^*.
\]

Dann gilt

\[
Q(v_S,v_S)=\frac1{1296}\sum_{g\in G}[S]\cdot g^*[S]-\frac{d^2}{6}.
\]

Die positive Definitheit auf primitiven reellen \((2,2)\)-Klassen ergibt den exakten Test

\[
v_S\ne0\quad\Longleftrightarrow\quad
\sum_{g\in G}[S]\cdot g^*[S]>216d^2.
\]

Gemeint sind wirkliche Schnittprodukte mit Multiplizitäten. Die Aussage setzt eine bereits algebraische Fläche voraus. Sie verwandelt die positive Norm eines numerischen Kandidaten nicht in einen Hodgebeweis.

## 7. Welche vermeintlichen Abkürzungen weiterhin nicht tragen

**Lineare Frobeniusfaktoren:** Im ungeraden orthogonalen Rang fünf besitzt jedes normierte Frobeniuselement bereits strukturell den Eigenwert seiner Determinante. Ein linearer Eulerfaktor beweist daher keine gemeinsame Tate-Linie. Auch für alle Gruppenelemente einzeln vorhandene Eigenvektoren müssen keinen gemeinsamen Fixvektor besitzen. Ein zusätzlicher Asai-Faktor bleibt eine wesentlich stärkere, hier vermutete Struktur.

**Spin und abelsche Varietäten:** Patrikis liefert motivierte Realisierungen; daraus folgt keine explizite algebraische Korrespondenz für unseren Kandidaten. [Markmans Satz über abelsche Vierfalten](https://arxiv.org/abs/2502.03415) erledigt die Dwork-Vierfaltigkeit nicht ohne einen geeigneten Transfer. Die Hodgezahlen \((1,1,1,1,1)\) allein schließen abelschen Motivursprung übrigens nicht aus: \(\operatorname{Sym}^4H^1(E)\) hat dasselbe Profil. Der Ausschluss einer solchen Identifikation der ganzen Familie benutzt ihre tatsächliche Monodromie, nicht allein die Hodgezahlen.

**Normalfunktionen und Flux-Vakua:** [Kerr, Satz 4.11(ii)](https://arxiv.org/pdf/2602.04128) setzt die entsprechende Hodgeklasse und zusätzliche Algebraizitätshypothesen voraus. Die Richtung lässt sich nicht umkehren. Die Selbstdualitätsbedingung \(DW=0\) in der [Flux-Literatur](https://arxiv.org/abs/2610.27077) erlaubt zusätzlich Komponenten vom Typ \((4,0)\) und \((0,4)\); für unsere reine \((2,2)\)-Klasse ist auch \(W=0\) erforderlich.

**Allgemeine Hodgeorte:** Die genauen Voraussetzungen neuer Sätze von [Klingler–Tayou](https://www2.mathematik.hu-berlin.de/~klingleb/papiers/ZP.pdf) liefern keine pauschale Rationalitäts- oder Algebraizitätsentscheidung für diese über \(\mathbf Q\) definierte Familie. Die [Voisin-Übersicht 2026](https://terrytao.wordpress.com/2026/09/12/the-status-of-the-hodge-conjecture/) erklärt zugleich, warum Felddefinitions- und Deformationsfragen weiterhin echte Hindernisse sind. Einzelheiten und Hypothesen sind in `r18_globale_abkuerzungen.md` dokumentiert.

Die geometrischen Ausschlüsse sind insbesondere kein Gegenbeispiel. Dafür müsste eine nachgewiesene rationale Hodgeklasse außerhalb des gesamten rationalen Zyklusklassenbildes liegen. Das Scheitern von zwei Flächenansätzen reicht nicht aus.

## 8. Tatsächlicher Prüfstand und nächste priorisierte Arbeit

Der gemeinsame Lauf `hodge_r18_pruefung.py` hat die drei Programme für Operator, Barneskoeffizienten und Geometrie erneut ausgeführt: alle mit **Exitcode 0**. Die Normen der drei Betti-Vektoren wurden zusätzlich mit rationaler Standardbibliotheksarithmetik nachgerechnet. Das Manifest und die tatsächlichen Ausgaben liegen in `hodge_r18_prueflauf.json` und `r18_logs/`.

Der schon erfolgreich ausgeführte 80/120-stellige Betti-Lauf wurde im Abschlusslauf nicht unnötig wiederholt. Sein Ergebnis, seine Originalausgabe und sein unabhängiger Audit sind beigefügt. Mit `python hodge_r18_pruefung.py --numeric` kann auch dieser Teil erneut ausgeführt werden. Die exakten Identitätsprüfungen, ausgeschriebenen allgemeinen Beweise und numerischen Spezialwerttests sind im Manifest getrennt ausgewiesen.

| Frage | Stand nach R18 |
|---|---|
| Sind die drei Parameter bereits bekannt? | Ja; ältere Perioden- und Asai-Literatur |
| Sind unsere konkreten Vektoren und Normen nachvollziehbar? | Ja; feste Wege, zwei Präzisionen, exakte Normrechnung |
| Ist die Barnesidentität (A) hergeleitet? | Ja; ausgeschriebener analytischer Beweis, exakte Koeffizientenprüfung und unabhängiger Audit |
| Ist die Implikation (C) ⇒ (B) hergeleitet? | Ja; Polarisationsidentitäten und vollständiger Basisvergleich |
| Ist (B) oder (C) bewiesen? | Nein |
| Ist ein algebraischer Flächenvertreter gefunden? | Nein |
| Ist die allgemeine Hodgevermutung oder ein Gegenbeispiel bewiesen? | Nein |

Die nächste Runde soll daher zuerst prüfen, ob eine bekannte Transformation, eine geeignete modulare Spezialwertformel oder ein exakter Auswertungsmechanismus (B) beziehungsweise die ganze Entwicklung (C) beweisen kann. Ein bloßer erneuter PSLQ-Treffer genügt nicht. Parallel ist eine wirklich spezielle algebraische Fläche auf \(X_{5/3}\) mit nachgewiesen nichtnull primitiver \(G\)-Projektion sinnvoll; die hier ausgeschlossenen Klassen brauchen nicht erneut durchsucht zu werden.

**Der erreichte Fortschritt ist eine genauere und überprüfbare Aufgabenstellung:** Die bisherige Suche ist an bekannte schwierige Spezialwertprobleme angeschlossen, der markierte Basisvergleich ist geschlossen und mehrere unbrauchbare Abkürzungen sind ausgeschlossen. Eine messbare Nähe zur allgemeinen Lösung lässt sich daraus nicht ableiten.
