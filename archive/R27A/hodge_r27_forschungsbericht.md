# R27-A — Absolute Irreduzibilität des Walcher-Hauptpolynoms und generischer Fasergrad

**5. Dezember 2026.** Abgeschlossene Forschungsiteration. Keine wissenschaftliche Priorität oder externe Begutachtung behauptet. Kein allgemeiner Hodge-Beweis/Gegenbeweis.

## 0. Grundlage und Ergebnis

Sein nächster Test lautet: absolute Irreduzibilität des Walcher-Polynoms Q_m und generische Fasern der Projektion des vorzeichenlosen Konikideals. R27 führt genau diesen Test aus.

**Neue intern exakt geprüfte Sätze:**

1. Das in Walcher (3.31) ausgeschriebene Polynom Q_m(u,v) ist absolut irreduzibel, mit Bigrad (14,11), Totalgrad 18. Auch P(x,y)=Q_m(x+y,xy) ist absolut irreduzibel, mit Bigrad (18,18), Totalgrad 25. Insbesondere zerfällt der Hauptast durch Rückkehr zu den geordneten Koeffizienten nicht in zwei Komponenten.
2. Auf dem normierten b2=1-Chart des ursprünglichen vorzeichenlosen Koniksystems gibt es über dem generischen Punkt von P=0 **höchstens eine** geometrische Lösung. Existiert eine, so liegt sie bereits im Funktionenkörper C(P), ist glatt als Konik und besitzt A,B,r,b4 ungleich null. Auch Lösungen mit singulärer zweiter linearer Rekonstruktion können nicht als weitere generisch über P dominante Komponenten auftreten. Der Beweis der oberen Schranke und dieser Wenn-dann-Aussagen ist unabhängig von Walchers nicht ausgeschriebenen Eliminationsnennern.
3. Die beiden R26-Randkeime projizieren nichtkonstant in die Ebene der geordneten Koeffizienten. Ihre Randpunkte liegen exakt auf P=0, sind dort glatt, und beide in R27 benutzten linearen Rekonstruktionsdeterminanten sind dort ungleich null.

**Grenze:** Die letzte vollständige Identifikation des tatsächlichen dominanten Bildes der R26-Keime mit P=0 wird hier nicht unabhängig von Walchers Resultantenzerlegung zertifiziert. Walcher (3.29)–(3.31) gibt diese Zerlegung und die generische Rekonstruktion an; die eigene vollständige Resultanten-Divisibilitätsprüfung und Kontrolle der verworfenen Faktoren bleibt als nächster Test. Insbesondere wird noch nicht behauptet, alle I2-Komponenten (auch außerhalb b2=1 oder mit konstantem Bild) seien erfasst. Kein Schluss auf Nichtalgebraizität von v11.

## 1. Zwei absolute Irreduzibilitätszertifikate

Quelle der exakt transkribierten ganzzahligen Koeffizienten: Johannes Walcher, *On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic*, arXiv:1201.6427v1, Gleichung (3.31), https://arxiv.org/html/1201.6427 . Achtung: u=x+y (nicht x−y), wie bereits durch (3.30) erzwungen. `hodge_r27_pruefung.py` enthält die vollständige Koeffizientenmatrix, konstruiert Q und dessen Pullback P symbolisch; keine angenommene absolute Irreduzibilität aus der Quelle.

Sei F(X,Y) eines der beiden Polynome. Reduziere modulo 13. Die Totalgrade und die Grade in X bleiben erhalten. Die GGT aller X-Koeffizienten in F_13[Y] hat Grad null. Für die folgenden Spezialisierungen bleibt der X-Grad erhalten und das univariate Polynom ist irreduzibel in F_13[X].

| F | Y=a | X-Grad | Koeffizienten in aufsteigender Ordnung modulo 13 |
|---|---:|---:|---|
| Q | 12 | 14 | 3,4,0,9,5,2,0,1,12,10,3,9,10,4,11 |
| P | 3 | 18 | 9,9,8,7,7,2,9,10,8,3,0,12,11,7,11,2,12,3,4 |

Die unabhängige Rabin-Prüfung mit binärer modularer Potenzierung ergibt X^(13^n)=X mod f, und ggT(f, X^(13^(n/l))−X)=1 für alle Primteiler l von n. Die geprüften Exponenten n/l sind 2,7 bzw. 6,9. Diese Tests sind exakt. Die übliche Irreduzibilitätsprüfung von SymPy liefert dasselbe Resultat.

**Beweis:** Eine nichttriviale Faktorisierung von F mod 13 kann wegen der Primitivität keine nur von Y abhängigen Faktoren haben. Beide Faktoren hätten daher positiven X-Grad. Der erhaltene Gesamt-X-Grad bei Y=a erzwingt die Erhaltung beider Faktorgrade, im Widerspruch zur irreduziblen Spezialisierung. Also ist F mod 13 irreduzibel über F_13. Um absolute Irreduzibilität zu erhalten, genügt zusätzlich ein glatter rationaler Punkt. Für Q ist (3,2) ein Nullpunkt mit partiellen Ableitungen (8,11) modulo 13; für P ist (2,1) ein Nullpunkt mit Ableitungen (6,4). Alle Werte wurden exakt geprüft. Wäre ein irreduzibles Polynom über dem endlichen Körper geometrisch reduzibel, so permutierte Frobenius die geometrischen irreduziblen Faktoren transitiv. Ein rationaler glatter Punkt liegt auf genau einem geometrischen Faktor, der folglich von Frobenius fixiert wird. Transitivität erzwingt genau einen Faktor. Mehrfachfaktoren wären an jedem Punkt der Nullmenge singulär. Damit ist die Reduktion absolut irreduzibel.

Schließlich folgt absolute Irreduzibilität in Charakteristik null: Homogenisiere in Totalgrad d (der beim Reduzieren erhalten bleibt). Eine geometrische Faktorisierung wäre über einem Zahlkörper definiert. Wähle eine diskrete Bewertung über 13, skaliere die homogenen Faktoren jeweils so, dass ihre Koeffizienten ganz und mindestens einer eine Einheit sind. Ihr Produkt hat nichtverschwindende Reduktion; die Skalierung des ursprünglichen primitiven Polynoms ist eine Einheit. Die Reduktion gäbe eine geometrische Faktorisierung in positiven homogenen Graden. Die Homogenisierung der absolut irreduziblen affinen Reduktion ist aber absolut irreduzibel, da kein Faktor der Homogenisierungsvariablen vorkommt. Widerspruch. Das Argument verwendet keine bloße endliche erfolglose Faktorsuche.

Insbesondere hat C(P) über C(Q) Grad genau zwei: generisch lösen x,y die Quadratik t²−ut+v, deren Wurzeln verschieden sind; die nichttriviale Vertauschung x↔y ist eine Automorphie des irreduziblen Pullbacks. Das zeigt, dass u²−4v in C(Q) kein Quadrat ist. Es ist **nicht** der Vorzeichenparameter r aus R26.

## 2. Vollständiges lineares Rekonstruktionsschema und zwei Restgleichungen

Bezeichne die Ebene wie in R26 durch S,T,D, und benutze A=a1^−5, B=a2^−5, p=eta/(a1²a2²), r=(a1 a3/a2)². Das Quintikpolynom lautet

    F=A(S^5+10r S³D²+5r² S D⁴)+B(T^5+10T³D²+5T D⁴)
       −16(S+T)^5+5p(S+T)(S²−rD²)(T²−D²).

Normiere die Konik auf q=xS²+ST+yT²+bD², mit x,y den geordneten binären Koeffizienten. Der kubische Quotient ist c1 S³+c2 S²T+c3 ST²+c4 T³+D²(e1 S+e2 T), weil beide Polynome gerade in D sind und der Polynomring nullteilerfrei ist. Koeffizientenvergleich ergibt aus D^0:

    M c = (-80,-160+5p,-160+5p,-80)^t,
    M = [[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]],
    A=16+x c1, B=16+y c4.

Schreibe Δ=det M=x²y²−3xy+1, N=adj(M)·rechte Seite, a=16Δ+xN1, d=16Δ+yN4. Für Δ≠0 sind c=N/Δ, A=a/Δ, B=d/Δ. Für den generischen Punkt von P=0 gilt Δ≠0, weil P absolut irreduzibel und von höherem Grad ist.

Aus D² ergibt sich das lineare System für (b,E1,E2,r) mit Ei=Δei:

    L = [[N1,x,0,-10a], [N2,1,x,0], [N3,y,1,5pΔ], [N4,0,y,5pΔ]],
    L · (b,E1,E2,r)^t = (-5pΔ,-5pΔ,0,10d)^t.

Sei Θ=det L und V_i die vier Cramer-Determinanten. Die adjungierte Matrix liefert selbst bei Θ=0 die Relationen Θ(b,E1,E2,r)=(V0,V1,V2,V3). Die beiden D⁴-Gleichungen sind b e1=5Ar²+5pr, b e2=5B+5pr. Multiplikation mit ΔΘ² liefert die notwendigen polynomialen Restgleichungen:

    f = V0 V1 − 5 a V3² − 5pΔ V3 Θ = 0,
    g = V0 V2 − 5 d Θ² − 5pΔ V3 Θ = 0.

Bei ΔΘ≠0 sind diese beiden Bedingungen zusammen mit den Rekonstruktionsformeln auch hinreichend. Beide f,g haben Grad 5 in p, wie exakt nachgerechnet. Dies ist ein vollständiger Vergleich aller zwölf Koeffizienten, nicht nur eine numerische Näherung.

## 3. Generische Faser: Rangzertifikat modulo 13

Über dem Punkt (x,y)=(1,2) der Reduktion P mod 13 (direkt geprüft) bleiben beide p-Grade 5. Die Polynome sind dort in absteigender Koeffizientenordnung

    f: 8,3,11,2,3,0;
    g: 9,0,8,6,4,3.

Ihr monischer GGT ist p−6. Im 10×10-Sylvestersystem der Abbildung (U,V)↦Uf+Vg, Grad U,V≤4, mit aufsteigender Koeffizientenordnung, hat der durch Streichen von Zeile 0 und Spalte 0 gebildete 9×9-Minor Determinante 7 mod 13. Die volle Determinante ist an diesem Punkt null. Δ=12, Θ(p=6)=1 mod 13. Eine unabhängige vollständige Multiplikation der rekonstruierten ternären Konik und Kubik gibt genau F mod 13. Rekonstruierte Werte: A=8, B=11, r=4, b=3, c=(5,6,10,4), e=(2,2). Die Konik ist glatt (b(4xy−1) ≠0).

**Beweis der generischen oberen Schranke:** Betrachte den Ring R=Z_(13)[x,y]/(P), der wegen der absoluten Irreduzibilität und der nichtverschwindenden primitiven Reduktion ein Integritätsbereich ist. Der angegebene Minor ist in R nicht null, denn er ist an dessen F_13-Punkt nicht null. Daher ist der Sylvesterrang über Q(P), und nach Konstanterweiterung über C(P), mindestens neun. Die p-Grade sind fünf, da die Leitkoeffizienten am selben Punkt nichtnull sind. Der Grad des GGT ist somit höchstens eins. Jede tatsächliche geometrische Koniklösung über dem generischen Punkt liefert eine gemeinsame p-Wurzel, auch wenn Θ=0, aufgrund der adjungierten Relationen in §2. Falls eine gemeinsame Wurzel existiert, ist der GGT linear und die Wurzel gehört bereits Q(P), also insbesondere C(P).

**Ausschluss der generisch singulären Rekonstruktion bei Existenz:** Lokalisiere R am maximalen Ideal (13,x−1,y−2). Der 9×9-Minor ist eine Einheit. Falls ein gemeinsamer generischer p-Wert existiert, ist die Sylvesterdeterminante identisch null und der Rang neun. Setze im Kernvektor den Koeffizienten U_0=1 und bestimme alle anderen Koeffizienten aus den letzten neun Gleichungen; die erste Gleichung folgt aus Rang neun über dem Bruchkörper und der Nullteilerfreiheit. Diese Koeffizienten sind im lokalen Ring regulär, und ihre Reduktion ist der entsprechend normierte eindeutige Kernvektor modulo 13. Bei einem linearen GGT p−p0 ist U proportional zu g/(p−p0); U_4 ist eine Einheit, denn der Leitkoeffizient von g ist am Punkt nichtnull. Daher gilt p0=U_3/U_4−g_4/g_5 und p0 ist im lokalen Ring regulär mit Reduktion 6. Folglich ist Θ(p0) eine Einheit, da Θ(6)=1 modulo 13. Auch Δ ist eine Einheit. Die vollständige Rekonstruktion ist damit eindeutig und rational. A,B,r,b und b(4xy−1) sind generisch nichtnull durch ihre nichtverschwindenden Reduktionen.

Dieser Schluss beweist **höchstens eine** geometrische Lösung (und bei Existenz den Grad eins) über dem generischen Punkt von P. Er beweist nicht durch bloße Existenz eines gemeinsamen Nullpunkts in Charakteristik 13 die Existenz einer Lösung in Charakteristik null. Zwei verschiedene dominante reduzierte Komponenten über P sind unmöglich, sobald sie im angegebenen Chart liegen. Nichtdominante Komponenten und andere Charts werden dadurch nicht behandelt.

## 4. Abgleich mit den R26-Randkeimen

Über K=Q[z]/(z^4+z³+z²+z+1) sei a0=(46z³+8z²+46z)/55 wie in R26. Die binären Koeffizienten am Rand sind qS=(1−a0)(1−za0), qST=2−(1+z)a0 und qT=1; also x=qS/qST und y=1/qST. Das Programm `rand_check.py` prüft exakt:

- P(x,y)=0, beide partiellen Ableitungen sind nichtnull; die Aussage gilt durch Galoiskonjugation auch für den zweiten R26-Randpunkt.
- Δ≠0; die F0-Division durch die binäre Konik ist exakt, und die unskalierte F2-Matrix bei p=0 ist invertierbar. Die unskalierte und die in §2 skalierte F2-Matrix gehen durch invertierbare Zeilen- und Variablenskalierungen mit Δ ineinander über; daher ist auch Θ am Rand ungleich null.
- P1=(−32z³−64z²−32z)a0^4≠0 und a0(a0−1)²−za0(za0−1)²≠0.

Der letzte Punkt beweist die Nichtkonstanz der Projektion, nicht nur die Lage eines Randpunkts. Wäre die Ableitung beider geordneten binären Koeffizienten nach dem R26-Uniformisierer r am Rand null, so blieben die normierten binären Wurzeln in erster Ordnung fest. Differenzieren von F0 an den beiden Grenzwurzeln x_bin=a0,za0 mit B'=0 und p'=P1 würde zweimal 80a0^4 a'(0)+5P1 x_bin(x_bin−1)²=0 ergeben. Die Differenz ist durch die dritte Prüfung nichtnull, ein Widerspruch. Somit hat das projizierte Bild Dimension eins und sogar eine nichtverschwindende erste Ableitung.

**Bedingte Verbindung:** Wenn die in Walcher (3.29) angegebene Resultantenzerlegung auf unserem exakten nichtsingulären Chart vollständig ist, liegen die R26-Keime auf P=0, denn sie erfüllen keine der drei anderen Faktoren generisch. Dann dominiert schon ein R26-Keim die absolut irreduzible Kurve P=0; §3 zeigt, dass er deren einzige dominante vorzeichenlose Konikkomponente trifft. Der R26-Nichtquadratnachweis würde damit für diese ganze Komponente gelten, auch nach dem konkreten Basiswechsel. Walcher beschreibt die generische Rekonstruktion ausdrücklich, behauptet aber keine allgemeine Irreduzibilität. In R27 wurde die vollständige Eliminationsidentität nicht neu ausgeführt; die genannte Verbindung ist deshalb als bedingt gekennzeichnet. Die absolute Irreduzibilität, der Rangtest und die Randprüfungen selbst sind unbedingte Ergebnisse für die ausgeschriebenen Polynome und das ursprüngliche Koniksystem.

## 5. Ausgeführte Kontrollen, Grenzen, Quellen

- `hodge_r27_pruefung.py`, `hodge_r27_faserpruefung.py`, `rand_check.py` liefen tatsächlich unter SymPy 1.14.0 mit Exitcode null. Zertifikate und Prüfprotokoll liegen bei. Irreduzibilität über F_13 mittels zweier Algorithmen, explizite Punkt- und Ableitungskontrolle, Sylvester-Minor zusätzlich zum GGT, sowie direktes Einsetzen in das ursprüngliche Faktorisierungsproblem. Die analytische Schlusskette aus R26 wurde für diese Anwendung übernommen und nicht neu zertifiziert. Keine Gleitkommarechnungen. Während der Randprüfung korrigiert: falscher Name der SymPy-Methode `alg_field` statt `algebraic_field`, anschließend unzulässige Konversion der algebraischen DomainMatrix-Einträge; der abschließende Lauf verwendet native algebraische Feldelemente und ist erfolgreich. Keine mathematische Änderung durch diese beiden API-Fehler.
Alternative exakte Rechenwege und ausgeschriebene algebraische Argumente dienen der internen Gegenprüfung. Keine formale Lean/Coq-Zertifizierung und keine externe Begutachtung.
- Primärquelle: Walcher, arXiv:1201.6427v1, https://arxiv.org/html/1201.6427 , §3.5, (3.25)–(3.31), §5.3 (5.30)–(5.33). Original-HTML gelesen; der Autor lässt die vollständige Irreduzibilitätsfrage offen. Das Polynom wurde manuell zeilenweise transkribiert; die Randpunkt- und Faktorisierungskontrollen sind zusätzliche Konsistenztests, kein unabhängiger vollständiger Resultantenabgleich. Keine Prioritätsbehauptung.
- Kein Hodge- oder Tate-Vermutungslemma. Die bloße Existenz oder Nichtexistenz einer bestimmten Konik ist kein allgemeiner Zyklusbeweis. Die allgemeine rationale Hodge-Vermutung und die algebraische Darstellung von v11 bleiben offen.

## 6. Genau nächster Test

Entscheide mit **exakter polynomialer Division**, ob P(x,y) die Resultante Res_p(f,g) aus §2 teilt, und identifiziere sämtliche verbleibenden Faktoren einschließlich der Faktoren, auf denen ΔΘ=0. Prüfe danach, dass die nichtkonstanten R26-Bilder tatsächlich auf P und nicht auf einem anderen Faktor liegen (z.B. vollständige lokale Faktorisierung am R26-Rand mit den obigen exakten Einheiten und den drei einfachen Faktoren). Der Grad-1-Satz aus §3 erledigt dann die dominante Faser vollständig. Falls die direkte Resultante zu groß ist, verwende zertifizierte Interpolation mit bewiesener Gradschranke oder exakte Subresultanten im Quotientenring; bloße modulare Übereinstimmung ohne Lift ist unzureichend. Anschließend erst die fehlenden b2=0- und konstanten Projektionsfälle bearbeiten. Keine erneute Suche nach der bereits nachgewiesenen absoluten Irreduzibilität nötig.
