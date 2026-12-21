# Welche vollständigen Durchschnittsflächen treffen die diagonalinvariante Hodge-Richtung?

6. Dezember 2026. Auf der glatten Dwork-Sextik \(X_k\subset\mathbf P^5\) sei \(F=\sum_{i=0}^5x_i^6-kM,\ M=\prod_{i=0}^5x_i,\ k^6\ne6^6\). Sei \(Z\) eine tatsächlich nachgewiesene vollständige Durchschnittsfläche mit homogenem Ideal \((g_1,g_2,g_3)\) und \(F=\sum g_i h_i\), wobei \(1\le\deg g_i\le5\). Das folgende Kriterium gilt insbesondere für integrale Flächen, auch wenn sie singulär sind. Sei \(G\) die endliche diagonale Gruppe der Produkteins-Sechstwurzeln modulo Skalaren und \(e_G\) ihre Mittelung. Dann gilt über \(\mathbf C\)
\[
 e_G[Z]_{\rm prim}\ne0
 \quad\Longleftrightarrow\quad
 M^2\notin(g_1,g_2,g_3,h_1,h_2,h_3).
\]
Eine Gröbner-Normalform entscheidet diese Frage über dem exakten Koeffizientenkörper der gegebenen Fläche. Ein positiver Test liefert durch endliche Mittelung eine rationale algebraische Klasse in der gesuchten Richtung. Für neue Kandidaten sind die angegebene Gleichung, das definierende Ideal und die Geometrie zu belegen. Für den unabhängig hergeleiteten Test mit der Determinante der sechs Gleichungen ist auch der Betrag der Schnittzahl verfügbar. Determinantenformel

## Warum ein einziges Monom genügt

In \(R=\mathbf C[x_0,\dots,x_5]/(\partial F)\) gilt \(x_i^6=(k/6)M\). Bei einem diagonalinvarianten Monom sind alle Exponenten modulo 6 gleich. In Grad 12 reduziert sich deshalb jeder invariante Zähler auf ein Vielfaches von \(M^2\), in Grad 24 auf ein Vielfaches von \(M^4\). Der Hesse-Determinant ist invariant und erzeugt auf der glatten Hyperfläche den eindimensionalen Sockel in Grad 24. Folglich sind \(M^4\) und \(M^2\) beide von null verschieden. Die projektive Volumenform ist unter \(G\) invariant. Nach der Griffiths-Isomorphie erzeugt der Anteil vom Typ \((2,2)\) der Residuenklasse von \(M^2\Omega/F^3\) die komplexe primitive \(G\)-invariante \((2,2)\)-Gerade. Eine Permutation wirkt darauf mit ihrem Vorzeichen. Bei Paarung mit einer algebraischen Fläche tragen die höheren Filtrationsanteile nichts bei. Die Polarisation ist auf dieser Geraden nichtausgeartet. Daher ist das Periodenintegral über \(Z\) genau dann ungleich null, wenn seine primitive Klasse auf die Gerade projiziert.

Für \(n=4,d=6,u=12\) ist der ergänzende Grad \(v=0\) in der Definition des Periodenideals von Movasati und Sertöz. Das Integral eines Zählers \(P\) vom Grad 12 verschwindet also genau für \(P\) im Grad-12-Teil dieses Ideals. Für einen vollständigen Durchschnitt wird es von den sechs \(g_i,h_i\) und den partiellen Ableitungen von \(F\) erzeugt. Die Ableitungen liegen durch die Produktregel bereits im Ideal der sechs Faktoren. Das beweist das Kriterium. [Movasati und Sertöz, Definition 2.1, Proposition 2.5 und Korollar 2.6](https://doi.org/10.1007/s12215-020-00562-x) · [Villaflor Loyola, Sätze 1.1 und 1.2](https://arxiv.org/abs/1812.03964)

## Zwei unabhängige Kontrollen

Auf \(X_{10}\) sind \(P=x_0x_1x_2,\ Q=x_3x_4x_5\) und \(C=P-3Q,\ C'=3P-Q\) die beiden kubischen Faktoren der schon konstruierten Flächen. Es gilt \(8P=3C'-C,\ 8Q=C'-3C\). Daher liegt \(M=PQ\) bereits im Periodenideal beider Flächen. Die exakt berechneten Reste von \(M^2\) sind jeweils null. Ihre primitive Differenz hat dennoch den Selbstschnitt 384. Gleichungen und Schnittzahl

Auf der Fermatfaser \(X_0\) sei \(\Pi\) die Ebene \(x_{2j}=i x_{2j+1}\) für \(j=0,1,2\). Der jeweils ergänzende Faktor von \(x^6+y^6=(x-iy)h\) wird nach \(x=iy\) zu \(6i^5y^5\). Der Quotient des Periodenideals ist also \(\mathbf Q(i)[x_1,x_3,x_5]/(x_1^5,x_3^5,x_5^5)\). Der berechnete Rest ist \(-x_1^4x_3^4x_5^4\ne0\).

Die Schnittzahl lässt sich hier unabhängig von jeder Periodenformel abzählen. Im \(G\)-Orbit entstehen 108 verschiedene Verhältnis-Tripel \((i\rho_1,i\rho_2,i\rho_3)\). In Exponenten einer primitiven sechsten Einheitswurzel sind genau die Tripel mit gerader Exponentensumme zulässig, da sich das Produkt der drei Verhältnisse durch ein Quadrat ausgleichen lassen muss. Von diesen stimmen 1, 6, 39 und 62 mit der Ausgangsebene in drei, zwei, einer und keiner Verhältnisgleichung überein. Für die identische Ebene ist der Selbstschnitt 21, weil ihr Normalbündel die Chernklasse \((1+h)^3/(1+6h)\) hat. Bei einer gemeinsamen Geraden ergibt das Überschussbündel Grad \(0-3-3+2=-4\). Bei einem einzelnen Punkt ist der Schnitt transversal, bei disjunkten Ebenen leer. Folglich
\[
 [\Pi]\cdot e_G[\Pi]=(21-6\cdot4+39)/108=1/3,\qquad
 (e_G[\Pi]_{\rm prim})^2=1/3-1/6=1/6.
\]
Diese Kontrollfläche trifft auf \(X_0\) genau die untersuchte Richtung. Für \(X_{10}\) bleibt der positive Wert zu konstruieren. Exaktes Prüfprogramm für beide Fasern

## Ein überprüfbarer Existenzauftrag

Für feste Grade lässt sich die Suche direkt auf Treffer einschränken. Neben \(F=\sum g_i h_i\) fordere ein lineares Funktional \(L\) auf den homogenen Polynomen vom Grad 12, das alle Monomvielfachen der sechs Faktoren in diesem Grad annulliert und \(L(M^2)=1\) erfüllt. Für fest vorgelegte Faktoren ist das ein lineares Gleichungssystem und äquivalent zu obigem Nichtverschwinden. Mit unbekannten Faktorkoeffizienten wird es zu einem endlichen polynomialen Gleichungssystem. Ein komplexer oder zahlkörperwertiger Zeuge mit den geometrischen Voraussetzungen wäre ein positiver Beweis für diese spezielle Hodge-Richtung bei \(k=10\). Die bisher geprüften Beispiele geben keinen solchen Zeugen bei diesem Parameter. Die allgemeine Hodge-Vermutung erfasst darüber hinaus alle glatten projektiven Varietäten und alle rationalen Hodge-Klassen.
