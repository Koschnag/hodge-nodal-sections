# Unabhängiger Audit: Transposition und endlicher Formstabilisator

Datum: 5. Dezember 2026. Auftrag: Gegenprüfung des Root-Beweises für den Involutionstyp (12)(3)(4)(5) sowie der Primordnungsreduktion. Keine Änderung kanonischer Forschungsdaten.

## Transpositionsbeweis

Alle angegebenen symbolischen Gleichungen wurden unabhängig aus den Ausgangsformen neu abgeleitet, nicht nur als bereits behauptete Ausdrücke untereinander verglichen. Das Prüfprogramm `verify_transposition_group.py` lief erfolgreich. Es bestätigt:

1. Die drei Koeffizienten von D(E)/30 und D(QR)/6.
2. Nach e1=m+d,e2=m-d,e3=1+e hat das lineare System aus erstem plus drittem E-Koeffizienten und halbem zweiten Koeffizienten die Determinante -2B³(B+8) in d,e.
3. Für B!=0,-8 folgt d=e=0; der erste Rest ist B((B+2)m-B-6). **B=-2 ist hier direkt unmöglich**. Für alle übrigen B ist m=(B+6)/(B+2), und der erste Produktrest ist 2B²(B+8)/(B+2)²!=0.
4. Bei B=-8 ist e=6d/5,m=d/5+1/3 die vollständige Lösung des linearen E-Systems. Die Produktreste sind 128d(9d+25)/75, 256d(3d+5)/75, 128d(21d+25)/75. Bereits die ersten beiden haben nur die gemeinsame Nullstelle d=0; damit e1=e2=1/3,e3=1.
5. Für v²=-2, r2=(-1+2v)/3,r3=(-1-2v)/3 ist exakt

       E|_(B=-8) = (1+11v)/2 (X+r2Y)^5 + (1-11v)/2 (X+r3Y)^5.

   Die Orientierung des Koeffizienten ist also: **Pluswurzel r2 trägt Pluszeichen im Koeffizienten**. Beide Koeffizienten sind nicht null. Das dritte L_j=X+Y hat Koeffizient null. Da E die halbe Summe der beiden bewegten Potenzen ist, entsteht eine Relation mit nur vier Trägern, entgegen der Voraussetzung.

Die logischen Reduktionen sind gültig. Wegen der eindeutigen vollen Relation müssen alle drei unter T fixierten Quadriken denselben Eigenwert haben. Der ungerade Eigenraum ist eindimensional und enthält nur die Formenlinie xy; daher sind alle drei fixierten Formen gerade. Die Normalisierung der bewegten Formen zu x²±bxy+y² ist zulässig, weil sonst die beiden Partner eine Nullstelle teilen würden. Die drei geraden Formen L_j=X+r_jY haben verschiedene r_j!=0. Ihre fünften Potenzen sind unabhängig (Vandermonde), weshalb der gerade Teil von V ihr Spann ist. Der Operator D=Produkt_j(r_j∂X-∂Y) vernichtet diesen Spann. Es werden nur **notwendige** Apolaritätsgleichungen verwendet; der Beweis braucht keine ungeprüfte Suffizienz.

## Stabilisatorreduktion

Sei A die Gruppe der PGL2-Transformationen, welche die fünf Quadrikenlinien als Menge erhält. Ihre Aktion auf den zehn verschiedenen Wurzeln ist treu: Ein Element, das alle zehn einzeln fixiert, fixiert mindestens drei Punkte und ist die Identität. Daher ist A endlich. Ein nichttriviales A besitzt nach Cauchy ein Element von Primordnung p. Seine Permutation der fünf Formen hat Ordnung 1 oder p.

Für p>=3 kann das Element diagonalisiert werden, und die Eigenquadriken sind genau die drei Linien x²,xy,y² (die drei Eigenwerte sind verschieden). Nur xy ist nichtdegeneriert. Für p=3 bleiben bei einer nichttrivialen Permutation mindestens zwei Formen fix, was unmöglich ist. Für p>5 sind alle fünf Formen fix, ebenfalls unmöglich. Der Fall identischer Formenpermutation bei p=5 ist genauso ausgeschlossen.

Bei p=2 und identischer Formenpermutation zwingt die volle eindeutige Potenzrelation alle fünf Formen in denselben T-Eigenraum. Dessen Dimension ist höchstens zwei; dies widerspricht dem geforderten Formenrang drei. Bei nichtidentischer Permutation sind nur Transposition und Doppeltransposition möglich. Die Transposition ist oben ausgeschlossen. Der Doppeltranspositionstyp zerfällt genau in (i) beide Wurzeln der fixierten Quadrik einzeln fixiert (dann diese Quadrik xy) und (ii) die Wurzeln vertauscht (dann die Quadrik gerade). Teil (i) ist im unabhängigen Lemma `reflection_fixed_zero_lemma.md` bewiesen. Teil (ii) muss durch den gesonderten Agentenbeweis belegt werden; dieses Audit behauptet ihn nicht aus eigener Rechnung.

## Fünferzyklus — eigenständige vollständige Prüfung

Bei einem Fünferzyklus lassen sich die Formen wegen disjunkter Wurzeln nach Skalierungen als

    q_i=x²+b ζ^i xy+ζ^(2i)y², i=0,...,4

schreiben, wobei ζ eine primitive fünfte Einheitswurzel ist. Eine lineare Relation zwischen q_i^5 zerfällt per Fouriertransformation in fünf Charakterblöcke. Setze C_j=[x^(10-j)y^j](x²+bxy+y²)^5; dann C_j=C_(10-j).

Block 0 enthält C_0=1 und kann nicht verschwinden. Die Blöcke 1 und 4 verlangen zugleich C_1=5b=0 und C_4=10+30b²+5b⁴=0, was unmöglich ist. Die Blöcke 2 und 3 verlangen C_2=5+10b²=0 und C_3=20b+10b³=0. Die erste Gleichung gibt b²=-1/2, dann ist C_3=15b!=0. Somit verschwindet kein Fourierblock; alle fünf Potenzen sind unabhängig. Der Rang-vier-Fall ist ausgeschlossen.

Im ersten vollständigen Prüflauf war die Konstante von C_4 irrtümlich mit 5 statt 10 angesetzt. Die exakte Expansion entdeckte diese Abweichung. Bericht und Skript wurden korrigiert, dann vollständig erneut erfolgreich ausgeführt; die Ausschlussargumentation ändert sich dadurch nicht, da C_4(0) weiterhin nicht null ist. Dies war kein Fehler im separat überprüften Transpositionsbeweis.

Falls der gesonderte Beweis des zweiten Doppeltranspositionstyps korrekt ist, folgt aus diesen Fällen **A={1} für jeden zulässigen vollen Fünfträger mit P in V**. Dies ist eine Aussage über den Formstabilisator in PGL2, nicht automatisch ein allgemeiner Hodge-Schluss. Ein monomialer Stabilisator der tatsächlich gewichteten Konik würde durch Parametrisierung einen solchen Formstabilisator induzieren; eine auf der Konik punktweise wirkende monomiale Abbildung muss gesondert behandelt werden, falls diese stärkere Formulierung verwendet wird.
