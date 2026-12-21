# R35-M — Irreduzible Residualkubik und unabhängiger Symmetrieaudit

**Datum:** 5. Dezember 2026. **Status:** abgeschlossene
Forschungsiteration mit ausgeschriebenem Teilbeweis, exakter Symbolrechnung und
unabhängigen parallelen Gegenprüfungen. Kein formaler Beweisassistent und keine
externe Begutachtung; keine wissenschaftliche Priorität behauptet.

## 1. Ergebnis

Abschnitt 5 untersucht die Irreduzibilität der zur Konik residualen Kubik.

## 2. Präziser Struktursatz — unabhängig bestätigte Herleitung von R34

Sei F ein algebraisch abgeschlossener Körper der Charakteristik null. Es seien

\[
 f_0,\ldots,f_4\in F[x,y]_2,\qquad
 V=\operatorname{span}_F(f_0^5,\ldots,f_4^5),\qquad
 P=\prod_{i=0}^4 f_i
\]

gegeben, mit sämtlichen folgenden Voraussetzungen:

1. Jede Quadrik hat zwei einfache projektive Nullstellen, und die insgesamt
   zehn Nullstellen sind paarweise verschieden.
2. Der lineare Spann der Quadriken hat Dimension drei.
3. Der Potenzspann V hat Dimension vier.
4. Seine bis auf Skalierung eindeutige Relation
   \(\sum_i c_i f_i^5=0\) hat \(c_i\ne0\) für jedes i.
5. Es gilt \(P\in V\).

Dann gilt

\[
\boxed{\operatorname{Stab}_{\mathrm{PGL}_2(F)}
       \bigl(\{[f_0],\ldots,[f_4]\}\bigr)=\{1\}.}
\]

Der Stabilisator meint die **fünf Formlinien beziehungsweise die fünf
markierten Wurzelpaare**. Es wird nicht behauptet, dass auch jede Symmetrie
der ungepaarten Zehn-Punkte-Menge ausgeschlossen ist: Eine solche könnte die
vorgegebene Paarung zerstören.

Für jede Wahl nichtnull Skalierungen \(Q_i=a_i f_i\) hat die dadurch
parametrisierte glatte Konik auch trivialen projektiven monomialen Stabilisator.
Das gilt insbesondere für die Gruppe \((\mu_5)^3\rtimes S_5\) der früheren
Dwork-Rechnung. Der Satz behauptet **keine Existenz** einer solchen Konfiguration.

### Konsequenz für die dokumentierte Fallteilung

Unter Übernahme des ausgeschriebenen R33-Vierträgersatzes wird bestätigt:
Der Vierträgerast besitzt die dort nachgewiesene Doppeltranspositionssymmetrie;
der volle Fünfträgerast kann keinen der 425 Involutionsfixorte aus R32 treffen.
Es handelt sich um eine scharfe Trennung der beiden Trägerfälle. Die Leere oder
Nichtleere des zweiten Falls bleibt offen. Alte konditionale Aussagen über
\(W^{\mathrm{Gal}}\) werden dadurch nicht zu unbedingten neuen Chow-Sätzen.

## 3. Beweis des Hauptsatzes: Gruppenreduktion und sämtliche Primordnungen

Unabhängige Skalierungen der einzelnen Formen sowie ein gemeinsamer
Variablenwechsel erhalten alle fünf Voraussetzungen. Insbesondere skaliert
das Produkt nur um eine nichtnull Konstante, und jede Potenzspanne bleibt
dieselbe. Diese Operationen werden in den Normalformen ausdrücklich verwendet.

Sei A der angegebene Stabilisator. Er wirkt auf der Menge der zehn Nullstellen.
Eine projektive Transformation, die alle diese Punkte fixiert, ist die
Identität, da bereits drei verschiedene Punkte eine Transformation bestimmen.
Also ist A eine endliche Gruppe. Wäre A nichttrivial, enthielte sie nach dem
Satz von Cauchy ein Element T von Primordnung p. Wir schließen alle p aus.

### 3.1 Primordnungen mindestens drei, außer fünf

Ein endliches Element der PGL2 ist in Charakteristik null diagonalisierbar.
Nach Koordinatenwechsel kann T durch \((x,y)\mapsto(x,\zeta y)\) dargestellt
werden, mit einer primitiven p-ten Einheitswurzel \(\zeta\). Für p>=3 sind die
drei Eigenwerte auf den Quadriken x²,xy,y² verschieden. Die einzige
quadratische Eigenform mit zwei verschiedenen Wurzeln ist xy.

Bei p=3 muss die Permutation der fünf Formlinien mindestens zwei Fixpunkte
haben. Diese beiden Formen wären proportional zu xy, ein Widerspruch. Bei
p>5 werden alle fünf Formlinien fixiert; derselbe Widerspruch gilt. Diese
Argumente schließen auch die triviale Permutationswirkung für solche p aus.

### 3.2 Ordnung fünf

Es bleibt nur eine volle Fünferbahn. Bei einer Form dieser Bahn sind beide
äußeren Koeffizienten nichtnull: Ein verschwindender x²- oder y²-Koeffizient
gäbe eine gemeinsame Nullstelle mit allen Bahnformen. Nach Skalierung und
diagonalem Variablenwechsel hat die Bahn daher die Form

\[
 q_j=x^2+b\zeta^jxy+\zeta^{2j}y^2,\qquad j=0,\ldots,4.
\]

Schreibe \(C_k=[x^{10-k}y^k](x^2+bxy+y^2)^5\). Es gilt \(C_k=C_{10-k}\) und

\[
C_0=1,\quad C_1=5b,\quad C_2=5+10b^2,\quad
C_3=20b+10b^3,\quad C_4=10+30b^2+5b^4.
\]

Die diskrete Fouriertransformation der fünf q_j^5 trennt die Koeffizienten
nach k modulo fünf. Der Charakter null ist wegen C0 nichtnull. Die Charaktere
eins und vier enthalten C1 und C4; bei b=0 ist C4=10, sodass beide niemals
gemeinsam verschwinden. Die Charaktere zwei und drei enthalten C2 und C3;
bei C2=0 gilt b²=-1/2 und C3=15b!=0. Somit sind alle fünf Fourierkomponenten
nichtnull und haben disjunkte Monomträger. Die fünf Potenzen sind unabhängig,
im Widerspruch zu dim V=4.

### 3.3 Involution mit trivialer Permutationswirkung

Nun sei T(x,y)=(-x,y). Fixierte Formlinien sind entweder gerade (im Raum
span(x²,y²)) oder die einzige ungerade Linie F*xy. Weil der Potenzkern
eindimensional und stabil ist, ist seine eindeutige Relation ein Eigenvektor.
Bei vollem Träger müssen deshalb sämtliche fixierten Formen denselben
Eigenwert haben. Sind alle fünf Formlinien fixiert, lägen sie also entweder
in einem zweidimensionalen geraden Raum oder in der eindimensionalen
ungeraden Linie. Beides widerspricht dem Formenrang drei.

### 3.4 Involution mit einer Transposition

Der vollständige Beweis steht in Anhang A. Er normiert das bewegte Paar als
x²±bxy+y² und die drei fixierten Formen als X+r_jY in X=x²,Y=y². Der dritte
Differentialoperator \(\prod_j(r_j\partial_X-\partial_Y)\) muss sowohl die
gerade Potenzpaarsumme als auch das Produkt vernichten. Sechs exakt geprüfte
Koeffizientgleichungen lassen, unter b!=0, nur b²=-8 und

\[
\prod_j(X+r_jY)=(X+Y)(X^2-\tfrac23XY+Y^2)
\]

zu. Dort ist der Koeffizient von (X+Y)^5 in der eindeutigen Relation null.
Damit scheidet auch dieser Ausnahmefall wegen fehlenden vollen Trägers aus.

### 3.5 Involution mit zwei Transpositionen

Eine Formlinie ist fixiert. Ihre zwei Nullstellen werden entweder einzeln
fixiert oder miteinander vertauscht. Anhang B behandelt beide Fälle mit
vollständigen Normalformen, einschließlich aller verschwindenden
Koeffizienten und sämtlicher zulässigen Divisionen.

Im ersten Fall erzwingen die Relation und das Produkt die Alternativen
einer wiederholten Form oder einer Vierträgerrelation. Im zweiten Fall
erzwingt ein Gradvergleich primitive zehnte Einheitswurzeln (nach Behandlung
des Werts -1). Drei notwendige Gleichungen werden linear in B=b²,E=e²,H=be.
Die eindeutig bestimmten Werte verletzen in beiden verbleibenden Fällen
H²=BE. Die Widersprüche sind explizite nichtnull Polynome von Grad höchstens
drei an einer Nullstelle des irreduziblen Φ10. Damit sind alle Involutionen
ausgeschlossen.

Die Fälle 3.1–3.5 sind erschöpfend; folglich A={1}. Dies ist ein vollständiger
Beweis des oben genau abgegrenzten Strukturlemmas.

### 3.6 Übergang zu tatsächlichen monomialen Konikstabilisatoren

Wegen des Formenrangs drei bilden die Q_i eine basispunktfreie vollständige
Veronese-Parametrisierung einer glatten ebenen Konik. Ein monomiales Element,
das diese Konik erhält, induziert eine PGL2-Transformation und damit eine
Permutation der fünf Wurzelpaare. Diese Transformation ist nach dem Satz
trivial. Ein Element im Kern der Wirkung erfüllt projektiv
\(\zeta_iQ_{\sigma(i)}=c(t)Q_i\), mit einem gemeinsamen rationalen Faktor.
Für die Nullstellendivisoren D_i ergibt sich
\(D_{\sigma(i)}-D_i=\operatorname{div}(c)\). Summieren liefert
\(5\operatorname{div}(c)=0\), also ist c konstant. Wegen der disjunkten
Wurzelpaare folgt \(\sigma=\mathrm{id}\), und alle \(\zeta_i\) sind derselbe
Skalar. Das projektive Element ist die Identität. Insbesondere wurde die
Symmetrie wirklicher gewichteter Koordinaten nicht bloß aus einer ungewichteten
Permutation angenommen.

## 4. Konkrete Primärquellenfamilie: zusätzliche Bedingung tatsächlich entschieden

**Bekanntes Resultat:** Maciej Ulas gibt in *Construction of diagonal quintic
threefolds with infinitely many rational points*, arXiv:2401.17369v1,
§3 Gleichung (1), die Formen

\[
\begin{aligned}
s_0&=xy,\\
s_{1,2}&=tx^2\pm(t^2-1)xy+ty^2,\\
s_{3,4}&=tx^2\mp(t^2+1)xy-ty^2
\end{aligned}
\]

mit Relationskoeffizienten
\((64t^2(1-t^8),t^2+1,-t^2-1,t^2-1,1-t^2)\).
Quelle: https://arxiv.org/pdf/2401.17369, §3, PDF-Seiten 3–4.
Die Identität ist bekannt; ihre Verwendung als Erzeugnis einer passenden
Dwork-Familie setzt zusätzlich die hier untersuchte Produktbedingung voraus.

**Eigene überprüfte Rechnung:** Für \(H_k=[x^{10-k}y^k]H\) gilt

\[
 L_t(H)=t^2H_3-2(t^4+1)H_1,\qquad
 L_t(s_i^5)=0,\qquad
 L_t(\prod_i s_i)=-4t^4(t^4+1).
\]

Die fünf Diskriminanten und zehn homogenen Resultanten zeigen exakt, dass
die zehn Wurzeln verschieden sind genau bei
\(t(t^4-1)(t^8-34t^4+1)\ne0\). Dort ist der Potenzrang vier. Voller Träger
verlangt zusätzlich t^4+1!=0. Also liegt das Produkt auf dem gesamten
zulässigen vollen Fünfträgerast dieser Familie nicht in V. Die einzige
mögliche Ausnahme t^4=-1 lässt gerade den Relationskoeffizienten von s0
verschwinden. Damit ist der Rückfall in den Vierträgerast erklärt und
kein vermeintlicher neuer Treffer übrig. Vollständige Prüfungen stehen in
`theory_audit/verify_reflection_fixed_zero.py`.

## 5. Geometrisches Korollar: irreduzible Residualkubik

**Bekannter Primärsatz:** Mustaţă, *Singular plane sections and the conics in
the Fermat quintic threefold*, arXiv:2111.01588v2, Corollary 7.1, PDF-Seite 22,
klassifiziert Ebenen, die gleichzeitig eine Fermat-Gerade und eine glatte
Fermat-Konik enthalten, durch die Bahnen ihrer Examples 2.1 und 2.2. Er ist
keine Klassifikation aller Fermat-Koniken. Quelle:
https://arxiv.org/pdf/2111.01588.

Nach Absorption der nichtnull c_i durch fünfte Wurzeln in die Formen liegt
die betrachtete Konik auf der Fermatquintik \(\sum z_i^5=0\). Unter den
Voraussetzungen des Hauptsatzes enthält ihre Ebene **keine Fermat-Gerade**.
Anhang C beweist dies unabhängig durch exakte Normalformrechnung, unter
Verwendung des genannten Primärsatzes. Example 2.1 verletzt die
Wurzeldisjunktheit. Im anderen Fall werden sämtliche Konikfaktoren der
klassifizierten Ebene ausdrücklich erfasst. Auf

\[
(f_0,f_1,f_2,f_3,f_4)=(s+t,s-t,ks+z,ks-z,ms),\qquad
z^2=As^2+Bt^2
\]

erzwingen die Fermatgleichung und die Produktbedingung

\[
1+kB^2=0,\quad 1+kB(k^2+A)=0,\quad
2+2k^5+20k^3A+10kA^2+m^5=0,\quad k^2-A+3B=0.
\]

Ihre reduzierte Gröbnerbasis über QQ ist
\([A+2k^2,B+k^2,m^5,k^5+1]\). Wegen m!=0 ist dies unmöglich; der
ausgeschriebene Beweis braucht nur elementare Substitutionen. Die zusätzliche
exakte Faktorisierung der ganzen Ebene schließt die Lücke, dass ein Satz über
Ebenen allein noch nicht jeden darin liegenden Konikfaktor identifiziert.

Die Ebene liegt nicht vollständig in der glatten Quintik: Enthielte eine
glatte Hypersurface in P4 vom Grad mindestens zwei eine Ebene, hätten die
beiden normalen partiellen Ableitungen auf dieser P2 eine gemeinsame
Nullstelle und die Hypersurface wäre dort singulär. Daher ist der
Ebenenschnitt ein nichtnull Produkt der irreduziblen Konikgleichung mit
einer Kubik. Jede reduzible Kubik über F besitzt einen linearen Faktor;
dies gäbe eine Fermat-Gerade in derselben Ebene. Die residuale Kubik ist
also geometrisch irreduzibel. Sie wird hier nicht zusätzlich als glatt
behauptet.

## 6. Prüfung, Fehlerkontrolle und Status der Aussagen

Drei parallele Agenten wurden tatsächlich eingesetzt:

- `five_support_theory`: erster Doppeltyp, Ulas-Ausschluss; anschließend
  unabhängiger Audit des Transpositionstyps, der Gruppenreduktion und des
  zweiten Doppeltyps.
- `five_support_examples`: eigenständige Herleitung beider Doppeltypen,
  einschließlich vier exakten zyklotomischen linearen Systemen.
- `five_support_audit`: Primärquellenprüfung und eigener Ausschluss aller
  zulässigen Koniken in Ebenen mit zusätzlicher Fermat-Gerade.

Der Hauptlauf leitete den einzelnen Transpositionstyp unabhängig her,
prüfte die Abdeckung der Fälle, öffnete die verwendeten Primärquellen selbst
und führte die endgültigen Programme erneut aus. Die zweite Doppeltypprüfung
erzeugte die Koeffizienten über die Newton-Identität für U^5+V^5 unabhängig
von der ersten Laurentpolynomrechnung. Kein Schluss beruht auf bloßer
Übereinstimmung von Agenten oder auf endlichem erfolglosem Suchen.

Die endgültigen sechs mathematischen Prüfprogramme und ihre tatsächlichen
Ausgaben sind im Paket enthalten. `validation_summary.json` erfasst
Rückgabecodes, Python-/SymPy-Version und Prüfsummen der ausgeführten Dateien.
Die vorbereitende Konstruktion des nächsten Gleichungssystems wurde als
siebter, getrennt gekennzeichneter Lauf ausgeführt; dieses System wurde
**nicht** saturiert oder gelöst.

Während der Gegenprüfung wurden folgende Punkte korrigiert beziehungsweise
präzisiert:

1. Ein zusätzliches Fünferzyklus-Audit hatte zunächst die Konstante in C4
   als 5 statt 10 notiert. Exakte Expansion entdeckte den Fehler. Die
   korrigierte Formel steht oben; der Ausschluss bleibt gültig.
2. Der Übergang von Mustaţǎs klassifizierter Ebene zu allen ihren glatten
   Koniken war zunächst nur implizit. Eine vollständige Ebenenfaktorisierung
   und Prüfung sämtlicher zulässiger Parameter schließt diese Reichweitenlücke.
3. Anfangs scheiterten einige technische Assertions an struktureller statt
   expandierter Ausdrucksgleichheit beziehungsweise nichtmonischer
   ganzzahliger Ausgabe einer Gröbnerbasis. Die finalen Skripte prüfen
   expandierte Differenzen und geben den rationalen Grundkörper ausdrücklich an.

**Bekannt:** die ausdrücklich benannten Primärsätze und Ulas-Identität.
**Eigene überprüfte Ergebnisse:** unabhängige Herleitungen des bereits in
R34 gespeicherten Struktursatzes und Ulas-Ausschlusses; zusätzlich das
geometrische Korollar zur irreduziblen Residualkubik mit der benannten
Literaturabhängigkeit. Die Normalformlemmata sind vollständig ausgeschrieben.
**Übernommen:** die R33-Vierträgerklassifikation; hier nicht vollständig
neu zertifiziert. **Konditional:** sämtliche weitergehenden Verwendungen
historischer Hodge-/Chow-Sätze bleiben von deren eigener Prüfung abhängig.
**Offen:** Existenz oder Nichtexistenz eines asymmetrischen Fünfträgertreffers,
der allgemeine reduzierte Rang-vier-Ast, Wurzelrandcharts und insbesondere
die allgemeine rationale Hodge-Vermutung. Keine dieser offenen Aussagen
wurde als Lemma eingesetzt. Es liegt kein Lösungskandidat für die allgemeine
Vermutung vor.

Der Lauf enthält neuen mathematischen Inhalt. Eine Serie von drei inhaltsleeren
Läufen wird damit nicht fortgesetzt; ein neuer Ansatzwechsel allein aus dieser
Regel ist hier nicht erforderlich.

## 7. Genau nächster Test — ein expliziter asymmetrischer Unterchart

Als **noch ungeprüfte Forschungsrichtung** wird ein Unterchart gewählt, in dem
nur drei der fünf Formlinien teilweise spiegelsymmetrisch angeordnet sind;
für die beiden übrigen wird keine Symmetrie angenommen:

\[
f_0=xy,\quad f_{1,2}=x^2\pm bxy+y^2,\quad
f_3=x^2+cxy+dy^2,\quad f_4=x^2+exy+hy^2.
\]

Dieser Test greift einen in Ulas §3 verwendeten Ansatz auf, arbeitet jedoch
über einem algebraischen Abschluss und erhält ausdrücklich auch nichtreelle
und nichtrationale Parameter. Er wird nicht als Normalform für alle
asymmetrischen Konfigurationen ausgegeben.

Sei M die 11x5-Koeffizientenmatrix der f_i^5 in der Zeilenreihenfolge
x^(10-j)y^j. Wähle die Zeilen 0,1,2 und die Spalten 1,2,3, mit

\[
J=M_{\{0,1,2\},\{1,2,3\}},\qquad
\Delta=\det J=-50b(d+2c^2-1-2b^2).
\]

Der konkret nächste Test betrifft ausschließlich \(\Delta(d-1)\ne0\).
Setze u=adj(J) M_{{0,1,2},4} und v=adj(J) P_{{0,1,2}}. Für jede der sieben
Zeilen j=3,4,6,7,8,9,10 fordere die beiden Gleichungen

\[
\Delta M_{j,4}-M_{j,\{1,2,3\}}u=0,\qquad
\Delta P_j-M_{j,\{1,2,3\}}v=0.
\]

Die fehlende Zeile 5 rekonstruiert den Koeffizienten von f0^5. Definiere
\(c_0=\Delta M_{5,4}-M_{5,\{1,2,3\}}u\). Die Potenzrelation hat Koeffizienten
\((-c_0,-u_1,-u_2,-u_3,\Delta)\); voller Träger verlangt deren Nichtverschwinden.
Fünf Diskriminanten und zehn homogene Resultanten müssen ebenfalls nichtnull
sein. d-1!=0 erhält den Formenrang drei.

**Der nächste einzelne Arbeitsschritt lautet:** Das Ideal dieser 14
expliziten Gleichungen über QQ nach dem Produkt aller genannten offenen
Faktoren saturieren und entweder die Leere durch ein exaktes Idealzertifikat
beweisen oder eine exakte zulässige Lösung beziehungsweise Komponente
bestimmen. Das vollständige System steht in `next_test_system.json` und wird
durch `prepare_next_test.py` reproduziert. In dieser Runde wurde nur seine
Konstruktion und Pivotrekonstruktion geprüft. Eine endliche Punktsuche wäre
kein Ersatz für den verlangten Abschluss. Andere Charts bleiben bei einem
leeren Ergebnis ausdrücklich offen.

Ein tatsächlicher Treffer wäre nach dem Hauptsatz automatisch asymmetrisch.
Alle Produktgewichte würden dann aus einer besonderen Lösung plus der
eindimensionalen vollen Potenzrelation rekonstruiert; endlich viele verbotene
Parameterwerte mit Nullgewichten sind zu entfernen. Anschließend wäre die
gesonderte Chow-Spurfrage nötig. Aus der bloßen Existenz einer solchen
Konikfamilie folgt keine Lösung der Hodge-Vermutung.

## 8. Quellen und Reproduktion

Primärquellen, am 5. Dezember 2026 im Hauptlauf geöffnet und an den genannten
Stellen geprüft:

- Maciej Ulas: *Construction of diagonal quintic threefolds with infinitely
  many rational points*, arXiv:2401.17369v1, §3, Gleichung (1).
  https://arxiv.org/pdf/2401.17369
- Anca Mustaţă: *Singular plane sections and the conics in the Fermat quintic
  threefold*, arXiv:2111.01588v2, Examples 2.1–2.2 und Corollary 7.1.
  https://arxiv.org/pdf/2111.01588
- Bruce Reznick: *Linearly dependent powers of binary quadratic forms*,
  arXiv:1903.11569, Theorem 1.7. Für die Abgrenzung des übernommenen
  Vierträgersatzes geprüft; kein Übertrag auf fünf Formen angenommen.
  https://arxiv.org/pdf/1903.11569

Reproduktion im entpackten Verzeichnis: `python3 run_checks.py`.

Rechenleistung. Das Paket enthält den vollständigen Bericht, alle finalen
Beweise, Prüfprogramme, echte Ausgaben, Zertifikate, Eingangsprüfsummen und
das noch ungelöste nächste Gleichungssystem.

Die folgenden Anhänge enthalten die vollständigen technischen Teilbeweise;
ihre engeren Einzelreichweiten werden durch den Beweis in Abschnitt 3
zusammengeführt.

---

## Anhang A — Einzelne Transposition

### R35-M: Ausschluss einer einzelnen Transposition

Datum: 5. Dezember 2026. Eigenständige Herleitung im Hauptlauf,
unabhängig algebraisch und logisch gegengeprüft durch `five_support_theory`.

#### Voraussetzungen und Aussage

Über einem algebraisch abgeschlossenen Körper F der Charakteristik null seien
f_1,...,f_5 binäre Quadriken mit zehn verschiedenen projektiven Nullstellen.
Der Potenzspann V=span(f_i^5) habe Dimension vier, seine eindeutige Relation
habe fünf von null verschiedene Koeffizienten, und P=Produkt f_i liege in V.
Dann kann keine nichttriviale projektive Involution die fünf Formlinien mit
Permutationstyp (12)(3)(4)(5) erhalten.

#### Normalform ohne Verlust offener Fälle

Diagonalisieren wir die Involution als T(x,y)=(-x,y). Eine von T fixierte
nichtdegenerierte Formlinie ist entweder F*xy (Eigenwert -1) oder liegt im
Raum span(x²,y²) (Eigenwert +1). Die eindeutige Potenzrelation ist ein
Eigenvektor für T. Wegen ihres vollen Trägers müssen alle drei fixierten
Formen denselben Eigenwert haben. Höchstens eine von ihnen könnte xy sein;
also sind alle drei gerade und die Relation ist invariant.

Die bewegten Formen lassen sich als x²±bxy+y² normieren. Ihre x²- und
y²-Koeffizienten können nicht verschwinden: Sonst hätten die beiden Formen
eine gemeinsame Wurzel. Eine diagonale Variablenänderung und unabhängige
Formskalierungen geben die angegebene Normalform. Weiter ist b!=0, weil die
Formlinien verschieden sind. Setze X=x², Y=y² und B=b²!=0. Die drei fixierten
Formen sind L_j=X+r_j Y mit paarweise verschiedenen r_j!=0; die beiden
Koeffizienten jeder geraden Quadrik sind wegen ihrer Quadratfreiheit nichtnull.

Die drei L_j^5 sind unabhängig: Schon ihre ersten drei Koeffizienten bilden
bis zu nichtnull Zeilenskalierungen eine Vandermonde-Matrix. Die gerade
Paarsumme ist

    E=((x²+bxy+y²)^5+(x²-bxy+y²)^5)/2
     =(X+Y)^5+10BXY(X+Y)^3+5B²X²Y²(X+Y).

Die volle Relation erzwingt E in span(L_3^5,L_4^5,L_5^5), und alle drei
entsprechenden Koeffizienten müssen nichtnull sein. Der ungerade Paarteil
ist nichtnull (sein x^9 y-Koeffizient ist 10b). Deshalb ist der gerade Teil
von V genau der Spann dieser drei fixierten Potenzen. Das Produkt P ist
gerade, also muss auch P in diesem dreidimensionalen Spann liegen.

#### Notwendige Apolaritätsgleichungen

Schreibe

    R=L_3 L_4 L_5=X³+e1 X²Y+e2 XY²+e3 Y³,
    Q=(X+Y)²-BXY,                 P=Q R,
    D=e3 ∂X³-e2 ∂X²∂Y+e1 ∂X∂Y²-∂Y³
     =Produkt_j (r_j ∂X-∂Y).

Jede Potenz L_j^5 wird von D vernichtet. Daher sind D(E)=D(QR)=0 notwendig.
Es wird kein Umkehrsatz zur Apolarität benötigt. In der Reihenfolge X²,XY,Y²
sind die Koeffizienten von D(E)/30:

    A0=B²e1-B²+6Be1-4Be2-6B+2e1-2e2+2e3-2,
    A1=2[(B²+6B+2)(e1-e2)+(4B+2)(e3-1)],
    A2=-B²e2+B²e3+4Be1-6Be2+6Be3+2e1-2e2+2e3-2.

Die Koeffizienten von D(QR)/6 sind:

    C0=(2-B)e1²-e1e2+(3B-6)e2+9e3,
    C1=2(e1²+3e1e3-e2²-3e2),
    C2=(6-3B)e1e3+(B-2)e2²+e1e2-9e3.

Setze e1=m+d,e2=m-d,e3=1+e. Die beiden Gleichungen A0+A2=0 und A1/2=0
sind homogen linear in d,e; ihre Determinante ist -2B³(B+8).

**Fall B!=-8.** Weil B!=0, folgen d=e=0. Die erste Gleichung wird
B[(B+2)m-B-6]=0. Bei B=-2 ist die linke Seite 8, also unmöglich.
Andernfalls m=(B+6)/(B+2). Einsetzen in C0 ergibt

    C0=2B²(B+8)/(B+2)² != 0,

ebenfalls ein Widerspruch. Keine der hier dividierten Größen kann in diesem
Fall verschwinden.

**Fall B=-8.** Die A-Gleichungen liefern e=6d/5 und m=d/5+1/3. Die drei
Produktgleichungen werden

    C0=128d(9d+25)/75,
    C1=256d(3d+5)/75,
    C2=128d(21d+25)/75.

Aus C0-(3/2)C1=256d/15 folgt d=0. Also

    e1=e2=1/3, e3=1,
    R=(X+Y)(X²-(2/3)XY+Y²).

Wähle k mit k²=-2 und setze r_±=(-1±2k)/3. Direkt gilt

    E|_(B=-8) = ((1+11k)/2)(X+r_+Y)^5
               +((1-11k)/2)(X+r_-Y)^5.

Der Koeffizient der dritten fixierten Potenz (X+Y)^5 ist null. Beide
angezeigten Koeffizienten sind nichtnull, ihr Produkt ist 243/4.
Die dadurch erhaltene Potenzrelation besitzt nur vier Trägerstellen.
Da der Potenzkern voraussetzungsgemäß eindimensional ist, kann daneben
keine Relation vollen Trägers existieren. Widerspruch. Damit ist der Satz
in allen Fällen bewiesen.

#### Tatsächliche Prüfung

`verify_transposition.py` prüft die sechs Ableitungsformeln, die Determinante,
sämtliche Fallsubstitutionen und die letzte Potenzidentität exakt. Zusätzlich
wird über QQ nach Hinzufügen von Bz-1 die reduzierte Gröbnerbasis

    [z+1/8, e3-1, e2-1/3, e1-1/3, B+8]

berechnet. Das ist eine unabhängige algebraische Gegenkontrolle; der Beweis
oben benötigt keine große Eliminationsrechnung. Zwei anfängliche technische
Assertionsfehler betrafen strukturelle statt expandierte Ausdrucksgleichheit
und ganzzahlige statt monischer rationaler Gröbnerbasis-Normierung. Nach
expliziter Expandierung beziehungsweise Angabe des Grundkörpers QQ bestand
der endgültige Lauf. Keine mathematische Ausschlussbehauptung musste geändert
werden. Kein numerischer Suchlauf, kein formaler Beweisassistent und kein
Gebrauch einer Hodge- oder Chow-Aussage.

---

## Anhang B — Beide Doppeltranspositionstypen

### Unabhängiger Gegencheck: voller Fünfträger und Doppeltransposition

Datum: 5. Dezember 2026. Eigenständige elementare Herleitung; kein Gebrauch der Hodge-Vermutung oder früherer Chow-Behauptungen. Autorrolle: paralleler Prüfagent `five_support_examples`. Die beiden Involutionstypen werden vollständig behandelt, nicht nur eine parametrisierte Familie.

#### Satz

Sei F ein algebraisch abgeschlossener Körper der Charakteristik null. Seien f_0,...,f_4 binäre Quadriken mit zehn verschiedenen projektiven Nullstellen. Angenommen, der Spann V ihrer fünften Potenzen habe Dimension vier, seine eindeutige Relation habe alle fünf Koeffizienten ungleich null, und P=∏f_i liege in V. Dann gibt es **keine nichttriviale projektive Involution auf P¹**, die die fünf Formlinien mit Permutationstyp (12)(34)(0) permutiert.

Die Zusatzbedingung, dass die Quadriken selbst Rang drei haben, wird für den Ausschluss nicht gebraucht. Der Satz behauptet nichts über Konfigurationen ohne solche Involution und nichts über die allgemeine Hodge-Vermutung.

#### Allgemeine Paritätsreduktion

Die involutionsfixierte Form f_0 hat zwei verschiedene Wurzeln. Die Involution fixiert sie entweder einzeln oder vertauscht sie. Unabhängige nichtnull Formskalierungen ändern Rang, Träger der Potenzrelation und Produktbedingung nicht. Man darf die bewegten Formen so wählen, dass sie jeweils durch den gewählten linearen Repräsentanten der Involution exakt vertauscht werden.

Da der Potenzkern eindimensional und stabil ist und sein Koeffizient bei f_0⁵ nicht verschwindet, liegt die Relation im Eigenraum, dem f_0⁵ angehört. Der zugehörige Eigenraum in V ist zweidimensional und wird von f_0⁵ und einer Paarsumme beziehungsweise Paardifferenz aufgespannt. Das Produkt P gehört demselben Eigenraum an: Die beiden Paarprodukte sind invariant, der Eigenwert ist der von f_0.

#### Typ I: die beiden Wurzeln von f_0 werden einzeln fixiert

Nach Koordinatenwechsel und Skalierungen ist f_0=xy, T(x,y)=(-x,y), und

f_1=x²+bxy+y², f_2=x²−bxy+y²,
f_3=x²+uxy+vy², f_4=x²−uxy+vy².

Die offenen Bedingungen geben b,u,v≠0. Setze B=b², U=u² und z=x²/y². Dann

(f_1⁵−f_2⁵)/(10bxy y⁸)=Q(B,1),
(f_3⁵−f_4⁵)/(10uxy y⁸)=Q(U,v),

mit

Q(A,c)=z⁴+(4c+2A)z³+(6c²+4Ac+A²/5)z²+(4c³+2Ac²)z+c⁴.

Die Potenzrelation vollen Trägers ist äquivalent zu
Q(B,1)−Q(U,v)=k z² mit k≠0. Aus den Koeffizienten von z⁰,z³,z¹ folgt

v⁴=1, U=B+2−2v, (v²−1)(B+2)=0.

Andererseits ist

P/(xy y⁸)=R(z)=(z²+(2−B)z+1)(z²+(2v−U)z+v²).

P∈V impliziert R∈span(Q(B,1),z²). Der Leitkoeffizient erzwingt R−Q(B,1)∈F z². Sein z³-Koeffizient ist nach U=B+2−2v genau 4(−B+v−1). Daher B=v−1. Einsetzen in die obige Gleichung gibt (v−1)(v+1)²=0.

* v=1 erzwingt B=0, im Widerspruch zu b≠0.
* v=−1 erzwingt B=−2,U=2. Dann ist auch der z²-Koeffizient von Q(B,1)−Q(U,v) null; also k=0, im Widerspruch zum vollen Träger.

Damit ist Typ I vollständig ausgeschlossen. Insbesondere erfasst dies die Gloden/Ulas-Familie und benötigt keine Beschränkung auf deren spezielle Parametrisierung.

#### Typ II: die beiden Wurzeln von f_0 werden vertauscht

Nun sei f_0=xy und T(x,y)=(y,x). Weil keine andere Form an 0 oder ∞ verschwindet, lassen sich die Paare normieren zu

f_1=x²+bxy+ρy², f_2=ρx²+bxy+y²,
f_3=x²+exy+σy², f_4=σx²+exy+y²,

mit ρσ≠0. Setze t=x/y, z=t+t⁻¹ und

S_{ρ,b}(z)=(f_1⁵+f_2⁵)/(xy)⁵,
A_{ρ,b}(z)=(f_1f_2)/(xy)²=ρz²+b(1+ρ)z+b²+(ρ−1)².

Der volle Potenzkern liegt hier im invarianten Teil, also sind S_{ρ,b}, S_{σ,e}, 1 linear abhängig, mit allen drei Koeffizienten ungleich null. Ihr Spann hat Dimension zwei. Ferner ist P/(xy)⁵=A_{ρ,b}A_{σ,e}, ein Polynom vom Grad vier mit Leitkoeffizient ρσ≠0.

Weil das Produkt im Spann von S_{ρ,b},1 liegt, muss S_{ρ,b} genau Grad vier haben. Sein ursprünglicher Grad-fünf-Koeffizient ist 1+ρ⁵. Folglich ρ⁵=−1; ebenso σ⁵=−1. Der Grad-vier-Koeffizient ist 5b(1+ρ⁴), also b≠0. Ebenso e≠0. Der Faktor 1+ρ⁴ ist für ρ⁵=−1 stets ungleich null.

Für ρ⁵=−1 haben die nichtkonstanten Koeffizienten C_j(ρ,b)=[z^j]S_{ρ,b} die expliziten Werte

C₄=5b(ρ⁴+1),
C₃=5(2b²+ρ)(ρ+1)(ρ²−ρ+1),
C₂=10b[b²(ρ²+1)−2ρ⁴+2ρ³+2ρ−2],
C₁=−5(ρ+1)[−b⁴+6b²(ρ−1)²+3ρ³−5ρ²+3ρ].

##### Ausnahme ρ=−1

Hier C₃=C₁=0. Proportionalität der nichtkonstanten Koeffizienten erzwingt C₃(σ,e)=C₁(σ,e)=0. Falls σ≠−1, ist auch σ²−σ+1≠0; deshalb e²=−σ/2. Dies ergibt jedoch C₁(σ,e)=−15σ²(σ+1)/4≠0. Also σ=−1.

Nun C₂/C₄=2b²−8, und dieselbe Proportionalität ergibt e²=b². Damit werden zwei Formlinien wiederholt, im Widerspruch zu zehn verschiedenen Wurzeln. Der Fall σ=−1 ist durch Paarvertauschung genauso ausgeschlossen.

##### Die primitiven zehnten Einheitswurzeln

Es bleiben ρ,σ als Nullstellen des irreduziblen Polynoms

Φ₁₀(r)=r⁴−r³+r²−r+1.

Schreibe r=ρ. Dann σ=r^k mit k∈{1,3,7,9}. Ein Vertauschen der beiden Formen des zweiten Paars, gefolgt von gemeinsamer Skalierung, ersetzt (σ,e) durch (σ⁻¹,e/σ). Daher genügen k=1 und k=3. Das Zertifikat rechnet zusätzlich k=7,9 unabhängig nach.

Setze B=b²,E=e²,H=be. Schreibe R=A_{r,b}A_{σ,e}, R_j=[z^j]R. Drei notwendige Gleichungen sind

(1) [C₂(σ,e)C₄(r,b)−C₂(r,b)C₄(σ,e)]/(50be)=0,
(2) [C₄(r,b)R₂−rσ C₂(r,b)]/(5b)=0,
(3) [C₄(r,b)R₃−rσ C₃(r,b)]/5=0.

Es wird ausschließlich durch nachweislich nichtnull Größen dividiert. Nach Reduktion modulo Φ₁₀ sind dies drei lineare Gleichungen in B,E,H. Ihre eindeutigen Lösungen sind:

| k | Determinante | B | E | H |
|---|---|---|---|---|
| 1 | −r³−2r²+5r−4 | 4r²+3r+4 | 4r²+3r+4 | 4r²+4r+4 |
| 3 | 4r³+5r²−14r+10 | (−7r²+r−7)/11 | (37r³+34r−34)/11 | (5r³−7r²+5r)/11 |

Die Determinanten sind nichtnull: Ein nichtnull rationales Polynom von Grad höchstens drei kann an einer Nullstelle des irreduziblen Φ₁₀ nicht verschwinden.

Die notwendige Identität H²=BE scheitert jedoch in beiden Fällen:

k=1: H²−BE = r(8r²+7r+8)≠0,

k=3: H²−BE = 3(r−1)(163r²+60r+163)/121≠0.

Auch diese Nichtnullaussagen folgen unmittelbar aus Irreduzibilität und Grad kleiner vier. Damit ist Typ II vollständig ausgeschlossen.

#### Tatsächlich ausgeführte Prüfung und Grenzen

`involution_certificate.py` expandiert die Quadrikpotenzen exakt, verifiziert die Laurentpolynomumrechnung und alle angegebenen Koeffizienten, prüft die notwendige Gleichungsreduktion, berechnet in den vier zyklotomischen Fällen die drei linearen Gleichungen und ihre eindeutigen Lösungen, und liefert inverse Polynome modulo Φ₁₀ für die nichtverschwindenden Widerspruchsterme. Ausschließlich SymPy-Rational-/Polynomarithmetik, keine Näherungswerte. Ein erster Assertionslauf benutzte strukturelle Gleichheit anstelle expandierter Differenzen und wurde entsprechend korrigiert; kein mathematischer Satz änderte sich.

Eine explorative Gröbnerrechnung mit den sechs notwendigen Koeffizientbedingungen ergab zuvor viermal das Einheitsideal. Der vorstehende Beweis benötigt diese Gröbnerrechnung nicht; das endgültige Zertifikat benutzt nur die kleinen linearen Systeme und explizite Polynomidentitäten.

Dies schließt den gesamten Doppeltranspositionsast **unter dem vollen Fünfträger und der Produktbedingung** aus. Es ist keine Aussage, dass sämtliche Rang-vier-Konfigurationen ausgeschlossen seien. Der Vierträgerast bleibt selbstverständlich möglich, wie die erste Fallanalyse an der Randbedingung k=0 ausdrücklich zeigt. Auch das Fehlen dieser Symmetrie ist kein Nachweis einer nichtsymmetrischen Familie.

---

## Anhang C — Alle Koniken in Ebenen mit Fermat-Gerade

### Unabhängige Gegenprüfung: Ausschluss von Ebenen mit zusätzlicher Fermat-Linie

Datum: 5. Dezember 2026. Keine Aussage über die allgemeine Hodge-Vermutung; keine wissenschaftliche Priorität behauptet.

#### Präzise Aussage

Sei F ein algebraisch abgeschlossener Körper der Charakteristik null. Seien f_0,...,f_4 binäre Quadriken, deren zehn projektive Nullstellen verschieden sind und die einen dreidimensionalen Raum aufspannen. Nach unabhängiger Skalierung sei

    Sum_i f_i^5 = 0.

Setze V=span(f_i^5), P=Produkt_i f_i und nehme P in V an. Dann enthält die von der glatten Konik C=[f_0:...:f_4] aufgespannte Ebene Lambda **keine Gerade der Fermatquintik** X: Sum_i x_i^5=0.

Damit ist der zur Konik residuale ebene kubische Faktor geometrisch irreduzibel. Diese Aussage erfordert nicht einmal ausdrücklich dim V=4, ist also unter den im Auftrag verlangten Voraussetzungen insbesondere anwendbar.

#### Verwendeter bekannter Primärsatz und seine Grenze

Anca Mustata, *Singular plane sections and the conics in the Fermat quintic threefold*, arXiv:2111.01588 v2, Corollary 7.1, PDF-Seite 22, klassifiziert Ebenen, die sowohl eine glatte Konik als auch eine Gerade auf X enthalten: Sie liegen in den Automorphismenbahnen von Examples 2.1 und 2.2 (PDF-Seiten 4–5). Die Automorphismen sind Koordinatenpermutationen und fünfte Einheitswurzelphasen. Diese erhalten Wurzeldisjunktheit und die Eigenschaft P in V.

Quelle: https://arxiv.org/pdf/2111.01588

Der unmittelbar anschließende Absatz erklärt ausdrücklich, dass die gesamte Lösungsmenge nicht systematisch klassifiziert wird. Corollary 7.1 ist somit **kein vollständiger Klassifikationssatz für alle Koniken**. Bruce Reznick, arXiv:1903.11569, Theorem 1.7 betrifft vier Formen; §5.3 (PDF-Seite 24) weist auf zusätzliche Schwierigkeiten für mehr als vier Formen hin. Aus keiner dieser Quellen folgt direkt der Ausschluss des gesamten Fünfträgerastes.

Für allgemeines F folgt der gebrauchte komplexe Primärsatz durch Einbettung des endlich erzeugten Koeffizientenkörpers in C und algebraischen Abschluss/Nullstellensatz; alle Existenz-, Gleichheits- und Offenheitsbedingungen sowie die Normalformtransformation sind algebraisch über Qbar. Man kann den folgenden Beweis alternativ zunächst nur über C verwenden, was für das komplexe Hodge-Ziel genügt.

#### Vollständige eigene Herleitung des Ausschlusses

**Example 2.1:** Die Ebenengleichung c x_3 = b x_4 erzwingt auf C proportionale Koordinatenformen oder eine identisch verschwindende Koordinate, sofern (b,c)!=(0,0). Für b=c=0 gilt a!=0; die andere Ebenengleichung c(x_0+x_1+x_2)=a x_4 erzwingt dann x_4=0. Beides widerspricht den zehn disjunkten einfachen Nullstellen. Dies betrifft jede Konik der jeweiligen Ebene, nicht nur den in Example 2.1 herausgestellten Faktor. Dieser Fall scheidet aus.

**Example 2.2:** Nach Permutation/Phasen und Wahl linearer Ebenenkoordinaten s,t,z haben die fünf Koordinaten die Form

    f_0=s+t, f_1=s-t, f_2=k s+z, f_3=k s-z, f_4=m s,

wobei k m != 0 gilt. Hier ist ausdrücklich zu begründen, warum nicht nur die angezeigten Beispielkoniken, sondern **jede** glatte Konik in einer solchen Ebene erfasst wird, da Corollary 7.1 Ebenen klassifiziert:

Die Ebenen in Example 2.2 haben die Gleichungen

    a^2(x_0+x_1)=b^2(x_2+x_3),   b x_4=c(x_0+x_1),
    a^10+b^10-4b^5c^5=0.

Die Offenheitsbedingungen erzwingen a b c !=0. Für a=0,b!=0 wären x_2,x_3 proportional; für b=0 erzwingt die Parameterkurve a=0 und daher c!=0, sodass x_0+x_1=0 gilt; für c=0,b!=0 ist x_4=0. Auch ein Grenzwert einer Ebene am Basispunkt a=b=0,c!=0 erfüllt weiterhin x_0+x_1=0, da die zweite Ebenengleichung dort nicht verschwindet. Solche Grenzen sind somit ebenfalls ausgeschlossen.

Auf dem verbleibenden Bereich setzen wir k=a^2/b^2 und m=2c/b. Die Parameterkurve wird

    m^5=8(1+k^5).

Wähle rho mit rho^2=-k. Die vollständige Einschränkung des Fermatpolynoms auf die Ebene faktorisiert exakt als

    F|Lambda = 10 s Q_+ Q_-,
    Q_+ = t^2+s^2+rho(z^2+k^2s^2),
    Q_- = t^2+s^2-rho(z^2+k^2s^2).

Wegen rho!=0 sind Q_+ und Q_- nicht proportional. Ihre t^2- und z^2-Koeffizienten sind von null verschieden. Falls einer ihrer s^2-Koeffizienten 1+rho*k^2 beziehungsweise 1-rho*k^2 verschwindet, folgt k^5=-1 und damit m^5=0, im Widerspruch zur Offenheitsbedingung. Also sind Q_+ und Q_- auf diesem gesamten Bereich **beide glatt, irreduzibel und verschieden**. In der eindeutigen Faktorisierung von F[s,t,z] muss jede irreduzible Konikgleichung, die F|Lambda teilt, zu Q_+ oder Q_- proportional sein. Es gibt dort somit keine weitere glatte Konik; Zusammenfallen oder Zerfallen der beiden Faktoren ist unter den Offenheitsbedingungen ausgeschlossen.

Jede zulässige Konik in einer Example-2.2-Ebene lässt sich deshalb schreiben als

    z^2=A s^2+B t^2.

Ihre Glattheit erzwingt A B != 0. Die drei Ebenenkoordinaten sind unabhängig. Der homogene Koordinatenring der Konik ist R=F[s,t,z]/(z^2-A s^2-B t^2). Gleichheit binärer Formen auf der Parametrisierung ist gleichbedeutend mit Gleichheit in R; die Konik ist glatt und ihre Parametrisierung ein Isomorphismus von P1 auf C.

Reduktion der Fermatgleichung modulo der Konik ergibt

    Sum f_i^5 = E0 s^5 + 20 E2 s^3 t^2 + 10 E4 s t^4,
    E4=1+k B^2,
    E2=1+k B(k^2+A),
    E0=2+2k^5+20k^3 A+10k A^2+m^5.

Die drei Monome sind in R unabhängig. Also E4=E2=E0=0. Aus E4 folgt k B^2=-1 und insbesondere kB!=0; daraus und E2 folgt A=B-k^2.

Die beiden Involutionen t -> -t und z -> -z wirken auf R. Das Produkt P ist invariant unter beiden. Der antiinvariante Anteil von f_0^5,f_1^5 ist f_0^5-f_1^5, ein von null verschiedenes Polynom (t^5-Koeffizient 2). Der antiinvariante Anteil von f_2^5,f_3^5 ist f_2^5-f_3^5; nach Reduktion ist sein z t^4-Koeffizient 2 B^2 !=0. Die zwei Anteile gehören verschiedenen Charakterräumen an und können sich nicht gegenseitig aufheben. Deshalb ist

    V^(Z2 x Z2) = span(U, Vpair, m^5 s^5),
    U=f_0^5+f_1^5=2s^5+20s^3t^2+10st^4,
    Vpair=f_2^5+f_3^5.

Wegen U+Vpair+m^5s^5=0 und m!=0 ist dieser Raum genau span(U,s^5). Das ist eine zweidimensionale Aussage, denn U hat den von null verschiedenen st^4-Koeffizienten 10.

Andererseits

    P=m s(s^2-t^2)((k^2-A)s^2-Bt^2).

Damit P in span(U,s^5) liegen kann, müssen die Koeffizienten von s^3t^2 und st^4 das Verhältnis 2 haben. Diese notwendige und hinreichende Bedingung für die beiden betreffenden Koeffizienten ist

    k^2-A+3B=0.

Mit A=B-k^2 ergibt sich B=-k^2 und A=-2k^2. Nun gibt E4 die Gleichung k^5=-1. Einsetzen in E0 liefert m^5=0. Das widerspricht m!=0. Der gesamte zulässige Example-2.2-Fall ist ausgeschlossen.

**Residualkubik:** Die Ebene Lambda ist nicht ganz in der glatten Fermatquintik enthalten. Allgemein kann eine glatte Hypersurface in P4 vom Grad >=2 keine Ebene enthalten: Aus F=x_3 G+x_4 H würden die beiden positiven-Grad-Formen G|Lambda,H|Lambda auf P2 eine gemeinsame Nullstelle besitzen, die eine Singularität wäre. Hier ist F|Lambda also ein nichtnull Vielfaches Q*R_3 der irreduziblen Konikgleichung. Wäre R_3 über F reducibel, so hätte R_3 als Kubik einen linearen Faktor, also enthielte Lambda eine Gerade von X. Dies wurde ausgeschlossen. Also ist R_3 irreduzibel. Insbesondere enthält F|Lambda auch keinen Faktor Q^2 (denn dann wäre R_3=Q*L).

#### Tatsächlich ausgeführte exakte Prüfung

`line_plane_exclusion.py` prüft zusätzlich die vollständige Ebenenfaktorisierung modulo rho^2+k und m^5-8(1+k^5), reduziert Fermatpolynom und Produkt im Konikring und kontrolliert alle Koeffizientenidentitäten sowie beide Nichtverschwindenszeugnisse. Über QQ wird für (E4,E2,E0,k^2-A+3B) mit lexikographischer Variablenordnung (A,B,m,k) die reduzierte Groebnerbasis

    [A+2k^2, B+k^2, m^5, k^5+1]

berechnet. Mit der zusätzlichen Gleichung m*n-1 ergibt sich die Einheitsbasis [1]. Dies ist eine exakte Idealrechnung, keine endliche Punktsuche. Sie prüft den algebraischen Normalformteil, nicht den externen Klassifikationssatz oder dessen Reichweite.

#### Weiterhin offen / genau nächster Test

Es bleibt der volle Fünfträgerast, dessen zugehörige Fermat-Ebene einen irreduziblen residualen Kubikfaktor besitzt. Konkret: in der allgemeinen Fünfquadriken-Konfiguration die beiden Teilbarkeiten Sum f_i^5=Q R_3 und Sum lambda_i f_i^5-P=Q S_3 in Ebenenkoordinaten unter Irreduzibilität von R_3 und sämtlichen ursprünglichen Offenheitsbedingungen prüfen. Der Ausschluss der linearen Residualkomponente ist vollständig; er gibt weder die Nichtexistenz der verbleibenden Konfigurationen noch einen Chow-Spursatz.
