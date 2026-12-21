# R17 — Kritische Einordnung gegenüber der Literatur

**Stand: 5. Dezember 2026.** Diese Notiz vergleicht den internen Forschungsstand R14–R16 mit tatsächlich nachgelesenen Primärquellen. Ein nicht gefundener Vorgänger ist kein Neuheitsnachweis. Ein neuer interner Beweis oder eine neue Rechnung ist nicht automatisch ein neues Forschungsresultat.

## 1. Antwort auf die beiden Fragen

**Kamen andere bereits so weit? Ja.** Die tragenden allgemeinen Sätze unserer Reduktion sind publizierte Mathematik. Für einzelne Spezialfasern, insbesondere die Fermat-Sextik, gibt es bereits wesentlich vollständigere explizite Zyklusbeschreibungen als die hier verwendete eine invariante Ausgangsklasse. Auch hypergeometrische Perioden, Monodromie und arithmetische Suchverfahren für die Spiegel-Sextik sind etablierte Forschung.

**Sind wir auf einem guten Weg? Als überprüfbares Teilprojekt ja; als nachgewiesener Weg zu einer allgemeinen Lösung bisher nicht.** Der Wert der Arbeit besteht in nachvollziehbaren Spezialrechnungen, dem Erkennen und Schließen konkreter Lücken und der Auswahl eines klar abgegrenzten offenen Restes. Bis R16 wurde jedoch keine neue invariante rationale Hodgeklasse außerhalb Fermat exakt gefunden, kein neuer algebraischer Vertreter einer solchen Klasse konstruiert und keine Nichtalgebraizität einer konkreten rationalen Hodgeklasse bewiesen. Diese drei fehlenden Aussagen lassen sich nicht durch die Anzahl erledigter Nebenfragen ersetzen.

Die aktuelle Clay-Seite führt die allgemeine rationale Hodge-Vermutung weiterhin unter „Unsolved“. Das ist die maßgebliche öffentliche Statuseinordnung, nicht eine Schlussfolgerung aus unserer Suche. [1]

## 2. Ergebnis-für-Ergebnis-Vergleich

| Interner Befund | Literaturstatus | Angemessene Einordnung |
|---|---|---|
| Motivische Reduktion der Dwork-Sextik auf den invarianten Rang fünf | Chatzistamatiou, Theorem 2.3 und Proposition 1.2, publiziert 2009 | Anwendung eines bekannten stärkeren Satzes |
| Volle orthogonale Monodromie des invarianten Systems | Katz, Theorem 8.6, ausdrücklich auf der ursprünglichen und der deszendierten Basis | Bekannter Satz; eigene Matrixprüfungen sind Kontrollen |
| Sehr allgemeine invariante Hodgeklassen verschwinden | Folgerung der bekannten Monodromie; unser Fermatjet-Beweis bietet einen direkten Nachweis | Eigene Herleitung einer durch Literatur zugänglichen Aussage |
| Globale Endlichkeit bei fester integraler Norm | CDK, Theorem 1.1, plus Ausschluss einer offenen nichtnull Hodgeklasse | Direkte Anwendung eines etablierten Satzes |
| Explizite Fermat-Sextik-Zyklen | Braun–Fortin–Lopez Garcia–Villaflor Loyola liefern 2024 eine volle Basis von 1751 primitiven Klassen | In dieser Spezialfaser ist die Literatur bereits vollständiger |
| Ausschluss aller Koordinatennormen bis 1000 auf sechs Segmenten | Konkrete interne exakte Intervallrechnung; keine identische Publikation in der begrenzten Suche festgestellt | Projektinternes Zertifikat; Priorität ungeklärt |
| Transzendenter Laurentkoeffizient in R16 | Eigene explizite Rechnung mit bekannter Gamma-Transzendenz | Nützliche unabhängige Kontrolle; keine neue Transzendenztheorie |
| Keine Polynomrelation über Qbar für die markierte Hodgekurve | In R17 sogar über C aus Katz-Monodromie herleitbar, siehe §4 | Eigene Anwendung bekannter Monodromie, kein Beleg für neue Forschungsfront |
| Ebenenausschluss für jede nichtnull Dwork-Sextik | Vollständig elementar bewiesene interne Aussage; genaue Literaturpriorität nicht geklärt | Nicht als „weltweit neu“ ausgeben |
| Endliche Schnitte mit einer festen algebraischen Kurve, Graduniformität | Folge aus Nichtalgebraizität, meromorphen Endpunkten und endlichdimensionaler Funktionentheorie | Strukturelles Korollar; entscheidet keine einzelnen rationalen Punkte |

Die Zahl der Kohomologiedimensionen ist dabei kein Fortschrittsprozentsatz. Ein einzelner übrig gebliebener Hodgevektor kann die gesamte noch offene Schwierigkeit tragen.

## 3. Was die etablierten Quellen tatsächlich leisten

### 3.1 Chatzistamatiou: unser Hauptreduktionssatz ist bekannt

Theorem 2.3 zerlegt das Motiv einer glatten Dworkfaser in den Quotientensummanden und einen effektiven, um einen Lefschetzfaktor verschobenen Summanden. Auf einer Vierfalt verwandelt die entsprechende algebraische Korrespondenz nichtinvariante rationale (2,2)-Klassen in rationale (1,1)-Klassen. Lefschetz (1,1) liefert Divisoren und damit nach Rücktransport Flächen. Diese Anwendung setzt keine allgemeine Hodge-Vermutung voraus. [2]

Die Konsequenz ist wertvoll, aber die theoretische Leistung stammt wesentlich aus dem veröffentlichten Motivsatz. Das erneute Herleiten oder numerische Kontrollieren der nichtinvarianten Teile darf nicht als weiterer Schritt über diese Literaturgrenze gezählt werden.

### 3.2 Katz: das Rang-fünf-System ist seit langem strukturell verstanden

In *Another Look at the Dwork Family*, Theorem 8.6, bestimmt Katz den Differential-Galois-Gruppenabschluss, zugleich den Zariskiabschluss der Monodromie, als orthogonale Gruppe für gerade Faserdimension. Der Satz nennt sowohl die Familie auf \(\mathbf A^1\setminus\mu_d\) als auch die deszendierte Familie. Mit \(n=d=6\), \(W=(1,\ldots,1)\) ergibt sich \(O_5\) auf unserer tatsächlichen \(\psi\)-Basis. [3]

Das ist erheblich stärker als die bloße Beobachtung komplizierter numerischer Perioden. Es erklärt unmittelbar, warum ein einfacher globaler algebraischer Zusammenhang zwischen geeigneten markierten Periodenkoordinaten nicht zu erwarten ist.

### 3.3 CDK: Normendlichkeit ist keine neue globale Lösung

Theorem 1.1 von Cattani–Deligne–Kaplan beschreibt den Raum integraler Hodgevektoren mit beschränkter Polarisationsnorm als algebraisch und endlich über der Basis. Auf unserer Kurve schließt das Jet-Lemma positive dimensionale Komponenten des nichtnull Teils aus. Die in R16 formulierte Endlichkeit ist deshalb eine saubere Anwendung. [4]

Sie liefert weder eine effektive Liste noch eine gleichzeitige Normschranke für sämtliche primitiven Hodgeklassen. Die Definitionskörperfrage bleibt ebenfalls separat: komplexe Algebraizität eines Punktes als Teil einer algebraischen Teilmenge bedeutet nicht, dass seine Koordinate algebraisch über Q ist.

### 3.4 Die Fermat-Sextik ist expliziter gelöst, als unsere Ausgangsklasse vermuten lässt

Braun, Fortin, Lopez Garcia und Villaflor Loyola, *More on G-flux and General Hodge Cycles on the Fermat Sextic*, JHEP06(2024)046, Theorem 1, liefern eine explizite Basis aller 1751 primitiven rationalen Hodgeklassen:

\[
1001\text{ lineare Zyklen}
+720\text{ Aoki–Shioda-Zyklen}
+30\text{ Typ-3-Zyklen}.
\]

Die Arbeit nennt dazu konkrete Singular-Algorithmen und ein öffentliches Repositorium. Sie weist zugleich darauf hin, dass die rationale Hodge-Vermutung für diese Fermatfaser bereits auf Shioda zurückgeht. Die integrale Variante wird davon getrennt. [5]

Andere haben im Fermat-Spezialfall tatsächlich bereits vollständige Zyklusbasen konstruiert. Unsere invariante Fermatklasse und ihre Monodromiebahn setzen auf diesem bekannten Terrain auf.

### 3.5 Jockers–Kotlewski–Kuusela: dieselbe schwierige Familie, aber andere Suchkriterien

Appendix E.3 von *Modular Calabi–Yau Fourfolds and Connections to M-Theory Fluxes* behandelt das Rang-fünf-Periodensystem der Spiegel-Sextik. Die Autorengruppe berechnet lokale Frobeniusdaten und beobachtet häufige quadratische Faktoren, findet aber keine außerhalb Fermat persistente Faktorisierung. Der Text lässt die betreffende Frage offen. [6]

Die genaue Reichweite ist wichtig: Gesucht werden insbesondere rationale Rang-zwei-Zerlegungen vom Attractor- oder AK3-Typ. Das ist nicht äquivalent zur bloßen Existenz einer rationalen mittleren Hodge-Linie. Ein durch die Funktionalgleichung erzwungener linearer Frobeniusfaktor ist laut §5.1 ausdrücklich kein Beweis einer rationalen Hodgezerlegung. Deshalb darf weder ihr Sucherfolg in der anderen Hulek–Verrill-Familie noch ihr negativer Suchbefund für die Sextik als Lösung unseres Restproblems ausgegeben werden.

## 4. Neue interne Folgerung: R16-Nichtalgebraizität folgt sogar stärker aus bekannter Monodromie

Dieser Vergleich führt selbst zu einer Verbesserung des internen Beweises. Die Notiz r17_perioden_zaehlung.md arbeitet den folgenden Schluss unabhängig weiter aus.

Sei \(V\) der komplexifizierte invariante Rang-fünf-Raum mit nichtentarteter Schnittform \(Q\), und

\[
S=\operatorname{span}_{\mathbf C}(\alpha,\beta_0,\beta_3).
\]

Die zuvor geometrisch bestimmte Gram-Matrix ist

\[
Q|_S=\frac1{18}
\begin{pmatrix}
3&-29&-29\\
-29&3&579\\
-29&579&3
\end{pmatrix},
\qquad \det(Q|_S)=-\frac{512}{81}\ne0.
\]

Im Bereich nichtverschwindender Higgsabbildung ist

\[
U_\psi=\operatorname{span}(\omega_\psi,\nabla\omega_\psi)=F^3_\psi
\]

eine isotrope Zweiebene. Die holomorphe Fortsetzung unserer realen Hodge-Linienkurve wird durch die rationale Abbildung

\[
\Phi:\operatorname{OGr}(2,V)\dashrightarrow\mathbf P(S),
\qquad
U\longmapsto\mathbf P(S\cap U^\perp)
\]

beschrieben. Auf dem betrachteten Intervall ist der Schnitt eine Gerade, wie bereits der nichtverschwindende Wronskian zeigt.

**Dominanz von \(\Phi\).** Für jede nichtisotrope Gerade \(\mathbf Cv\subset S\) wähle über C eine orthonormale Basis \(v,e_2,e_3\) von \(S\) und \(e_4,e_5\) von \(S^\perp\). Die Zweiebene

\[
U=\operatorname{span}(e_2+i e_4,\ e_3+i e_5)
\]

ist isotrop und erfüllt \(S\cap U^\perp=\mathbf Cv\). Somit erreicht \(\Phi\) jede nichtisotrope Gerade und ist dominant.

**Monodromieschluss.** Angenommen, die markierte Hodgekurve erfüllte eine nichtnull homogene Polynomrelation mit beliebigen komplexen Koeffizienten. Die Relation zwischen den analytischen Wronskian-Minoren setzt sich auf der universellen Überlagerung fort. Am gewählten Basispunkt gilt sie daher für jede durch Monodromie fortgesetzte Bestimmung \(\Phi(\gamma U_0)\), soweit \(\Phi\) dort definiert ist. Nach Katz ist die Monodromie Zariski-dicht in \(O_5\). Dessen Bahn einer maximal isotropen Zweiebene ist die ganze orthogonale Grassmannvarietät. Dominanz von \(\Phi\) macht die Bildmenge Zariski-dicht in \(\mathbf P(S)\). Das Polynom müsste identisch null sein: Widerspruch.

Damit folgt sogar:

\[
\boxed{\text{Keine nichttriviale Polynomrelation über }\mathbf C
\text{ zwischen }A\text{ und }C.}
\]

Die möglichen Nullstellen der Wronskian-Minoren sind keine Lücke: Man argumentiert mit homogenen Polynomen in den Minoren und beschränkt sich für den rationalen Abbildungsschritt auf die nichtleere Definitionsmenge. Dichte bleibt auf dieser offenen Menge erhalten.

Die neuen Aussagen sind stärker als der R16-Schluss über Qbar. Zugleich zeigen sie, warum die R16-Transzendenzrechnung keine neue grundlegende Transzendenztheorie darstellt: Ihre qualitative Konsequenz liegt bereits in der Reichweite der publizierten Monodromie. Die explizite Laurentzahl bleibt als unabhängige quantitative Kontrolle nützlich.

## 5. Aktuelle Quellen von 2026: genaue Grenzen und eine verworfene Spur

### 5.1 Diamond: enger konstruktiver Spezialfall

Benjamin E. Diamond, arXiv:2603.29157v3, zuletzt geändert am 12. November 2026, behandelt die verallgemeinerte Hodge-Vermutung für einen durch eine Involution bestimmten Koniveau-eins-Teil von Sextikvierfalten. Theorem 3.16 nimmt eine glatte ternäre Sextik \(f=L_0^6+L_1^6+L_2^6\) von Waring-Rang drei an und konstruiert einen Divisor, außerhalb dessen der betreffende Teil verschwindet. [7]

**Eigene Einordnung aus dem Beweis:** Glattheit erzwingt die lineare Unabhängigkeit der drei \(L_i\). Nach Koordinatenwechsel ist \(f\) daher eine Fermatform; auch \(f(X)-f(Y)\) ist projektiv eine Fermat-Sextik. Der konstruktive Algorithmus und die Koniveauaussage können technisch interessant sein, liefern aber keinen Satz für unsere variierenden glatten Dworkfasern mit \(\psi\ne0\). Die im Text genannten Parameterdimensionen dürfen nicht ohne Quotientierung nach Koordinatenwechseln als neue Moduldimensionen gelesen werden.

### 5.2 Hexagon-Manuskript: bibliografische Diskrepanz

Eine sehr frische Suchspur führte zu Vincent Liu, *Alien Hodge Motives II*, auf hexagonmath.org. Das dortige Manuskript ist als Preprint, Version 1.0.0, Dezember 2026 bezeichnet und nennt in §50.5 die Dwork-Sextik als nicht erledigten Testfall; insbesondere bleiben nach eigener Aussage Zielmotiv und Korrespondenz unbekannt.

Diese Spur wird **nicht als tragende Quelle für einen anerkannten Forschungsstand verwendet**. Das gelesene PDF nennt auf der ersten Seite „arXiv:2612.00359v1“. Die direkt geprüfte arXiv-Seite zu dieser Nummer gehört jedoch zu Joel Sheltons *Near-Trinions over Finite Fields*, einer anderen Arbeit. Auch die Nummer 2611.01265 des ersten Hexagon-Manuskripts bezeichnet bei arXiv eine andere Publikation über Coding-Agenten. Die Diskrepanz ist nicht aufgelöst. Die Behauptungen des Manuskripts werden hier weder vorausgesetzt noch begutachtet.

Für die Einordnung reichen die unabhängig überprüften etablierten Quellen ohnehin aus. Ein junges, bibliografisch widersprüchliches Manuskript sollte keine stärkere Vertrauensbasis vortäuschen.

## 6. Forschungsentscheidung

Die Methode bleibt sinnvoll, solange ein Lauf eine wirklich entscheidbare neue Aussage liefert und anschließend klar geprüft wird, ob diese über bekannte Anwendungen hinausgeht. Erneute Ausschlüsse bekannter Unterklassen sind kein Indikator, dass die allgemeine Lösung näher sein muss.

Die nächste Arbeit sollte deshalb an einem der folgenden überprüfbaren Ziele gemessen werden:

1. **Ein neuer exakter spezieller Hodgepunkt:** einen Parameter außerhalb Fermat und eine nichtnull invariante rationale Hodgeklasse exakt nachweisen. Numerische Nähe zu rationalen Perioden genügt nicht.
2. **Ein echter Zyklusvertreter:** für eine solche Klasse eine spezielle nichtlineare Fläche oder Korrespondenz konstruieren und ihre nichtnull primitive G-Mittelung berechnen. R16 schließt einen über der ganzen Basis mitlaufenden Zyklus mit nichtnull primitiver invarianter Klasse aus; besondere einzelne Fasern bleiben der relevante Fall.
3. **Ein globaler Existenz- oder Nichtexistenzsatz:** eine Aussage, die sämtliche Kandidaten der betreffenden Familie erfasst. Eine höhere endliche Suchgrenze oder subpolynomiales Wachstum von Kandidaten entscheidet deren Existenz nicht.
4. **Eine externe Prüfung eines kompakten Resultats:** Die eigenen Beweise zu Ebenenausschluss und markierter Periodenkurve können als separat lesbare Aussagen vorbereitet werden. Mehrere KI-Audits sind interne Gegenprüfungen; Literaturpriorität und unabhängige fachliche Begutachtung bleiben eigene Schritte.

Selbst ein vollständiger Beweis für alle Dwork-Sextiken wäre ein Spezialfall der allgemeinen rationalen Hodge-Vermutung. Ein einziges wirklich nachgewiesenes Gegenbeispiel wäre dagegen ausreichend; ein solches liegt nicht vor.

## Primärquellen und geprüfte Fundstellen

1. Clay Mathematics Institute, aktuelle Seite [Hodge Conjecture](https://www.claymath.org/millennium/hodge-conjecture/), Status „Unsolved“, geprüft am 5. Dezember 2026.
2. André Chatzistamatiou, [First coniveau notch of the Dwork family and its mirror](https://arxiv.org/pdf/0804.2472), v3 vom 5. März 2009; Theorem 2.3 und Proposition 1.2.
3. Nicholas M. Katz, [Another Look at the Dwork Family](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf), Theorem 8.6, Druckseiten 112–113, PDF-Seiten 28–29.
4. Eduardo Cattani, Pierre Deligne, Aroldo Kaplan, [On the locus of Hodge classes](https://arxiv.org/pdf/alg-geom/9402009), Theorem 1.1, Corollary 1.3 und Einleitung.
5. Andreas P. Braun, Hugo Fortin, Daniel Lopez Garcia, Roberto Villaflor Loyola, [More on G-flux and General Hodge Cycles on the Fermat Sextic](https://arxiv.org/html/2401.00470v2), JHEP06(2024)046, §3, Theorem 1; §§2.2 und 3.1–3.3. [DOI](https://doi.org/10.1007/JHEP06(2024)046).
6. Hans Jockers, Sören Kotlewski, Pyry Kuusela, [Modular Calabi–Yau Fourfolds and Connections to M-Theory Fluxes](https://arxiv.org/pdf/2312.07611), Appendix E.3, Druckseiten 75–77; §5.1 für den Unterschied zwischen erzwungenem linearem Frobeniusfaktor und rationaler Hodgezerlegung.
7. Benjamin E. Diamond, [Hodge Structures in Sextic Fourfolds Equipped with an Involution](https://arxiv.org/abs/2603.29157), v3 vom 12. November 2026; [PDF](https://arxiv.org/pdf/2603.29157), Theorem 3.16, PDF-Seite 23.
8. Nur für die Quellenprüfung: [Hexagon-Manuskript](https://hexagonmath.org/pdf/2612.00359v1#page=200), erste Seite und §50.5; tatsächlich andere Publikationen unter [arXiv:2612.00359](https://arxiv.org/abs/2612.00359) und [arXiv:2611.01265](https://arxiv.org/abs/2611.01265). Aus Quelle 8 wird kein mathematischer Satz übernommen.
