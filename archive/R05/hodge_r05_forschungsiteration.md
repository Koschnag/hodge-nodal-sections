# R05 — Dwork-Sextik: exakte Hodgepunkte und arithmetisches Hindernis

Datum: 4. Dezember 2026. R04 hat die Scrollrichtung an der zertifizierten Stelle bereits algebraisch integriert. Die dortige Frage ist nicht erneut offen. R05 prüft die nächste im Protokoll festgelegte Gegenbeweisroute. Eigene Herleitungen aus Standardtheorie, kein Anspruch auf erstmalige Entdeckung und keine formale Beweisassistentenprüfung.

## 1. Familie, rationaler Symmetrieprojektor und isolierte Hodgepunkte

Setze M=x_0···x_5 und F_ψ=Σx_i^6−6ψM, X_ψ=V(F_ψ)⊂P^5. Basis B=A¹\{ψ^6=1}, über Q. Glattheit: Falls eine Koordinate eines singulären Punktes null wäre, erzwingen die Ableitungen auch das Verschwinden jeder nichtnull Koordinate. Sind alle Koordinaten nichtnull, folgt x_i^6=ψM für alle i, daher ψ^6=1. Umgekehrt ergeben sich für ψ^6=1 singuläre Punkte durch geeignete sechste Einheitswurzeln.

Die faserweise wirkende Gruppe G=ker(μ_6^6→μ_6, Produkt)/diagonale μ_6 hat Ordnung 6^4. Ihr Mittelungsprojektor |G|⁻¹Σ_g g* ist rational auf Betti-Kohomologie und horizontal für die Gauss-Manin-Verbindung. Er definiert V=(R⁴π_*Q_prim)^G. Nach Griffiths identifiziert sich H^{4−k,k}_prim mit dem Grad 6k des Jacobianrings R_ψ=C[x_0,…,x_5]/(∂F_ψ). Die Identifikation respektiert G, da Ω unter G invariant ist.

Am Fermatpunkt sind die Monome x^e mit 0≤e_i≤4 eine Basis. G-Invarianz verlangt e_i≡e_j mod 6, also e_i=k für alle i in Grad 6k. Jeder der fünf invarianten Hodgegrade hat Dimension eins. Die Hodgezahlen der G-Eigensummen sind auf der glatten zusammenhängenden Basis konstant (die Eigenprojektoren sind horizontale Endomorphismen der VHS). In R_ψ gelten x_i^6=ψM, weshalb jedes invariante Monom vom Grad 6k auf ein Vielfaches von M^k reduziert werden kann. Also ist M^k in R_ψ nichtnull für 0≤k≤4 auf ganz B.

Die Hodgeabbildung längs ∂/∂ψ entspricht bis auf einen nichtnull Faktor der Multiplikation mit M. Sie ist zwischen den aufeinanderfolgenden eindimensionalen invarianten Hodgegraden ein Isomorphismus. Insbesondere gilt für jede nichtnull rationale Hodgeklasse α∈V_ψ^{2,2}: rang θ_α=1. Ihr lokaler Hodge-Keim in B ist isoliert und reduziert. Nach R04.4 würde ψ∉Qbar bereits ein vollständiges Nichtalgebraizitätszertifikat ergeben. Die Existenz eines solchen ψ ist NICHT bewiesen.

## 2. Exakte Periodengleichung und Bedingungen, ohne rationales Koordinatensystem zu erfinden

Auf einem einfach zusammenhängenden Gebiet sei α eine flache rationale Klasse in V. Setze Ω_ψ=Res(Ω/F_ψ), W_α(ψ)=∫_{X_ψ} α∪Ω_ψ. Da Ω_ψ und ∇_ψΩ_ψ die F³-Filtration aufspannen und α rational (also reell) ist, gilt genau:

α ist Hodge ⇔ W_α(ψ)=W'_α(ψ)=0.

An einem solchen Punkt ist W''_α≠0: ∇²Ω_ψ mod F³ entspricht einem nichtnull Vielfachen von M², und die Paarung auf dem eindimensionalen mittleren Hodgegrad ist nach Polarisation nicht ausgeartet. Die Nullstelle hat exakt Ordnung zwei. Ein beliebiger komplexer Lösungsvektor der Differentialgleichung ist keine rationale Klasse.

Die Normalisierung ohne ψ-Vorfaktor ergibt mit D=ψ d/dψ die Differentialgleichung

D(D−1)(D−2)(D−3)(D−4)W = ψ⁶(D+1)^5 W.

Herleitung: Entwickle 1/F_ψ = Σ_{k≥0}(6ψ)^k M^k/F_0^{k+1} in der Umgebung von 0. Griffiths' exakte Reduktion bei F_0=Σx_i⁶ reduziert einen Exponenten e_i≥5 bei Polordnung p um 6 und multipliziert mit (e_i−5)/(6(p−1)); bei e_i=5 verschwindet die Klasse. Die sechs Reduktionen von k zu k−6 liefern für k≥6 den Rekursionsfaktor (k−5)^5/[k(k−1)(k−2)(k−3)(k−4)]. Die Koeffizienten mit k≡5 mod 6 verschwinden. Die fünf Anfangskoeffizienten k=0,…,4 sind unabhängige Perioden, da die fünf entsprechenden Fermat-Residuen verschiedene Charaktere der zusätzlichen Automorphie x_0→ζ_6 x_0 haben und die Poincaré-Paarung nicht ausgeartet ist. Damit ist die Ordnung fünf tatsächlich die Ordnung des invarianten Systems. Die ODE gilt durch analytische Fortsetzung.

Mit z=(6ψ)⁻⁶ und der üblichen Normalisierung U=ψW ergibt sich θ_z⁵U=6z∏_{j=1}^5(6θ_z+j)U. Diese ist auch die in der Literatur verwendete Picard–Fuchs-Gleichung der horizontalen Variation des Spiegel-Sextikvierfalts.

## 3. Tatsächlicher Ausschluss einer Klasse und einer Familie von Richtungen

Definiere für j=0,…,4, a=(j+1)/6 und t=ψ⁶:

f_j(ψ)=ψ^j H_j(t),  H_j(t)=Σ_{n≥0} a_{j,n} t^n,
 a_{j,n}=∏_{l=1}^5 (a)_n/(a+l/6)_n.

Hier ist (a)_n das steigende Pochhammer-Symbol. Die Rekursion aus §2 beweist, dass die fünf f_j eine lokale Lösungsbasis bilden. An ψ=0 besitzt die zusätzliche Automorphie g:x_0→ζ_6x_0 die Eigenwerte ζ_6^{j+1} auf den Residuen vom Grad 6j. Daher zerfällt V_{0,Q} rational in die drei Cyclotomie-Summanden Φ_6 (Dimension zwei, Perioden j=0,4), Φ_3 (Dimension zwei, j=1,3) und Φ_2 (Dimension eins, j=2). Hier wird die Klasse durch die Poincaré-Paarung mit dem jeweils inversen Eigenwert gepaart, was die Summanden nicht ändert. Eine rationale Klasse mit nur einem nichtnull Summanden besitzt somit eine Periodenfunktion mit höchstens zwei f_j. Die Koeffizienten c_j in W=Σc_j f_j sind im Allgemeinen NICHT rationale Zahlen; Rationalität bezieht sich auf den Betti-Vektor.

### 3.1 Nullstellenfreier exakter Test für die Fermat-Hodgelinie

Seien U_l unabhängige Beta-verteilte Variablen mit Parametern (a,l/6), l=1,…,5 und Z=∏U_l. Ihre Momente sind exakt E(Z^n)=a_{j,n}. Daraus folgt H_j(t)=E[(1−tZ)⁻¹] für |t|<1 und dann durch analytische Fortsetzung für t∈C\[1,∞). Für reelles t<1 ist der Integrand positiv. Für nichtreelles t hat sein Imaginärteil das Vorzeichen von Im(t), denn Im(1−tZ)⁻¹=Z Im(t)/|1−tZ|² und Z>0 fast sicher. Folglich ist H_j auf diesem Gebiet nirgends null.

Die rationale Fermat-Hodgelinie ist genau der Φ_2-Summand (j=2). Jede ihrer nichtnull flachen Fortsetzungen hat W=c ψ² H_2(ψ⁶), c≠0. Auf dem sternförmigen Gebiet U={ψ:ψ⁶∉[1,∞)} mit dem von 0 aus festgelegten Transport hat W außer 0 keine Nullstelle, also erst recht keine weitere Hodge-Nullstelle. Dies ist ein exakter Ausschluss auch jenseits der bloß infinitesimalen Betrachtung. Andere Monodromietransporte außerhalb U sind nicht ausgeschlossen.

### 3.2 Uniformer Wronski-Ausschluss für alle Zweiterm-Kombinationen

Für 0<|ψ|≤1/2, ρ=|ψ|⁶≤1/64 gilt wegen 0<a_{j,n}≤1:

|H_j−1|≤ε=1/63,  |t H'_j|≤η=64/3969.

Für j<k ist der Wronski-Determinant f_j f'_k−f'_j f_k gleich

ψ^{j+k−1}[(k−j) H_j H_k + 6t(H_j H'_k−H'_j H_k)].

Der Betrag der Abweichung der Klammer von k−j, dividiert durch k−j, ist höchstens 2ε+ε²+12(1+ε)η=19051/83349<1. Daher verschwindet der Wronski-Determinant dort nie. Keine nichtnull lineare Kombination von höchstens zwei f_j (sogar mit beliebigen komplexen Koeffizienten) hat dort eine doppelte Nullstelle. Jeder rationale Hodgekandidat im punktierten kreisgebiet 0<|ψ|≤1/2 benötigt also mindestens zwei der drei rationalen Cyclotomie-Summanden; ein einzelner Summand ist ausgeschlossen.

Zusatz für t∈(0,1): Die Quotienten a_{k,n}/a_{j,n} steigen streng mit n für k>j, weil a^5/∏_{l=1}^5(a+l/6) streng wächst mit a>0. Durch Paaren der Summanden in H_j H'_k−H'_j H_k folgt dessen Positivität für t>0. Damit ist die Wronski-Klammer auch auf allen sechs radialen Strecken ψ⁶∈(0,1) strikt positiv. Dort sind ebenfalls alle Zweiterm-Kombinationen ausgeschlossen.

## 4. Exakte rationale Symmetriezerlegung der gesamten primitiven Kohomologie

Die bisherige Untersuchung des invarianten Blocks darf nicht mit der ganzen primitiven Kohomologie gleichgesetzt werden. Die vollständige Enumeration am Fermatpunkt läuft über alle e∈{0,…,4}⁶ mit Σe_i=6k. Der Charakter ist e+1 modulo gemeinsamer Addition einer Konstanten; repräsentiere ihn durch c_i=e_i−e_0 mod 6. Galois über Q(ζ_6)/Q identifiziert c und −c. Für jede rationale Charakterbahn zählt das Programm die fünf Hodgegrade. Konstanz der Eigensummen über der glatten Basis liefert dieselben Zahlen in jeder Faser.

| Hodgezahlen (4,0;3,1;2,2;1,3;0,4) | rationale Charakterbahnen |
|---|---:|
| (1,1,1,1,1) | 1 |
| (0,0,2,0,0) | 180 |
| (0,0,4,0,0) | 180 |
| (0,0,6,0,0) | 15 |
| (0,1,2,1,0) | 135 |
| (0,2,2,2,0) | 135 |
| (0,2,4,2,0) | 10 |

Summe: 656 rationale Charakterbahnen, primitiver Rang 2605, Hodgezahlen (1,426,1751,426,1). Davon haben 1170 Dimensionen durchgehend Typ (2,2), für sie ist θ identisch null und das Kriterium d+rang θ>1 nicht anwendbar. Das behauptet NICHT ihre Algebraizität. Die übrigen nichttrivialen Blöcke sind vom Hodge-Level 2; ein Block davon erlaubt eine stärkere Existenzkontrolle als das invariante Rang-fünf-System.

## 5. Ein konkreter Rang-vier-Block: dichte isolierte rationale Hodgepunkte, rigoros

Wähle die selbstinverse Charakterklasse c=(0,0,0,0,3,3) (Ordnung zwei). Der Projektor auf diese Charakterklasse ist rational; sei U die entsprechende Rang-vier-VHS. Sie hat Hodgezahlen (0,1,2,1,0). Die vier Fermatmonome sind

P=x_4³x_5³ (Grad 6),
A=x_0x_1x_2x_3 x_4⁴x_5⁴ (Grad 12),
B=x_0³x_1³x_2³x_3³ (Grad 12),
C=x_0⁴x_1⁴x_2⁴x_3⁴ x_4x_5 (Grad 18).

Am Fermatpunkt sind A und B konjugierte Eigenlinien (die volle Diagonalgruppe wirkt mit Charakter e+1, deren inverser Charakter der Komplementexponent 4−e ist). Jeder nichtnull reelle mittlere Hodgevektor hat deshalb nichtnull Koeffizienten in beiden Linien. Die Kodaira–Spencer-Multiplikation mit M ist exakt A↦0 (wegen x_4⁵ und x_5⁵), B↦C≠0. Also ist θ_α≠0 für JEDEN nichtnull reellen Hodgevektor in U am Fermatpunkt.

**Dichtheitssatz in einer kleinen Umgebung von 0:** Trivialisiere das lokale System über einer kleinen analytischen Scheibe um 0 und betrachte das reelle Rang-zwei-Bündel E=U_R^{2,2} über der Scheibe. Die Abbildung e:E→U_{0,R} sendet (ψ,v) auf den flach zurücktransportierten Vektor. Ihr Differential bei (0,v), v≠0, ist invertierbar: in Faserrichtung liefert es H^{2,2}_R, und modulo dieser Ebene liefert die Variation längs des komplexen Basisparameters die Abbildung θ_v auf die eindimensionale komplexe H^{1,3}-Linie plus deren Konjugierte. Da θ_v≠0, ist dies eine reell-lineare Isomorphie der beiden reellen Dimensionen des Basistangentialraums mit dem reellen Normalraum. Der reelle inverse Funktionensatz macht e nahe (0,v) zu einem Diffeomorphismus auf eine offene Teilmenge des vierdimensionalen reellen Vektorraums. Rationale Betti-Vektoren sind darin dicht; ihre Urbilder sind dichte Punkte in diesem offenen Stück von E, und Projektion des Bündels auf die Basis ist offen. Folglich sind in einer offenen Umgebung von ψ=0 Parameter mit nichtnull rationaler Hodgeklasse in U dicht. Durch Verkleinerung der Umgebung ist θ_v≠0 für die betrachteten Vektoren; für die jeweilige feste Klasse sind die Hodgepunkte daher isoliert und reduziert. Dies ist eine eigene direkte Beweisableitung des einschlägigen lokalen Dichtheitsmechanismus, nicht der Schluss aus numerischen Periodennullstellen.

Damit ist das erste Erfordernis der Gegenbeweisroute (Existenz vieler rationaler isolierter Hodgepunkte) für diesen Block rigoros gesichert. Für mindestens einen dieser Punkte ψ∉Qbar zu beweisen wäre ein Gegenbeweis zur rationalen HC. Die Dichtheit liefert das NICHT: auch Qbar ist abzählbar und dicht; die beiden Mengen können vollständig ineinander liegen. Die einzelnen Klassen sind nicht ohne Weiteres durch einen Hodgeweg von 0 aus transportiert worden.

### 5.1 Exakte Differentialgleichung des Rang-vier-Blocks

Setze ω=Res(PΩ/F_ψ²), die H^{3,1}-Filtrationslinie dieses Blocks. Für flaches rationales α∈U gilt Hodge ⇔ W_α=∫α∪ω=0 (die konjugierte Bedingung folgt aus Rationalität). Entwickle F_ψ⁻²=Σ(k+1)(6ψ)^k M^k/F_0^{k+2}. Die sechs Polreduktionen für k≥6 liefern (k−5)^3(k−2)/[k(k−1)(k−3)(k−4)], die Klassen mit k≡2,5 mod6 verschwinden. Somit

D(D−1)(D−3)(D−4)W = ψ⁶(D+1)^3(D+4)W.

Die vier nichtnull Anfangsresiduen k=0,1,3,4 sind die vier oben genannten Charakterlinien (ggf. nach exakter Polreduktion) und haben verschiedene Eigenwerte der Automorphie x_0→ζ_6x_0. Daher ist das Periodensystem tatsächlich vierdimensional. Die vier analytischen Lösungen sind mit Potenzreihenkoeffizienten rational normierbar; die unbekannten rationalen Betti-Kombinationen werden dadurch NICHT automatisch rational normiert.

## 6. Grenzen, Präzisierung und nächste Forschungsaufgabe

R04.4 ist für eine transzendente Basiskoordinate weiterhin ein korrektes hinreichendes Gegenbeweiskriterium. Wichtig: Principle B und Voisin, Lemma 1.4, betreffen eine Klasse, die entlang einer zusammenhängenden Hodge-Familie transportiert wird, bzw. eine schon schwach absolute Klasse an dem untersuchten Punkt. Aus einer absoluten Klasse an ψ=0 folgt NICHT allein, dass jeder entlang einer beliebigen Kurve parallel transportierte Vektor, falls er anderswo erneut Hodge wird, dort absolut ist. Isolierte Hodgepunkte desselben markierten Vektors müssen nicht im selben Hodge-Lokus-Zweig liegen. Der Ausschluss in §3 ist ein eigenständiges exaktes Argument, keine solche unzulässige Anwendung.

Die primäre Rang-fünf-Variation besitzt eine echte Hodge-Level-vier-Struktur; die rank-vier-Level-zwei-Komponente hat nach Tate-Twist U(1) Hodgezahlen (1,2,1) und orthogonale Signatur (2,2) bis auf das Gesamtvorzeichen der Polarisation. Ein möglicher nächster Ansatz ist die Zerlegung des zugehörigen Periodensystems in zwei elliptische Rang-zwei-Systeme (Spin(2,2), ggf. nach endlicher Überlagerung). Eine bloß komplexe Differentialgleichungsisomorphie reicht nicht: benötigt werden ein algebraischer Qbar-definierter geometrischer Zusammenhang, die rationale Struktur und die Hodge-Filtration. Wenn diese nachgewiesen sind und die betreffenden Hodgevektoren als elliptische Isogeniekorrespondenzen bzw. absolute Klassen identifiziert werden können, wäre die arithmetische Gegenbeweisroute für diesen Block ausgeschlossen. Andernfalls weiter nach einem beweisbar transzendenten Hodgeparameter suchen. Nächster Test R06: die explizite Rang-vier-ODE auf eine rationale orthogonale Spin-Zerlegung und einen tatsächlich algebraischen elliptischen Ursprung untersuchen (nicht einfach eine numerische Faktorisierung). Insbesondere den Spezialwert ψ^6 und lokale Monodromien bei 0,1,∞ überprüfen.

## 7. Tatsächlich ausgeführte Kontrollen und Quellen

- Python-Programm hodge_r05_dwork.py, ausschließlich exakte Ganzzahl-/Bruchrechnung. Exitcode 0. 45 Koeffizienten der Rang-fünf-ODE gegen explizite Polreduktion verglichen, 9 verschwindende Charakterterme kontrolliert; Wronski-Bound exakt 19051/83349; alle 5⁶ Monomvektoren enumeriert, 656 rationale Blöcke und Rang 1170 vom Typ (2,2); Fermat-Vollfamilienmultiplikation M²:R_6→R_18 hat Rang 141 gegenüber Dimension 426 (Voisins Surjektivitätsbedingung in der Vollfamilie gilt am Fermatpunkt für diese Klasse gerade nicht); vier Monome und Kodaira–Spencer-Multiplikation des Rang-vier-Blocks geprüft; 32 Rekursionswerte und 18 Nullterme dieses Blocks gegen separate Polreduktionsimplementierung geprüft. Diese endlichen Tests stützen die oben ausgeschriebenen allgemeinen Identitäten; sie sind nicht deren alleinige Rechtfertigung.
- Keine verfügbaren separaten KI-Prüfagenten in diesem Lauf; stattdessen unabhängige exakte Rechenkontrolle plus ausgeschriebene theoretische Ableitung. Keine formale Verifikation und kein Originalitätsanspruch.
- Griffiths, On the periods of certain rational integrals I/II, Ann. Math. 90 (1969), 460–541, insbesondere analytische Polreduktion und Hodge-Filtration. DOI https://doi.org/10.2307/1970746 und https://doi.org/10.2307/1970747. Polreduktion direkt hergeleitet aus dem exakten Differential; keine Annahme der HC.
- Dücker, Klemm, Piribauer, Calabi–Yau Period Geometry and Restricted Moduli in Type II Compactifications, JHEP 07 (2025) 225, arXiv:2503.00272, insbesondere (5.67)–(5.69), (8.10). https://arxiv.org/html/2503.00272v2 . Bestätigt die bekannte rationale Orbifold-Charakterzerlegung der Spiegel-Sextik und die Rang-fünf-Picard–Fuchs-Gleichung; die weitergehenden Ausschlüsse und die volle Charakterenumeration betreffen die hier explizit betrachtete Familie.
- Voisin, Hodge loci and absolute Hodge classes, Compositio Math. 143 (2007), Lemma 1.4 und Theorem 3.1, https://arxiv.org/pdf/math/0605766 . Original einschließlich Seitenansicht von Lemma 1.4 geprüft. Der Satz darf nicht auf einen beliebigen isolierten Punkt ohne die Voraussetzungen angewandt werden.
- Lam–Tripathy, Attractors are not algebraic, Compositio Math. 160 (2024), https://doi.org/10.1112/S0010437X24007036 . Originaleinleitung und Definition 1.1.2 geprüft. Die dortigen bedingten Gegenbeispiele zur Attractor-Vermutung betreffen andere Hodgebedingungen, nicht rationale Klassen reinen Typs (2,2); keine Übertragung auf die HC vorgenommen.

Ergebnis: 1) exakte Ausschlüsse im invarianten Block; 2) rigorose Existenz dichter isolierter rationaler Hodgepunkte in einem anderen expliziten Block; 3) exakte ODE für diesen Block. Kein transzendenter solcher Punkt nachgewiesen. Die allgemeine rationale Hodge-Vermutung ist weiterhin ungelöst. Eine nachweisbare Entfernung zur vollständigen Lösung kann nicht angegeben werden.
