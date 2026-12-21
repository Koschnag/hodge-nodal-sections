# R17 — Stand gegenüber der Forschung, rationale Periodenpunkte und spezielle Flächenschnitte

**Manueller Forschungsdurchlauf vom 5. Dezember 2026.** Dieser Bericht setzt R14–R16 fort. Er unterscheidet veröffentlichte Grundlagen, eigene Anwendungen dieser Grundlagen und weiterhin offene Ziele. Die allgemeine rationale Hodge-Vermutung bleibt offen; die aktuelle [Clay-Seite](https://www.claymath.org/millennium/hodge-conjecture/) führt sie unter „Unsolved“.

## 1. Kamen andere schon so weit, und sind wir auf einem guten Weg?

**Ja, andere haben die tragenden Grundlagen längst bewiesen und einzelne Spezialfälle wesentlich vollständiger bearbeitet.** Für die Fermat-Sextik existiert bereits eine vollständige explizite Basis ihrer **1751 primitiven rationalen Hodgeklassen**: **1001 lineare, 720 Aoki–Shioda- und 30 Typ-3-Zyklen**. Das ist Theorem 1 von Braun, Fortin, Lopez Garcia und Villaflor Loyola, [*More on G-flux and General Hodge Cycles on the Fermat Sextic*](https://arxiv.org/html/2401.00470v2), veröffentlicht 2024. Unsere Verwendung einer invarianten Fermat-Ausgangsklasse liegt deutlich unter diesem bereits erreichten Stand.

Die bisherige Arbeit ist als überprüfbares Spezialprojekt sinnvoll. Sie hat konkrete Rechnungen abgesichert, ungeeignete Ansätze ausgeschlossen und jetzt zusätzliche strukturelle Aussagen ermöglicht. **Ein nachgewiesener Weg zu einem allgemeinen Beweis oder Gegenbeispiel ist daraus bisher nicht entstanden.** Auch nach R17 haben wir keinen neuen besonderen invarianten rationalen Hodgepunkt außerhalb Fermat exakt gefunden, keinen algebraischen Vertreter einer solchen Klasse konstruiert und keine konkrete rationale Hodgeklasse als nichtalgebraisch bewiesen.

Diese Unterscheidung bestimmt die Einordnung des neuen Durchlaufs: Die markierte Periodenkurve ist sogar über \(\mathbf C\) nichtalgebraisch; ihre rationalen Punkte wachsen hinsichtlich der Höhe subpolynomial; und eine genau abgegrenzte Klasse möglicher Flächenkonstruktionen scheitert vollständig. Das sind nachvollziehbare Fortschritte innerhalb des gewählten Ansatzes. Eine Neuheit gegenüber sämtlichen früheren Anwendungen wird nicht behauptet.

| Gegenstand | Bereits bekannte Grundlage | Unser tatsächlicher Beitrag und seine Grenze |
|---|---|---|
| Offener invarianter Rang-5-Block der Dwork-Sextik | Chatzistamatiou, motivische Zerlegung | Anwendung der bekannten Reduktion; kein neuer allgemeiner Reduktionssatz |
| Orthogonale Monodromie | Katz, Theorem 8.6 | Exakte Verwendung auf der ursprünglichen Parameterbasis |
| Fermat-Hodgeklassen | Vollständige explizite 1751er-Basis in der Literatur | Unser Ausgangspunkt ist ein kleiner Teil des bekannten Spezialfalls |
| Hodge-Lokus bei beschränkter integraler Norm | Cattani–Deligne–Kaplan, Theorem 1.1 | Bekannte Algebraizität ersetzt keine effektive vollständige Punktbestimmung |
| Komplexe Nichtalgebraizität der markierten Kurve | Katz plus elementare quadratische Geometrie | Neue interne Herleitung; Priorität dieser Anwendung ungeklärt |
| Rationale Punkte bis Höhe \(H\) | Pila–Wilkie, Theorem 1.8 | Prüfung sämtlicher Anwendungsvoraussetzungen auf unserem ganzen offenen Segment |
| Besondere \(\mathbf P^3\)-Schnitte | Elementare Singularitäts- und Bewertungsargumente | Vollständiger Ausschluss innerhalb einer ausdrücklich eingeschränkten Parameterklasse |

## 2. Untersuchter Spezialfall und veröffentlichte Grundlagen

Wir betrachten

\[
X_\psi=\left\{\sum_{i=0}^{5}x_i^6-6\psi\prod_{i=0}^{5}x_i=0\right\}\subset\mathbf P^5.
\]

Die glatten Fasern haben \(\psi^6\ne1\); \(\psi=0\) ist die Fermat-Faser. Der primitive, unter der diagonalen Symmetriegruppe \(G\) invariante Teil von \(H^4\) hat Rang fünf und Hodgeprofil \((1,1,1,1,1)\). Chatzistamatiou stellt in [*First coniveau notch of the Dwork family and its mirror*](https://arxiv.org/pdf/0804.2472), Theorem 2.3 und Proposition 1.2, eine motivische Zerlegung mit Tate-Twist des übrigen effektiven Motivs bereit. Im hier betrachteten Grad führt der nichtinvariante Teil dadurch auf algebraische Divisorklassen zurück. Diese Literatur erklärt, weshalb der invariante Block unser entscheidender Rest ist.

Die generische Monodromie dieses Blocks ist vollständig orthogonal. [Katz, *Another Look at the Dwork Family*](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf), Theorem 8.6, Druckseiten 112–113, behandelt ausdrücklich sowohl die ursprüngliche Familie auf \(\mathbf A^1\setminus\mu_6\) als auch die deszendierte Familie. Hier ergibt sich \(O(5,\mathbf C)\) als Zariski-Abschluss. Der Übergang zwischen diesen Basen wird deshalb nicht bloß vermutet.

[Cattani–Deligne–Kaplan, *On the locus of Hodge classes*](https://arxiv.org/pdf/alg-geom/9402009), Theorem 1.1, liefert dagegen die Algebraizität des Lokus integraler Hodgeklassen mit beschränkter Polarisationsnorm. Das ist eine qualitative geometrische Aussage. Sie identifiziert weder sämtliche Punkte noch deren Zyklusvertreter und macht unsere rationalen Koordinatengitter nicht automatisch zu integralen Betti-Gittern.

## 3. Die markierte Hodgekurve ist sogar über \(\mathbf C\) nichtalgebraisch

Auf \(I=(0,1)\) wurde die einzige reelle Hodge-Linie des invarianten Blocks bereits als

\[
[H_\psi]=[A(\psi)\alpha+C(\psi)\beta_0+\beta_3]
\]

bestimmt. Dabei ist \(C\) streng fallend und bildet \(I\) bijektiv auf \((-\infty,-1)\) ab. Die Klassen \(\alpha,\beta_0,\beta_3\) sind geometrisch festgelegte rationale Betti-Klassen. Für ihren Raum \(S\) lautet die tatsächliche Gramform

\[
Q|_S=\frac1{18}
\begin{pmatrix}3&-29&-29\\-29&3&579\\-29&579&3\end{pmatrix},
\qquad \det(Q|_S)=-\frac{512}{81}\ne0.
\]

### Die algebraische Projektion

Die Vierform und ihre Gauß–Manin-Ableitung spannen die isotrope Zweiebene

\[
U_\psi=\langle\omega_\psi,\nabla\omega_\psi\rangle=F^3V_{\psi,\mathbf C}.
\]

Die geprüften Wronskians gewährleisten auf \(I\) ihren Rang zwei. Auf der orthogonalen Grassmannvarietät besteht die rationale Abbildung

\[
\phi:\operatorname{OG}(2,V_\mathbf C,Q)\dashrightarrow\mathbf P(S_\mathbf C),
\qquad U\longmapsto\mathbf P(S_\mathbf C\cap U^\perp).
\]

Sie ist definiert, wenn die beiden Orthogonalitätsbedingungen auf \(S\) unabhängig sind. Ihre Koordinaten sind die drei entsprechenden \(2\times2\)-Minoren. Auf dem reellen Segment ergibt sie genau die markierte Hodge-Linie.

Diese Projektion ist dominant. Sei dazu \([v]\) eine nichtisotrope Linie in \(S\). Weil \(S\) und \(S^\perp\) nichtentartet sind, lassen sich komplexe orthonormale Basen \(e_2,e_3\) von \(S\cap v^\perp\) und \(e_4,e_5\) von \(S^\perp\) wählen. Dann ist

\[
U=\langle e_2+i e_4,e_3+i e_5\rangle
\]

isotrop und erfüllt \(S\cap U^\perp=\mathbf Cv\). Die Projektion trifft daher das offene dichte Komplement des isotropen Kegelschnitts in \(\mathbf P(S)\).

### Monodromie beseitigt jede Polynomrelation

Angenommen, ein nichtnull \(R\in\mathbf C[X,Y]\) erfüllte \(R(A(\psi),C(\psi))=0\) auf \(I\). Seine Homogenisierung liefert eine Relation zwischen den drei Minoren. Diese holomorphe Identität setzt sich auf der universellen Überlagerung der glatten Basis fort. An Stellen, an denen die rationale Projektion undefiniert ist, bleiben die homogenen Minoren und ihre polynomiale Identität verwendbar.

Nach Fortsetzung längs jeder Schleife gilt die Relation somit auf \(\phi(\gamma U_*)\) für die Monodromieelemente \(\gamma\), soweit \(\phi\) definiert ist. Katz liefert Zariski-Dichtheit der Monodromie in \(O(5)\). Weil bereits \(SO(5)\) transitiv auf \(\operatorname{OG}(2,5)\) wirkt, ist diese Bahn dicht. Die Dominanz von \(\phi\) erzwingt anschließend, dass die homogenisierte Relation auf der ganzen projektiven Ebene verschwindet. Das widerspricht ihrer Nichtnullheit.

Damit ist die komplexe Nichtalgebraizität bewiesen. Für nichtreelle Parameter bezeichnet \(\phi(U_\psi)\) dabei die holomorphe Fortsetzung des markierten Bogens; sie wird nicht als reelle Hodge-Linie ausgegeben. Der transzendente Laurentkoeffizient aus R16 ist eine zusätzliche explizite Kontrolle, für diesen stärkeren strukturellen Beweis aber nicht erforderlich.

## 4. Subpolynomiale Zählung rationaler Richtungen

### Definierbarkeit auf dem ganzen Segment

Die Endpunktprüfung aus R16 besagt: In \(\xi=\sqrt{1-\psi}\) besitzen \(A,C\) eine gemeinsame meromorphe Fortsetzung auf eine komplexe Umgebung von \([0,1]\). Am Konifoldende sind reguläre Singularität und die tatsächliche involutorische Monodromie entscheidend. Nur die Indizialexponenten hätten logarithmische Terme nicht ausgeschlossen.

Ein ausreichend großes \(m\) macht mit \(h(\xi)=\xi^m(1-\xi)^m\) die Funktionen \(hA,hC\) auf dieser kompakten Strecke analytisch. Ihre eingeschränkten Graphen sind in \(\mathbf R_{\rm an}\) definierbar. Weil \(h\) im Inneren nichtnull ist, sind auch Division durch \(h\) und Projektion definierbar. Folglich ist die gesamte unbeschränkte Bildkurve

\[
\mathcal C=\{(A(\psi),C(\psi)):0<\psi<1\}
\]

definierbar. Es werden nicht nur einzelne kompakte Teilintervalle behandelt.

Ihr algebraischer Teil im Sinn von Pila–Wilkie ist leer. Ein positiver dimensionaler verbundener semialgebraischer Teil enthielte einen nichttrivialen Bogen. Wegen der Monotonie von \(C\) entspräche dieser einem offenen Parameterstück. Ein solcher semialgebraischer Bogen erfüllt eine nichtnull reelle Polynomrelation; der analytische Identitätssatz würde diese auf ganz \(I\) fortsetzen. Abschnitt 3 schließt das aus.

### Die richtige Höhe und die primitive Norm

[Pila–Wilkie, *The rational points of a definable set*](https://eprints.maths.manchester.ac.uk/942/1/The_rational_points.pdf), Theorem 1.8, zählt rationale Punkte außerhalb des algebraischen Teils mit \(O_\varepsilon(H^\varepsilon)\). Der Satz verlangt keine Beschränktheit der definierbaren Menge. Seine Höhe ist koordinatenweise: Für gekürztes \(a/d\), \(d>0\), gilt \(H(a/d)=\max(|a|,d)\).

Verwende das rationale Koordinatengitter

\[
L=\mathbf Z\alpha\oplus\mathbf Z\beta_0\oplus\mathbf Z\beta_1\oplus\mathbf Z\beta_2\oplus\mathbf Z\beta_3.
\]

Es ist nicht als tatsächliches integrales Betti-Gitter identifiziert. Eine rationale Hodge-Linie auf \(I\) besitzt den eindeutigen primitiven Vertreter

\[
v=a\alpha+b\beta_0+d\beta_3,\quad
\gcd(a,b,d)=1,\quad d>0.
\]

Dann sind \(A=a/d,C=b/d\) und \(H_{\rm aff}(A,C)\le H_{\rm proj}([a:b:d])\). Pila–Wilkie schätzt somit eine Obermenge der gesuchten Punkte ab. Die strikte Monotonie verhindert mehrfach gezählte Parameter innerhalb des Segments. Folglich

\[
N(H)=\#\{\text{rationale Hodge-Linien auf }I:\ H_{\rm proj}\le H\}
\ll_\varepsilon H^\varepsilon.
\]

Für die Norm muss zusätzlich gerechnet werden. Aus den bereits bewiesenen Schranken \(C<-1\), \(A+C>61/3\), \(A>97/2\) folgt \(H_{\rm proj}=a\). Setze \(u=-b-d>0\). Die Gramform ergibt

\[
18Q(v,v)=3a^2-1152d^2+3u^2+(58a-1152d)u.
\]

Wegen \(d<2a/97\) und \(58a-1152d>0\) folgt exakt

\[
Q(v,v)>\frac{7873}{56454}a^2>\frac19a^2.
\]

Damit ist \(H_{\rm proj}<3\sqrt Q\). Die Höhenschranke mit Exponent \(2\varepsilon\) liefert für primitive \(L\)-Erzeuger

\[
M(K)\le N(3\sqrt K)\ll_\varepsilon K^\varepsilon.
\]

Die geometrisch transportierten sechs radialen Segmente verändern nur die Konstante. Gezählt werden verschiedene Richtungen, keine beliebigen Vielfachen. Der Satz beweist weder Leere noch Endlichkeit und liefert hier keine effektive Konstante. Die bisherige Normsperre bis 1000 wird dadurch nicht um einen neu bestimmten einzelnen Kandidaten erweitert.

## 5. Ein abgegrenzter Flächenansatz ist vollständig ausgeschlossen

Die zweite Untersuchung sucht spezielle nichtlineare Flächen als Komponenten von \(X_\psi\cap L_0\), \(L_0\simeq\mathbf P^3\). Zugelassen sind genau die Räume, auf denen jede der sechs Koordinaten entweder null oder proportional zu einer von vier unabhängigen Formen \(u,v,w,t\) ist; jede Richtung muss auftreten. Sämtliche komplexen Proportionalitätskonstanten und Koordinatenpermutationen sind erlaubt. Allgemeine \(\mathbf P^3\)-Lagen sind nicht erfasst.

**Ergebnis:** Für jedes endliche \(\psi\ne0\) ist jeder Schnitt dieser Klasse eine reduzierte irreduzible sextische Fläche. Der Satz gilt sogar ohne Glattheit der ambientalen Faser.

### Die beiden Hauptfälle

Bei sechs nichtnull Koordinaten gibt es nur die Gruppengrößen \((2,2,1,1)\) und \((3,1,1,1)\). Nach Skalierung lauten die Restriktionen

\[
F_{22}=A_0u^6+B_0v^6+w^6+t^6-Du^2v^2wt,
\]
\[
F_{31}=A_0u^6+v^6+w^6+t^6-Du^3vwt,
\qquad D\ne0.
\]

Sind sämtliche Diagonalkoeffizienten nichtnull, hat ein singulärer Punkt keine Nullkoordinate. Setze \(q\) gleich dem jeweiligen Mischterm einschließlich des Koeffizienten \(D\) und normiere \(t=1\). Die Gradientenbedingungen ergeben für \(F_{22}\)

\[
q=6,\quad u^6=2/A_0,\quad v^6=2/B_0,\quad w^6=1,
\]

und für \(F_{31}\)

\[
q=6,\quad u^6=3/A_0,\quad v^6=w^6=1.
\]

Es gibt höchstens 216 mögliche Punkte. Eine reduzible Fläche in \(\mathbf P^3\) hätte dagegen eine mindestens eindimensionale Singularmenge: Verschiedene Flächenfaktoren schneiden sich entlang einer Kurve; ein mehrfacher Faktor macht eine ganze Komponente singulär. Die endliche Singularmenge beweist daher reduzierte Irreduzibilität.

### Auslöschungen und Nullkoordinaten

Die Diagonalkoeffizienten können durch Auslöschung verschwinden. Dafür genügt das vorherige Argument nicht. Bei \(A_0=0\) in \(F_{22}\) ergibt sich über \(\mathbf C(v,w,t)\)

\[
u^2=\frac{B_0v^6+w^6+t^6}{Dv^2wt}.
\]

Die rechte Seite hat am Divisor \(w=0\) Bewertung \(-1\), ist also kein Quadrat. Das ursprüngliche Polynom ist primitiv, weshalb das Gauß-Lemma Irreduzibilität liefert. Dies erfasst auch \(A_0=B_0=0\), obwohl dort tatsächlich eine singuläre Gerade vorkommt. Der Fall \(B_0=0\) folgt symmetrisch.

Bei \(A_0=0\) in \(F_{31}\) liefert dieselbe Argumentation

\[
u^3=\frac{v^6+w^6+t^6}{Dvwt}.
\]

Die Bewertung am Divisor \(v=0\) ist \(-1\); die rechte Seite ist kein Kubus. Ein reduzibles kubisches Polynom über einem Körper hätte einen linearen Faktor. Wieder folgen Irreduzibilität und das Gauß-Lemma.

Bei Nullkoordinaten verschwindet der Mischterm. Wegen Rang vier bleiben vier oder fünf nichtnull Koordinaten, also mindestens drei nichtnull sechste Potenzen unabhängiger Formen. Die diagonale Fläche ist glatt oder besitzt nur einen singulären Scheitelpunkt. Das Singularmengen-Kriterium schließt auch diese Ränder ab.

### 36 Knoten erzeugen keine zusätzliche Flächenkomponente

Die nichtdegenerierten Schnitte sind genau bei

\[
D^6=2916A_0^2B_0^2
\quad\text{beziehungsweise}\quad
D^6=1728A_0^3
\]

singulär. Die zugehörigen surjektiven Phasenabbildungen \(\mu_6^3\to\mu_6\) haben Fasern der Größe 36. Die logarithmischen Hesseformen besitzen Determinanten \(144q^3\) beziehungsweise \(108q^3\); somit sind diese 36 Punkte gewöhnliche Doppelpunkte.

Ein konkretes Beispiel ist

\[
x_1=x_0,\qquad x_3=2x_2,\qquad \psi^3=65/16.
\]

Hier sind \(A_0=2,B_0=65,D=12\psi\). Die Schnittfläche hat genau 36 Knoten, während \(\psi^6=4225/256\ne1\) die ambientale Dwork-Faser glatt lässt. Der Schnitt bleibt irreduzibel und besitzt als vollständiger Schnitt zweier Hyperflächen vom Grad eins die Klasse \(h^2\). Seine primitive Projektion und damit seine primitive \(G\)-Mittelung sind null.

Damit scheitern in der untersuchten Raumklasse sämtliche echten Flächenfaktorisierungen, insbesondere in Grade \((2,4)\), \((3,3)\) oder \((2,2,2)\). Dies ist keine vollständige Klassifikation quadratischer Flächen auf der Dwork-Sextik. Allgemeinere lineare Lagen, Flächen mit größerem Spannraum und höhergradige Schnitte bleiben außerhalb des Satzes.

## 6. Prüfstatus und präzise Ziele für R18

Die beiden ausgearbeiteten Anwendungen wurden intern gegengeprüft. `r17_perioden_zaehlung.py` kontrolliert mit exakter Symbolrechnung die tatsächliche Gramform, Nichtentartung, isotrope Modell-Ebene und Höhen-Norm-Identität. `r17_spezielle_flaechen.py` prüft die vollständigen Gruppengrößen, Gradientenrelationen, Diskriminanten, Phasenfasergrößen, Bewertungsreste, Hesseformen und das Beispiel. Die JSON-Zertifikate dokumentieren diese algebraischen Kontrollen; die ausgeschriebenen Beweise tragen die allgemeinen Quantoren.

Im gemeinsamen Abschlussprüflauf am 5. Beide endeten mit **Exitcode 0**; ihre tatsächlichen Ausgaben stimmten mit den gespeicherten Erfolgszertifikaten überein. `hodge_r17_prueflauf.json` und die Dateien in `r17_logs/` dokumentieren diesen Lauf samt Programm- und Zertifikat-Prüfsummen. Eine formale Verifikation der gesamten Argumentation oder unabhängige externe Begutachtung wird damit nicht behauptet.

**R18 sollte an einem entscheidbaren neuen Ziel gemessen werden:**

1. **Exakter besonderer Hodgepunkt außerhalb Fermat.** Gesucht sind ein bestimmter Parameter und eine nichtnull rationale invariante Klasse mit exakt bewiesenen Hodgebedingungen. Numerische Nähe zu rationalen Werten ist kein Zertifikat. Gelingt nur eine Näherung, muss sie als Kandidat stehen bleiben.
2. **Zyklus mit nichtnull primitiver invarianter Klasse.** Ein neuer geometrischer Ansatz muss die abgeschlossene Koordinatengruppen-Klasse verlassen. Ein konkretes Ideal, seine enthaltene Fläche und die nichtnull primitive \(G\)-Projektion wären überprüfbare Erfolgskriterien. Ein weiterer vollständiger Schnitt der Klasse \(h^2\) genügt nicht.
3. **Globaler Satz über den verbleibenden Periodenbogen.** Eine echte Existenz- oder Nichtexistenzentscheidung für sämtliche rationalen Punkte wäre stärker als eine höhere Suchgrenze. Pila–Wilkie liefert diese Entscheidung nicht; ein weiterer Schritt müsste zusätzliche Arithmetik des konkreten Systems verwenden und eigenständig beweisen.

Ein vollständiger Beweis für alle Dwork-Sextiken wäre weiterhin ein Spezialfall der allgemeinen Hodge-Vermutung. Ein wirklich nachgewiesenes Gegenbeispiel würde dagegen bereits genügen. R17 liefert keines, aber präzisiert, welche weiteren Aussagen für einen solchen Fortschritt tatsächlich erforderlich wären.
