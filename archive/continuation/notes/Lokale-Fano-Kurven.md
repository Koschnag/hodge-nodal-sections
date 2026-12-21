# Die lokalen Fano-Kurven an den 41 472 markierten Geraden

6. Dezember 2026. Auf der komplexen Dwork-Sextik \(X_{10}\) ist das Schema der Geraden an jeder der 41 472 Geraden im bereits konstruierten geordneten Schnitt glatt und eindimensional. Der Kreuzverhältnisparameter ist dort eine lokale Koordinate. Die relative Geradenfamilie über dem Parameter \(k\) ist an denselben Punkten glatt von relativer Dimension eins. Welche globalen Komponenten der Faser sich treffen oder aufspalten und welche projizierte Klasse die überstrichenen Flächen haben, ist weiter offen. Gleichungen und Zählung des Schnitts

## Beweis über den komplexen Zahlen

Auf der Geraden haben die sechs Koordinaten sechs verschiedene Nullstellen. Eine projektive Parametrisierung fixiert drei Nullstellen bei \(0,1,\infty\). Die verbleibenden Knoten seien \(\nu,a,b\). Mit den normierten Gewichten \(c_i=\lambda_i^6/(k\prod_j\lambda_j)\) erhält man auf dem offenen Torus die Gleichungen
\[
  \prod c_i=k^{-6},\qquad \prod \ell_i=\sum c_i\ell_i^6 .
\]
Die Gewichtsabbildung ist nach Quotient durch gemeinsame Skalierung étale, da die logarithmische Ableitung \(6I-J\) genau die gemeinsame Skalierung als Kern hat. Die Koeffizienten von sechs verschiedenen sechsten Potenzen binärer Linearformen sind linear unabhängig. Eine Vandermonde-Untermatrix erlaubt daher die Elimination der sechs Gewichte durch sechs Koeffizientengleichungen. Die letzte Koeffizientengleichung und die Produktbedingung ergeben zwei lokale Gleichungen in drei Knotenvariablen.

Auf \(\nu=-1\) darf man \(s=a+b,\ t=ab\) als Koordinaten verwenden, denn \(a\ne b\). Die zwei Gleichungen aus der publizierten Projektrechnung sind, nach Multiplikation mit lokalen Einheiten und sukzessiver Elimination, \(H=8s^2+3t^2-26t+3=0\) und \(10^6q(t)-1=0\). Es gilt \(H_s=16s\ne0\). Der Zähler der zweiten Gleichung ist das separable Polynom achten Grades im verlinkten Beweis. Somit ist der Jacobi bezüglich \(s,t\) invertierbar. Der Grassmannsche Schnitt hat an allen 41 472 angegebenen Punkten Rang sieben in Dimension acht. Der implizite Funktionensatz liefert \(\nu+1\) als lokalen Parameter der Faser und \((\nu+1,k-10)\) für den Gesamtraum. Diese glatte lokale Fortsetzung bestimmt keine globale Klasse eines einzelnen Bestandteils der Spezialfaser.

## Zwei unabhängige Rechnungen in endlicher Charakteristik

Im Grassmann-Chart setze \(x_0=S,\ x_5=T,\ x_i=a_iS+b_iT\) für \(1\le i\le4\). Die sieben Koeffizienten von \(F\) sind Gleichungen in acht Variablen. Für die Spalten zu \(a_i,b_i\) nimmt man die Koeffizienten von \(S\,\partial_iF\) und \(T\,\partial_iF\) auf der Geraden.

Über \(\mathbf F_{179}\) liefert \(t=44,\ s=79\) die geordneten Knoten \(0,1,178,97,161,\infty\) und Skalare \(114,142,104,103,138,155\). Die vier Paare im Chart sind \((130,170),(70,115),(59,21),(86,165)\). Die acht maximalen Minoren in der Reihenfolge der gestrichenen Spalte sind \(52,90,77,46,105,37,68,93\). Die Oktikwurzel ist einfach, die Ableitung bei 44 hat Wert 67. Die ursprüngliche Fano-Gleichung und die Minoren wurden exakt geprüft.

Die früher kontrollierte Gerade über \(\mathbf F_{11}\) hat einen anderen lokalen Charakter. Dort verschwinden alle acht maximalen Minoren der festen Faser. Der Minor der ersten sechs Spalten und der zusätzlichen \(k\)-Spalte ist 2. Die feste Jacobi hat Rang sechs und die relative Jacobi Rang sieben. Auf einer Basis \((v,w)\) des zweidimensionalen Tangentenkerns ist der quadratische Term der verbleibenden Gleichung
\[
 7t^2+5tu+4u^2=4(u-2t)(u-5t).
\]
Das ist ein gewöhnlicher gespaltener Knoten der Faser in Charakteristik elf. Der Gesamtraum bleibt dort glatt. Die Koordinaten, Kernvektoren, Projektionsfunktional und Koeffizientenprüfung stehen im ausgeführten Skript. Diese spezielle Reduktion entscheidet keine Frage über das globale Zerfallen der komplexen Faser. Ausgeführtes Prüfskript
