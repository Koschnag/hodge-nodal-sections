# R12: Explizite Flächen vom Typ (2,2,3) in der Dwork-Sextik

## Status und Reichweite

Diese Notiz beweist eine konkrete neue Konstruktion innerhalb der laufenden Rechnung. Eine Neuheit gegenüber der Literatur wird nicht beansprucht. Sie ist kein Beweis der allgemeinen Hodge-Vermutung.

Der ursprünglich untersuchte Ausnahmefall des binomialen Quadrikenschnitts mit 432 Knoten und Defekt 8 bleibt hinsichtlich seines tatsächlichen primitiven Pushforwards offen. Die folgende Konstruktion benutzt andere Quadriken, nämlich Summen von drei Quadraten. Sie umgeht daher die in R11 bewiesenen Beschränkungen der binomialen Quadrikenschnitte, ohne ihnen zu widersprechen.

**Bewiesenes Ergebnis dieser Notiz.** Jede glatte Dwork-Sextik

\[
X_\psi=V(F_\psi)\subset\mathbf P^5,\qquad
F_\psi=\sum_{j=0}^5x_j^6-6\psi\prod_{j=0}^5x_j,
\qquad \psi^6\ne1,
\]

enthält eine integrale Fläche vom vollständigen Durchschnittstyp (2,2,3). Sie hat genau zwölf gewöhnliche Doppelpunkte. Ihre Klasse hat Grad 12, Selbstschnitt 120 und einen primitiven Anteil mit Quadrat 96. Die Flächen lassen sich auf einem expliziten endlichen étalen Cover der glatten Parameterbasis zu einer algebraischen Familie zusammenfassen. Ihre Klassen sind dort echte flache integrale Betti-Klassen. Dies gilt auch für alle unten definierten Diagonaltwists und Koordinatenpermutationen.

Die separate R12-Residuenrechnung des Hauptlaufs verwendet diese geometrische Aussage, um einen am Fermat-Punkt berechneten Rang auf alle glatten Fasern zu transportieren. Die Aussage über einen Rang von 90 benötigt zusätzlich jene Residuen- und Charakterrechnung; sie wird hier nicht aus dem Grad oder dem Selbstschnitt allein abgeleitet.

## 1. Gleichungen und exakte Identität

Schreibe

\[
(u,v,w)=(x_0,x_2,x_4),\qquad
(a,b,c)=(x_1,x_3,x_5),
\]

und setze

\[
Q_1=u^2+v^2+w^2,\quad Q_2=a^2+b^2+c^2,
\qquad A=uvw,\quad B=abc.
\]

Die elementare Identität

\[
u^6+v^6+w^6-3u^2v^2w^2
=(u^2+v^2+w^2)
(u^4+v^4+w^4-u^2v^2-u^2w^2-v^2w^2)
\]

definiert einen Quartikfaktor \(R_1\). Definiere \(R_2\) mit \((a,b,c)\) entsprechend.

Für \(\kappa\in\mathbf C^*\) setze

\[
\psi=\frac{\kappa+\kappa^{-1}}2,\qquad
g_\kappa=A-\kappa B.
\]

Dann gilt als exakte Polynomidentität

\[
\boxed{F_\psi=Q_1R_1+Q_2R_2+3g_\kappa g_{\kappa^{-1}}.}
\tag{1}
\]

Damit liegt die geschlossene Fläche

\[
\boxed{S_\kappa=V(Q_1,Q_2,g_\kappa)\subset\mathbf P^5}
\tag{2}
\]

in \(X_\psi\). Jede endliche Zahl \(\psi\in\mathbf C\) besitzt zwei Lösungen von
\(\kappa^2-2\psi\kappa+1=0\), mit Vielfachheiten gezählt; keine davon ist null.

Die Begleitdatei überprüft (1) symbolisch über \(\mathbf Q[\kappa,\kappa^{-1}]\), ohne numerische Näherung.

## 2. Vollständiger Durchschnitt und Flachheit

### 2.1 Die drei Gleichungen bilden eine reguläre Folge

Der Ring

\[
R=\mathbf C[u,v,w,a,b,c]/(Q_1,Q_2)
\]

ist ein Integritätsbereich: Er ist das Tensorprodukt der Koordinatenringe zweier geometrisch integraler affiner Quadrikkegel über dem algebraisch abgeschlossenen Körper \(\mathbf C\). Geometrisch ist

\[
T=V(Q_1,Q_2)\subset\mathbf P^5
\]

der Join zweier glatter, in disjunkten Koordinatenebenen liegender Kegelschnitte. Er hat Dimension 3.

Der Ring \(R\) besitzt die natürliche Bigraduierung nach den beiden Variablentripeln. Die nichtnull Elemente \(A\) und \(B\) haben Bigrade \((3,0)\) bzw. \((0,3)\). Deshalb ist \(A-\kappa B\) für jedes \(\kappa\ne0\) ein nichtnull Element des Integritätsbereichs \(R\), also ein Nichtnullteiler.

Somit bilden \(Q_1,Q_2,g_\kappa\) eine reguläre Folge. Jede Faser \(S_\kappa\) ist ein reiner vollständiger Durchschnitt vom Typ (2,2,3), also eine Cohen–Macaulay-Fläche vom Grad

\[
\deg S_\kappa=2\cdot2\cdot3=12.
\tag{3}
\]

### 2.2 Explizite trivialisierende Überlagerung

Es gibt sogar eine direkte Absicherung der Flachheit. Ziehe die Familie entlang des endlichen étalen Covers

\[
\mathbf G_{m,t}\longrightarrow\mathbf G_{m,\kappa},\qquad\kappa=t^3
\]

zurück. Die projektive Diagonalskalierung

\[
D_t:[u:a:v:b:w:c]\longmapsto[tu:a:tv:b:tw:c]
\]

bildet \(S_1\) isomorph auf \(S_{t^3}\) ab: \(Q_1\) wird mit \(t^2\), \(A\) mit \(t^3\), und \(Q_2,B\) werden mit 1 multipliziert. Daher ist die zurückgezogene gesamte Familie isomorph zur Produktfamilie

\[
S_1\times\mathbf G_{m,t}.
\tag{4}
\]

Insbesondere ist sie projektiv und flach. Flachheit steigt entlang des treuflach-étalen Covers ab. Alternativ folgt sie aus der relativen vollständigen Durchschnittsdarstellung und dem faserweise exakten Koszulkomplex. Die Hilbertreihe jeder Faser ist

\[
\frac{(1-z^2)^2(1-z^3)}{(1-z)^6}.
\]

Die Verwendung von \(S_1\) in (4) ist unproblematisch: Zwar ist die zugehörige Dwork-Faser \(X_1\) singulär, die Fläche \(S_1\) selbst ist wohldefiniert und hat dieselbe in Abschnitt 3 beschriebene Geometrie wie jede \(S_\kappa\). Der Betti-Transport wird erst nach Einschränkung auf glatte Dwork-Fasern verwendet.

## 3. Integrität und genau zwölf A1-Singularitäten

Seien \(C_1\) und \(C_2\) die beiden glatten Kegelschnitte der beiden Variablentripel. Auf

\[
T^\circ=T\setminus(C_1\cup C_2)
\]

ist die Projektion auf \(C_1\times C_2\) ein \(\mathbf G_m\)-Bündel. Nach lokaler Wahl von Repräsentanten der beiden projektiven Tripel besitzt ein Punkt die Form \([r p:q]\), und die Gleichung der Fläche lautet

\[
r^3a(p)=\kappa b(q),\qquad r\ne0,
\tag{5}
\]

wobei \(a\) und \(b\) jeweils das Produkt der drei Koordinaten des Kegelschnitts sind.

### 3.1 Integrität

Auf einem glatten Kegelschnitt hat jedes der drei Koordinatenprodukte sechs verschiedene einfache Nullstellen. Denn jede Koordinatengerade trifft \(u^2+v^2+w^2=0\) in zwei verschiedenen Punkten, und kein Punkt dieses Kegelschnitts hat zwei verschwindende Koordinaten.

Über dem Funktionenkörper von \(C_1\times C_2\) ist die rechte Seite \(\kappa b/a\) in (5) kein Kubus. An einem der sechs vertikalen Nullstellendivisoren von \(a\) besitzt sie eine Bewertung, die modulo 3 gleich \(-1\) ist. Eine andere Wahl des rationalen Rahmens ändert diese Bewertung nur um ein Vielfaches von 3. Deshalb ist \(r^3-\kappa b/a\) über diesem Funktionenkörper irreduzibel.

Damit ist der über dem dichten offenen Bereich \(ab\ne0\) liegende Teil von \(S_\kappa\) integral. Ein etwaiger zusätzlicher Flächenbestandteil über dem Rand \(ab=0\) ist ausgeschlossen: In \(T^\circ\) verlangt (5) dort zugleich \(a=b=0\); dessen Urbild ist eine endliche Vereinigung von \(\mathbf G_m\)-Kurven. Außerhalb von \(T^\circ\) treffen wir nur die zwölf unten beschriebenen Punkte. Ein weiterer zweidimensionaler Bestandteil könnte dort also nicht liegen. Da \(S_\kappa\) ein reiner Cohen–Macaulay-Durchschnitt ist und auf einem dichten offenen Bereich reduziert ist, ist es insgesamt reduziert und integral.

### 3.2 Glattheit außerhalb der beiden Kegelschnitte

Falls \(a,b\ne0\), ist die Ableitung der linken Seite von (5) nach \(r\) gleich \(3r^2a\ne0\). Die Fläche ist dort glatt.

Verschwindet eines von \(a,b\), so erzwingt (5), dass beide verschwinden. Deren Nullstellen auf den jeweiligen Kegelschnitten sind einfach. Daher ist beispielsweise die Ableitung nach einem lokalen Parameter von \(p\) gleich \(r^3a'(p)\ne0\). Auch diese Punkte sind glatt.

### 3.3 Die zwölf Randpunkte

Wenn \(u=v=w=0\), bleiben auf dem anderen Kegelschnitt die Bedingungen

\[
a^2+b^2+c^2=0,\qquad abc=0.
\]

Das liefert genau sechs Punkte. Beispielsweise sind bei \(a=0\) die beiden Punkte \([a:b:c]=[0:1:i]\) und \([0:1:-i]\) möglich. Durch die drei möglichen verschwindenden Koordinaten erhält man sechs verschiedene Punkte. Beim Vertauschen der beiden Tripel entstehen sechs weitere. Alle zwölf Punkte sind von \(\kappa\) unabhängig.

In einer Umgebung des Punktes mit erstem Tripel null und \((a,b,c)=(0,1,i)\) arbeiten wir im affinen Chart \(b=1\). Die beiden Gleichungen

\[
Q_2=a^2+1+c^2=0,\qquad g_\kappa=uvw-\kappa ac=0
\]

haben bezüglich \((a,c)\) die Jacobi-Matrix

\[
\begin{pmatrix}0&2i\\-\kappa i&0\end{pmatrix},
\qquad\det=-2\kappa\ne0.
\]

Sie eliminieren daher \(a,c\) analytisch. Die verbleibende Gleichung ist exakt

\[
u^2+v^2+w^2=0.
\tag{6}
\]

Das ist eine gewöhnliche Doppelpunktsingularität einer Fläche, vom Typ A1. Die anderen elf Punkte sind durch dieselbe Rechnung oder Symmetrie erfasst. Nach 3.2 existieren keine weiteren Singularitäten.

Die Fläche ist damit regulär in Kodimension 1 und erfüllt als vollständiger Durchschnitt die Bedingung S2; sie ist also normal.

### 3.4 Gleichzeitige Auflösung

Blase die zwölf disjunkten konstanten Singularitätssektionen in der gesamten Flächenfamilie auf. Lokal ist die Familie bei jeder solchen Sektion analytisch das Produkt von (6) mit der glatten Parameterbasis. Das Aufblasen des Scheitels der nichtdegenerierten Quadrik (6) ist glatt; die Ausnahmefaser ist ein glatter Kegelschnitt, also \(\mathbf P^1\).

Folglich entsteht eine glatte projektive Familie aufgelöster Flächen

\[
\widetilde{\mathcal S}\longrightarrow\mathbf G_{m,\kappa}.
\tag{7}
\]

Dies lässt sich außerdem an (4) prüfen: Nach \(\kappa=t^3\) ist die Aufblasung die Produktfamilie der Aufblasung von \(S_1\) an ihren zwölf Knoten. Die zwölf Zentren werden von \(D_t\) jeweils auf sich selbst abgebildet. Glattheit und die Beschreibung der Auflösung steigen über das étale Cover ab.

## 4. Reguläre Einbettung in die glatte Vierfalt und Selbstschnitt

Wir setzen nun \(\psi^6\ne1\) voraus. Obwohl \(S_\kappa\) zwölf Singularitäten hat, ist seine Einbettung in \(X_\psi\) regulär von Kodimension 2.

Tatsächlich ist \((Q_1,Q_2,g_\kappa)\) lokal eine reguläre Folge im glatten \(\mathbf P^5\). In ihrer Darstellung (1) hat \(F_\psi\) die Koeffizienten

\[
R_1,\qquad R_2,\qquad 3g_{\kappa^{-1}}.
\]

Diese Koeffizienten können an keinem Punkt von \(S_\kappa\) gleichzeitig verschwinden. Sonst wäre dort wegen (1)

\[
dF_\psi=R_1\,dQ_1+R_2\,dQ_2+3g_{\kappa^{-1}}\,dg_\kappa=0,
\]

im Widerspruch zur Glattheit von \(X_\psi\). Lokal ist also mindestens einer der Koeffizienten eine Einheit. Ein invertibler Wechsel der Erzeuger ersetzt einen der drei Erzeuger durch \(F_\psi\). Nach Quotientieren durch \(F_\psi\) bleiben zwei reguläre Erzeuger des Ideals von \(S_\kappa\) in \(X_\psi\).

Insbesondere ist das Normalbündel lokal frei vom Rang 2 und die Sequenz

\[
0\longrightarrow N_{S_\kappa/X_\psi}
\longrightarrow \mathcal O_{S_\kappa}(2)^{\oplus2}\oplus\mathcal O_{S_\kappa}(3)
\longrightarrow\mathcal O_{S_\kappa}(6)
\longrightarrow0
\tag{8}
\]

ist exakt. Mit \(h=c_1(\mathcal O(1))\) folgt

\[
c(N)=\frac{(1+2h)^2(1+3h)}{1+6h}
=1+h+10h^2\quad\text{bis zum Grad 2}.
\tag{9}
\]

Die Selbstschnittformel für eine reguläre Einbettung gilt auch bei singulärem Quellschema: \(i^!i_*[S]=c_2(N)\cap[S]\). Daher

\[
[S_\kappa]^2=\int_{S_\kappa}c_2(N)=10\cdot12=120.
\tag{10}
\]

Die verwendete allgemeine Formel ist Fultons *Intersection Theory*, Corollary 6.3, S. 103; die Regularität der Einbettung, die für ihre Anwendung benötigt wird, wurde gerade ausdrücklich nachgewiesen. Es wird keine Glattheit der Fläche vorausgesetzt.

Auf der Sextik gilt \(\int_Xh^4=6\), während \(\int_X[S_\kappa]h^2=12\). Der primitive Anteil ist somit

\[
\boxed{\alpha_\kappa=[S_\kappa]-2h^2,\qquad
\alpha_\kappa\cdot h^2=0,\qquad\alpha_\kappa^2=96.}
\tag{11}
\]

Die Orthogonalität gegen \(h^2\) ist auf einer glatten hypersurfacen Vierfalt äquivalent zur Primitivität in \(H^4\), da das zugehörige nichtprimitive Summand nach dem schwachen Lefschetzsatz eindimensional ist. Insbesondere ist \(\alpha_\kappa\) ein nichtnull rationaler, sogar integraler algebraischer primitiver Zyklus.

### 4.1 Die beiden Zweige

Auf der glatten Parameterbasis ist insbesondere \(\psi\ne\pm1\), also \(\kappa\ne\kappa^{-1}\). Auf \(T\) faktorisiert der Schnitt mit \(X_\psi\) gemäß (1) in zwei verschiedene, generisch reduzierte Cartier-Divisoren. Deshalb gilt als Zyklenklasse

\[
[S_\kappa]+[S_{\kappa^{-1}}]=4h^2,
\qquad
\alpha_{\kappa^{-1}}=-\alpha_\kappa.
\tag{12}
\]

Die beiden Flächen teilen keinen Flächenbestandteil: Ihr gemeinsamer Teil ist durch \(A=B=0\) in \(T\) gegeben und höchstens eindimensional. Der Deckwechsel der zweifachen Überlagerung ändert also das Vorzeichen der primitiven Klasse.

## 5. Echter Betti-Transport auf dem Parametercover

Sei

\[
\mathcal B=\mathbf A^1_\psi\setminus\{\psi:\psi^6=1\}.
\]

Die Dwork-Familie \(\mathcal X\to\mathcal B\) ist glatt und projektiv. Die Gleichung

\[
\kappa^2-2\psi\kappa+1=0
\tag{13}
\]

definiert eine endliche zweifache Überlagerung \(\mathcal B'\to\mathcal B\). Ihre einzigen Verzweigungspunkte über der affinen \(\psi\)-Geraden sind \(\psi=\pm1\), die aus \(\mathcal B\) entfernt sind. Also ist die Überlagerung étale.

Die auf \(\mathcal B'\) eingeschränkte Familie (7) ist glatt und projektiv. Die Auflösungsabbildung und die Einbettung (2) geben einen Morphismus über \(\mathcal B'\)

\[
f:\widetilde{\mathcal S}\longrightarrow\mathcal X_{\mathcal B'}.
\]

Für eine Faser ist \(f_*[\widetilde S_\kappa]=[S_\kappa]\), da die Auflösung birational ist und den einzigen zweidimensionalen Bestandteil mit Grad 1 abbildet.

Eine glatte eigentliche komplexe Familie ist differentiell lokal trivial (Ehresmann). Die Fundamentalklassen der kompakten orientierten Flächen bilden daher eine flache integrale Sektion von \(H_4\) ihrer Familie. Der stetige Morphismus \(f\) induziert eine mit Transport verträgliche Abbildung der Homologie-Lokalsysteme; lokal unter Trivialisierungen ist eine stetige Familie von Abbildungen eine Homotopie, also auf Homologie konstant. Somit ist

\[
\kappa\longmapsto[S_\kappa]
\]

eine flache integrale Sektion des zurückgezogenen Lokalsystems \(R^4p_*\mathbf Z\), nach Poincaré-Dualität. Dasselbe gilt für \(\alpha_\kappa\), weil die Hyperflächenklasse \(h\) ebenfalls global und flach ist.

Hier wird kein analytischer Periodenvektor willkürlich mit einem rationalen Zyklus identifiziert. Der Transport stammt aus einem konkreten Morphismus glatter eigentlicher Familien und ist auf der integralen Betti-Kohomologie definiert.

## 6. Die volle Fermat-Diagonalgruppe als Familie von Twists

Sei \(g=\operatorname{diag}(\zeta_0,\ldots,\zeta_5)\), mit \(\zeta_j^6=1\), und schreibe

\[
\eta=\prod_{j=0}^5\zeta_j\in\mu_6.
\]

Die Wahl eines skalaren Repräsentanten für die projektive Diagonalklasse ändert \(\eta\) nicht, denn ein solcher Skalar hat sechste Potenz 1. Direktes Einsetzen ergibt

\[
F_\psi(gx)=F_{\eta\psi}(x).
\tag{14}
\]

Also ist \(g:X_{\eta\psi}\xrightarrow\sim X_\psi\). Die Fläche

\[
S^{g}_\psi=g(S_\kappa),\qquad
\kappa+\kappa^{-1}=2\eta\psi,
\tag{15}
\]

liegt in \(X_\psi\). Ihre Definition benötigt das zweifache Cover

\[
\kappa^2-2\eta\psi\kappa+1=0.
\]

Dessen Verzweigung liegt bei \(\psi=\pm\eta^{-1}\). Weil \(\eta^6=1\), sind alle diese Punkte bereits aus \(\mathcal B\) entfernt. Auch dieses Cover ist daher auf \(\mathcal B\) endlich étale. Alle geometrischen Aussagen, einschließlich der glatten Auflösungsfamilie und des integralen Betti-Transports, bleiben unter dem konstanten projektiven Isomorphismus \(g\) gültig.

Koordinatenpermutationen wirken bereits auf der gesamten Dwork-Familie und können zusätzlich angewendet werden. Für jede endliche Menge solcher Diagonaltwists und Permutationen kann man das Faserprodukt ihrer endlich étalen Cover bilden und die Zusammenhangskomponente durch die gewünschten Punkte über \(\psi=0\) wählen. Darauf sind sämtliche betreffenden Zyklen gleichzeitig definiert.

**Folgerung für eine Rangrechnung am Fermat-Punkt.** Wählt man dort endlich viele dieser primitiven Zyklusklassen, die über \(\mathbf Q\) linear unabhängig sind, so bleiben sie nach simultanem Transport zu jeder glatten Faser über \(\mathbf Q\) linear unabhängig. Dazu wählt man einen Weg von 0 zur gewünschten Faser und hebt ihn in das gemeinsame Cover. Paralleltransport ist ein Isomorphismus der rationalen Betti-Kohomologien und transportiert genau die konkreten Zyklen (15).

Dies ist die notwendige geometrische Brücke für die separate exakte Fermat-Charakterrechnung. Insbesondere muss man die volle Fermat-Diagonalgruppe nicht fälschlich als faserweise Symmetrie einer festen allgemeinen Dwork-Faser behandeln: Die Diagonalelemente mit \(\eta\ne1\) werden korrekt durch die Parameterverdrehung in (15) realisiert.

## 7. Prüfumfang und offene Punkte

Die Datei `r12_quadratic_pushforward.py` kontrolliert mit exakter symbolischer Arithmetik die beiden Polynomidentitäten, die trivialisierende Skalierung, die sechs einfachen Nullstellen auf einem Kegelschnitt, die lokale Jacobi- und Hessian-Rechnung, den Chernkoeffizienten sowie Grad und Selbstschnitt. Sie überprüft außerdem die algebraischen Beziehungen der Parametercover und die Twistidentität modulo \(\zeta_j^6-1\).

Die geometrischen Sätze über Integrität, Auflösung und Betti-Transport sind durch die vorstehenden Argumente bewiesen; sie werden nicht durch endliche Stichproben ersetzt.

Offen bleibt hier ausdrücklich die ursprüngliche Frage nach dem gesamten Bild der acht zusätzlichen Defektrichtungen des speziellen **binomialen** Quadrikenschnitts aus R11. Die nun konstruierten Flächen liegen auf Quadriken vom anderen Typ. Diese Notiz leitet weder eine neue Aussage über jene acht Richtungen noch die Hodge-Vermutung für beliebige Varietäten ab.

## Quellen für die verwendeten allgemeinen Werkzeuge

1. William Fulton, *Intersection Theory*, Kapitel 6, insbesondere Corollary 6.3, S. 103: Selbstschnittformel für reguläre Einbettungen. Verlagsnachweis: <https://link.springer.com/book/10.1007/978-3-662-02421-8>.
2. The Stacks Project, Abschnitt 10.136, syntomische Morphismen und Abstieg/Flachheit: <https://stacks.math.columbia.edu/tag/00SK>; Abschnitt 29.31: <https://stacks.math.columbia.edu/tag/01UB>. Die Flachheit kann hier bereits unmittelbar durch die explizite Produkttrivialisierung (4) nachgewiesen werden.
3. Für den topologischen Schritt genügt der klassische Satz von Ehresmann über glatte eigentliche Submersionen; die Verträglichkeit der Fundamentalklasse und der Homologieabbildung wurde oben unter lokalen Trivialisierungen explizit erläutert.

Stand: manuelle Forschungsrunde R12, 4. Dezember 2026.
