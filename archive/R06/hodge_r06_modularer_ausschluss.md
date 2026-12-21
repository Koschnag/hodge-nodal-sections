# R06 — Rationaler Split und modularer Ausschluss transzendenter Hodgeparameter

Datum: 4. Dezember 2026. Eigene Ableitung aus Standardresultaten; kein Anspruch auf erstmalige Entdeckung. Nicht unabhängig durch weitere KI-Agenten oder einen Beweisassistenten verifiziert. Die exakt ausgeführten Rechnungen sind in hodge_r06_monodromie.py reproduzierbar.

## 1. Aussage und Reichweite

Sei X_ψ ⊂ P⁵ die glatte sextische Dwork-Vierfalt Σxᵢ⁶−6ψ∏xᵢ=0, ψ⁶≠1. Sei U die rationale Rang-vier-Komponente der primitiven H⁴ für die selbstinverse Diagonalsymmetrie-Charakterklasse (0,0,0,0,3,3), wie in R05 §5. Ihre Hodgezahlen sind (0,1,2,1,0). **Behauptung:** Ist U_ψ ∩ H^{2,2}(X_ψ) ≠ 0 (U_ψ als rationaler Vektorraum verstanden), so ist ψ algebraisch über Q. Insbesondere kann dieser Block keinen transzendenten Hodgeparameter für das Kriterium R04.4 liefern.

Wir beweisen die Aussage im Folgenden mittels einer rationalen Spaltung des quadratischen Raums und algebraischer modularer Periodenabbildungen. Die Algebraizität der Hodgeklassen auf X_ψ selbst ist damit NICHT bewiesen. Die Verbindung zu elliptischen Kurven ist eine rationale Hodge-/Periodenidentifikation, keine konstruierte algebraische Korrespondenz auf X_ψ. Diese Unterscheidung ist wesentlich.

## 2. Hypergeometrische Monodromie und rationale Struktur

Die vierdimensionale Periodengleichung R05 lautet

D(D−1)(D−3)(D−4)W = ψ⁶(D+1)³(D+4)W, D=ψ∂_ψ.

Ihre Herleitung beruht auf der Entwicklung von Res(x₄³x₅³ Ω/F_ψ²) bei ψ=0. Die exakten R05-Rekursionen wurden erneut als Regressionstest für diese Eingabegleichung ausgeführt (32 nichtverschwindende Rekursionswerte, 18 Nullterme des Rang-vier-Blocks); keine neue mathematische Aussage wird aus diesem Wiederholungstest abgeleitet. Die vier Anfangsresiduen sind unabhängig, daher ist die Periodenabbildung vom Raum flacher Klassen zum Lösungsraum ein Isomorphismus über C.

Auf der punktierten Basis ψ≠0 setze t=ψ⁶, θ=t∂_t und y=ψ W. Dann lautet die Gleichung exakt

(θ−1/6)(θ−1/3)(θ−2/3)(θ−5/6)y = t θ³(θ+1/2)y.

Die Normierung y besitzt eine rationale Betti-Abstammung auf T=P¹\{0,1,∞}: Für eine primitive sechste Einheitswurzel ζ ist die Abbildung x₀↦ζ x₀ ein Isomorphismus X_{ζψ}→X_ψ; er kommutiert mit der Charakterprojektorgruppe. Sein Pullback von ω_ψ=Res(x₄³x₅³ Ω/F_ψ²) ist ζ ω_{ζψ}, weil Ω den Determinantenfaktor ζ erhält. Folglich ist ψω_ψ unter der Deckgruppenwirkung verträglich. Die Isomorphismen wirken auf Betti-Kohomologie Q-linear und erhalten die Schnittpaarung. Deswegen existiert auf T eine rationale polarisierte lokale Struktur, deren komplexer Periodenlösungsraum die angegebene Gleichung ist. Hier wird ausdrücklich nicht aus rationalen ODE-Koeffizienten auf eine rationale Betti-Basis geschlossen.

Die Exponenten bei t=0 sind 1/6,1/3,2/3,5/6; bei t=∞ 0,0,0,1/2. Beide Parameterspektren sind disjunkt. Beukers–Heckman, Propositionen 3.2, 3.3 und Levelts Theorem 3.5 identifizieren die Monodromie (bis auf Basiswahl und übliche Schleifenkonventionen) mit den Begleitmatrizen A,B der Polynome

f=(X−1)³(X+1)=X⁴−2X³+2X−1,
g=Φ₃Φ₆=X⁴+X²+1.

A = [[0,0,0,1],[1,0,0,−2],[0,1,0,0],[0,0,1,2]],
B = [[0,0,0,−1],[1,0,0,0],[0,1,0,−1],[0,0,1,0]].

Ein komplexer Intertwiner zwischen der tatsächlichen rationalen Darstellung und dieser rationalen Begleitmatrixdarstellung erfüllt lineare Gleichungen über Q. Der Lösungsraum enthält einen invertierbaren komplexen Punkt; das Determinantenpolynom ist daher nicht identisch null auf diesem über Q definierten Raum. Ein rationaler invertierbarer Intertwiner existiert (Q-Punkte eines Q-Vektorraums sind Zariski-dicht). Die tatsächliche rationale Struktur darf somit für diese Rechnung durch die Begleitmatrixdarstellung ersetzt werden; eine etwaige duale Konvention ändert weder Spaltung noch Zariski-Abschluss.

## 3. Exakte orthogonale Spaltung und volle Monodromie

Die symmetrische Invariante ist bis auf einen Skalar eindeutig (Rang 9 des Gleichungssystems in zehn Variablen). Eine ganzzahlige Wahl ist

Q = [[2,2,−1,−4],[2,2,2,−1],[−1,2,2,2],[−4,−1,2,2]].

AᵀQA=BᵀQB=Q, det Q=81. Die Vektoren v=(1,−1,0,0), w=(0,0,1,−1) spannen eine total isotrope rationale Ebene. Q ist also nicht nur über R, sondern bereits über Q hyperbolisch gespalten (Witt-Index 2). Die tatsächliche Polarisation ist ein rationales Vielfaches dieser Form, daher ebenso gespalten. Ein expliziter Basiswechsel auf zwei hyperbolische Ebenen wird vom Prüfprogramm ausgegeben.

Lokale Monodromien: B hat Ordnung 6; A⁻¹B ist eine Reflexion der Ordnung 2 (Rang(A⁻¹B−I)=1). E=A²−I hat E³=0, E²≠0. Der Logarithmus N=E−E²/2 gehört zur Lie-Algebra des Zariski-Abschlusses, weil exp(mN)=(A²)^m für alle ganzen m und die ganzen Zahlen Zariski-dicht in A¹ sind. Die sechs Konjugierten Nᵢ=BⁱNB⁻ⁱ (0≤i<6) gehören ebenfalls dazu, sowie alle ihre Kommutatoren. Die 16×42-Matrix der flach ausgeschriebenen Nᵢ und aller geordneten Kommutatoren [Nᵢ,Nⱼ] hat Rang 6. Expliziter Nichtnullminor: bei nullbasierter Indizierung Zeilen (0,1,2,4,5,8), Spalten (0,1,2,3,7,8), Determinante −1296. Sämtliche Spalten sind Q-skew. Da dim so(Q)=6, ist die Lie-Algebra genau so(Q), und der zusammenhängende Zariski-Abschluss ist SO(Q). Dies bleibt nach Übergang zu jeder Untergruppe endlichen Index und insbesondere der ψ-Überlagerung bestehen. Keine Behauptung, die Monodromiegruppe selbst habe endlichen Index in der arithmetischen Gruppe; ihre Zariski-Dichtheit genügt.

## 4. Algebraische modulare Periodenabbildungen über Qbar

Nach Tate-Twist U(1) liegt eine polarisierte Gewicht-zwei-VHS mit Hodgezahlen (1,2,1) vor. Ihr Periodengebiet ist eine Komponente des Raums isotroper komplexer Linien mit positiver hermitescher Norm (nach Wahl des Polarisationsvorzeichens). Im gespaltenen rationalen Raum kann die Form als rationales Vielfaches der Determinante auf Mat₂(Q) geschrieben werden. Projektive isotrope Linien sind Rang-eins-Matrizen, also Punkte der Segre-Fläche P¹×P¹. Die Positivitätsbedingung auf einer solchen Linie ist ein Vorzeichen für das Produkt der Imaginärteile der beiden Koordinaten; durch einen rationalen Basiswechsel mit negativer Determinante in einem Faktor kann die gewählte Komponente als H×H geschrieben werden (H obere Halbebene). Die beiden Periodenkoordinaten τ₁,τ₂ sind holomorph. Das ist eine explizite Realisierung der gespaltenen orthogonalen Spin-Zerlegung; SO(Q) adjungiert entspricht PGL₂×PGL₂.

Die Monodromie erhält ein ganzzahliges Gitter, nämlich die Schnittmenge der rationalen Charakterkomponente mit der integralen Betti-Kohomologie modulo Torsion. Im rationalen Matrizenmodell ist dieses Gitter kommensurabel mit L=Mat₂(Z). Nach Übergang zu einer Untergruppe endlichen Index erhält die Monodromie auch L: es gibt d mit dΛ⊂L⊂d⁻¹Λ, und die endlich vielen Untergitter zwischen diesen beiden werden permutiert. Wir beschränken weiter auf die Untergruppe, welche die beiden Segre-Faktoren einzeln erhält. Ein rationaler linearer Automorphismus, der die Segre-Fläche mitsamt beiden Scharen erhält, ist bis auf Skalar P⊗R mit P,R∈GL₂(Q): dies folgt aus den beiden induzierten projektiven Automorphismen von P¹ und der Segre-Einbettung. Normiere P,R zu primitiven ganzzahligen Matrizen. Die Einträge ihres Tensorprodukts haben ggT 1, daher ist der verbleibende rationale Skalar ganzzahlig. Unimodularität auf L erzwingt aus det(P⊗R)=det(P)²det(R)² den Skalar ±1 und det(P),det(R)=±1. Da die Faktoren die gewählte Halbebene erhalten, sind beide Determinanten positiv. Die projektive Monodromie liegt jetzt in PSL₂(Z)×PSL₂(Z).

Durch erneute endliche Überlagerung können wir beide Monodromien in die Hauptkongruenzgruppen der Stufe 7 bringen. Somit erhält man von einer zusammenhängenden endlichen étalen analytischen Überlagerung C° der punktierten ψ-Basis zwei holomorphe Abbildungen

f_i:C°→Y(7)=Γ(7)\H.

C° und seine endliche Abbildung auf die ψ-Basis sind über Qbar definierbar: Riemanns Existenzsatz und Invarianz der endlichen étalen Überlagerungen unter Erweiterung algebraisch abgeschlossener Körper in Charakteristik null (SGA 1). Alternativ hat die kompaktifizierte Überlagerung über t=ψ⁶ Verzweigung nur über 0,1,∞, also handelt es sich um ein Belyi-Paar. Es geht um die Definition der Abbildung und nicht lediglich der abstrakten Kurve.

Bekannt: Y(7) ist eine algebraische Modulkurve mit voller Stufenstruktur, über Q(ζ₇) definiert. Ihre glatte projektive Kompaktifizierung X(7) hat Geschlecht 3: der Index der projektiven Hauptkongruenzgruppe ist 168, die Zahl der Spitzen 24, keine elliptischen Fixpunkte, also g=1+168/12−24/2=3. Nach Borels Erweiterungssatz (1972, Theorem A) erstrecken sich die f_i holomorph auf die glatte projektive Kompaktifizierung C→X(7), und sie sind algebraische Morphismen über C (GAGA). Die Zariski-Dichtheit aus §3 garantiert, dass beide nichtkonstant sind: eine konstante τ_i auf der universellen Überlagerung würde die entsprechende projektive Monodromie in einer Punktstabilisatorgruppe einschließen; diese ist über C eine echte algebraische Untergruppe. Konstanz von f_i würde wegen diskreter Fasern der Quotientenabbildung Konstanz von τ_i implizieren.

**Arithmetischer Abstieg der Morphismen:** Für feste glatte projektive Kurven C,X(7) über Qbar ist ein nichtkonstanter Morphismus C_C→X(7)_C ein isolierter Punkt des über Qbar definierten Hom-Schemas: sein Zariski-Tangentialraum ist H⁰(C,f_i* T_X(7)), welcher wegen deg f_i* T_X(7)=deg(f_i)(2−2g(X(7)))<0 verschwindet. Im lokal endlich typisierten Hom-Schema ist ein solcher Punkt isoliert (lokaler Ring nach Basiswechsel mit Tangentialdimension 0); eine null-dimensionale Komponente über einem algebraisch abgeschlossenen Körper hat nur Punkte über diesem Körper. Folglich sind beide f_i über Qbar definiert. Alternativ: de Franchis' Endlichkeit nichtkonstanter Abbildungen zwischen festen Kurven und Ausbreitung der Morphismen. Das schließt die entscheidende Definitionskörperlücke; bloße Borel-Algebraizität über C würde nicht genügen.

Insbesondere sind j₁=j∘f₁ und j₂=j∘f₂ rationale Funktionen auf C über Qbar. Auf C° existieren auch die beiden algebraischen elliptischen Familien als Pullback der universellen elliptischen Kurve mit Stufe 7. Die projektive Hodge-Linienidentifikation ist rational, nicht nur komplex. Falls eine exakte Tensorisomorphie der lokalen Systeme gewünscht ist, unterscheiden sich die Tensor-Monodromie der beiden Stufe-7-Familien und die orthogonale Monodromie in der rationalen Matrizenidentifikation nur um einen zentralen ±1-Charakter; dieser wird durch eine weitere endliche étale Überlagerung trivial. Der Tensor der Gewicht-eins-Hodge-Linien ist die isotrope Gewicht-zwei-Linie und bestimmt mit der rationalen Form die restliche Filtration. Damit besteht nach dieser Überlagerung eine rationale VHS-Isomorphie U(1)≅H¹(E₁)⊗H¹(E₂), mit den gegebenenfalls durch Symplektik identifizierten dualen Faktoren. Wir behaupten NICHT, dass diese Isomorphie von einer algebraischen Korrespondenz zwischen den Varietäten induziert wird.

## 5. Alle nichttrivialen Hodgeparameter dieses Blocks sind algebraisch

Für einen nichtnull rationalen Vektor v ist die Hodge-Bedingung in Gewicht zwei genau die Orthogonalität zur isotropen H^{2,0}-Linie (die konjugierte Gleichung folgt aus Rationalität). Im Matrizenmodell lautet sie für gewisse rationale a,b,c,d, nicht alle null,

 a τ₁τ₂ + b τ₁ + c τ₂ + d = 0.

Die Koeffizientenmatrix muss Rang 2 haben: Rang 1 würde die linke Seite in zwei nichtnull reelle Linearformen der einzelnen Halbebenenvariablen faktorisieren, und keine davon hat in H eine Nullstelle. Somit gilt τ₂=mτ₁ mit m∈PGL₂⁺(Q), die Positivität folgt daraus, dass beide Variablen in H liegen. Normiere m auf eine primitive ganzzahlige Matrix positiver Determinante n. Die elliptischen Kurven sind dann zyklisch n-isogen (Smith-Normalform mit Elementarteilern 1,n), also Φ_n(j₁,j₂)=0, wobei Φ_n das klassische modulare Polynom über Z ist.

Für kein n kann die rationale Funktion Φ_n(j₁,j₂) auf C identisch null sein. Andernfalls gilt auf der zusammenhängenden universellen Überlagerung für jeden Punkt eine Beziehung τ₂=mτ₁ mit einem aus der abzählbaren Menge der zulässigen rationalen Matrizen. Wenn keine dieser holomorphen Gleichungen identisch erfüllt wäre, wäre jede Nullstellenmenge diskret und abzählbar; ihre abzählbare Vereinigung könnte nicht die ganze Überlagerung überdecken. Es gäbe also ein festes m mit τ₂=mτ₁ identisch. Äquivarianz liefert dann für jede Schleife γ die Identität ρ₂(γ)m τ₁(z)=mρ₁(γ)τ₁(z). Da τ₁ nichtkonstant ist, folgt als Möbius-Identität ρ₂(γ)=mρ₁(γ)m⁻¹. Die projektive Monodromie wäre in einem echten Diagonalgraphen enthalten. Widerspruch zur vollen Lie-Algebra so(2,2) aus §3.

Die nichtnull Funktion Φ_n(j₁,j₂) über Qbar hat ausschließlich algebraische Nullstellen auf C. Jeder betrachtete Hodgepunkt besitzt einen Lift zu C° und ist Nullstelle einer solchen Funktion. Da die Abbildung C°→ψ-Basis über Qbar definiert ist, folgt ψ∈Qbar. Der entfernte Fermatpunkt ψ=0 ist bereits algebraisch. Das beweist die Behauptung für alle glatten Fasern und alle nichtnull rationalen Klassen dieses Blocks, nicht nur in einer Umgebung des Fermatpunktes. Die Dichtheit aus R05 ist damit kompatibel: die dichte Menge besteht aus algebraischen Punkten. Der arithmetische Gegenbeweisweg ist für diesen Block abgeschlossen.

## 6. Prüfungen, Quellen, offene Fragen

- SymPy, hodge_r06_monodromie.py, Exitcode 0: Begleitmatrizen und Spektren, ggT der Polynome, invariante Form, Eindeutigkeit, explizite hyperbolische Basis, lokale Monodromie, 6×6-Nichtnullminor, Rang 6 und Q-skew-Eigenschaft sämtlicher Lie-Spalten, Geschlecht von X(7) exakt geprüft. Die geometrischen Schlüsse sind theoretische Ableitungen aus diesen Zertifikaten und den genannten Sätzen; keine numerischen Perioden oder endliche Suche als Beweis. R05-Regressionsskript ebenfalls Exitcode 0.
- F. Beukers, G. Heckman, Monodromy for the hypergeometric function nF(n−1), Invent. Math. 95 (1989), 325–354, Propositionen 3.2, 3.3, Theorem 3.5 (Levelt). https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf — Originalseiten 331–332 einschließlich Seitenbildern geprüft.
- A. Borel, Some metric properties of arithmetic quotients of symmetric spaces and an extension theorem, J. Differential Geometry 6 (1972), 543–560, Theorem A. https://doi.org/10.4310/jdg/1214430642 — Originaltext geprüft; der Seitenbildabruf lieferte eine HTML-Zwischenseite.
- M. Baker, E. González-Jiménez, J. González, B. Poonen, Finiteness results for modular curves of genus at least 2, Amer. J. Math. 127 (2005), 1325–1387, §5.3, Theorem 5.7. https://math.mit.edu/~poonen/papers/finiteness.pdf — Originalseite 21 einschließlich Seitenbild geprüft; die verwendete Abstiegsargumentation ist zusätzlich direkt über den negativen Tangentialraum ausgeschrieben.
- SGA 1, Revêtements étales et groupe fondamental, Exp. XIII (Grundgruppeninvarianz in Charakteristik 0 für glatte offene Kurven); Standardresultat. Alternativer Belyi-Abstieg des Paares vgl. https://www.dam.brown.edu/people/mumford/alg_geom/papers/AGII.pdf , IX §2 (Satz über Kurven; für den Paar-Abstieg ist die stärkere Standardform bzw. SGA 1 erforderlich). Kein Rückgriff auf HC.
- Klassische modulare Polynome und zyklische Isogenien: https://math.mit.edu/~drew/ClassicalModPolys.html . Die polynomielle Relation betrifft nur die elliptischen Faktoren, nicht Zyklusklassen auf X_ψ.
- Separate KI-Prüfagenten waren in diesem Lauf nicht verfügbar. Kein fachlich unabhängiges Peer Review; kein Originalitätsanspruch. Die allgemeine rationale HC bleibt offen; weder ein Gegenbeweis noch ein vollständiger Beweis für alle Klassen des Dwork-Blocks folgt.

## 7. Genau nächster Test R07 (Ansatzwechsel)

Den modular ausgeschlossenen Rang-vier-Block nicht weiter nach transzendenten Hodgepunkten durchsuchen. Stattdessen algebraische Realisierung eines konstanten Hodgeblocks versuchen: wähle den Diagonalcharakter c=(0,1,2,2,3,4) und seinen inversen Charakter. Die Fermat-Monomenumeration ergibt für c genau das Monom mit Exponenten (0,1,2,2,3,4) (Grad 12); auch der inverse Charakter hat genau einen mittleren Hodgegrad. Der rationale Block hat daher Rang zwei und durchgehend Typ (2,2). Seine polarisierte integrale Monodromie ist endlich (definite Form, diskrete ganzzahlige Gruppe), sodass die VHS nach endlicher étaler Überlagerung konstant ist. Dies allein ist kein Algebraizitätsbeweis. Die Exponenten plus eins (1,2,3,3,4,5) lassen sich am Fermatpunkt in komplementäre Paare zerlegen. Nächster konkreter Test: berechne den Charakterprojektor einer entsprechenden Fermat-Ebene und versuche, diesen projizierten Zyklus durch explizite Gleichungen bzw. eine algebraische Korrespondenz in der Dwork-Familie zu realisieren; prüfe, ob er den rationalen Rang-zwei-Block spannt. Die nötige variationale Algebraizität nicht als Lemma annehmen. Bei negativem Befund genau den algebraischen Flaschenhals festhalten. Dieser Weg untersucht eine andere Hodge-Struktur und ein anderes Hindernis als R06.
