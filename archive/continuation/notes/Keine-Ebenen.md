# Die nichttrivialen Fasern der Dwork-Sextik enthalten keine projektive Ebene

**Satz.** Über \(\mathbf C\) enthält
\[
  X_k:\ x_0^6+\cdots+x_5^6=kx_0x_1x_2x_3x_4x_5\ \subset\mathbf P^5
\]
für jedes \(k\ne0\) keine lineare \(\mathbf P^2\). Dies schließt auch die singulären Fasern ein. Es verstärkt für lineare Flächen den bisherigen Ausschluss von Trägern in Hyperebenen mit höchstens drei Koeffizienten. Früherer Teilbeweis

Eine Ebene wäre durch sechs Linearformen \(\ell_i\) auf einem dreidimensionalen Vektorraum parametrisiert, die zusammen Rang drei haben. Auf der Ebene müsste die Gleichung der Sextik eine Polynomidentität sein.

**Interpolation.** Die sechsten Potenzen von bis zu sieben paarweise nichtproportionalen binären Linearformen sind linear unabhängig. Nach einem Basiswechsel und Skalierung sind sie von der Gestalt \((U-r_jV)^6\) mit verschiedenen \(r_j\). Im Koeffizientenvergleich liefern die ersten benötigten Zeilen eine Vandermonde-Matrix, multipliziert mit nichtverschwindenden Binomialkoeffizienten. Dasselbe Unabhängigkeitsargument funktioniert für eine endliche Liste von bis zu sieben ternären Formen: Man schränkt auf eine allgemeine zweidimensionale Vektorebene ein, auf der keine Form verschwindet und keine zwei Formen proportional werden.

Ist eine \(\ell_i\) identisch null, muss die Summe der höchstens fünf übrigen sechsten Potenzen verschwinden. Fasse proportionale Formen zusammen. Nach Interpolation muss der Koeffizient jeder Richtungsgruppe null sein. Dazu braucht sie mindestens zwei nichtverschwindende Formen. Fünf Formen können so höchstens zwei Richtungen tragen, im Widerspruch zu Rang drei.

Sind alle \(\ell_i\ne0\), schreibe die verschiedenen Richtungen als \(L_h\) mit Vielfachheiten \(m_h\). Dann gilt mit \(\kappa\ne0\)
\[
       \sum_h A_hL_h^6=\kappa\prod_h L_h^{m_h}\ne0 .
\]
Nenne eine Richtung aktiv, wenn \(A_h\ne0\). Die aktiven Richtungen spannen den vollen Raum der Linearformen. Andernfalls wäre die linke Seite von einer Koordinate unabhängig, von der mindestens ein Faktor rechts abhängt. Im Polynomring über einem Integritätsbereich addieren sich die Grade der Faktoren in dieser Koordinate. Die rechte Seite hätte positiven Grad.

Die höchstens sechs verschiedenen aktiven Geraden \(L_h=0\) sind damit nicht alle kopunktal. Auf jeder einzelnen verschwindet das Produkt identisch. Dort schränkt sich die linke Seite auf eine Summe von höchstens fünf binären sechsten Potenzen ein. Zwei darunter haben genau dann dieselbe Richtung, wenn ihre Geraden die betrachtete Gerade im selben Punkt schneiden. Ein Schnittpunkt mit genau einer weiteren aktiven Geraden gäbe einen einzelnen nichtverschwindenden Koeffizienten. Das ist nach der Interpolation unmöglich. Somit müsste jeder Schnittpunkt von mindestens drei aktiven Geraden durchlaufen werden.

Das kann bei höchstens sechs nicht kopunktalen Geraden nicht geschehen. Gehen mindestens vier durch den gleichen Punkt, bleiben höchstens zwei äußere Geraden. Bei einer einzigen schneidet diese jede Büschelgerade in einem Doppelpunkt. Bei zweien müsste ihr einziger gegenseitiger Schnittpunkt gleichzeitig auf jeder Büschelgeraden und außerhalb des Büschelzentrums liegen. Gehen höchstens drei Geraden durch einen Punkt, müssten sämtliche Schnittpunkte Dreifachpunkte sein. Für \(n\) Geraden ist dann \(n-1\) gerade und \(n(n-1)\) durch sechs teilbar. Für \(3\le n\le6\) kommt nur \(n=3\) in Frage, und diese drei wären kopunktal. Dieser Widerspruch beweist den Satz.

Die Voraussetzung \(k\ne0\) ist wesentlich. Auf der Fermatfaser geben etwa \((u,\xi u,v,\xi v,w,\xi w)\) mit \(\xi^6=-1\) tatsächlich Ebenen. Für die Suche auf \(X_{10}\) bleiben unter anderem von Geraden überstrichene, nichtlineare Flächen offen.
