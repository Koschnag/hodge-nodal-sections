# R36: Kreuzprüfung des Gesamtbeweises und der nächsten vorbereiteten Karte

## Prüfgegenstand und Ergebnis

Gelesen wurden `agent_elimination/verify_cyclotomic_certificates.py`,
`agent_elimination/cyclotomic_exclusion.md`, die zusammengefassten Ergebnisse
in `cyclotomic_verification_summary.json`, der vollständige Paritätsbeweis
und `prepare_even_fixed_next_test.py`. Diese Kreuzprüfung prüft die logische
Verknüpfung und den Geltungsbereich; sie ist kein erneuter Testlauf, keine
externe Begutachtung und keine Verifikation in einem Beweisassistenten.

**Ergebnis:** Die fünf cyclotomischen Zertifikate und der Paritätsbeweis
schließen zusammen die gesamte normalisierte Familie

\[
 xy,\quad x^2+bxy+y^2,\quad x^2-bxy+y^2,\quad
 x^2+cxy+dy^2,\quad x^2+exy+hy^2
\]

unter den unten genannten Voraussetzungen aus, einschließlich der
Pivot-Ausnahmefälle. Die nächste Familie mit einer gerade fixierten Form
ist davon verschieden. Ihr vorbereitetes Gleichungssystem ist ausschließlich
auf der ausdrücklich angegebenen offenen Karte äquivalent zum gewünschten
Existenzproblem und wurde noch nicht gelöst.

## 1. Minimale Voraussetzungen des abgeschlossenen Familienausschlusses

Es genügen ein Körper der Charakteristik null, paarweise nicht proportionale
fünf Formen, eine reine Relation mit allen fünf Koeffizienten ungleich null
und Produktzugehörigkeit zum Spann der fünften Potenzen. Insbesondere werden
weder zehn verschiedene Wurzeln noch Quadratfreiheit, d h ≠ 0, Potenzrang
vier oder Formenspann drei benötigt.

Die Nichtproportionalität erzwingt b ≠ 0. Die volle Unterstützung erlaubt
insbesondere, in einer Produktdarstellung den Koeffizienten von f₄⁵ mittels
der reinen Relation zu beseitigen. Genau diese Voraussetzungen tragen die
Division durch b und die Schur-Notwendigkeit im cyclotomischen Teil.

Die Argumentation kann nach Erweiterung auf einen algebraischen Abschluss
geführt werden. Ein Widerspruch dort schließt auch einen Ausgangspunkt über
jedem kleineren Körper der Charakteristik null aus.

## 2. Vollständigkeit der Fallabdeckung

Der Paritätsbeweis liefert d⁵ = h⁵ = 1 und c + e ≠ 0 für jede hypothetische
Lösung. Dabei wurde der gesamte Zweig c + e = 0 einschließlich Delta = 0
ausgeschlossen, ohne den Symmetriesatz aus R34 vorauszusetzen.

Für d = h = 1 ist der direkt geprüfte Potenzminor

\[
 -1000b(c^2-b^2)(e^2-b^2)(e-c)
\]

unter Nichtproportionalität nicht null. Daher gibt es in diesem Fall keine
reine Relation.

Wenn d ≠ 1 ist, hat d wegen d⁵ = 1 genau Ordnung fünf. Jede fünfte
Einheitswurzel ist dann eines der fünf paarweise verschiedenen Elemente
1,d,d²,d³,d⁴. Die fünf Fälle h = d^k, k = 0,…,4, sind vollständig; sie
beschränken sich weder auf reelle noch auf rationale Parameter. Die
cyclotomischen Zertifikate erzwingen in jedem dieser Fälle c + e = 0,
im Widerspruch zur Paritätsfolgerung.

Wenn d = 1 und h ≠ 1 ist, vertauscht man f₃ und f₄. Das vertauscht c mit e
und d mit h und bringt den Fall auf den vorigen. Nichtproportionalität,
Produktzugehörigkeit und volle Unterstützung sind unter dieser Vertauschung
invariant. Insbesondere ist der zur Beseitigung der nun vierten Spalte
benötigte Relationskoeffizient weiterhin ungleich null. Ein bestimmter
Pivot muss nach der Vertauschung nicht erhalten bleiben, weil die
cyclotomische Notwendigkeit Delta ≠ 0 nicht voraussetzt.

Damit fehlt in der normalisierten Fünfparameterfamilie kein Endkoeffizienten-
oder Pivot-Ausnahmezweig.

## 3. Aussagekraft der cyclotomischen Zertifikate

Der Verifier rekonstruiert die ursprüngliche Potenzmatrix, die Produktspalte,
den Dreizeilenpivot und dessen Adjugierte direkt aus den fünf Formen. Die
Residuen sind auch für Delta = 0 notwendig: Aus einer Produktdarstellung
mit verschwindendem f₄⁵-Koeffizienten folgt durch
adj(J) J = det(J) I die verwendete Identität ohne Matrixinversion.

Die Division durch b ist wegen b ≠ 0 erlaubt. Danach werden nur nicht null
seiende rationale Inhalte entfernt und b² durch B bezeichnet. Es wird keine
Wurzelwahl für b benötigt. Die Spezialisierung h = d^k und die Reduktion
modulo Phi₅(d) sind bei Phi₅(d) = 0 äquivalent zu den unreduzierten
notwendigen Gleichungen.

Jede abgelegte Identität hat die Form

\[
 c+e=\sum_{j=1}^7 A_{j,k}G_{j,k}+A_{8,k}\Phi_5(d)
 \quad\text{in }\mathbb Q[B,c,e,d].
\]

Der Verifier überprüft diese Gleichheit durch exakte Multiplikation,
Addition und Koeffizientenvergleich. Seine Gültigkeit hängt nicht davon ab,
ob die bei der Erzeugung verwendete Gröbnerbasisroutine vollständig oder
optimal war. Die zusammengefassten Prüfresultate melden alle fünf
Identitäten als verifiziert. Es gibt keinen Schluss von einem endlichen
Körper auf Charakteristik null und keine numerische Toleranz.

## 4. Geometrische Normalisierung der nächsten Familie

Die nächste vorbereitete Familie lautet

\[
 f_0=x^2+ay^2,\quad f_{1,2}=x^2\pm bxy+y^2,\quad
 f_3=x^2+cxy+dy^2,\quad f_4=x^2+exy+hy^2.
\]

Sie beschreibt eine bezüglich x → −x gerade fixierte Form und ein
vertauschtes Paar. Die übrigen beiden Formen sind in der gewählten affinen
Karte beliebig. Es wird keine globale Invarianz der ganzen Fünfermenge
unter dieser Involution behauptet.

Für eine nichttriviale projektive Involution über einem algebraisch
abgeschlossenen Körper der Charakteristik null lassen sich die beiden
Fixpunkte als Koordinatenachsen wählen, sodass die Involution x → −x ist.
Eine gerade Eigenform hat die Gestalt A x² + D y². Ist sie quadratfrei,
so ist A D ≠ 0. Nach Skalierung und der nachfolgenden diagonalen
Koordinatennormalisierung erhält man x² + a y² mit a ≠ 0.

Ein vertauschtes Paar lässt sich nach unabhängiger Skalierung als
alpha x² ± beta xy + gamma y² schreiben. Sind seine beiden Wurzelpaare
disjunkt, so gilt alpha gamma ≠ 0: Für alpha = 0 hätten beide Formen
den Faktor y; für gamma = 0 hätten beide den Faktor x. Über dem
algebraischen Abschluss kann eine diagonale Koordinatenänderung zusammen
mit einer gemeinsamen Skalierung die beiden Endkoeffizienten auf eins
bringen. Die Verschiedenheit des Paars erzwingt beta ≠ 0 und danach b ≠ 0.

**Zusätzliche offene Normalisierung:** Dass auch beide übrigen Formen
einen nicht null seienden x²-Koeffizienten haben und auf diesen Koeffizienten
eins normiert werden können, folgt nicht allein aus zehn verschiedenen
Wurzeln. Dies ist eine weitere offene affine Karte. Beispielsweise können
die beiden übrigen Formen y(x+3y) und x(x+4y) sein; eine davon hat in jeder
der beiden möglichen Orientierungen der Fixpunktachsen verschwindenden
Leitkoeffizienten. Solche Randlagen werden durch die angegebene monische
Sechsparameterfamilie nicht insgesamt erfasst. Eine globale Abdeckung aller
Konfigurationen mit gerade fixierter Form wird deshalb nicht behauptet.

## 5. Korrektheit und Reichweite der vierzehn vorbereiteten Gleichungen

Sei M die 11×5-Matrix der fünften Potenzen und C ihre ersten vier Spalten.
Die Vorbereitung verwendet die Zeilen R = {0,1,2,3},
J = M_{R,{0,1,2,3}} und

\[
 \Delta_6=\det J
 =500bc(a-2b^2-1)(b^2-c^2-2d+2).
\]

Mit u = adj(J) M_{R,4} und v = adj(J) P_R lauten die Residuen

\[
 \Delta_6 M_{:,4}-Cu,\qquad \Delta_6P-Cv.
\]

Die ersten vier Zeilen verschwinden identisch. Die verbleibenden sieben
Zeilen je Residuum geben genau vierzehn Gleichungen. Auf Delta₆ ≠ 0 hat
C Rang vier. Deshalb sind die ersten sieben Gleichungen äquivalent dazu,
dass M Rang vier hat und

\[
 (-u_0,-u_1,-u_2,-u_3,\Delta_6)
\]

die eindeutige Relationsrichtung bildet. Die vier zusätzlichen
Nichtnullbedingungen u_i ≠ 0 erzwingen volle Unterstützung. Sind diese
Potenzgleichungen erfüllt, sind die zweiten sieben Gleichungen äquivalent
zu P im Potenzspann; eine konkrete Darstellung hat Koeffizienten
(v₀,v₁,v₂,v₃,0)/Delta₆.

Die fünf nicht verschwindenden Diskriminanten erzwingen Quadratfreiheit;
die zehn nicht verschwindenden homogenen Resultanten erzwingen paarweise
disjunkte Wurzelpaare. Für f₀ ist die Diskriminante −4a, also ist a ≠ 0
bereits enthalten. Der gewählte Pivot verlangt weitere offene Bedingungen,
insbesondere c ≠ 0; diese folgen nicht sämtlich aus den Wurzelbedingungen.

Diese Äquivalenz gilt nur auf der ausdrücklich angegebenen Karte
Delta₆ ≠ 0 innerhalb der monischen Sechsparameterfamilie. Die Vorbereitung
enthält keine Sättigung, keinen Einheitsidealnachweis und keinen zulässigen
Punkt. Andere Pivotkarten, die genannten Normalisierungsrandlagen und die
allgemeine Siebenparameterkonfiguration bleiben offen.

## Schlussbewertung

Der abgeschlossene R36-Ausschluss ist eine beweisbare lokale Einschränkung
des Forschungsprogramms auf der Ebene einer expliziten Formfamilie. Die
vorbereitete nächste Karte ist ein genau formuliertes neues Existenzproblem.
Beide Aussagen sind von einem Beweis der allgemeinen rationalen
Hodge-Vermutung und von einer Algebraizitäts- oder Nichtalgebraizitätsaussage
über die noch offene Hodgeklasse strikt zu unterscheiden.
