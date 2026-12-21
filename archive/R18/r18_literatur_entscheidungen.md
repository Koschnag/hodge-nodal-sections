# R18: Literaturgeleitete Entscheidungen zur invarianten Dwork-Sextik

## Ergebnis und Forschungsentscheidung

Die Literatur nennt **drei konkrete besonders geeignete Nicht-Fermat-Kandidaten für unser hypergeometrisches Rang-5-System**. Almkvist–Guillera untersuchten diese bereits 2010/2012 anhand von Periodenidentitäten; Dembélé–Panchishkin–Voight–Zudilin (DPVZ) verbanden sie später mit vermuteten Asai-Zerlegungen. Unsere gegenwärtigen Betti-Rechnungen sind deshalb als zusätzliche, nachvollziehbare Kontrolle bekannter Kandidaten einzuordnen. Eine erstmalige Entdeckung dieser besonderen Parameter oder ein neuer Beweis ihrer Hodge-Eigenschaft ist nicht belegt.

**Entscheidung:** Den Parameter \(\psi=5/3\) zuerst bearbeiten. Er liegt über \(\mathbb Q\), hat eine konvergente bekannte Ramanujan-artige Reihe und liefert im R18-Rechenlauf einen kleinen rationalen Betti-Kandidaten. Priorität haben ein exakter Periodenvergleich und eine algebraische Zykluskonstruktion. Die nächste breite Suche nach beliebigen Parametern, erneutes Auffinden der drei Parameter und das bloße Sammeln linearer Frobeniusfaktoren entfallen.

| Bereits vorhandener Ansatz | Genaues Ergebnis bzw. Hypothese | Konsequenz für unsere Arbeit |
|---|---|---|
| Movasati, §7.4 | Rationale isolierte Hodgezyklen der Sextik werden durch zwei rationale Wronskianquotienten gesucht. | Das Grundprinzip unserer rationalen Periodenkurve ist bekannt. |
| Almkvist–Guillera, §2–3, Anhang 1 | Drei spezielle Sextikparameter; numerisch rationale Größen \(k,j\); stärkere verschobene Reihenidentitäten werden vermutet. | Diese Kandidaten und die zugrunde liegende numerische Suche übernehmen. |
| DPVZ, Vermutung 5.1 | Vermutete Gleichheit von Eulerfaktoren mit Tate- und Asai-Faktor. | Liefert präzise arithmetische Zielwerte, aber noch keinen Betti-Hodgevektor. |
| Jockers–Kotlewski–Kuusela, Anhang E.3 | Endliche Suche nach zusätzlichen quadratischen Faktorisierungen der Spiegel-Sextik. | Ihr negatives Suchergebnis schließt die hier relevante Tate-plus-Rang-4-Konstellation nicht aus. |
| Kerr, Satz 4.11(ii) | Ein Hodgepunkt und ein algebraischer Zyklus mit angegebenem Definitionskörper werden vorausgesetzt. | Der Satz darf nicht rückwärts als Beweis der vorausgesetzten Hodgeklasse verwendet werden. |
| Flux-Vakua-Index | Die Bedingung \(DW=0\) und teils zusätzliche Randhypothesen werden untersucht. | Für unsere reine \((2,2)\)-Klasse ist außerdem \(W=0\) notwendig. |

Die allgemeine rationale Hodge-Vermutung bleibt offen. Auch der Nachweis eines dieser drei besonderen Hodgepunkte würde zunächst nur einen engen Spezialfall betreffen; dessen Algebraizität wäre anschließend gesondert nachzuweisen. [Clay Mathematics Institute](https://www.claymath.org/millennium/hodge-conjecture/)

## 1. Parameterwörterbuch: die drei Koordinaten nicht verwechseln

Unsere Familie lautet

\[
X_\psi:\quad x_0^6+\cdots+x_5^6-6\psi x_0x_1x_2x_3x_4x_5=0.
\]

Setze

\[
\lambda=(6\psi)^{-6},\qquad z=6^6\lambda=\psi^{-6},\qquad
\boldsymbol\alpha=(1/6,1/3,1/2,2/3,5/6).
\]

Dann ist die holomorphe Lösung am großkomplexen Grenzpunkt

\[
w_0(\lambda)=\sum_{n\ge0}\frac{(6n)!}{(n!)^6}\lambda^n
={}_5F_4\!\left(\boldsymbol\alpha;1,1,1,1;z\right).
\]

Die Gleichheit folgt auch unmittelbar aus der Multiplikationsformel für die Gammafunktion. DPVZ, Beispiel 3.15, verwendet genau diese Sextik und diesen Koordinatenwechsel. Die nachstehende Umrechnung ist daher keine Identifizierung anhand bloß ähnlicher Differentialgleichungen.

| DPVZ-Zeile | Hypergeometrischer Parameter \(z\) | Faktorielle Koordinate \(\lambda\) | Eine Wahl von \(\psi\) | \(d_F\) des vermuteten Hilbert-Basisfeldes |
|---|---|---|---|---|
| 11 | \(-(3/4)^6\) | \(-8^{-6}\) | \((4/3)e^{i\pi/6}\) | 193 |
| 12 | \((3/5)^6\) | \(10^{-6}\) | \(5/3\) | 76, also \(F=\mathbb Q(\sqrt{19})\) |
| 13 | \(-80^{-3}\) | \(-2880^{-3}\) | \(4i\sqrt5\) | 129 |

Alle drei Fasern sind glatt: \(\psi^6\ne1\). Sie liegen außerhalb der in R15–R17 untersuchten offenen Radien \(\zeta_6^j(0,1)\). Die dortigen Ausschlüsse nach Norm und die dortige Pila–Wilkie-Aussage dürfen auf diese Parameter nicht übertragen werden.

In Zeile 11 ist alternativ \(\psi=4i/3\) möglich; diese Wahl unterscheidet sich um eine sechste Einheitswurzel. Sie ist für den Definitionskörper einfacher, ändert aber den markierten Transportweg und damit die Betti-Koordinaten. In Zeile 13 gehört die gewählte \(\psi\)-Koordinate zu \(\mathbb Q(\sqrt{-5})\). Die Felder dieser Parameter sind von den reellen Hilbert-Basisfeldern \(F\) zu unterscheiden.

**Primärquelle:** [DPVZ, aktuelle Autorversion vom 19. Juni 2020](https://jvoight.github.io/articles/hgm-asai-061920.pdf), Beispiel 3.15, Tabellen 2.10 und 5.2. Publiziert in *Experimental Mathematics* 31 (2022), 1278–1290; [DOI](https://doi.org/10.1080/10586458.2020.1737990).

## 2. Was die Asai-Aussage genau behauptet

DPVZ, Vermutung 5.1, lautet an guten Primzahlen

\[
L_p(H,T)\stackrel?=(1-\chi(p)p^2T)
L_p(f,T/p,\mathrm{Asai},\epsilon),
\]

mit einer Hilbertform vom Gewicht \((2,4)\). Für Zeile 12 werden \(\chi=1\), Niveau \((8)\), trivialer Zentralcharakter und \(\epsilon=\chi_{-4}\) angegeben. Für Zeile 11 sind Niveau \((1)\) und alle genannten Charaktere trivial. Zeile 13 enthält ausdrücklich offene Einträge und Fragezeichen; diese dürfen nicht entfernt werden.

Der Gewichtsausgleich lässt sich anhand von §4 kontrollieren: \(w_0=\max(2,4)-1=3\); Tensorinduktion ergibt Gewicht 6, und \(T/p\) entspricht dem Tate-Twist \((1)\), also Gewicht 4. Die herauszulösende Linie wäre \(\chi\otimes\mathbb Q(-2)\). Das ist eine Interpretation der Vermutung, kein dort bewiesener motivischer oder Betti-Split.

Die [Errata vom 8. Dezember 2023](https://jvoight.github.io/articles/hgm-asai-errata.pdf) ergänzt in §4 den fehlenden Zentralcharakter in den lokalen quadratischen Polynomen. Sie verändert weder die drei Parameter noch den Vermutungsstatus. Das Hilbert-Basisfeld ist außerdem nicht automatisch das Endomorphismenfeld eines Spin-Motivs. Ein solcher Schluss benötigt einen unabhängigen Vergleich der Realisierungen.

## 3. Die wichtigste ältere Rechnung: eine ganze verschobene Reihe

[Almkvist–Guillera, *Ramanujan-like series for \(1/\pi^2\) and String Theory*](https://arxiv.org/pdf/1009.5202), Version 3 vom 21. März 2012, enthält die positive Sextikreihe schon in der Einleitung, Gleichung (1). In unserer hypergeometrischen Koordinate lautet sie

\[
\sum_{n\ge0}
\frac{(1/6)_n(1/3)_n(1/2)_n(2/3)_n(5/6)_n}{(n!)^5}
(532n^2+126n+9)(3/5)^{6n}
\stackrel?=\frac{375}{4\pi^2}.
\]

**Der Faktor 4 im Nenner ist erforderlich.** Einzelne Suchtextauszüge von Vortragsfolien verlieren ihn. Die Originalgleichung und Guilleras 2019-Folien bestätigen die Normierung.

Die eigentliche Zielaussage ist stärker. Definiere

\[
A_t=\frac{\Gamma(6t+1)}{\Gamma(t+1)^6},\quad
P(t)=\frac4{375}(532t^2+126t+9),\quad
S(x)=\sum_{n\ge0}A_{n+x}P(n+x)10^{-6(n+x)}.
\]

Die in §2, Gleichung (2), betrachtete Vermutung spezialisiert sich auf

\[
S(x)\stackrel?=\frac1{\pi^2}-\frac43x^2
+\frac{20}{3}\pi^2x^4+O(x^5).
\]

Dabei sind \(k=8/3\), \(j=160\). Die beiden anderen Sextikparameter haben \((k,j)=(5/3,85)\) bzw. \((15,2661)\), mit entsprechend signbereinigter Potenz bei negativem Parameter. Anhang 1 gibt ein Mapleprogramm und bereits ungefähr 50-stellige numerische Treffer für alle drei Fälle. §2 bezeichnet die behauptete Rationalität von \(k,j\) ausdrücklich als Vermutung.

Diese Stelle spart erhebliche Doppelarbeit: Es gibt bereits konkrete Zahlen, Operatoren und eine stärkere Zielidentität. Das beiliegende Programm enthält außerdem den Sextik-Yifan–Yang-Operator mit dem konstanten Koeffizienten **755** im Polynom \(2592n^4+5184n^3+6066n^2+3474n+755\). Dieser Wert dient dem separaten R18-Operatorabgleich als zusätzliche Primärkontrolle.

Guilleras [aktuelle Autorenseite, Abschnitt 2010](https://anamat.unizar.es/jguillera/samples.html) bezeichnet die gemeinsame Formel weiterhin ausdrücklich als vermutet. Die [Hauptseite](https://anamat.unizar.es/jguillera/index.html) nennt als letztes Update den 9. Februar 2026. Die [Publikationsliste](https://anamat.unizar.es/jguillera/publications.html) und die gezielte Suche ergaben keinen übernehmbaren Beweis genau dieser Sextikidentität. Das ist eine dokumentierte Recherchegrenze, kein Beweis, dass weltweit kein neuer Beweis existiert.

Weitere Primärkontrollen: [Guillera, Rutgers-Vortrag 2019](https://anamat.unizar.es/jguillera/talks/EM-rutgers-2019.pdf), Folien 19–21; [*Bilateral sums related to Ramanujan-like series*](https://arxiv.org/pdf/1610.04839), §3 und Anhang, Gleichung (33); [*Bilateral Ramanujan-like series for \(1/\pi^k\) and their congruences*](https://arxiv.org/pdf/1908.05123), §2 und Tabelle 3. Eine endliche Fourierform allein beweist dort nicht die Rationalität ihrer aus Numerik erkannten Koeffizienten.

## 4. Warum eine skalare Identität die Hodgeklasse noch nicht beweist

Für einen fest markierten rationalen Betti-Vektor \(v\) seien

\[
W_v(\psi)=Q(v,\Omega_\psi),\qquad
W'_v(\psi)=Q(v,\nabla_{\partial_\psi}\Omega_\psi).
\]

Im hier betrachteten Rang-5-System hat \(F^3\) Dimension 2 und wird lokal von den beiden angezeigten Formen aufgespannt. Für reelles \(v\) gilt daher

\[
v\in H^{2,2}\quad\Longleftrightarrow\quad W_v=W'_v=0.
\]

Die konjugierten Gleichungen beseitigen die komplementären Hodgekomponenten. Das sind vier reelle lineare Bedingungen an die rationalen Koordinaten von \(v\).

Eine einzelne Formel \(P(\theta)w_0(z_0)=c/\pi^2\) beschreibt dagegen zunächst nur den Wert eines ausgewählten Periodenfunktionals auf einer de-Rham-Klasse. Daraus folgt nicht, dass die gesamte Vergleichsklasse rationale Betti-Koordinaten hat. Für diesen Schluss muss der volle Vergleich mit der rationalen Betti-Struktur kontrolliert werden.

Die verschobene Reihe aus §3 ist deshalb die bessere Anschlussstelle: Ihre ersten fünf Koeffizienten kodieren fünf Frobeniuslösungen einschließlich der notwendigen Gammafaktoren. **Der genaue Basisvergleich ist inzwischen in R18 erledigt:** `r18_perioden_entscheidungen.md`, §§5–6, leitet mit Barnes-Fortsetzung für den oberen Randwert

\[
W_v(\psi)=-\frac{i}{3\pi^2\psi}R((6\psi)^{-6}),\qquad
R=3G_4-19\pi^2G_2+56\pi^4G_0
\]

her. Dabei bezeichnet \(G_j=[x^j]\sum_{n\ge0}A_{n+x}\lambda^{n+x}\). Für den unten angegebenen Vektor der Zeile 12 ist die Hodgebedingung somit exakt äquivalent zu \(R(10^{-6})=(\theta R)(10^{-6})=0\). Die stärkere AG-Entwicklung impliziert diese beiden Nullwerte durch die bewiesene Bilinearidentität der Frobeniusperioden. `r18_barnes_audit.md` kontrolliert die Normierungen und die Implikationsrichtung unabhängig. **Offen bleiben die beiden speziellen Nullidentitäten beziehungsweise ein Beweis der hinreichenden AG-Entwicklung.** Der Basisvergleich beweist deren Eingangsbehauptung nicht.

Der vorhandene R18-Rechenlauf findet folgende Richtungen in der Basis \((\alpha,\beta_0,\beta_1,\beta_2,\beta_3)\):

| Zeile | Numerischer rationaler Kandidat \(v\) | Exakt berechnete Norm \(Q(v)\) | Exakte Quadratsklasse im verwendeten Cliffordmodell |
|---|---|---|---|
| 11 | \((23,5,7,-2,2)\) | \(579/2\) | \(486Q=27^2\cdot193\) |
| 12 | \((157,28,20,-7,10)\) | \(1824\) | \(486Q=216^2\cdot19\) |
| 13 | \((109,7,-9,-9,7)\) | \(1075/18\) | \(486Q=15^2\cdot129\) |

Quelle dieses neuen Vergleichs ist `r18_betti_kandidaten_ergebnis.json`. Dort stehen Rechnungen mit 80 und 120 Dezimalstellen sowie eine unabhängige ODE-Fortsetzung für Zeile 12. Die kleinen Periodenreste sind Gleitkommaergebnisse ohne zertifizierte Intervallumhüllung. Die Normidentitäten sind exakt, setzen aber nur die angegebenen rationalen Vektoren voraus. Ihre Übereinstimmung mit den drei reellen Feldern ist eine zusätzliche Konsistenzprüfung; sie ersetzt den fehlenden Nullstellenbeweis nicht. Die Koordinaten sind überdies pfadabhängig und dürfen nicht mit anderen Wurzelwahlen oder einem nachgewiesenen integralen Betti-Gitter gleichgesetzt werden.

## 5. Eine bewiesene Sperre gegen einen unbrauchbaren Suchfilter

Ein linearer Frobeniusfaktor ist in ungeradem orthogonalem Rang allein nicht aussagekräftig. Sei \(A\) ein Frobenius mit \(A^tQA=p^4Q\) und \(B=p^{-2}A\). Dann liegt \(B\) in \(O_5\). Seine Eigenwerte treten außerhalb von \(\{1,-1\}\) in reziproken Paaren auf. Wegen des ungeraden Rangs ist \(\det(B)\in\{1,-1\}\) selbst ein Eigenwert. Somit ist

\[
1-\det(B)p^2T
\]

bereits aus der orthogonalen Struktur ein Faktor von \(\det(1-AT)\).

Auch ein solcher Faktor für sämtliche Gruppenelemente erzwingt keine gemeinsame feste Linie. Beispielsweise besitzen

\[
g_1=\operatorname{diag}(1,-1,-1,-1,-1),\qquad
g_2=\operatorname{diag}(-1,1,-1,-1,-1)
\]

in \(SO_5\) jeweils den Eigenwert 1, während ihre Fixräume sich nur in 0 schneiden. Ihre gesamte erzeugte Gruppe liegt weiterhin in \(SO_5\).

Damit entfällt die vermeintliche Abkürzung „viele lineare Faktoren ergeben eine rationale Hodgeklasse“. Eine endliche Primzahlenliste kann erst recht keinen gemeinsamen Betti-Tate-Summanden beweisen. [Jockers–Kotlewski–Kuusela](https://arxiv.org/pdf/2312.07611v3), §5.1–5.2 und Anhang E.3, unterscheiden diese Probleme ebenfalls. Ihr Sextiktest sucht zusätzliche quadratische Faktorisierungen; die hier vermutete Rang-4-Asai-Komponente muss nicht an jeder Primzahl in zwei quadratische Faktoren zerfallen.

## 6. Zwei weitere vermeintliche Abkürzungen und ihre genauen Grenzen

**Normalfunktionen.** [Kerr, *Three vignettes on hypergeometric normal functions*](https://arxiv.org/pdf/2602.04128), Satz 4.11(ii), setzt einen rationalen Hodgepunkt voraus; hinzu kommen dort die Gültigkeit der Hodge-Vermutung für die betreffende Klasse und ein Zyklus über \(\mathbb Q\). Unter diesen Hypothesen entsteht eine besondere umgekehrte Ramanujanidentität. Wir können das Ergebnis nach einer Zykluskonstruktion verwenden. Als Beweis der vorher schon vorausgesetzten Klasse wäre die Anwendung zirkulär. Die Beispiele 4.14 betreffen zudem andere Exponentensätze.

**Flux-Vakua.** [Balavoine–Lüst, *Flux Vacua, Asymptotic Periods, and Relatively Anosov Representations*](https://arxiv.org/abs/2610.27077), §2.1, behandelt die Selbstdualitätsbedingung. Für reelle primitive Vierformen erlaubt sie \(H^{4,0}\oplus H^{2,2}\oplus H^{0,4}\). Unsere gesuchte reine \((2,2)\)-Klasse benötigt zusätzlich \(W=0\). Die allgemeine Randindexbehauptung in Gleichung (4.30) wird außerdem als Vermutung gekennzeichnet; bestimmte eingeschränkte Resultate sind unter ihren ausdrücklichen Hypothesen bewiesen. Weder darf der gesamte Ansatz als unbewiesen abgetan noch ein \(DW=0\)-Existenzsatz als Lösung unseres Problems ausgegeben werden.

## 7. Bereits bekannte Grundlagen und präzise nächste Ziele

[Movasati, *Modular and Automorphic Forms & Beyond*](https://w3.impa.br/~hossein/myarticles/ModularFormsBeyond.pdf), Autorversion vom 20. November 2020, §7.4 „Isolated Hodge cycles“, gedruckte S.111–112, formuliert das rationale Wronskianproblem ausdrücklich für die Dwork-Vierfaltigkeit. [Movasati–Nikdelan](https://arxiv.org/pdf/1603.09411), Satz 1.1, stellt den zugehörigen modularen Vektorfluss bereit. Dessen Existenz ist keine automatische klassische modulare Uniformisierung: Satz 1.2 identifiziert klassische quasimodulare Lösungen nur in den dort angegebenen kleinen Dimensionen. Ein beliebiger algebraischer Parameter wird dadurch nicht zum CM-Punkt.

Für die Fortsetzung gelten deshalb folgende konkrete Entscheidungen:

1. **\(\psi=5/3\) als erstes exaktes Ziel behalten.** Die drei Parameter sind literaturbekannt; ein weiterer breiter Suchlauf hat derzeit geringeren Erkenntniswert als der Beweis einer konkreten Identität.
2. **Die nun genau formulierten Nullidentitäten beweisen.** Barnes-Basiswechsel und bedingte AG-Implikation sind in R18 nachgewiesen. Das offene Ziel lautet \(R(10^{-6})=(\theta R)(10^{-6})=0\); ein Beweis der stärkeren AG-Entwicklung wäre hinreichend. Eine weitere PSLQ-Erkennung ersetzt diesen Schritt nicht.
3. **Zyklen parallel an genau dieser Faser suchen.** Eine explizite Fläche mit nachgewiesenem nichtverschwindendem Projektionsanteil auf die Kandidatenlinie wäre wesentlich stärker als zusätzliche numerische Genauigkeit. Gleichungen, Enthaltensein und Klassenvergleich müssen getrennt geprüft werden.
4. **Spin nur mit kontrollierten Realisierungen übertragen.** Eine Rang-4-Differentialgleichung, eine motivierte Realisierung und eine algebraische Korrespondenz sind unterschiedliche Ergebnisse. Die separate R18-Prüfung behandelt die genaue Yifan–Yang-Formel und Patrikis' Reichweite.
5. **Negativresultate lokal halten.** R15–R17 gelten in ihrem angegebenen Parameterbereich; begrenzte Zyklusansätze schließen andere Flächen nicht aus. Die allgemeine Hodge-Vermutung oder ein Gegenbeispiel folgt aus keiner der hier vorliegenden Prüfungen.

Die gegenwärtige Verbesserung ist konkret: Wir bearbeiten nun die durch ältere Perioden- und arithmetische Literatur gemeinsam ausgewählten Fasern und kennen die nächste fehlende Beweisaussage. Das ist eine bessere Forschungsentscheidung, aber noch kein Nachweis einer neuen rationalen Hodgeklasse oder ihrer Algebraizität.
