# Ein singulärer Schnitt erkennt den primitiven Diagonalanteil auf Produkten von Flächen

6. Dezember 2026. Sei \(S\) eine glatte zusammenhängende komplexe projektive Fläche mit \(q(S)=0,\ b_2(S)>1\), sei \(H\) sehr ample und \(m=\int_S H^2\). Auf \(X=S\times S\) schreiben wir \(H_j=\mathrm{pr}_j^*H,\ h=H_1+H_2\). Aus einem allgemeinen Büschel in \(|H|\) entsteht ein integraler singulärer ampler Divisor \(D\subset X\), der den primitiven Anteil der Diagonalen explizit erkennt. Seine Gleichung braucht nur zwei Schnitte des Geradenbündels \(H\). Bei einer glatten Quartik-K3-Fläche besitzt \(D\) genau 52 gewöhnliche Doppelpunkte. Die nach Auflösung gemessene Schnittzahl ist 21.

## Klasse und Gleichung

Sei \(o\) ein Punkt auf \(S\). Die rationale algebraische Klasse
\[
  \alpha=[\Delta_S]-[o\times S]-[S\times o]-H_1H_2/m
\]
ist unter Künneth die Identitätskorrespondenz auf dem Orthogonalkomplement von \(H\) in \(H^2(S,\mathbf Q)\). Die ungeraden Kohomologiegruppen von \(S\) verschwinden. Daher gilt \(h\alpha=0\) und
\[
 \int_X\alpha^2=\int_{\Delta_S}\alpha=b_2(S)-1.
\]
Für die zweite Gleichung kann man auch direkt zählen. Das Normalbündel der Diagonalen ist \(T_S\) und ihr Selbstschnitt ist \(e(S)=b_2+2\). Jede der drei abgezogenen Klassen paart sich mit der Diagonalen zu eins. Die erste Gleichung für das Quadrat folgt ebenfalls durch die Identitätskorrespondenz auf dem Unterraum von Dimension \(b_2-1\).

Wähle ein allgemeines Lefschetz-Büschel mit Erzeugern \(s_0,s_1\) und \(m\) transversalen Basispunkten \(B\). Die Gleichung
\[
 D:\ s_0(x)s_1(y)-s_1(x)s_0(y)=0
\]
definiert einen effektiven Cartierdivisor der Klasse \(h\) und enthält die Diagonale. Außerhalb der Basis ist \(D\) das Faserprodukt des Büschels mit sich selbst über \(\mathbf P^1\). Der generische Kurvenschnitt ist glatt und geometrisch integral, sein Selbstprodukt ebenfalls. Keine spezielle Faser hat Dimension drei. \(B\times S\) und \(S\times B\) haben Dimension zwei. Damit hat \(D\) eine einzige irreduzible Komponente. Die generische Glattheit und die Cartier-Eigenschaft im glatten \(X\) geben Reduziertheit. [Katz, SGA 7 II, Exposé XVII, Definition 2.2 und Satz 2.5.2](https://web.math.princeton.edu/~nmk/old/pinclef.pdf)

## Singularitäten und Detektion

An einem Basispaar sind die beiden unabhängigen Büschelschnitte in jedem Faktor lokale Koordinaten. Die Gleichung ist \(ad-bc=0\), ein gewöhnlicher Doppelpunkt. Bei genau einem Basispunkt hat der Divisor nichtverschwindendes Differential. Außerhalb der Basis ist seine Gleichung lokal \(f(x)-f(y)=0\), mit der Büschelabbildung \(f\) in einer lokalen Basiskoordinate. Sie ist genau an den Paaren kritischer Punkte mit gleichem kritischen Wert singulär. Ein Lefschetz-Büschel hat einen kritischen Punkt je kritischer Faser. Jede solche Faser liefert daher einen weiteren gewöhnlichen Doppelpunkt bei \((p,p)\). Am generischen Punkt der Diagonalen ist \(D\) glatt.

Sei \(\pi:\widetilde D\to D\hookrightarrow X\) eine projektive Auflösung, die über dem glatten Teil ein Isomorphismus ist. Die strikte Transformierte der Diagonalen bildet birational auf \(\Delta_S\) ab. Nach Projektionsformel gilt
\[
             \int_{\widetilde\Delta_S}\pi^*\alpha=b_2(S)-1>0 .
\]
Für \(S\) eine glatte Quartik in \(\mathbf P^3\) gilt \(m=4,\ b_2=22,\ e(S)=24\). Das Aufblasen der vier Basispunkte ergibt Eulerzahl 28. Die glatten ebenen Quartiken haben Geschlecht 3 und Eulerzahl \(-4\). Jeder Lefschetz-Knoten erhöht die Eulerzahl einer Faser um eins. Aus \(28=2(-4)+N\) folgen \(N=36\) kritische Fasern und insgesamt \(4^2+36=52\) Knoten auf \(D\). Die gemessene Paarung ist 21.

Damit ist die Konstruktion für die angegebene Klasse auf der ganzen Familie von Produkten bewiesen. Einen passenden Schnitt aus einer beliebig vorgegebenen rationalen Hodge-Klasse zu gewinnen, bleibt das offene allgemeine Existenzproblem. Allgemeine Reduktion · Anderes explizites Beispiel auf der Dwork-Sextik
