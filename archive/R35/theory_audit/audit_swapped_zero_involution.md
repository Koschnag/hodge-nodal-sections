# Zweiter unabhängiger Audit des Doppeltranspositionstyps mit vertauschten Nullstellen

Datum: 5. Dezember 2026. Geprüfte Eingänge: `../agent_examples/involution_proof.md` und `involution_certificate.py`.

## Ergebnis

Der Ausschluss dieses Involutionstyps ist korrekt. Zusammen mit dem bereits separat bewiesenen Typ mit einzeln fixierten Nullstellen sind sämtliche Doppeltranspositionen ausgeschlossen. Die Voraussetzungen voller Fünfträger, Rang vier, zehn verschiedene Nullstellen und Produktbedingung werden durchgehend benötigt und erhalten.

## Unabhängiger algebraischer Zugang

Im Normalformchart f0=xy, T(x,y)=(y,x), f1=x²+bxy+r y², f2=r x²+bxy+y² setze t=x/y, z=t+t^-1, U=f1/(xy), V=f2/(xy). Dann gelten direkt

    U+V=(1+r)z+2b,
    UV=A(r,b)=r z²+b(1+r)z+b²+(r-1)².

Die Newton-Identität

    U⁵+V⁵=(U+V)⁵-5UV(U+V)³+5(UV)²(U+V)

gibt S(r,b) als Polynom in z, ohne die Laurent-/Chebyshev-Umrechnung des Erstautors zu verwenden. Diese Expansion bestätigt alle dort angegebenen Koeffizienten C_j; insbesondere C5=1+r⁵ und C4=5b(1+r⁴).

Aus P/(xy)^5=A(r,b)A(s,e) mit nichtnull Leitkoeffizient rs und der Zugehörigkeit zu span(1,S(r,b)) folgt zwingend deg S(r,b)=4. Der S-Koeffizient in einer Darstellung des Produkts kann nicht null sein, weil das Produkt Grad vier hat. Daher r⁵=-1, b!=0; der Faktor 1+r⁴ ist auf r⁵=-1 nie null. Dasselbe gilt für s,e. **Somit gehen keine Äste mit b=0 oder e=0 verloren.**

Die Normierung selbst ist vollständig: Die anderen Formen haben wegen Disjunktheit zu f0=xy sowohl nichtverschwindende x²- als auch y²-Koeffizienten; deshalb sind r,s!=0 und die Normierungen des ersten Koeffizienten erlaubt. T lässt sich nach einer diagonalen Koordinatenskalierung als Vertauschung x,y darstellen. Exakte Paarvertauschung erreicht man durch individuelle Formskalierungen. Diese ändern die Produktbedingung nur um einen gemeinsamen nichtnull Faktor.

## Ausnahmen und primitive Wurzeln

Der Fall r=-1 ist korrekt behandelt. C3(s,e)=0 bei s!=-1 erzwingt e²=-s/2, da s²-s+1 und s⁵+1 teilerfremd sind. Die unabhängig abgeleitete Formel ergibt C1(s,e)=-15s²(s+1)/4!=0. Daher wäre auch s=-1. Der Vergleich C2/C4=2b²-8 führt dann zu e²=b² und somit zu wiederholten Formlinien. Es bleibt kein Ausnahmeast.

Im übrigen ist r eine primitive zehnte Einheitswurzel, und s=r^k mit k=1,3,7,9. Vertauschen der beiden Formen des zweiten Paars, gefolgt von gemeinsamer Skalierung durch 1/s, ersetzt (s,e) exakt durch (s^-1,e/s). Das deckt k=9 durch k=1 und k=7 durch k=3 ab. Produktbedingung und Träger bleiben dabei unverändert.

Die drei notwendigen Gleichungen wurden mit der Newton-Expansion unabhängig erzeugt. Alle Divisionen erfolgen ausschließlich durch 5, b oder e, die nicht null sind. Sie ergeben nach B=b²,E=e²,H=be und Reduktion modulo Φ10 folgende lineare Systeme:

k=1:

    -r³ B+r³ E=0,
    (-2r³-r+1)B+(r-1)E+(r³+2r-2)H-2r³-2r²+2r+2=0,
    (1-r²)B+(r²-1)H-r³+r=0.

k=3:

    (-r³-r²-r)B+(r³-r²+1)E-2r³-4r+4=0,
    (-r³+r²+2)B+(r-1)E+(2r³-3r²+3r-2)H+3r²+r+3=0,
    (-r³+2r²-r+1)B+(-r²+2r-2)H+r³+1=0.

Der separate Prüflauf bildete jeweils die Gröbnerbasis dieser drei Gleichungen zusammen mit H²-BE und Φ10(r). In beiden Fällen ist die Basis exakt [1]. Zusätzlich wurden die angegebenen linearen Lösungen und die Widerspruchsterme direkt eingesetzt und reduziert. Sie stimmen mit dem Erstzertifikat überein; H²-BE ist modulo Φ10 invertierbar. Der ausgeschriebene Beweis des Erstautors mit den kleinen linearen Systemen ist ausreichend und braucht die Gröbnerrechnung nicht.

`verify_swapped_zero_involution.py` und die tatsächliche Ausgabe dokumentieren diesen zweiten Rechenweg. Kein numerischer Test, keine Hodge-Annahme und keine wissenschaftliche Prioritätsbehauptung.

## Konsequenz für die Gruppenreduktion

Damit ist die zuvor im Audit `audit_transposition_group.md` offengelassene Voraussetzung erfüllt: Unter den genannten Voraussetzungen ist der gesamte Formstabilisator A in PGL2 trivial.

Auch der Stabilisator der tatsächlich gewichteten Konik unter projektiven monomialen Transformationen injiziert in A. Zum Nachweis des Kerns: Wenn ζ_i Q_{σ(i)}=c(t)Q_i für ein gemeinsames rationales c(t), folgt für die Nullstellendivisoren D_i die Gleichung D_{σ(i)}-D_i=div(c) für alle fünf i. Summieren ergibt 5 div(c)=0, also c konstant. Die disjunkten D_i erzwingen σ=id; alle ζ_i sind gleich. Das monomiale Element ist daher projektiv die Identität. Dieser Zusatzschluss verwendet keine Chow-Aussage.
