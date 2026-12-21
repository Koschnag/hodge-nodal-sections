# Unabhängiger Teilbeweis: Involution mit festgehaltenen Nullstellen der fünften Quadrik

Datum: 5. Dezember 2026.

## Aussage (abgeschlossener Teilbereich, keine allgemeine Klassifikation)

Sei F algebraisch abgeschlossen, Charakteristik null. Seien fünf binäre Quadriken f_0,...,f_4 gegeben, mit zehn verschiedenen projektiven Nullstellen. Ihre fünften Potenzen sollen Rang vier haben und ihre bis auf Skalierung eindeutige Relation vollen Träger besitzen. Angenommen, eine nichttriviale projektive Involution vertauscht die Formenlinien paarweise (f_1,f_2), (f_3,f_4), lässt f_0 invariant und **fixiert beide Nullstellen von f_0 einzeln**. Dann gilt

    P = Produkt f_i liegt NICHT in V = span(f_i^5).

Die Annahme über einzeln fixierte Nullstellen ist wesentlich für den bewiesenen Teilbereich. Eine Involution, die diese beiden Nullstellen vertauscht, fällt nicht unter den Satz. Ebenso keine Aussage über Konfigurationen ohne solche Involution.

## Normalisierung und vollständiger Beweis

Die beiden Fixpunkte einer nichttrivialen Involution auf P^1 können als 0 und unendlich gewählt werden. Dann ist T:(x,y)->(-x,y), und f_0 kann als xy normiert werden. Durch unabhängige Formskalierung, eine diagonale Variablenskalierung und Wahl von Quadratwurzeln können die beiden vertauschten Paare als

    q_± = x² ± bxy + y²,
    r_± = x² ± exy + ρy²

geschrieben werden. Hier b,e,ρ != 0: andernfalls fallen Paarformen zusammen oder teilen eine Nullstelle mit xy. Die Normalisierung der Koeffizienten von q_± und r_± ist möglich, weil wegen der Disjunktheit zu xy deren x²- und y²-Koeffizienten nicht null sind. Nichtnullskalierungen verändern weder den Rang noch die Frage P in V.

T wirkt auf f_0^5 durch -1 und vertauscht die Paarpotenzen. Da die eindeutige Relation einen nichtverschwindenden Koeffizienten von f_0^5 hat, ist diese Relation anti-invariant. Folglich hat sie die Form

    A (xy)^5 + B (q_+^5-q_-^5) + C (r_+^5-r_-^5) = 0,

mit A,B,C != 0. Definiere

    O(c,d) = ((x²+dxy+cy²)^5-(x²-dxy+cy²)^5)/(10d).

Für H_k=[x^(10-k)y^k]H gilt exakt:

    O(c,d)_1 = 1,
    O(c,d)_3 = 4c+2d²,
    O(c,d)_5 = 6c²+4cd²+d⁴/5,
    O(c,d)_7 = c²(4c+2d²),
    O(c,d)_9 = c⁴.

Der Vergleich von H_1 in der Relation zeigt, dass O(1,b)-O(ρ,e) ein Vielfaches von (xy)^5 ist. Die Koeffizienten H_3,H_7,H_9 liefern daher

    e² = b²+2-2ρ,
    (1-ρ²)(b²+2) = 0,
    ρ⁴ = 1.                                      (R)

Außerdem ist dieses Vielfache wegen A!=0 nicht null.

Das Produkt P=xy q_+q_-r_+r_- ist anti-invariant. Der anti-invariante Teil von V ist wegen der Relation genau span((xy)^5,O(1,b)). Falls P in V läge, wäre daher P=O(1,b)+D(xy)^5, wobei der Koeffizient von O durch H_1(P)=1 festliegt. Aus

    q_+q_- = x⁴+(2-b²)x²y²+y⁴,
    r_+r_- = x⁴+(2ρ-e²)x²y²+ρ²y⁴

folgt H_3(P)=2+2ρ-b²-e². Gleichsetzen mit H_3(O(1,b))=4+2b² und Einsetzen der ersten Gleichung (R) ergibt b²=ρ-1. Die zweite Gleichung (R) erzwingt nun

    (1-ρ²)(ρ+1) = -(ρ-1)(ρ+1)² = 0.

Es bleiben zwei Fälle. Für ρ=1 ist e²=b², sodass eines der r-Paare mit einem q-Paar zusammenfällt, im Widerspruch zu zehn verschiedenen Nullstellen. Für ρ=-1 folgt b²=-2 und e²=2. Die fünf oben ausgeschriebenen Koeffizienten zeigen dann O(1,b)=O(-1,e): beide haben H_1=H_9=1, H_3=H_7=0 und H_5=-6/5. Das widerspricht dem nichtverschwindenden Vielfachen von (xy)^5, also A!=0. Damit ist P in V ausgeschlossen. QED.

Der Beweis benötigt keine Hodge-Aussage und keinen Chow-Satz. Die vollständige nichttriviale Stabilisatorbehandlung aus R32 wird nicht als Lemma verwendet.

## Konkrete Primärquellenfamilie und schärferes direktes Zertifikat

Maciej Ulas, *Construction of diagonal quintic threefolds with infinitely many rational points*, arXiv:2401.17369v1, §3 Gleichung (1), gibt die Formen

    s0=xy,
    s1=t x²+(t²-1)xy+t y²,
    s2=t x²-(t²-1)xy+t y²,
    s3=t x²-(t²+1)xy-t y²,
    s4=t x²+(t²+1)xy-t y²,

mit der Potenzrelation zu Koeffizienten

    (64t²(1-t⁸), t²+1, -t²-1, t²-1, 1-t²).

Quelle: https://arxiv.org/pdf/2401.17369, geöffnet und Text §3 geprüft am 5. Dezember 2026. Die Publikation konstruiert diese Familie; sie behauptet nicht die hier nachgeprüfte Produktbedingung. Der folgende Ausschluss ist eine eigene exakte Rechnung, keine Prioritätsbehauptung.

Die fünf Diskriminanten sind 1, (t⁴-6t²+1) zweimal, (t⁴+6t²+1) zweimal. Die zehn homogenen Resultanten sind in Indexreihenfolge

    R01=R02=t², R03=R04=-t²,
    R12=4t²(t²-1)²,
    R13=R14=R23=R24=8t⁴,
    R34=-4t²(t²+1)².

Somit sind die zehn Nullstellen genau auf t(t⁴-1)(t⁸-34t⁴+1)!=0 verschieden. Dort haben die Formen Rang drei und die Potenzen Rang vier: zwei unabhängige gerade Teile folgen aus den x^10/y^10-Koeffizienten, und (xy)^5 sowie der erste Paarunterschied bilden zwei unabhängige ungerade Teile. Die angegebene Relation ist also eindeutig. Sie hat vollen Träger genau wenn zusätzlich t⁴+1!=0.

Der Funktional

    L_t(H)=t² H_3-2(t⁴+1)H_1

vernichtet jede der fünf Potenzen, während

    L_t(Produkt s_i)=-4t⁴(t⁴+1).

Damit scheitert die Produktbedingung für jeden Parameter im vollen Fünfträgerast dieser Familie. Der einzige mit t!=0 mögliche Ausnahmefall t⁴=-1 hat Relationskoeffizient von s0 gleich null; er gehört zum bereits getrennt behandelten Vierträgerast. Dies erklärt präzise, weshalb die bekannte volle Potenzrelation allein noch keine neue Dwork-Konikfamilie mit festen Wurzeln liefert.

## Tatsächlich ausgeführte Prüfung und Grenze

`verify_reflection_fixed_zero.py` prüft alle symbolischen Identitäten, die Ausschlussgleichung, die vollständige Ulas-Identität, das Nullfunktional, Diskriminanten und zehn homogene Resultanten exakt mit SymPy. Die Beweisvollständigkeit der Normalisierung, der Parität und der Fälle ist oben ausgeschrieben; die Rechnung ist kein endlicher Suchlauf. Kein formaler Lean-/Coq-Nachweis und keine externe Begutachtung.

Genau nächster Test aus Sicht dieses Teilbeweises: den komplementären Involutionstyp untersuchen, bei dem die beiden Nullstellen der fixierten Quadrik vertauscht werden. In T-Koordinaten ist diese Quadrik dann gerade, nicht xy; das gerade Potenzsystem hat drei Generatoren und Rang zwei. Eine allgemeine Involutionsexistenz im minimalen Fünfträgerast wird dabei weiterhin nicht vorausgesetzt.
