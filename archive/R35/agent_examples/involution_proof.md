# Unabhängiger Gegencheck: voller Fünfträger und Doppeltransposition

Datum: 5. Dezember 2026. Eigenständige elementare Herleitung; kein Gebrauch der Hodge-Vermutung oder früherer Chow-Behauptungen. Autorrolle: paralleler Prüfagent `five_support_examples`. Die beiden Involutionstypen werden vollständig behandelt, nicht nur eine parametrisierte Familie.

## Satz

Sei F ein algebraisch abgeschlossener Körper der Charakteristik null. Seien f_0,...,f_4 binäre Quadriken mit zehn verschiedenen projektiven Nullstellen. Angenommen, der Spann V ihrer fünften Potenzen habe Dimension vier, seine eindeutige Relation habe alle fünf Koeffizienten ungleich null, und P=∏f_i liege in V. Dann gibt es **keine nichttriviale projektive Involution auf P¹**, die die fünf Formlinien mit Permutationstyp (12)(34)(0) permutiert.

Die Zusatzbedingung, dass die Quadriken selbst Rang drei haben, wird für den Ausschluss nicht gebraucht. Der Satz behauptet nichts über Konfigurationen ohne solche Involution und nichts über die allgemeine Hodge-Vermutung.

## Allgemeine Paritätsreduktion

Die involutionsfixierte Form f_0 hat zwei verschiedene Wurzeln. Die Involution fixiert sie entweder einzeln oder vertauscht sie. Unabhängige nichtnull Formskalierungen ändern Rang, Träger der Potenzrelation und Produktbedingung nicht. Man darf die bewegten Formen so wählen, dass sie jeweils durch den gewählten linearen Repräsentanten der Involution exakt vertauscht werden.

Da der Potenzkern eindimensional und stabil ist und sein Koeffizient bei f_0⁵ nicht verschwindet, liegt die Relation im Eigenraum, dem f_0⁵ angehört. Der zugehörige Eigenraum in V ist zweidimensional und wird von f_0⁵ und einer Paarsumme beziehungsweise Paardifferenz aufgespannt. Das Produkt P gehört demselben Eigenraum an: Die beiden Paarprodukte sind invariant, der Eigenwert ist der von f_0.

## Typ I: die beiden Wurzeln von f_0 werden einzeln fixiert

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

## Typ II: die beiden Wurzeln von f_0 werden vertauscht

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

### Ausnahme ρ=−1

Hier C₃=C₁=0. Proportionalität der nichtkonstanten Koeffizienten erzwingt C₃(σ,e)=C₁(σ,e)=0. Falls σ≠−1, ist auch σ²−σ+1≠0; deshalb e²=−σ/2. Dies ergibt jedoch C₁(σ,e)=−15σ²(σ+1)/4≠0. Also σ=−1.

Nun C₂/C₄=2b²−8, und dieselbe Proportionalität ergibt e²=b². Damit werden zwei Formlinien wiederholt, im Widerspruch zu zehn verschiedenen Wurzeln. Der Fall σ=−1 ist durch Paarvertauschung genauso ausgeschlossen.

### Die primitiven zehnten Einheitswurzeln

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

## Tatsächlich ausgeführte Prüfung und Grenzen

`involution_certificate.py` expandiert die Quadrikpotenzen exakt, verifiziert die Laurentpolynomumrechnung und alle angegebenen Koeffizienten, prüft die notwendige Gleichungsreduktion, berechnet in den vier zyklotomischen Fällen die drei linearen Gleichungen und ihre eindeutigen Lösungen, und liefert inverse Polynome modulo Φ₁₀ für die nichtverschwindenden Widerspruchsterme. Ausschließlich SymPy-Rational-/Polynomarithmetik, keine Näherungswerte. Ein erster Assertionslauf benutzte strukturelle Gleichheit anstelle expandierter Differenzen und wurde entsprechend korrigiert; kein mathematischer Satz änderte sich.

Eine explorative Gröbnerrechnung mit den sechs notwendigen Koeffizientbedingungen ergab zuvor viermal das Einheitsideal. Der vorstehende Beweis benötigt diese Gröbnerrechnung nicht; das endgültige Zertifikat benutzt nur die kleinen linearen Systeme und explizite Polynomidentitäten.

Dies schließt den gesamten Doppeltranspositionsast **unter dem vollen Fünfträger und der Produktbedingung** aus. Es ist keine Aussage, dass sämtliche Rang-vier-Konfigurationen ausgeschlossen seien. Der Vierträgerast bleibt selbstverständlich möglich, wie die erste Fallanalyse an der Randbedingung k=0 ausdrücklich zeigt. Auch das Fehlen dieser Symmetrie ist kein Nachweis einer nichtsymmetrischen Familie.
