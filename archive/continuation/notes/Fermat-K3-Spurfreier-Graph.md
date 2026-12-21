# Die Fermatquartik mit einem Detektor für den spurfreien Hodge-Endomorphismus

6. Dezember 2026. Für \(S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\}\) gibt es auf \(S\times S\) einen explizit über \(\mathbf Q\) definierten integralen amplen Divisor. Eine Auflösung erkennt alle **404 Dimensionen** des rationalen Raums der geometrischen Hodge-Klassen vom Typ \((2,2)\). Unter den Testflächen liegt der Graph einer Automorphie der Ordnung vier. Er erfasst auch einen spurfreien Operator auf der transzendenten Kohomologie.

Eine Involution auf einer projektiven K3-Fläche kann den gesuchten nichtskalaren Operator auf ihrem transzendenten Teil nicht liefern. Ihre rationalen \(\pm1\)-Eigenräume sind Hodge-Unterstrukturen. Nur einer von ihnen enthält \(H^{2,0}\) und \(H^{0,2}\). Der andere bestünde aus rationalen \((1,1)\)-Klassen und verschwindet im Orthogonalkomplement des Néron–Severi-Raums. Die folgende Automorphie der Ordnung vier gibt einen konstruktiven Ersatz. Voriger Arbeitsauftrag

## Eine Gleichung für den gemeinsamen Schnitt

Die Abbildung \(\pi:S\to\mathbf P^2\) vergisst \(x_0\). Sie ist eine zyklische Vierfachüberlagerung über \(\mathbf C\), verzweigt über \(B:x_1^4+x_2^4+x_3^4=0\). Der Deckautomorphismus \(f(x_0,x_1,x_2,x_3)=(ix_0,x_1,x_2,x_3)\) fixiert den Quotienten. Auf der Ebene setze
\[
 P_0=(x_1^4+x_2^4)(x_1^4+x_3^4)(x_2^4+x_3^4),
 \qquad P_1=x_1^{12}+2x_2^{12}+4x_3^{12}.
\]
Die gleiche Schreibweise bezeichnet ihre Rückzüge auf \(S\). Der gewünschte Divisor ist
\[
                     D:\ P_0(x)P_1(y)=P_1(x)P_0(y).
\]
Das Büschel besitzt auf der Ebene 144 einfache Basispunkte. Auf jeder der zwölf Geraden \(x_l=u x_m,\ u^4=-1\), ist die zweite Gleichung \(c_jx_j^{12}+(c_m-c_l)x_m^{12}=0\) mit \((c_1,c_2,c_3)=(1,2,4)\). Sie hat zwölf verschiedene Lösungen mit nichtverschwindenden Koordinaten. Die Zahlen \(c_i\) sind paarweise verschieden und keine ist die Summe der beiden anderen. Das schließt die Schnittpunkte der Geraden und die Verzweigungskurve als Basispunkte aus. Über diesen Punkten liegen 576 einfache Basispunkte auf \(S\).

Die ebene Kurve \(P_1=0\) ist glatt und schneidet \(B\) transversal. Bei lauter von null verschiedenen Koordinaten würde eine Tangentialität \(c_i(x_i^4)^2=\text{konstant}\) und \(\sum x_i^4=0\) erzwingen. Es gibt keine Vorzeichenwahl mit \(\pm1\pm1/\sqrt2\pm1/2=0\). An einer Koordinatenachse schließt die Verschiedenheit der verbleibenden Koeffizienten eine Tangentialität ebenfalls aus. Der Rückzug von \(P_1=0\) ist daher glatt und als ampler Divisor auf \(S\) zusammenhängend. Der allgemeine Büschelschnitt ist geometrisch integral. Das Selbstfaserprodukt außerhalb der Basis hat somit eine einzige dominante Komponente. Jede spezielle Faser sowie die Basispunktränder haben höchstens Dimension zwei. Die Cartier-Eigenschaft und die generische Glattheit geben die Integrität des dreidimensionalen \(D\).

## Die Testflächen und ihre Klassen

Die 48 Linien der Form \(x_0=\zeta_8^a x_j,\ x_l=\zeta_8^b x_m\), mit \(a,b\) ungerade und \(\{j,l,m\}=\{1,2,3\},l<m\), liegen in der Faser \(P_0=0\). Ihre Schnittmatrix besitzt einen exakt berechneten Hauptminor der Ordnung 20 mit Determinante \(-64\). Der Selbstschnitt einer Linie ist \(-2\), zwei verschiedene Geraden haben Schnittzahl 1 oder 0 je nachdem, ob die linearen Gleichungen einen gemeinsamen projektiven Punkt zulassen. Da \(h^{1,1}(S)=20\), ist der Picardrang genau 20 und die ausgewählten Linien bilden über \(\mathbf Q\) eine Basis. Der transzendente Teil \(T\) hat Rang zwei. Ausgeführte Rechnung mit den 20 Basislinien · [Schütt, Shioda und van Luijk, Lines on Fermat surfaces](https://www.sciencedirect.com/science/article/pii/S0022314X10000454)

Auf \(H^{2,0}\) wirkt \(f^*\) durch \(i\): In der Residuenbeschreibung der holomorphen Form hat die lineare Koordinatenänderung Determinante \(i\). Auf \(H^{0,2}\) wirkt sie durch \(-i\). Somit ist \(J=f^*|_T\) ein rationaler Operator mit \(J^2=-1\) und Spur null. Jeder Hodge-Endomorphismus von \(T\) erhält die beiden komplexen Eigenlinien und kommutiert mit \(J\). Der rationale Zentralisator der regulären \(2\times2\)-Matrix \(J\) ist \(\mathbf Q(i)\), also ist dies der ganze Hodge-Endomorphismenkörper.

Für einen geometrischen Basispunkt \(o\) enthält \(D\) die Flächen \(o\times S,\ S\times o\), alle Produkte zweier Basislinien, die Diagonale und \(\Gamma_f\). Bei einem allgemeinen Punkt jeder dieser Flächen ist \(D\) glatt. Für die Graphen genügt, dass das Büschel im allgemeinen Punkt submersiv ist und der Quotient unter \(f\) fest bleibt. Die beiden Faktoren einer Linienpaarung liegen generisch auf einfachen Bestandteilen der Faser \(P_0=0\), außerhalb von Basis und Kreuzungen. Alle Testflächen besitzen daher birationale strikte Transformierte.

Die Künnethzerlegung liefert zwei Punkt-Faktor-Klassen, \(20^2\) Produkte von Divisorklassen und zwei transzendente Operatoren, Identität und \(J\) bis zur Orientierung des Graphen. Unter der Spurpaarung hat der transzendente Graphanteil Norm \(\operatorname{Tr}(J^\dagger J)=2\) und Paarung \(\operatorname{Tr}(J)=0\) mit der transzendenten Diagonale. Zusammen mit den nichtausgearteten Punkt- und Néron–Severi-Blöcken erkennt eine Auflösung von \(D\) damit sämtliche rationalen \((2,2)\)-Klassen. Über \(\mathbf Q\) definiert sind \(S,\pi,P_0,P_1,D\). Der einzelne Graph ist über \(\mathbf Q(i)\) definiert und die beschriebenen Linien sind über \(\mathbf Q(\zeta_8)\) definiert. Der skalare Fall auf allgemeinen K3-Quadraten
