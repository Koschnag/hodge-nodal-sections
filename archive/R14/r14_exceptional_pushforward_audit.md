# R14 — Unabhängiger Audit der Norm 576 und des primitiven Pushforward-Rangs acht

Geprüfte Arbeitsgrundlage: `r14_exceptional_pushforward.md`, nach Korrektur der Wahl von \(\omega\), und das zugehörige exakte Programm. Die ältere Defektzahl acht und die Auflösungsgeometrie aus R11 werden mit ihrer dort dokumentierten Begründung verwendet. Hauptstatus und Hauptbericht wurden nicht verändert.

## Ergebnis

Die konkrete Beweiskette trägt:

\[
\psi^6=\tfrac14,\quad\lambda^6=-1,
\qquad
\alpha=i_*(S_j-S_k)
\quad\Longrightarrow\quad
\alpha^2=576.
\]

Die vier konstruierten zweidimensionalen Differenzräume liefern einen primitiven rationalen Pushforward-Rang von genau acht. Mit dem ambienten Anteil hat das gesamte Bild Rang neun. Keine Folgerung auf einen nichtnull gemischten \(000222\)-Anteil wird daraus gezogen.

Ein kleiner tatsächlicher Fehler wurde gefunden und vom Verfasser repariert: Aus \(\lambda^3=i\) folgt nicht, dass \(\lambda^4\) eine primitive dritte Einheitswurzel ist; \(\lambda=-i\) ist ein Gegenbeispiel. In der korrigierten Notiz wird \(\omega\) unabhängig als primitive dritte Einheitswurzel gewählt. Das Programm verwendete bereits diese korrekte unabhängige Wahl.

## 1. Das graphische Modell ist wirklich die benötigte Aufblasung

Schreibe über \(A=\mathbf P^1\)

\[
E_0=\mathcal O_A(-1)^{\oplus2},\qquad
W=\mathbf P_A(E_0\oplus\mathcal O_A^{\oplus2}).
\]

Das Zentrum der rationalen Projektion \([x_4:x_5]\) ist der glatte Scroll
\(J=\mathbf P_A(E_0)\), definiert durch \(x_4=x_5=0\). Die Graphauflösung ist die Aufblasung des von diesen zwei Koordinaten erzeugten Ideals. Über einem Paar \((a,\ell)\in A\times\mathbf P^1\), mit \(\ell\subset\mathbf C^2\), ist ihre Faser \(\mathbf P(E_{0,a}\oplus\ell)\). Deshalb ist sie genau

\[
\operatorname{Bl}_J W
\simeq
\mathbf P_{\mathbf P^1\times\mathbf P^1}
\bigl(\mathcal O(-1,0)^{\oplus2}\oplus\mathcal O(0,-1)\bigr).
\]

Die tautologische Klasse \(\xi\) bleibt die zurückgezogene Hyperflächenklasse.

Der Schnitt \(\Gamma=Z\cap J\) hat Gleichung

\[
(a^6+b^6)r^6+(a^6-b^6)s^6=0.
\]

Er ist glatt: Bei \(rs\ne0\) sind beide Koeffizienten nichtnull und eine Faserableitung verschwindet nicht. Bei \(r=0\) beziehungsweise \(s=0\) besitzt der entsprechende verschwindende Basiskoeffizient eine einfache Nullstelle. Somit ist \(Z\) entlang \(\Gamma\) glatt und schneidet \(J\) transversal. Die strikte Transformierte ist folglich tatsächlich

\[
T=\operatorname{Bl}_\Gamma Z.
\]

Die Kurve liegt außerhalb sämtlicher Torus- und Vertexknoten. Es entstehen also keine weiteren Singularitäten des dreidimensionalen Modells; die 432 alten Torusknoten bleiben unverändert. Die Kurvenaufblasung und ihre Divisorvergleichsformel können auch nach Auflösen dieser Knoten verwendet werden, da die Zentren disjunkt sind.

## 2. Die Nennerstellen erzeugen keine versteckten Schnittkurven

Auf \(C_+\) lauten die generischen Faktoren

\[
Q_j=r^2+\omega^j\lambda w s^2+
\omega^{2j}\frac{2\psi a^2}{a^6+1}z^2.
\]

Jeder Abschluss ist ein Cartierdivisor auf dem glatten \(\mathbf P^2\)-Bündel über \(C_+\). Die folgende Randkontrolle verwendet lokale Trivialisierungen dieses Bündels, nicht bloß eine Multiplikation rationaler Gleichungen ohne Sättigung.

* Bei \(a=0\) verschwindet nur der Koeffizient von \(z^2\); die anderen beiden sind nichtnull.
* Bei \(b=0\) gilt dasselbe nach Basistrivialisierung: Mit \(t=b/a\) lautet der letzte Koeffizient \(2\psi t^2/(1+t^6)\).
* Bei \(w=0\) ist \(a^6=1\); nur der Koeffizient von \(s^2\) verschwindet.
* Bei \(w=\infty\) setze \(t=w_1/w_0\), und schreibe \(x_4=z'\), \(x_5=t z'\). Die Gleichung von \(C_+\) wird \(A+iB_0t^3=0\). Eine reguläre Faktorform ist

\[
t r^2+\omega^j\lambda s^2+
\omega^{2j}\frac{2\psi a^2t^3}{A}(z')^2.
\]

Hier ist \(t^3/A=i/B_0\) regulär und nichtnull. Daher verschwindet nur der Koeffizient von \(r^2\).

In jedem Randfall besitzen die beiden verbleibenden Koeffizienten für verschiedene \(j\) unterschiedliche Verhältnisse. Zwei der degenerierten Diagonalquadriken teilen deshalb keine Linie. Auch im Inneren haben verschiedene Faktoren keine gemeinsame Komponente. Jede paarweise gemeinsame Kurve dominiert somit \(C_+\); es gibt keine zusätzliche vertikale Schnittkurve. Der Fall \(C_-\) folgt durch den tatsächlichen Koordinatentausch \(x_4\leftrightarrow x_5\), also \(w\mapsto1/w\) samt Fasertrivialisierung.

Über einem allgemeinen Punkt der gemeinsamen Kurve liegt \(T\) außerhalb seiner endlich vielen Knoten. Dort kann die Gleichung als \(Q_jQ_kQ_l+tR\) geschrieben werden, mit \(t=0\) als Gleichung der glatten Basiskurve. An einem gemeinsamen Nullpunkt von \(Q_j,Q_k\) muss \(R\) eine Einheit sein; andernfalls wäre \(T\) dort singulär. Das Divisorprodukt auf \(T\) ist deshalb generisch genau der Schnitt der beiden Quadriken auf \(\mathbf P(E|_C)\). Zusätzliche Kurven einer Knotenauflösung haben Hyperflächengrad null.

## 3. Die globale Rechnung von \(\int hD^2\)

Für die drei Komponenten gilt auf dem Bündel über \(C\)

\[
[S_j]=2\xi+\pi^*M_j.
\]

Keine ganze \(\mathbf P^2\)-Faser ist in \(F=0\) enthalten, weil seine Koeffizienten nicht gleichzeitig verschwinden. Daher summieren sich die drei Divisoren zu \(6\xi\). Die zyklische Symmetrie erhält \(\xi\), wirkt auf \(C\) durch einen Automorphismus und permutiert die drei Divisoren. Folglich haben die \(M_j\) gleichen Grad, und ihre Summe hat Grad null: \(\deg M_j=0\).

Damit gilt, unabhängig davon, ob die \(M_j\) als Linienbündel trivial sind,

\[
\int_{\mathbf P(E|_C)}\xi^3=12,
\qquad
e=\int hS_jS_k=4\cdot12=48\quad(j\ne k).
\]

Außerdem ist \(C^2=(6f+3g)^2=36\). Weil die generische Faser jeder Komponente ein Kegelschnitt ist, gibt die Projektionsformel

\[
\int hS_j(S_0+S_1+S_2)=2C^2=72.
\]

Auf einer großen Knotenauflösung kann die Cartier-Pullbackklasse von \(C\) zusätzliche Ausnahmeflächen enthalten. Ihre Beiträge zur letzten Gleichung verschwinden, da \(h\) auf ihnen trivial ist. Deshalb ist die Verwendung der Gleichung auch dort zulässig.

Somit sind \(\int hS_j^2=-24\) und

\[
\boxed{\int h(S_j-S_k)^2=2(-24)-2(48)=-144.}
\]

Die einzelnen strikten Flächenklassen ändern sich beim Kurvenblowup. Für ihre Differenzen gibt es jedoch keine fehlende Korrektur: An einem allgemeinen Punkt der integralen Kurve \(\Gamma\) sind \(r,s,A,B_0\ne0\), und die drei Flächen besitzen die verschiedenen linearen Tangentialgleichungen

\[
x_4=-\omega^{-j}\lambda^{-1}(r^2/s^2)x_5+O(x_5^3)
\]

für \(C_+\), entsprechend für \(C_-\). Jede enthält das Zentrum mit Verschwindungsgrad eins. Nach Auflösen der disjunkten Knoten gilt daher
\(\widetilde S_j=\mu^*S_j-E_\Gamma\), also
\(\widetilde S_j-\widetilde S_k=\mu^*(S_j-S_k)\).
Genau für die verwendete Differenz bleiben Pushforward und \(\int hD^2\) unverändert.

## 4. Lokale Vorzeichen und die Norm

Die allgemeine Formel der Arbeitsnotiz wurde unabhängig nachgerechnet:

\[
(i_*D)(i_*D')=2\int hDD'+\sum_pq_p(D)q_p(D'),
\qquad q_p(D)=a_p-b_p.
\]

Das Pluszeichen des Knotenterms ist korrekt. In der Ambientaufblasung gilt \(E_p^4=-1\) und \(i_*D=\pi^*\alpha+\sum(a_p+b_p)E_p^2\). Die reguläre Selbstschnittformel liefert den Term \(-2(ab'+ba')\); nach Vergleich bleibt \((a-b)(a'-b')\).

An einem Torusknoten besitzt das Modell \(xy=st\). Die zwei anwesenden Komponenten über \(s=0\) haben die entgegengesetzten lokalen Klassen \(+1,-1\). Vertauschen der beiden Rulungen ändert beide Vorzeichen zugleich und lässt die verwendeten Quadrate unverändert.

Von den 432 Torusknoten liegen je 144 auf einem der drei Komponentenpaare. Für \(D=S_j-S_k\) entstehen daher 144-mal \(q^2=4\) und 288-mal \(q^2=1\): Summe 864.

Die Untergruppe \(\tau_1=\tau_2=1\) permutiert jedes Dreiersystem zyklisch und erhält jede kleine Vertex-Ausnahme-P¹ einzeln. Ihre Wirkung auf deren zweite Homologie ist trivial. Die drei Divisoren haben dort folglich gleichen Schnittgrad, ihre Differenzen Grad null. Im gemeinsamen Vergleich mit der großen Knotenauflösung zieht eine solche Differenz auf die Ausnahmequadric mit Graden \((0,0)\) zurück. Alle sechs Vertexbeiträge sind null.

Damit ergibt sich einschließlich aller 438 ursprünglichen Knoten

\[
\boxed{(i_*D)^2=2(-144)+864+0=576.}
\]

## 5. Charaktere, Rationalität und exakter Rang

Die Charakterberechnung lässt sich unmittelbar an den Faktoren prüfen. Nach Normierung des \(r^2\)-Koeffizienten ist die Skalierung des \(s^2\)-Koeffizienten unter \(K'\)

\[
\rho_+=(\tau_0\tau_1)^{-2},
\qquad
\rho_-=\tau_0^{-2}\tau_1^2\tau_2^{-2}.
\]

Die Skalierung des \(z^2\)-Koeffizienten ist jeweils \(\rho_\pm^2\). Deshalb werden die Komponenten zyklisch permutiert, mit den beiden inversen nichttrivialen Charakteren des jeweiligen Dreiersystems. Der Wechsel zwischen Pullback und Pushforward invertiert sie nur und verändert das Paar nicht.

Es folgen genau die vier disjunkten Charakterpaare der Arbeitsnotiz:

| System | Charakterpaar |
|---|---|
| \(C_+\) | \((2,2,0),(4,4,0)\) |
| \(C_-\) | \((4,2,4),(2,4,2)\) |
| erstes System nach \(x_2\leftrightarrow x_3\) | \((2,0,2),(4,0,4)\) |
| zweites System nach \(x_2\leftrightarrow x_3\) | \((4,4,2),(2,2,4)\) |

Der Koordinatentausch erhält \(Y\), \(X\) und \(h\) und vertauscht die letzten zwei Einträge des \(K'\)-Charakters. Er darf die beiden kleinen Quadrikrulungen vertauschen; für die Zyklusbilder und die Norm ist das unerheblich.

Die algebraischen Flächen besitzen rationale, sogar ganzzahlige Bettiklassen. Ihr zweidimensionaler Differenzraum ist die irreduzible rationale Standarddarstellung von \(C_3\): Die Gruppenspur einer Differenz ist null, und eine nichtnull triviale Unterdarstellung kann darin nicht vorkommen. Da der äquivariante Pushforward nach der Normrechnung nichtnull ist, ist er auf diesem Raum injektiv. Die vier komplexen Charakterpaare sind disjunkt, also sind auch die vier rationalen Bilder unabhängig.

Alle Differenzen sind wegen der Symmetrie vom Grad null und werden daher primitiv. Der zusätzliche Quellraum hat nach der geprüften Defektsequenz Dimension acht; die zwei trivialen Quellrichtungen haben ausschließlich ambienten Pushforward. Das ergibt genau acht primitive und insgesamt neun Bilddimensionen.

## 6. Was damit weiterhin nicht bewiesen ist

Die \(K'\)-Charaktere unterscheiden nicht zwischen ihren verschiedenen Erweiterungen zu \(G\). Die acht Richtungen können daher Beiträge in bereits algebraischen reinen Blöcken besitzen. Der mögliche \(000222\)-Anteil muss mit einem eigenen \(G\)-Projektor oder einer gleichwertigen Rechnung geprüft werden. Der Normwert 576 und der Rang acht beantworten diese zusätzliche Frage nicht.

Das Skript `r14_exceptional_pushforward.py` wurde im Audit erneut exakt ausgeführt und endete mit Exitcode null. Es bestätigt Faktorisierungen, Knoten- und Charakterzahlen sowie die abschließende Arithmetik. Die globalen Vergleichsargumente sind in den Abschnitten 1–4 dieses Audits zusätzlich geometrisch begründet.
