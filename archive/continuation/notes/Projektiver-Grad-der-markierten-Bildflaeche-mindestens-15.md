# Die markierte Kegelschnittfläche auf X₁₀ hat projektiven Grad mindestens 15

Sei \(Z\subset X_{10}\subset\mathbf P^5_{\mathbf C}\) die irreduzible Bildfläche der durch die glatte 17-adische Markierung gewählten Kegelschnittkomponente. Dann gilt
\[
                            \deg_{\mathbf P^5} Z\ \geq\ 15 .
\]
Die Schranke betrifft die reduzierte Bildfläche selbst. Für die Kurve ihrer Parameter im \((d,a)\)-Produktraum war zuvor Grad mindestens 28 bekannt. Der neue Beleg bestimmt weder den exakten Grad noch das Vorzeichen der projizierten Norm \(D(Z)\). Definition der Fläche · Frühere Schranke für die Parameterkurve

Wir verwenden die lineare Projektion \(\pi=(x_0:x_2:x_4:x_5)\) und setzen \(Y=\overline{\pi(Z)}\). Im Konikchart \(q(s)\) schreiben wir \(T=d-d(P)\) am algebraischen charakteristisch-null-Punkt \(P\) der gewählten Markierung. Die Reduktion ergibt \(d=2+T\). Der Jacobi-Minor der sieben Gleichungen nach Fixieren von \(d\) ist \(4\bmod17\). Der formale implizite Funktionensatz liefert über dem lokalen Ganzheitsring einen eindeutigen integralen Keim mit den verwendeten reduzierten Entwicklungskoeffizienten. Für \(T=0,s=1\) ist \(q_0\) eine Einheit. Die beiden projektiven Ableitungen nach \(T,s\) in den drei Verhältnissen zu \(q_0\) haben, nach Multiplikation mit gemeinsamen Einheiten, die drei Zweierminoren \(14,13,6\bmod17\). Also ist \(Y\) eine Fläche. Verifizierter Entwicklungskeim

Für die vier gewählten Bildkoordinaten gibt es 680 homogene Monome vom Grad 14. Wir setzen in jedes Monom die sechs Konikkoordinaten ein und nehmen die Koeffizienten von \(T^0,\ldots,T^{53}\) bei 17 festen ganzzahligen Werten \(s=0,\ldots,16\). Die so entstehende Matrix über \(\mathbf F_{17}\) hat 918 Zeilen und Rang 680. In der dokumentierten Reihenfolge ist die Determinante des ausgewählten Minors \(3\bmod17\). Python überprüft die sieben Kegelschnittidentitäten des Keims, die Tangentenminoren, die Pivots und den quadratischen Minor. PARI/GP berechnet unabhängig mit den drei Verhältnissen zu \(q_0\) und allen Monomen bis Grad 14. Die 15 regulären Werte von \(s\) ergeben 810 Zeilen und wiederum Rang 680. Der PARI-Lauf verwendet 350 MB Stack. Python-Zertifikat · PARI/GP-Zertifikat

Der ganzzahlige gehobene Minor ist eine Einheit am gewählten Ort und somit auch im Zahlkörper ungleich null. Beim Übergang nach \(\mathbf C\) bleibt sein Rang erhalten. Eine über \(\mathbf C\) geltende homogene Relation vom Grad 14 würde auf demselben markierten Keim bei allen gewählten Werten von \(s\) verschwinden und damit einen nichttrivialen Kernvektor liefern. Da \(Y\) eine irreduzible Fläche in \(\mathbf P^3\) ist, besitzt sie eine definierende Gleichung vom Grad \(\deg Y\). Wäre dieser höchstens 14, gäbe es durch Multiplikation mit einer geeigneten Monompotenz eine Relation vom Grad 14. Also gilt \(\deg Y\ge15\).

Auch ein positiver Basisort der Projektion beeinträchtigt die Übertragung auf \(Z\) nicht. Auf einer Auflösung \(\mu:\widetilde Z\to Z\) des Basisideals und der Fläche induziert die Projektion einen Morphismus \(f:\widetilde Z\to Y\) von generischem Grad \(\delta\ge1\). Schreibe \(L=\mu^*\mathcal O_Z(1)\), \(M=f^*\mathcal O_Y(1)\). Die Projektionsformen definieren \(L=M+E\) mit effektivem festem Divisor \(E\). Beide zurückgezogenen Hyperplanenklassen sind nef. Daher gilt
\[
  \deg Z-\delta\deg Y = L^2-M^2=E\cdot(L+M)\ge0 .
\]
Zusammen folgt \(\deg Z\ge15\). Die Auflösung wird auf der Bildfläche vorgenommen und benötigt keine Annahme über Randmultiplizitäten der Parametrisierung.

Für die Existenzfrage ist weiterhin der vollständige Diagonalprojektor zu bewerten. Der bereits bekannte lokale Schnittbeitrag \(+1\) und die neue Gradschranke liefern dafür getrennte, geprüfte Eingangsdaten. Die vollständige Summe der Schnittzahlen der Translaten und die exakte Gradkorrektur fehlen. Lokaler Schnittbeitrag · Globaler Normtest
