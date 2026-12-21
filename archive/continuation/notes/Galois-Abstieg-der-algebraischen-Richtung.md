# Die gesuchte algebraische Richtung auf der Dwork-Sextik steigt im Existenzfall nach Q ab

6. Dezember 2026. Sei \(X=\{\sum_{i=0}^5 x_i^6=10M\}\subset\mathbf P^5_{\mathbf Q}\), \(M=\prod x_i\). Sei \(V\) die diagonalinvariante primitive Kohomologie im Grad vier. Sie hat Rang fünf und einen eindimensionalen komplexen Anteil vom Typ \((2,2)\). **Jede algebraische rationale Klasse in diesem Anteil lässt sich durch einen über \(\mathbf Q\) definierten algebraischen Zyklus mit rationalen Koeffizienten darstellen.** Für eine eingehende Suche nach solchen Zyklen ist dieser Abstieg verlustfrei. Der Satz setzt für eine von null verschiedene Klasse deren geometrische Algebraizität voraus. Die Existenz einer solchen Klasse auf \(X\) bleibt offen. Der Abstieg betrifft eine Zykluskombination. Die einzelnen geometrischen Komponenten können größere Definitionskörper haben.

## Algebraische Klassen und mögliche Charaktere

Die Diagonalmittelung \(e_G\) und der Abzug des Hyperplanenanteils sind rationale algebraische Korrespondenzen über \(\mathbf Q\). Hier hat die effektive Diagonalgruppe \(|G|=6^4\). Die Projektionen aller rationalen algebraischen Zyklen auf \(V\) bilden entweder den Nullraum oder eine rationale Gerade. Ein über \(\mathbf C\) gegebener algebraischer Zyklus lässt sich innerhalb seiner Kohomologieklasse über \(\overline{\mathbf Q}\) realisieren, durch Ausbreitung und Spezialisierung in einer zusammenhängenden Familie von Zyklen auf dem festen \(X\). Endlich viele Gleichungen genügen dann über einem Zahlkörper. Auf einer erzeugten Geraden wirkt Galois mit endlichem Bild in \(\mathbf Q^\times\), also mit einem Charakter \(\chi\) mit Werten \(\pm1\). Der Vergleich mit \(H^4_{\rm et}(X_{\overline{\mathbf Q}},\mathbf Q_\ell(2))\) verwendet die Zyklusklasse mit Tate-Drehung. Homologische Gleichheit algebraischer Zyklen ist unter dieser Galoiswirkung stabil. [Deligne, Beweis von Proposition 1.5 und Vergleich der Zyklusklassen](https://www.jmilne.org/math/Documents/Deligne82.pdf#page=11)

Glatte eigentliche Reduktion gibt Unverzweigtheit an jeder Primstelle außerhalb \(2,3,7,19\), jeweils mit \(\ell\ne p\). Insbesondere ist die Reduktion bei 5 glatt. Für \(p\nmid6\) könnten singuläre Punkte nur auf dem Torus liegen und würden \(10^6=6^6\bmod p\) erzwingen. Es gilt \(\Delta=10^6-6^6=19\cdot224^2\). Der quadratische Charakter gehört daher zu einer Quadratklasse \(d\in\{\pm2^a3^b7^c19^e:a,b,c,e\in\{0,1\}\}\).

An den vier folgenden guten Primstellen hat der ungedrehte Frobenius auf \(V\) keinen Eigenwert \(-p^2\). Die Werte sind direkte Zählungen über den Körpern mit \(p\) und \(p^2\) Elementen. Eine unabhängige Berechnung mit PARI/GP 2.17.2 gibt dieselben Brüche.

| \(p\) | \(\operatorname{Tr}F_p\) | \(\operatorname{Tr}F_p^2\) | \(P_p(-p^{-2})\) | \(({-1},2,3,7,19)\) als Legendre-Werte |
|---:|---:|---:|---:|---|
|17|154|219794|3528/4913| \(+,+,-,-,+\) |
|31|637|1727237|56448/29791| \(-,+,-,+,+\) |
|59|4804|39960794|691488/205379| \(-,-,+,+,+\) |
|73|9874|51386594|2851272/389017| \(+,+,+,-,+\) |

Für die direkte Zählung sei \(N_q\) die Zahl geordneter Einheiten-Sextupel mit Summe 10 und Produkt 1. Dann ist \(T_q=N_q-((q-1)^5+1)/q\). Das kompakte Programm zählt Tripel getrennt nach Summe und Produkt. Die Verteilungen für Summe null und eins bestimmen alle übrigen durch Skalierung. Bei \(q=p,p^2\) genügen daher \(O(q^2)\) Rechenschritte. Der Vergleich mit der projektiven Sextik erfolgt über den endlichen Diagonalquotienten und sein Torusoffenes. Der reine Rang-fünf-Anteil vom Gewicht vier aus \(H^4_c\) injiziert in die invariante projektive Kohomologie, da die dritte Kohomologie des eigentlichen Randes Gewicht höchstens drei hat. Der Hyperplanenanteil verschwindet rational auf dem Torus. Die Ranggleichheit identifiziert das Bild mit \(V\). Die bekannte Determinante des ungedrehten Frobenius auf \(V\) ist \(p^{10}(19/p)\). Alle vier Primstellen spalten in \(\mathbf Q(\sqrt{19})\). Schreibt man \(s=p^2,A=T_p,B=T_{p^2}\), liefert die Orthogonalität
\[
 P_p(-1/s)=2\bigl(1+A/s+(A^2-B)/(2s^2)\bigr).
\]
Folglich ist \(\chi(p)=1\) an allen vier Primstellen. Die letzten Tabellenspalten lassen von den 32 Quadratklassen genau \(1,19\) übrig. Zählcode · Acht Punktzahlen und PARI-Abgleich · Projektiver Vergleich · [Rojas-León und Wan](https://arxiv.org/abs/math/0702679) · [Beukers, Cohen und Mellit](https://arxiv.org/abs/1505.02900)

## Die Schnittform für beliebige algebraische Zyklen

Setze \(w=\operatorname{gr}_F^2\operatorname{Res}(M^2\Omega/F^3)\) und \(\beta=-w/3\). Beide sind über \(\mathbf Q\) definiert, und \(\beta\) erzeugt die eindimensionale graduierte Komponente. Die Identität im Jacobiring \(\det\operatorname{Hess}(F)=-5^6\Delta M^4\) folgt aus der Grad-24-Reduktion. Das Residuen-Paarungsresultat von Villaflor Loyola, Proposition 6.1, gilt für beliebige Residuenpolynome. Mit der de-Rham-Spur, die unter dem Vergleich \((2\pi i)^{-4}\int_X\) entspricht, ergibt sich
\[
 Q(w,w)=-\frac{6\cdot5^6}{(2!)^2}\frac{-1}{5^6\Delta}
     =\frac{3}{2\Delta},\qquad Q(\beta,\beta)=\frac{1}{6\Delta}.
\]
Für eine über einem Zahlkörper definierte algebraische projizierte Klasse \(z\) schreibe \(\operatorname{gr}^2\mathrm{cl}_{\rm dR}(z)=\lambda\beta\). Die Filtrationsorthogonalität \(Q(F^3,F^2)=0\) und der Vergleich des de-Rham-Zyklus mit \((2\pi i)^2\mathrm{cl}_{\rm top}(z)\) geben die übliche rationale Schnittzahl
\[
                 q=Q(z,z)=\lambda^2/(6\Delta).
\]
Das benötigt keine Erzeugung durch vollständige Durchschnitte. Bei vollständigen Durchschnitten ist \(\lambda\) genau die bereits berechenbare Determinantenkoordinate. Für \(z\ne0\) ist \(\lambda\ne0\). Weil die Basis \(\beta\) rational ist, transformiert der Koeffizient des markierten Zyklus durch \(\sigma(\lambda)=\chi(\sigma)\lambda\). Für \(\chi=\chi_{19}\) wäre daher \(\lambda=r\sqrt{19}\), \(r\in\mathbf Q^\times\). Die rationale Norm \(q\) hätte Quadratklasse \(6\). [Villaflor Loyola, Proposition 6.1 und Satz 1.1](https://arxiv.org/pdf/1812.03964#page=15) · Konkrete Determinantenrechnung

## Die Reduktion bei 19 entscheidet den verbleibenden Charakter

Im Chart \(x_5=1\) erfüllen die geometrischen singulären Punkte \(x_i^6=1\) und \(\prod_{i=0}^{4}x_i=6/10=12\bmod19\). Das sind genau \(6^4=1296\) rationale Punkte, frei und transitiv von \(G\) permutiert. In den fünf skalierten lokalen Koordinaten ist die Hesse-Matrix modulo 19 gleich \(36I_5-6J_5\), mit Determinante \(6\cdot36^4=1\bmod19\). Jeder Punkt ist ein gewöhnlicher Doppelpunkt. Hebt man die Koordinaten zu sechsten Einheitswurzeln über \(\mathbf Z_{19}\), so hat \(F\) an der Hebung den Wert \(6-10\zeta\). Genau einer der sechs Faktoren im Produkt \(6^6-10^6=\prod_{\zeta^6=1}(6-10\zeta)\) verschwindet modulo 19 und dieses Produkt hat Bewertung eins. Die totale Gleichung liegt somit an jedem Knoten außerhalb des Quadrats des maximalen Ideals im glatten Umgebungsraum. Das flache projektive Modell ist an den Knoten regulär. Nachrechnung der Knoten, Bewertung und Hesse-Matrix

Wende die étale Picard–Lefschetz-Formel über dem streng henselschen Trait bei 19 mit \(\ell=5\) an. Zu jedem Knoten gehört ein bis auf Vorzeichen bestimmter, bereits über \(\mathbf Z_5\) normierter verschwindender Zyklus \(\delta_x\) in der Tate-gedrehten mittleren Kohomologie. Die Zyklen sind paarweise orthogonal und \((\delta_x,\delta_x)=+2\), da die relative Dimension vier ist. Für das reguläre Modell in ungerader Restcharakteristik wirkt die nichttriviale quadratische Trägheit mit \(-1\) auf allen diesen Zyklen und trivial auf deren orthogonalem Komplement. Weil die Gruppenwirkung auf den Knoten frei und transitiv ist, erzeugt \(v=\sum_{g\in G}g\delta_{x_0}\) die einzige \(G\)-invariante Gerade dieses negativen Eigenraums. Es gilt
\[
                 (v,v)=2\cdot1296=2\cdot36^2 .
\]
Jeder nichtverschwindende Vektor auf dieser Geraden hat über \(\mathbf Q_5\) Normquadratklasse \(2\). Der Charakter \(\chi_{19}\) ist bei 19 ramifiziert. Eine von ihm getragene algebraische Gerade müsste folglich genau diese lokale Gerade sein. Aber \(6\) ist in \(\mathbf Q_5\) ein Quadrat (\(6=1\bmod5\)) und \(2\) ist dort ein Nichtquadrat. Das widerspricht der de-Rham-Rechnung. [Deligne, SGA 7 II, Exposé XV, Proposition 3.2.1 und Théorème 3.4, S. 188–196](https://publications.ias.edu/sites/default/files/Number12.pdf#page=196)

Damit bleibt nur \(\chi=1\). Hat ein Zyklus über einem endlichen Galois-Körper \(K\) eine nichtverschwindende projizierte Klasse, stellt die durch \([K:\mathbf Q]\) geteilte Galoisspur einen über \(\mathbf Q\) definierten rationalen Zyklus mit derselben projizierten Klasse dar. Der Projektor selbst ist über \(\mathbf Q\) definiert. Für eine ganzzahlige Fläche ist \(1296q=\sum_{g\in G}[Z]\cdot[gZ]-216(\deg Z)^2\) ganzzahlig. Aus \(\lambda\in\mathbf Q\) folgt \(1296q=114a^2\), \(a\in\mathbf Z\). Die frühere Normbedingung gilt somit auch für über Zahlkörpern vorgelegte Flächen. Bei Gradtyp \((2,2,3)\) bleiben \(|a|\le33\). Keine dieser Bedingungen liefert allein eine Fläche mit \(a\ne0\). Bisheriger Normtest für rationale Faktoren
