# R38: unabhängige Gegenprüfung der globalen Abdeckung durch die Standardkarte

Datum: 6. Dezember 2026.

**Ergebnis:** Die Wronskian-Reduktion ist unter den unten genannten Voraussetzungen
vollständig bewiesen. Mindestens zwei der zehn Wurzeln erlauben einen invertierbaren
Pivot aus den Koeffizientenzeilen 0, 1, 2. Nach Umbenennung und projektivem
Koordinatenwechsel erfasst die bereits vorbereitete allgemeine Siebenparameter-
Standardkarte deshalb jede zulässige Konfiguration. Ein Ausschluss der
Standardkarte selbst wird damit nicht behauptet.

Die Gegenprüfung erfolgt nach Bekanntwerden des konsolidierten Forschungsstands
Version 24. Die zuvor bearbeiteten Teilzweige des Sechsparameteransatzes sind
dadurch historische Audits, kein zusätzlicher neuer Ausschluss gegenüber Version 24.

## 1. Genaue Aussage

Sei K ein algebraisch abgeschlossener Körper der Charakteristik null. Seien
\(f_0,\ldots,f_4\) nichtnullige homogene quadratische Formen in zwei Variablen.
Es gelte:

1. \(P=\prod_{i=0}^4f_i\) hat zehn verschiedene projektive Nullstellen.
2. \(V=\operatorname{span}_K(f_0^5,\ldots,f_4^5)\) hat Dimension vier.
3. Die eindeutige Relation zwischen den fünf fünften Potenzen hat volle
   Unterstützung: \(\sum r_i f_i^5=0\) mit jedem \(r_i\ne0\).

Für mindestens zwei der zehn Nullstellen \(p\) hat die Auswertung der zweiten
Jets

\[
j_p^2:V\longrightarrow\mathcal O(10)_p/\mathfrak m_p^3\mathcal O(10)_p
\]

Rang drei. Die Formulierung meint einen dreidimensionalen Zielraum, also die
Werte der Koeffizienten von Ordnung 0, 1, 2 in einer lokalen Trivialisierung.

Nach Wahl einer solchen Nullstelle, Umbenennung ihrer Form zu \(f_0\), einem
projektiven Koordinatenwechsel und individuellen Formskalierungen lautet die
Konfiguration

\[
f_0=xy,\qquad f_1=(x-y)(x-\ell y),\qquad
f_j=x^2+b_jxy+d_jy^2\quad(j=2,3,4),
\]

und jeder Dreispaltenminor der ersten drei Koeffizientenzeilen der vier letzten
fünften Potenzen ist ungleich null. Insbesondere ist der Minor der Spalten
1, 2, 3 in den Zeilen 0, 1, 2 ungleich null.

Die Aussage über mindestens zwei gute Wurzeln benötigt nur Voraussetzungen 1
und 2. Voraussetzung 3 wird für die Nichtnullheit **jedes** Dreispaltenminors
benutzt. Die zusätzliche ursprüngliche Produktmitgliedschaft \(P\in V\), der
Formenrang drei und die dreißig R37-Invarianten werden für diesen Beweis nicht
benötigt. Sie bleiben bei der Normalisierung erhalten und können daher im
anschließenden Existenzproblem unverändert beibehalten werden.

## 2. Elementarer vollständiger Wronskian-Beweis

### 2.1 Nichtverschwindender Wronskian und globale Gradschranke

Wähle zunächst eine affine Koordinate \(z\), deren Punkt im Unendlichen keine
der zehn Wurzeln ist. Dies ist über K möglich, weil K unendlich ist. In der
entsprechenden Trivialisierung bestehen die Elemente von V aus Polynomen vom
Grad höchstens zehn.

Durch lineare Elimination der höchsten Koeffizienten erhält man eine Basis
\(s_0,s_1,s_2,s_3\) mit vier verschiedenen Graden
\(0\le m_0<m_1<m_2<m_3\le10\). Setze

\[
W(z)=\det\bigl(s_j^{(i)}(z)\bigr)_{0\le i,j\le3}.
\]

Ist der führende Koeffizient von \(s_j\) gleich \(c_j\ne0\), so ist der
führende Wronskiankoeffizient

\[
\left(\prod_jc_j\right)
\det\bigl((m_j)_i\bigr)_{0\le i,j\le3}
=\left(\prod_jc_j\right)\prod_{i<j}(m_j-m_i)\ne0.
\]

Dabei ist \((m)_i=m(m-1)\cdots(m-i+1)\). Die letzte Gleichheit ist die
Vandermonde-Identität für die monischen Polynome \((m)_i\) der Grade i.
Die Nichtnullheit verwendet Charakteristik null. Daher ist W nicht null und

\[
\deg W=\sum_jm_j-(0+1+2+3)\le7+8+9+10-6=28.
\tag{A}
\]

Insbesondere wird nicht die falsche naive Schranke 34 verwendet, die entsteht,
wenn viermal der Grad zehn vor der Eliminierung der höchsten Terme eingesetzt
wird.

### 2.2 Lokale Ordnungsformel

An einem Punkt p wähle eine lokale Koordinate \(t\) mit \(t(p)=0\).
Taylor-Elimination liefert eine Basis mit verschiedenen Verschwindungsordnungen

\[
0\le a_0<a_1<a_2<a_3\le10.
\]

Ist \(s_j=c_jt^{a_j}+\text{höhere Terme}\), so liefert dieselbe
Vandermonde-Identität den nichtverschwindenden niedrigsten Koeffizienten des
Wronskians. Folglich

\[
\operatorname{ord}_pW=\sum_{j=0}^3a_j-6.
\tag{B}
\]

Basiswechsel in V multiplizieren W lediglich mit einer nichtnulligen Konstante.
Auch lokale Koordinaten- und Trivialisierungswechsel verändern die Ordnung
nicht: Für \(\widetilde s_j(t)=u(t)s_j(\varphi(t))\) gilt

\[
\widetilde W=u^4(\varphi')^6(W\circ\varphi).
\]

Hier sind u und \(\varphi'\) lokale Einheiten. Die zweiten Jets werden dabei
durch eine invertierbare untere Dreiecksmatrix transformiert, deren Determinante
\(u^3(\varphi')^3\) ist. Insbesondere ist die Jet-Rangbedingung intrinsisch.

Für einen allgemeinen homogenen Koordinatenwechsel kann dieselbe Rechnung
global als Kovarianz eines binären Wronskians vom Grad 28 gelesen werden.
Bei \(\varphi(t)=(At+B)/(Ct+D)\), \(u=(Ct+D)^{10}\), lautet der Faktor
\((AD-BC)^6(Ct+D)^{28}\). Die affine Zählung unten benötigt diese globale
Interpretation jedoch nicht: Alle zehn gezählten Wurzeln sind in der zuerst
gewählten affinen Koordinate endlich.

### 2.3 Zählung guter Wurzeln

An jeder der zehn Wurzeln p verschwindet mindestens eine der Formen einfach.
Ihre fünfte Potenz ist ein nichtnulliges Element von V mit Ordnung genau fünf.
Daher ist \(a_3\ge5\). Zusammen mit den strikt steigenden Ordnungen folgt

\[
\operatorname{ord}_pW\ge0+1+2+5-6=2.
\]

Hat \(j_p^2\) Rang höchstens zwei, so können höchstens zwei Basisordnungen
kleiner als drei sein. Deshalb \(a_2\ge3\), und

\[
\operatorname{ord}_pW\ge0+1+3+5-6=3.
\]

Seien b der zehn Wurzeln schlecht, also vom Jet-Rang höchstens zwei. Da alle
zehn Punkte verschieden und in der gewählten affinen Koordinate endlich sind,
geben (A) und (B)

\[
28\ge\deg W\ge2(10-b)+3b=20+b.
\]

Somit \(b\le8\): **Mindestens zwei Wurzeln haben Jet-Rang drei.** Es ist nicht
bewiesen oder erforderlich, dass diese zwei Wurzeln zu verschiedenen Formen
gehören. Es wird keine Wurzel im Unendlichen versehentlich ausgelassen.

## 3. Vom guten Punkt zur vorbereiteten Standardkarte

Wähle eine gute Wurzel p und bezeichne ihre Form mit \(f_0\). Die andere
Wurzel q dieser Form ist von p verschieden. Ein projektiver Koordinatenwechsel
legt \(p=(1:0)\) und \(q=(0:1)\); durch Formskalierung wird \(f_0=xy\).

Alle übrigen Formen sind an p und q von null verschieden. Daher sind ihre
beiden äußeren Koeffizienten von null verschieden. Insbesondere kann jede
monisch in \(x^2\) normiert werden. Bei p benutzt man die lokale Koordinate
\(t=y/x\) und die Trivialisierung durch \(x^{10}\). Die drei Jetkoeffizienten
von \(f_j^5\), \(j\ge1\), sind dann genau

\[
J_j=(1,5b_j,10b_j^2+5d_j)^T.
\]

Die fünfte Potenz von \(f_0\) hat lokal Ordnung fünf und daher verschwindende
zweite Jets. Weil der gesamte Jet-Rang drei ist, hat die Matrix
\(J=(J_1,J_2,J_3,J_4)\) Rang drei. Die ursprüngliche volle Relation liefert
\(J(r_1,r_2,r_3,r_4)^T=0\).

Der Kern einer 3×4-Matrix vom Rang drei ist eindimensional. Sein Vektor aus
signierten maximalen Minoren ist nicht null und proportional zum vorliegenden
Vektor mit vier nichtnulligen Koordinaten. Also sind **alle vier maximalen
Minoren** ungleich null. Äquivalent: Eine Abhängigkeit dreier Spalten ergäbe
einen Kernvektor mit einer Nullkoordinate und widerspräche der vollen Relation.

Wähle nun eine beliebige andere Form als \(f_1\). Ihre beiden Wurzeln sind
endlich und von null verschieden. Eine verbleibende diagonale Koordinatenänderung
legt eine davon auf eins. Nach monischer Normierung hat diese Form die Gestalt
\((x-y)(x-\ell y)\), mit \(\ell\ne0,1\). Die diagonale Änderung erhält p,
q und den Jet-Rang. Die resultierende Normalform ist genau die vorbereitete
allgemeine Siebenparameterkarte.

Alle verwendeten Operationen sind invertierbar. Sie erhalten die zehn
verschiedenen Wurzeln, die beiden Rangbedingungen, volle Unterstützung,
Produktmitgliedschaft und die intrinsischen Nichtnullbedingungen aus R37.
Die Abdeckung gilt geometrisch über einem algebraischen Abschluss. Eine
Normalisierung über dem ursprünglichen rationalen Grundkörper wird nicht
behauptet oder für die Untersuchung geometrischer Leere benötigt.

## 4. Geprüfte Quellen und Einordnung

Die verwendeten allgemeinen Wronskian-Tatsachen sind bekannte Resultate:

- Dan Laksov, *Wronskians and Plücker formulas for linear systems on curves*,
  Annales scientifiques de l'É.N.S. 17 (1984), 45–66, Theorem 15(ii), S. 62:
  lokale Ordnung als Summe der Verschwindungsordnungen minus Standardordnungen.
  Primärquelle tatsächlich geöffnet:
  <https://www.numdam.org/article/ASENS_1984_4_17_1_45_0.pdf>.
- Kevin Purbhoo, *Jeu de taquin and a monodromy problem for Wronskians of
  polynomials*, §1.1: Für \(V\subset\mathbb C_{n-1}[z]\), \(\dim V=d\),
  besitzt der Wronskian Grad höchstens \(d(n-d)\). Hier sind \(n=11,d=4\).
  Primärquelle tatsächlich geöffnet: <https://arxiv.org/pdf/0902.1321>.

Die Übertragung auf die fünf quadratischen Formen und die konkrete Abdeckung
der Standardkarte sind die in dieser Iteration geprüfte Anwendung. Der obige
elementare Beweis begründet alle benötigten Aussagen in Charakteristik null
auch ohne eine Übertragung des komplexen Grundkörpers einer Literaturquelle.
Es wird kein Prioritätsanspruch erhoben.

## 5. Tatsächlich ausgeführte Gegenprüfungen

`verify_wronskian_cover.py` ist ohne historische Eingabedateien ausführbar.
Der tatsächlich abgeschlossene Lauf besteht **28 exakte Prüfungen** (Exitcode 0):

- symbolische Vandermonde-Identität der fallenden Fakultäten;
- sämtliche vier Zeilen der allgemeinen Kettenregel;
- die beiden Dreiecksmatrixdeterminanten für Wronskian und zweite Jets;
- homogener Koordinatenfaktor und Grad 28;
- vollständige Prüfung der 330 möglichen verschiedenen Gradquadruple in
  \(\{0,\ldots,10\}\) und der benötigten ganzzahligen Ordnungsschranken;
- symbolische Kofaktorkernidentität einer allgemeinen 3×4-Matrix;
- direkte Rekonstruktion sämtlicher zwölf Jetkoeffizienten aus den fünften
  Potenzen sowie des expliziten Standardminors.

Die endliche Prüfung der Ordnungstupel bestätigt eine vollständig begründete
endliche Ungleichung. Sie ersetzt nicht den allgemeinen Wronskian-Beweis und
ist keine Suche nach zulässigen Konfigurationen. Zertifikat und tatsächliches
Ausführungsprotokoll stehen in `wronskian_cover_certificate.json` und
`wronskian_cover_verification.log`. Eine formale Beweisassistentenprüfung wird
nicht behauptet.

## 6. Frühere Endpunktidee und genau nächster Test

Die zuerst erwogene Endpunktreduktion ist konditional korrekt: Sind nach
\(f_0=xy\) die reduzierten Zeilen \((1,1,1,1)\) und
\((d_1^5,d_2^5,d_3^5,d_4^5)\) unabhängig, dann erzwingt die
Produktmitgliedschaft mit \(P_0=P_{10}=0\), \(P_1=1\) die Unabhängigkeit
der zusätzlichen Zeile 1. Volle Unterstützung macht anschließend jeden
Dreispaltenpivot der Zeilen 0, 1, 10 nichtnullig.

Ein Tausch der beiden Wurzeln von \(f_0\) invertiert alle \(d_i\) und kann
die Ausnahme \(d_1^5=\cdots=d_4^5\) nicht beseitigen. Eine allgemeine
Behauptung, dass Umbenennung von \(f_0\) stets diese Endpunktausnahme beseitigt,
wurde hier weder bewiesen noch widerlegt. Sie wird für die unabhängig bewiesene
Abdeckung durch die Standardzeilen 0, 1, 2 nicht benötigt; die diesbezügliche
Suche wurde deshalb beendet.

**Genau nächster Test:** Das bereits vorbereitete Vierzehngleichungssystem
`next_general_system.json` auf seiner Standardkarte mit Zeilen 0, 1, 2 an allen
angegebenen offenen Faktoren exakt entscheiden: Einheitszertifikat oder ein
zulässiger Charakteristik-null-Punkt beziehungsweise eine Komponente.
Der hier bewiesene Satz beseitigt die zuvor offene Abdeckungsfrage der
120 Rangpatches, nicht die Lösung dieses Gleichungssystems.

Die allgemeine rationale Hodge-Vermutung und die nachgelagerten Zyklus- und
Abstiegsfragen bleiben davon unentschieden. Keine offene Hodge-Aussage wird in
diesem Beweis als Hilfssatz verwendet.
