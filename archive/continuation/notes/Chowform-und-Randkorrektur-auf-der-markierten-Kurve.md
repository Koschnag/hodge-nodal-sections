# Die Randkorrektur der Chowform für die markierte Kegelschnittfläche auf X₁₀

Für die Fläche \(Z\) aus [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) lässt sich der projektive Grad als Summe **expliziter lokaler Bewertungen** auf der Parameterkurve bestimmen. Auf dem gesamten affinen Parameterchart ist der Korrekturterm vollständig beschrieben. Dort bleiben höchstens 156 verschiedene Punkte, an denen er positiv sein kann. Ob diese Punkte auf der markierten Komponente liegen, mit welchen Zweigen und in welchen Ordnungen, bleibt zu bestimmen. Hinzu kommen die Stellen im Unendlichen. Der bisher bewiesene numerische Stand ist \(\deg Z\ge15\). Konstruktion · Gradschranke

**Der lokale Term.** Sei \(B\) die glatte projektive Vervollständigung der Normalisierung der markierten affinen Parameterkomponente, mit Funktionenkörper \(\mathbf C(B)\). Schreibe die sechs binären Quadriken als Vektor \(A t^2+Ust+C s^2\) mit
\[
 A=(a,a,e,e,g,i),\qquad U=(1,-1,d,-d,0,0),\qquad C=(1,1,c,c,f,h).
\]
Für zwei allgemeine Hyperplanenformen \(\ell,m\) bedeutet \([V,W]=\ell(V)m(W)-m(V)\ell(W)\). Die Resultante der beiden zurückgezogenen Quadriken ist
\[
 R_{\ell,m}=[A,C]^2-[A,U][U,C].
\]
Die Endpunktvertauschung ersetzt \((A,U,C)\) durch \((aC,U,A/a)\) und bewahrt \(R\) exakt als rationale Funktion. Die Formel ist das Chowkriterium dafür, dass der Kegelschnitt die beiden Hyperplanen in einem gemeinsamen Punkt trifft. [Allgemeiner Hintergrund zur Chowform](https://math.berkeley.edu/~bernd/chowforms.pdf)

Für eine Stelle \(p\) sei \(r_V\) das Minimum der Bewertungen der Koordinaten von \(V\), und \(r_{AC}\) das Minimum aller Zweierminoren von \(A,C\). Eine identisch nullte Koordinate erhält die Bewertung \(+\infty\). Der kleinste Wert \(m_p\) der Koeffizienten von \(R\), aufgefasst als Polynom in den beiden unabhängigen Hyperplanenformen, ist genau
\[
                 m_p=\min\{2r_{AC},\ r_A+r_C+2r_U\}.
\]
Die Abschätzung nach unten folgt direkt aus der Resultante. Für die Gleichheit zerlegen wir nach der Involution \((0\,1)(2\,3)\). \(A,C\) sind symmetrisch, \(U\) ist antisymmetrisch. Zwei symmetrische Formen lassen ausschließlich \([A,C]^2\) übrig. Sie können einen kleinsten Minor auswählen. Ist \(\ell\) antisymmetrisch und \(m\) symmetrisch, ergibt sich exakt \(\ell(U)^2 m(A)m(C)\). Eine generische Restklassenwahl von \(m\) erfasst zugleich die führenden Koeffizienten von \(A\) und \(C\). Damit wird auch der zweite Wert erreicht. Das Argument gilt an jeder Stelle, einschließlich Polen.

**Der globale Grad.** Bezeichne mit \(e_B\) den generischen Grad der Parameterkurve über der geometrischen Hilbert-Komponente. Dann gilt
\[
                         e_B\deg Z=-\sum_{p\in B}m_p.
\]
Tatsächlich definieren die rationalen Koeffizienten von \(R\) nach lokaler Division durch eine Uniformisiererpotenz \(t_p^{m_p}\) einen überall definierten Chow-Morphismus. Der Grad seines zurückgezogenen Hyperplanenbündels beträgt \(-\sum m_p\), da der Divisor einer nichtverschwindenden rationalen Funktion Grad null hat. Die Auswertung an einem allgemeinen Paar \(\ell,m\) ist ein Schnitt dieses Bündels. Ein allgemeiner linearer Raum der Kodimension zwei vermeidet die Randkegelschnitte und die Ausnahmebilder der birationalen universellen Inzidenz. Er schneidet \(Z\) in \(\deg Z\) Punkten mit ihren Schnittvielfachheiten. Der Rückzug auf die parametrisierte Inzidenz zählt diese mit dem Faktor \(e_B\). Die getrennte Analyse der normierten Parametrisierungen gibt \(e_B\in\{1,2\}\); die konkrete Wahl für die Komponente bleibt offen. Birationalität und Umparametrisierungen

**Vollständige Liste der affinen Möglichkeiten.** Bei ganzzahligen affinen Koordinaten am betrachteten Punkt, das heißt bei im lokalen Ring regulären Parametern, gilt \(r_U=r_C=0\) und \(r_{AC}\ge r_A\ge0\). Daher ist \(m_p=r_A=\min(v_p(a),v_p(e),v_p(g),v_p(i))\). Positiv kann der Term nur bei \(a=e=g=i=0\) sein. Nach Abteilen des gemeinsamen Faktors der sechs Quadriken reduziert sich die Sextikbedingung auf eine Geradengleichung. Mit \(x=c^2/d^2\) erhalten wir aus den drei höchsten geraden Koeffizienten
\[
 d^6=-1,\qquad d^2fh=3(1-x),\qquad 6(1-x^2)=0 .
\]
Für \(x=1\) erzwingt der konstante Koeffizient zusammen mit \(fh=0\) die Gleichungen \(f=h=0\). Es bleiben sechs mögliche \(d\) und je zwei \(c\), also 12 Punkte. Für \(x=-1\) sind \(fh=6/d^2\) und \(f^6+h^6=-64\). Die beiden sechsten Potenzen sind die verschiedenen, von null verschiedenen Wurzeln von \(w^2+64w+46656\) mit Diskriminante \(-182528\). Es gibt sechs Möglichkeiten für \(d\), zwei für \(c\), zwei für \(f^6\) und sechs für \(f\); danach ist \(h\) bestimmt. Das ergibt weitere 144 Punkte. Beide Rechnungen finden über \(\mathbf C\) statt. Die 156 Punkte betreffen den gesamten affinen Sonderort des Gleichungssystems. Aus deren Anzahl folgt keine Anzahl von Zweigen auf \(B\).

SymPy und PARI/GP bestätigen unabhängig die Resultante, ihre exakte Invarianz und die Koeffizientenelimination. Die Bewertungs- und Gradformeln wurden getrennt mathematisch geprüft. Die nächste konkrete Aufgabe ist die Bestimmung der Zweige des markierten \(B\) über den affinen Kandidaten und an seinen Polstellen. Die Gradkorrektur in der Normrechnung sowie die übrigen Diagonalschnitte bleiben offen. SymPy-Zertifikat · PARI/GP-Zertifikat · Lokaler Schnittbeitrag
