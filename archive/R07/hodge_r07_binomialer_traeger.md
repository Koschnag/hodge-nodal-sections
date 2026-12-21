# R07 — Trägerausschluss und exakter Knotendefekt auf binomialen Hyperflächenschnitten

Datum: 4. Dezember 2026. R06 §7 legt den Rang-zwei-Block fest. Der folgende Beweisversuch ist eine eigene Ableitung aus Standardresultaten und exakten Rechnungen; keine Behauptung über Originalität oder unabhängiges Peer Review.

## 1. Aussage und Voraussetzungen

Sei X_ψ ⊂ P⁵ die glatte sextische Dwork-Vierfalt Σx_i⁶−6ψ∏x_i=0, ψ⁶≠1. Sei h die Hyperflächenklasse. Die Gruppe G={ (ζ_i)∈μ₆⁶ : ∏ζ_i=1 }/μ₆ wirkt auf der Familie. Der Charakter mit Exponenten a=(1,2,3,3,4,5), äquivalent zu c=(0,1,2,2,3,4), und sein Inverses bestimmen den rationalen Rang-zwei-Block U⊂H⁴_prim. Es handelt sich durchgehend um eine Hodge-Struktur vom Typ (2,2). Ziel: die Fermat-Repräsentanten dieses Blocks konstruktiv fortsetzen.

**Ergebnis A:** Am Fermatpunkt erzeugt der rationale Charakterprojektor einer bestimmten Ebene zusammen mit einem G-Translat den gesamten Block U; die Gramdeterminante ist 1/12. Die Ebene selbst kann nicht einmal in erster Ordnung in die Dwork-Richtung deformiert werden.

**Ergebnis B (stärker als der zunächst geplante Trägertest):** Für ψ≠0 und ψ⁶≠1, i≠j, λ∈C*, sei Y=X_ψ∩{x_i=λx_j}. Ist

(1+λ⁶)² ≠ 4ψ⁶λ⁶,

so hat JEDE algebraische Fläche in Y auf X_ψ eine Klasse proportional zu h². Insbesondere können beliebige endliche rationale Kombinationen von Flächen, die jeweils in solchen Schnitten liegen, U nicht erzeugen. Das umfasst sämtliche 90 Fermat-Auslöschungshyperebenen λ⁶=−1, nicht nur den ausgewählten Charakter und nicht nur Flächen eines beschränkten Grades. Dies ist ein eingeschränkter Trägerausschluss, kein allgemeiner Nichtalgebraizitätsnachweis.

**Ergebnis C:** Die verbleibenden binomialen Schnitte, für die Gleichheit gilt, sind projektiv isomorph zur festen nodalen Sextik in P⁴

Y* : 2t⁶+u⁶+v⁶+w⁶+s⁶−6t²uvws=0.

Sie haben genau 216 gewöhnliche Doppelpunkte und Defekt b₄−b₂=12. Ihre rationale vierte Homologie ist vollständig durch algebraische Flächen erzeugt. Somit lässt sich die Frage nach Zyklenträgern auf diesen besonderen Schnitten auf einen konkreten Homologie-Pushforward reduzieren. Dessen Rang im Zielblock U ist noch NICHT bestimmt.

## 2. Fermatprojektor und direkte Deformation

Bekannt: Am Fermatpunkt sind die primitiven H⁴-Eigenräume der vollen Diagonalgruppe durch Exponenten b_i∈{1,...,5}, Σ b_i≡0 mod 6, parametrisiert (Griffiths-Residuen und Fermat-Jacobianring). Bei Σ b_i=18 liegt Hodge-Typ (2,2) vor. Auf G werden Exponenten identifiziert, die sich um eine gemeinsame Konstante mod 6 unterscheiden. Die sechs Verschiebungen von a enthalten nur eine mit sämtlichen Einträgen ungleich null: a selbst. Entsprechendes gilt für −a, das modulo 6 zu (5,4,3,3,2,1) wird. Beide sind verschieden modulo gemeinsame Verschiebung. Die Galoisgruppe von Q(ζ₆) vertauscht beide. Somit ist e=e_a+e_−a ein rationaler idempotenter Charakterprojektor auf einen Rang-zwei-Raum. Da die G-Wirkung über der glatten Familie definiert ist, bleiben Ränge der Eigenräume und deren Hodgezahlen lokal konstant; die Basis C\{ψ⁶=1} ist zusammenhängend. Der Block bleibt Typ (2,2). Seine endliche Monodromie folgt aus dem definiten primitiven Schnittprodukt und der Erhaltung eines Gitters; eine algebraische Fortsetzung der Klasse folgt daraus NICHT.

Wähle die drei Paare (0,5),(1,4),(2,3). Für λ₁⁶=λ₂⁶=λ₃⁶=−1 definiert x_i=λ_k x_j je Paar eine Ebene P⊂X₀. Die vollen 216 Paarverhältnistranslate werden durch r∈(Z/6)³ parametrisiert. Setze ζ=ζ₆. Weil die Exponenten der Paarpartner komplementär sind, ist der volle Diagonalcharakter auf dem Stabilisator der Ebene trivial. Die Projektion auf a ist daher genau die normierte Fourier-Summe (1/216) Σ_r ζ^{−Σ a_i r_k}[P_r]. Auf primitiver Kohomologie stimmt sie mit der G-Projektion überein, da kein anderer gültiger Fermat-Charakter dieselbe G-Restriktion hat. Die triviale Hyperflächenklasse wird ohnehin von beiden nichttrivialen Projektoren getötet. Das inverse Vorzeichen führt zur konjugierten Summe.

Nach Aljovin–Movasati–Villaflor Loyola, §3.1, Gl. (6), ist P·P_r=(1−(−5)^k)/6, wobei k die Zahl übereinstimmender Paarverhältnisse bezeichnet (Schnittdimension k−1). Der Fourier-Schnitt mit P ergibt

Σ_r ζ^{−Σ a_i r_k}(P·P_r) = −(1/6)∏_{k=1}³(−5+Σ_{r_k=1}⁵ζ^{−a_i r_k}) = −(1/6)(−6)³=36,

da alle a_i in diesen Paaren ungleich null mod 6 sind und der konstante Term der Schnittformel Fourier-Summe null ergibt. Also P·e_a P=P·e_−a P=1/6. Der rationale Projektor e ist selbstadjungiert, daher (eP)²=P·eP=1/3. Wähle g∈G mit Diagonale (ζ,ζ⁻¹,1,1,1,1), sodass χ_a(g)=ζ^(1−2)=ζ⁻¹. Für V=eP sind V·gV=(ζ+ζ⁻¹)/6=1/6 und (gV)²=1/3 (bei anderer Wirkungskonvention werden die Eigenwerte vertauscht). Die Gramdeterminante 1/9−1/36=1/12 ist positiv. V,gV bilden somit eine rationale Basis von U₀ und sind als rationale Linearkombinationen von Ebenen algebraisch.

**Der geplante direkte Ebenenweg scheitert:** Bei einem infinitesimalen Dwork-Parameter ε mit ε²=0 müsste die Änderung der Ebene in P⁵ (Normalbündel O(1)^⊕3) den Term −6∏x_i|_P kompensieren. Auf P ist dieser Term ein von null verschiedenes Vielfaches von t²u²v² in drei homogenen Koordinaten. Die lineare Normalabbildung der Fermatgleichung hat Bild (t⁵,u⁵,v⁵)_6, denn die Normalableitungen der drei komplementären Paare sind von null verschiedene Vielfache der fünften Potenzen. Das Monom t²u²v² liegt nicht im Bild. Dies ist eine tatsächliche relative Obstruktion erster Ordnung für jede solche einzelne Ebene; kein Schluss für ihre projizierte Klassenkombination.

## 3. Beweis des Trägerausschlusses

Schreibe x_i=λx_j, x_j=t, die übrigen Koordinaten u,v,w,s. Dann ist Y eine Sextik in P⁴ mit Gleichung

A t⁶+u⁶+v⁶+w⁶+s⁶−B t²uvws=0, A=1+λ⁶, B=6ψλ.

Für diesen Abschnitt gilt B≠0. Auf dem offenen Torus s=1, t,u,v,w≠0 lautet das Laurentpolynom

f=A t⁶+u⁶+v⁶+w⁶+1−B t²uvw.

### 3.1 Fall A=0

Das Newtonpolytop besitzt die fünf Ecken 0,(0,6,0,0),(0,0,6,0),(0,0,0,6),(2,1,1,1). Die Determinante der vier Nichtnullvektoren ist 432, also sind sie affin unabhängig. Jede Teilmenge dieser Exponenten ist affin unabhängig. Für eine Gesichtsgleichung kann somit der Vektor der nichtverschwindenden Monomwerte nicht gleichzeitig die Gleichung und alle logarithmischen Ableitungen zum Verschwinden bringen: die erweiterten Exponentenvektoren (1,m) sind linear unabhängig. Das gilt auch für das ganze Polytop. Die Laurent-Hyperfläche Z=Y∩{alle Koordinaten ≠0} ist somit nichtdegeneriert im Sinne von Danilov–Khovanskii; sie ist glatt von Dimension 3 in T=(C*)⁴.

Bekannt (Danilov–Khovanskii, Prop. 3.9 und duale Formulierung in Bem. 3.10): H^i(T,Q)→H^i(Z,Q) ist ein Isomorphismus für i<3. Für i=2 ist dies ein Isomorphismus gemischter Hodge-Strukturen, weil die natürliche Restriktion eines algebraischen Morphismus zugrunde liegt. H²(T,Q)=Q(−2)^6 ist rein vom Gewicht 4 und Typ (2,2). Die Klasse eines algebraischen Divisors auf dem glatten Z ist ein Bild von Q(−1) (via erste Chernklasse) in H²(Z,Q). Ein Morphismus gemischter Hodge-Strukturen von reinem Gewicht 2 nach reinem Gewicht 4 ist null. Somit verschwindet die Einschränkung jeder Flächenfundamentalklasse auf Z in H⁽BM⁾₄(Z,Q) durch Poincaré-Dualität. Flächen, die nicht Z treffen, haben ohnehin Restriktion null.

Die Borel–Moore-Lokalisierungssequenz für den geschlossenen Rand D=Y\Z liefert Exaktheit

H⁽BM⁾₄(D,Q) → H⁽BM⁾₄(Y,Q) → H⁽BM⁾₄(Z,Q).

D hat Dimension höchstens 2, da keine Koordinatenhyperfläche eine Komponente von Y ist (die Einschränkung der Sextik auf jede Koordinatenhyperfläche in P⁴ ist nicht das Nullpolynom). Seine oberste vierte Homologie wird von den irreduziblen zweidimensionalen Komponenten erzeugt. Jede solche Komponente liegt in einem Koordinatenschnitt D_i=X_ψ∩{x_i=0}, einer glatten Fermat-Sextikdreifalt in P⁴. Nach klassischem schwachen Lefschetz ist H²(D_i,Q)=Q h|_{D_i}; mittels Poincaré-Dualität ist H₄(D_i,Q) daher eindimensional. Der Pushforward nach X_ψ entspricht in Kohomologie einem Vielfachen von h², da D_i selbst ein Hyperflächenschnitt ist. Also wird auch jede Fläche auf Y nach Pushforward eine Klasse proportional zu h². Dies verwendet weder Faktorialität von Y noch Auflösung seiner Randsingularitäten. Insbesondere gilt es für alle λ mit λ⁶=−1, für alle 15 ungeordneten Koordinatenpaare und alle 6 Verhältnisse, also 90 Hyperebenen.

### 3.2 Fall A≠0: exakte Singularitätsbedingung

In P⁴ besitzt Y keine Rand-Singularität: bei t=0 ist mindestens eine der vier übrigen Koordinaten ungleich null und ihre partielle Ableitung ist eine nichtnull fünfte Potenz. Wenn eine der übrigen Koordinaten null und t≠0 ist, ist die t-Ableitung 6At⁵≠0. Alle möglichen Singularitäten liegen daher im Torus. Dort sind die logarithmischen Ableitungen äquivalent zu

6At⁶=2Bt²uvw, 6u⁶=6v⁶=6w⁶=Bt²uvw.

Setze q=Bt²uvw/6. Dann At⁶=2q, u⁶=v⁶=w⁶=q, f=1−q. Also q=1 an jedem singulären Punkt. Daraus folgen t⁶=2/A, u⁶=v⁶=w⁶=1, Bt²uvw=6. Die sechste Potenz der letzten Gleichung ergibt B⁶(2/A)²=6⁶, äquivalent zu A²=4(ψλ)⁶. Umgekehrt, wenn diese Bedingung gilt, wähle t₀⁶=2/A und dann u₀v₀w₀=6/(Bt₀²), was wegen der Bedingung eine sechste Einheitswurzel ist. So existiert ein singulärer Punkt mit den genannten Gleichungen. Die Bedingung ist also notwendig UND hinreichend.

Wenn A≠0 und A²≠4ψ⁶λ⁶, ist Y glatt und der klassische schwache Lefschetz-Satz gibt H²(Y,Q)=Q h|_Y. Seine Flächenklassen haben deshalb nach Pushforward in X_ψ ausschließlich die Richtung h². Zusammen mit 3.1 ist Ergebnis B vollständig bewiesen.

## 4. Ausnahmeschnitte: 216 Knoten und Defekt 12

Wenn A²=4ψ⁶λ⁶, ist A≠0. Wähle einen oben konstruierten singulären Toruspunkt (t₀,u₀,v₀,w₀,1) und skaliere die vier Variablen mit diesen Werten. Dann wird At₀⁶=2, u₀⁶=v₀⁶=w₀⁶=1, Bt₀²u₀v₀w₀=6 und die Gleichung wird exakt zur in Ergebnis C genannten Normalform Y*. Die Singularitätsanalyse ergibt in der Karte s=1 genau die Menge N={ (t,u,v,w)∈μ₆⁴ : t²uvw=1 }, also 6⁴/6=216 Punkte. Die logarithmische Hessematrix an jedem davon ist

H=diag(72,36,36,36)−6zzᵀ, z=(2,1,1,1)ᵀ.

Mit der Determinantenlemma ergibt sich det H=(72·36³)(1−6(4/72+3/36))=559872 ≠0. Logarithmische lokale Koordinaten sind auf dem Torus reguläre analytische Koordinaten, somit handelt es sich sämtlich um gewöhnliche Doppelpunkte. Andere Singularitäten gibt es nach 3.2 nicht. Die Sextik ist reduziert und irreduzibel: mehrere hypersurfaciale Komponenten in P⁴ hätten einen mindestens zweidimensionalen singulären Schnitt, und eine nichtreduzierte Komponente wäre vollständig singulär. Für jedes Koordinatenpaar hat die Gleichung für y=λ⁶ die Form y²+(2−4ψ⁶)y+1=0. Ihre Diskriminante 16ψ⁶(ψ⁶−1) ist unter den Voraussetzungen nicht null; die beiden Wurzeln sind nicht null. Daher gibt es genau zwölf Verhältnisse pro Paar und insgesamt 180 verschiedene Ausnahmeschnitte in jeder solchen Faser.

### 4.1 Exakter Defekt

Bekannt: Für eine nodale Hypersurface in P⁴ vom Grad d ist δ=b₄−b₂=#N−rank(ev_{2d−5}), wobei ev die Auswertung homogener Formen auf den Knoten ist (Kloosterman, Proposition 3.7). Hier ist der Grad 7; die Karte s=1 identifiziert die 330 Monome mit allen nichtnegativen Exponenten m∈Z⁴ mit Σm_i≤7. N ist die endliche abelsche Gruppe ker(χ_{(2,1,1,1)}: μ₆⁴→μ₆). Die Auswertung des Monoms m ist exakt der Charakter χ_m auf N. Zwei solche Funktionen sind gleich genau dann, wenn die Exponenten modulo 6 sich um ein Vielfaches von (2,1,1,1) unterscheiden. Verschiedene Charaktere sind über C linear unabhängig (Orthogonalität). Somit ist der Rang gleich der Zahl der von diesen Monomen getroffenen Restklassen, keine numerische Approximation.

Das ausgeführte Programm enumeriert alle 216 Charakterklassen und die 330 Monome; genau 204 Charaktere werden getroffen, zwölf fehlen. Die fehlenden Repräsentanten (lexikographisch kleinste Vertreter) sind im Python-Ausgabecode festgehalten. Ein unabhängiger modularer Gaußtest der 216×330-Auswertungsmatrix über F₁₃ mit primitiver sechster Einheitswurzel 4 ergibt ebenfalls Rang 204. Daher ist δ=216−204=12. Da b₂=1 (schwaches Lefschetz für projektive Hypersurfaces), ist b₄=13. Die Zahl betrifft die gesamte Homologie von Y*, nicht schon das primitive Bild in X_ψ.

### 4.2 Alle rationalen Homologieklassen H₄(Y*,Q) sind algebraisch

Blase die 216 Knoten auf, π:Ŷ→Y*. Der Blow-up eines gewöhnlichen dreidimensionalen Doppelpunkts ist glatt und hat als Ausnahmefläche eine glatte Quadrik P¹×P¹. Die Ausnahmeflächen E sind disjunkt. Die Diskriminantenquadratsequenz (vgl. Kloosterman, Beweis Prop. 3.3) liefert die Exaktheit von H²(Y*,Q)→H²(Ŷ,Q)→H²(E,Q); H²(Y*,Q)=Q h ist Typ (1,1) und H²(E,Q) ist ebenfalls ausschließlich Typ (1,1). Damit ist H^{2,0}(Ŷ)=0 und wegen komplexer Konjugation auch H^{0,2}(Ŷ)=0. Nach Lefschetz (1,1) ist H²(Ŷ,Q) vollständig durch Divisoren erzeugt. Poincaré-Dualität auf der glatten projektiven Dreifalt Ŷ identifiziert diese mit H₄(Ŷ,Q). Die Homologiesequenz des Diskriminantenquadrats (oder die relativen Sequenzen für (Ŷ,E) und (Y*,N), deren Quotientenräume durch π identifiziert sind) zeigt, dass π_*:H₄(Ŷ,Q)→H₄(Y*,Q) surjektiv ist, weil H₃(E,Q)=0 und H₄(N,Q)=0. Eigentliche Pushforwards von Flächenfundamentalklassen sind wiederum algebraische Zyklusklassen (bei Dimensionsverlust null). Somit ist die gesamte H₄(Y*,Q) algebraisch erzeugt. Das ist eine Anwendung bekannter Sätze in Dimension drei, nicht der Hodge-Vermutung für X_ψ.

## 5. Prüfungen und nächster Test

Tatsächlich ausgeführt: hodge_r07_binomial.py, Exitcode 0. Exakte Verschiebungsprüfung beider Charaktere, Fourier-Summe in Q[z]/(z²−z+1) mit Ergebnis 36, Gramdeterminante 1/12, Normalmonom, Simplexdeterminante 432, Knotenhessian 559872, 216 Knoten, exakter Charakterzählrang 204, unabhängiger modularer Auswertungsrang 204. Keine Gleitkommaentscheidung. Die Programmkontrollen ergänzen den geometrischen Beweis; sie ersetzen nicht die MHS- und Lokalisierungsargumente. Separate KI-Prüfagenten standen im verfügbaren Werkzeugsatz nicht zur Verfügung. Selbstprüfung erfolgte durch zwei verschiedene Wege im Fourier-/Defektschritt; eine unabhängige fachliche Begutachtung bleibt ausstehend.

Primärquellen geprüft:
- Aljovin–Movasati–Villaflor Loyola, *Integral Hodge conjecture for Fermat varieties*, arXiv:1711.02628, §3.1, Gl. (6): https://arxiv.org/abs/1711.02628 (Originaltext der Autoren).
- Movasati–Villaflor Loyola, *Periods of linear algebraic cycles*, arXiv:1705.00084, §1 und Fermatperioden: https://arxiv.org/abs/1705.00084 . Die konkrete Fourier-Norm ist oben eigenständig hergeleitet.
- Danilov–Khovanskii, *Newton polyhedra and an algorithm for computing Hodge-Deligne numbers*, Math. USSR Izv. 29 (1987), §3.9–3.11, S. 289 (Originalseite als Seitenbild geprüft): https://www.math.toronto.edu/askold/1986-Izvestiya-5-english-s-Danilovym.pdf . Der Satz betrifft voll-dimensionale nichtdegenerierte Newtonpolytope; beides ist in §3.1 überprüft.
- Kloosterman, *Maximal families of nodal varieties with defect*, Math. Z. 300 (2022), Prop. 3.3, Def. 3.4, Rem. 3.5, Prop. 3.7: https://doi.org/10.1007/s00209-021-02814-7 . Originaltext der Zeitschrift geprüft. Standardresultate: Poincaré-Dualität, schwaches Lefschetz, Lefschetz (1,1), Funktorialität und Striktheit gemischter Hodge-Strukturen, Borel–Moore-Lokalisierung. Keine der Aussagen setzt allgemeine rationale HC voraus.

**Genau nächster Test R08:** Berechne die Komposition H₄(Y*,Q)→H₄(X_ψ,Q)→U_ψ unter Poincaré-Dualität für die 180 besonderen binomialen Schnitte. Wegen der G-Äquivarianz genügt ein einziger nachgewiesener nichtnull projizierter rationaler Vektor: der Block U ist eine irreduzible zweidimensionale rationale G-Darstellung, daher spannen seine G-Translate U. Wegen §4.2 wäre dies bereits ein algebraischer Realisierungsbeweis für diesen Block, ohne explizite Gleichungen jedes Flächenvertreters. Umgekehrt wäre das Verschwinden aller 180 Kompositionen nur ein Trägerausschluss, kein Gegenbeweis. Konkrete erste Teilrechnung: Bestimme für jedes Paar den auf G_{ij} (Stabilisator x_i=λx_j) restringierten Zielcharakter und den tatsächlichen G_{ij}-Modul der Defektkohomologie. Die zwölf fehlenden Monomcharaktere aus der Auswertung dürfen nicht ohne Prüfung der Determinanten-/Residuen-Twists und Dualisierung mit den Defekt-Homologiecharakteren identifiziert werden. Erst danach Nichtnull-Pushforward prüfen (z.B. über die Spezialisierung ψ→0 der 180 Schnitte oder eine geometrisch konstruierte Weildivisor-Klasse). Dieses ist ein endlicher und präziser Test, nicht die Behauptung, alle algebraischen Zyklen auf X_ψ seien dort getragen.

**Offene Lücke:** Weder ein algebraischer Repräsentant der Klasse auf nichttrivialen Dwork-Fasern noch ein Gegenbeweis der allgemeinen HC wurde gefunden. Der Ausschluss in §3 ist allgemein bezüglich Flächen auf den angegebenen Trägern, aber keine Beschränkung auf alle möglichen Träger. Die zwölf Defektrichtungen auf Y* müssen nicht in U ankommen. Kein Fortschrittsprozentsatz, keine Annahme eines Durchbruchs.

Die vollständige R06-Fortsetzung wird mit diesem R07-Eintrag als neue dauerhafte Datei erhalten.
