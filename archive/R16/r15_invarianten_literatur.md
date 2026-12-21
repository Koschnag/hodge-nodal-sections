# R16 — Globale Endlichkeit bei fester integraler Norm im invarianten Rang-fünf-System

**Arbeitspräfix R15; manueller Abschluss R16.** Die automatische R15 war vor diesem Abschluss bereits gespeichert. Sie dokumentiert eine Anwendung etablierter Sätze und beansprucht keine Neuheit.

## Ergebnis

Für jede feste Schranke der geometrischen Selbstschnittzahl gibt es auf der gesamten glatten Dworkbasis nur endlich viele Parameter mit einer nichtnull **integralen** primitiven invarianten Hodgeklasse unter dieser Schranke. Insbesondere besitzt jede einzelne rationale Monodromiebahn nur endlich viele globale Hodgeparameter. Für die bereits geometrisch markierte Fermatklasse lässt sich die integrale Schranke **1944** verwenden.

Der Schluss ist eine unmittelbare Anwendung von Cattani–Deligne–Kaplan, Theorem 1.1 beziehungsweise Corollary 1.3, zusammen mit einem unten nochmals bewiesenen Fermatjet-Lemma. Er ist stärker als die bloße Abzählbarkeit des Ausnahmeorts. Er liefert keine effektive Liste, keine einheitliche Normschranke für sämtliche rationalen Hodge-Linien und keine Algebraizität der gesuchten Klassen.

Die überprüften allgemeinen Resultate von Baldi–Klingler–Ullmo und Bakker–Tsimerman schließen die übrigen isolierten Hodgepunkte nicht aus. Die konkrete Dimensionsrechnung zeigt, warum: Es sind atypische Punkte von Periodendimension null.

## 1. Familie, integrales Gitter und ein kurzer Ausschlusssatz

Es sei

\[
X_\psi:\quad F_\psi=\sum_{i=0}^{5}x_i^6-6\psi M=0,
\qquad M=x_0\cdots x_5,
\qquad B=\mathbf A^1_\mathbf C\setminus\mu_6.
\]

Die Variation

\[
V_\mathbf Q=(R^4\pi_*\mathbf Q)_{\mathrm{prim}}^G
\]

hat Rang fünf und Hodgezahlen \((1,1,1,1,1)\). Verwendet wird das tatsächliche gesättigte integrale Teilgitter

\[
\Lambda=V_\mathbf Q\cap (R^4\pi_*\mathbf Z/\mathrm{tors}).
\]

Die primitive Schnittform \(Q\) ist auf \(\Lambda\) ganzzahlig, nichtentartet und positiv auf reellen \((2,2)\)-Klassen. Nach dem Tate-Twist \((2)\) ist dies eine polarisierte integrale Variation vom Gewicht null. \(\Lambda\) ist nicht mit dem rationalen Koordinatengitter \(L=\mathbf Z\alpha+\sum_{j=0}^3\mathbf Z\beta_j\) aus R14 gleichzusetzen.

**Lemma.** Keine nichtnull flache lokale Sektion von \(V_\mathbf C\) kann auf einer nichtleeren analytisch offenen Menge überall vom Typ \((2,2)\) sein.

**Beweis.** Setze eine solche Sektion \(v\) flach auf die universelle Überlagerung von \(B\) fort. Für die holomorphe Vierform

\[
\omega_\psi=\operatorname{Res}\frac{\Omega}{F_\psi}
\]

gilt auf der angenommenen offenen Menge \(Q(v,\omega)=0\). Die Gleichung ist holomorph und gilt nach dem Identitätssatz auf der gesamten zusammenhängenden Überlagerung. An einem Lift von \(\psi=0\) folgt für \(0\le j\le4\)

\[
Q\!\left(v_0,\nabla_{\partial_\psi}^{j}\omega\big|_0\right)=0,
\qquad
\nabla_{\partial_\psi}^{j}\omega\big|_0
=6^j j!\operatorname{Res}\frac{M^j\Omega}{F_0^{j+1}}.
\tag{1}
\]

Die fünf rechts stehenden Residuen sind nichtnull: Ihre Monome haben in jeder Koordinate Exponent \(j\le4\), liegen also in der Fermat-Jacobiringbasis. Sie gehören zu den fünf verschiedenen invarianten Fermatcharakterlinien beziehungsweise Hodgegraden \((4-j,j)\). Sie bilden daher eine Basis von \(V_{0,\mathbf C}\). Nichtentartung von \(Q\) gibt \(v_0=0\), also \(v=0\). \(\square\)

Dieses Argument findet auf der tatsächlichen \(\psi\)-Basis statt. Es bleibt nach jedem endlichen Basiswechsel gültig, da eine lokale Sektion auf einem unverzweigten offenen Teil auch lokal auf \(B\) betrachtet werden kann. Ein unbegründeter Schluss von Irreduzibilität vor einem Kummer-Basiswechsel wird nicht benötigt. Die Residuen- und Jetidentitäten wurden bereits in `r14_generic_monodromy.md` und den dortigen exakten Programmen geprüft.

## 2. Der unmittelbar anwendbare CDK-Satz

**Literatureingabe [1].** Cattani–Deligne–Kaplan, Theorem 1.1, sagt für eine polarisierte integrale Variation vom Gewicht null: Der Raum der Paare aus Basispunkt und integralem Hodgevektor mit Polarisationsnorm höchstens \(K\) ist eine algebraische Varietät, endlich über der Basis. Corollary 1.3 behandelt den Hodgeort aller Bestimmungen einer fest gewählten flachen Sektion auf der universellen Überlagerung.

**Satz A — Globale Endlichkeit bei fester integraler Norm.** Für jedes \(K\in\mathbf Z_{\ge1}\) ist

\[
T_K=\{(\psi,v):\psi\in B,\ v\in\Lambda_\psi,
\ 0<Q(v,v)\le K,\ v\in H^{2,2}(X_\psi)\}
\tag{2}
\]

eine endliche Menge. Insbesondere ist ihre Projektion \(E_K\subset B\) endlich.

**Beweis der Anwendung.** CDK liefert zunächst eine algebraische Varietät \(B^{(K)}\), endlich über \(B\), einschließlich der Nullsektion. Die Funktion \(Q(v,v)\) ist auf dem Raum der integralen Hodgeklassen lokal konstant und nimmt hier nur die Werte \(0,\ldots,K\) an. Wegen Positivität auf Hodgeklassen ist die Norm-null-Komponente genau die Nullsektion. Die positive Normteile bilden damit ebenfalls eine algebraische Varietät von endlichem Typ.

Eine eindimensionale irreduzible Komponente dieses positiven Teils würde endlich und dominant auf die Kurve \(B\) abbilden. Über einer hinreichend kleinen offenen Menge wäre ein Zweig eine nichtnull flache integrale Hodgeklasse. Das widerspricht dem Lemma aus Abschnitt 1. Alle verbleibenden Komponenten sind folglich nulldimensional; eine nulldimensionale algebraische Varietät von endlichem Typ über \(\mathbf C\) besitzt nur endlich viele Punkte. \(\square\)

Die Schlussfolgerung gilt global auf \(B\), nicht lediglich auf einem kompakten Teilstück. Bei festem \(K\) ist auch eine unendliche Folge solcher Parameter gegen einen entfernten Konifoldpunkt oder gegen unendlich ausgeschlossen. An den entfernten singulären Fasern selbst wird keine Aussage gemacht.

**Satz B — Eine ganze rationale Monodromiebahn.** Fixiere \(v\ne0\) in einer rationalen Faser und betrachte alle seine Paralleltransporte entlang aller Wege, insbesondere alle Monodromiebestimmungen. Die Menge der Parameter, an denen eine dieser Bestimmungen Hodge ist, ist endlich.

Wähle dazu \(N\ge1\) mit \(Nv\in\Lambda\). Für \(Q(v,v)\le0\) ist die Menge wegen Hodge–Riemann leer. Andernfalls liegt sie nach Monodromieinvarianz von \(\Lambda\) und \(Q\) in \(E_{Q(Nv,Nv)}\). Äquivalent folgt Satz B aus CDK, Corollary 1.3, weil dieser algebraische Hodgeort nach Abschnitt 1 eine echte Teilmenge der irreduziblen Kurve ist.

**Exakte Grenze.** Da \(h^{2,2}(V)=1\), besitzt eine rationale Hodge-Linie einen bis auf Vorzeichen eindeutigen primitiven Erzeuger \(v_\psi\in\Lambda_\psi\). Setze \(m(\psi)=Q(v_\psi,v_\psi)\in\mathbf Z_{>0}\). Für jedes feste \(K\) liegen nur endlich viele Hodgeparameter mit \(m(\psi)\le K\) vor. Falls es insgesamt unendlich viele solche Parameter gibt, müssen diese primitiven Normen unbeschränkt sein. Ein normbeschränkter **beliebiger rationaler** Vektor genügt nicht: Rationale Skalierung würde jede positive Norm beliebig klein machen.

## 3. Konkrete Anwendung auf die Fermat-Monodromiebahn

Die bereits in R05 konstruierte algebraische Klasse ist

\[
\alpha=\frac{[Z]}{108}-\frac{h^2}{6},
\qquad
108\alpha=[Z]-18h^2\in\Lambda_0,
\qquad Q(\alpha,\alpha)=\frac16.
\]

Hier ist \(Z\) die Summe eines \(G\)-Orbits von 108 Fermatebenen. Die Klasse \([Z]-18h^2\) ist tatsächlich integral und primitiv bezüglich des Hyperflächenanteils; eine Behauptung, sie sei der primitive Gittererzeuger ihrer rationalen Linie, wird nicht benötigt. Mit den bereits geprüften Schnittzahlen

\[
Z^2=3888,\qquad Z\cdot h^2=108,\qquad h^4=6
\]

erhält man unabhängig

\[
Q(108\alpha,108\alpha)
=3888-36\cdot108+324\cdot6
=1944.
\tag{3}
\]

**Folgerung.** Die gesamte Monodromiebahn \(\Gamma\alpha\), einschließlich aller rationalen Vielfachen ihrer Linien, hat nur endlich viele globale Hodgeparameter; sie liegen in \(E_{1944}\). Dass eine rationale Vielfache Hodge ist, ist äquivalent dazu, dass die ursprüngliche Bestimmung selbst Hodge ist.

Der Fermatpunkt \(\psi=0\) gehört zu dieser endlichen Menge. Der R14-Ausschluss betrifft auf \(I=(0,1)\) die ganze Monodromiebahn. Die geometrische Rotation \(\psi\mapsto\zeta_6^j\psi\) normalisiert die Schleifenwirkung und wirkt auf der Fermatlinie durch \((-1)^j\). Daher gilt der Ausschluss auf allen sechs offenen radialen Segmenten

\[
\bigcup_{j=0}^{5}\zeta_6^j(0,1).
\tag{4}
\]

Diese lokalen Ausschlüsse und die neue globale Endlichkeit ergänzen einander. Sie beweisen **nicht**, dass \(\psi=0\) der einzige Hodgeparameter der Bahn ist. Die automatische R15-Normschranke im rationalen Koordinatengitter ist eine zusätzliche, getrennte Aussage; sie wird hier nicht mit einer Schranke im gesättigten integralen Betti-Gitter verwechselt.

## 4. Warum die verbliebenen Punkte außerhalb des einschlägigen geometrischen Zilber–Pink-Satzes liegen

Katz, Theorem 8.6 [2], bestimmt für \(n=d=6\), \(W=(1,1,1,1,1,1)\) die algebraische Monodromie des invarianten primitiven Systems auf der ursprünglichen Basis als \(O_5\); ihr Zusammenhangsteil ist \(SO_5\). Zusammen mit der Polarisation ergibt dies die generische abgeleitete Mumford–Tate-Gruppe \(SO(V,Q)\).

Die folgenden Dimensionen sind eine eigene Auswertung für das hier vorliegende System. Nach dem Twist \((2)\) besitzt \(V\) die Hodgegewichte \(2,1,0,-1,-2\), je einmal. Über \(\mathbf C\) gilt als Hodge-Liealgebra

\[
\mathfrak {so}(V,Q)\simeq\bigwedge^2V,
\qquad
\dim\mathfrak g^{j,-j}=(1,1,2,2,2,1,1)
\quad(j=3,2,1,0,-1,-2,-3).
\tag{5}
\]

Der Level im Sinn von BKU, Definitionen 4.13–4.15, ist somit **3**. Er ist nicht mit dem gewöhnlichen Hodgelevel 4 der Gewicht-vier-Variation gleichzusetzen. Der Periodenbereich hat komplexe Dimension \(2+1+1=4\), während das Bild unserer nichtkonstanten Periodenabbildung Dimension eins hat.

Für einen festen nichtnull rationalen Hodgevektor \(v\) ist \(Q(v,v)>0\). Sein orthogonales Komplement hat Signatur \((2,2)\). Der entsprechende Unterperiodenbereich \(D_v\) hat komplexe Dimension zwei. Direkt in der kompakten Dualen parametrisiert man Flags \(\ell\subset P\subset v^\perp_\mathbf C\), wobei \(P\) eine isotrope Zweiebene und \(\ell\) eine Gerade in ihr ist: Die Wahl von \(P\) hat je Komponente Dimension eins, die von \(\ell\) ebenfalls eins.

Der wirkliche Mumford–Tate-Unterbereich \(D_H\) eines solchen Punktes kann kleiner sein, liegt aber in \(D_v\); seine Kodimension im vierdimensionalen \(D\) ist mindestens zwei. Somit gilt für den isolierten Schnittpunkt

\[
\operatorname{codim}_D(\text{Punkt})=4
<3+2
\le\operatorname{codim}_D\Phi(B)+\operatorname{codim}_D D_H.
\tag{6}
\]

Es handelt sich also um einen **atypischen** speziellen Punkt mit Periodendimension null.

**Geprüfte Reichweite von BKU [3].** Theorem 1.5 und der geometrische Zilber–Pink-Satz 3.1 behandeln positive, teilweise faktorweise positive Periodendimension. Unsere strikten speziellen Teilmengen der Basiskurve sind Punkte und erfüllen diese Voraussetzung nicht. Theorem 3.3 bestätigt bei Level mindestens drei die Leere des typischen Hodgeorts. Theorem 3.9 und Remark 3.10 erfassen auch typische Punkte von Periodendimension null; unsere Punkte sind jedoch atypisch. Die Vollständigkeit des gesamten Hodgeorts wird im überprüften Text als Conjecture 3.5 formuliert.

Das bedeutet nicht, dass die vorhandenen Theoreme fehlerhaft oder nutzlos wären. Die genau fehlende Voraussetzung für ihren Endlichkeitsschluss ist hier die **positive Periodendimension**. Sie geben keine zusätzliche Endlichkeit, die gleichzeitig alle unbeschränkten Normen aus Abschnitt 2 erfasst.

## 5. Ax–Schanuel: anwendbare Ungleichung, aber kein neuer Ausschluss

Bakker–Tsimerman, Theorem 1.1 [4], besagt bei einer unerwartet großen Schnittkomponente einer algebraischen Teilmenge mit dem Graphen der Periodenabbildung, dass deren Projektion in einer echten schwach speziellen Teilvarietät liegt.

Hier hat \(B\times\check D\) Dimension fünf. Für \(A=B\times\check D_v\) gelten \(\dim A=3\) und \(\operatorname{codim}A=2\). Der lokale Periodengraph \(W\) hat Dimension eins und Kodimension vier. Eine isolierte Schnittkomponente \(U\) hat Kodimension fünf, erfüllt also tatsächlich

\[
5<2+4.
\]

Der Satz kann somit benutzt werden. Seine Schlussfolgerung erlaubt aber genau den untersuchten Punkt als echte schwach spezielle Teilvarietät: Für einen einzelnen Periodenwert liefert bereits die triviale normale Untergruppe einen nulldimensionalen schwachen Mumford–Tate-Bereich; auf unserer nichtkonstanten Basiskurve sind die entsprechenden Fasern nulldimensional. Es entsteht weder ein Widerspruch noch eine Schranke für die Zahl verschiedener solcher Punkte.

Ein isolierter Hodgepunkt ist außerdem nicht automatisch ein CM-Punkt. Eine rationale mittlere Linie zwingt die Mumford–Tate-Gruppe lediglich in ihren orthogonalen Stabilisator; der auf dem Komplement mögliche Zusammenhangsteil \(SO(2,2)\) ist nicht kommutativ. Weder André–Oort für CM-Punkte noch die abstrakte Isogenie \(\operatorname{Spin}(3,2)\simeq\operatorname{Sp}_4\) ersetzt hier eine bewiesene Shimura-Periodenabbildung oder algebraische Korrespondenz. Die konkrete Spin-Blockade wurde separat in `r12_rank5_struktur.md` geprüft.

## 6. Endlichkeit über C ist kein Abstieg nach Qbar

Eine endliche algebraische Teilmenge von \(B_\mathbf C\) kann aus Punkten mit transzendenten Koordinaten bestehen. Die CDK-Endlichkeit liefert keine Aussage, dass \(E_K\) über \(\overline{\mathbf Q}\) definiert ist. Rationalität eines Betti-Vektors ist keine Rationalität seiner de-Rham-Koordinaten und keine Algebraizität des Basisparameters.

**Genau fehlende Voraussetzung in [5].** Saito–Schnell, Theorem 1, liefert den Abstieg einer irreduziblen Hodgeortskomponente nach einem algebraisch abgeschlossenen Körper \(k\), wenn sie bereits einen \(k\)-Punkt enthält. Für \(k=\overline{\mathbf Q}\) und eine Punktkomponente \(\{\psi\}\) setzt dies gerade \(\psi\in\overline{\mathbf Q}\) voraus. Theorem 2 verlangt entsprechend einen \(k\)-Punkt im algebraischen Hodgebündel; eine rationale Bettimarkierung reicht dafür nicht.

Eine zusätzliche korrekte, aber nur bedingte Konsequenz ist hilfreich: **Eine nichtnull primitive invariante rationale Hodgeklasse an einem transzendenten Parameter könnte nicht algebraisch sein.** Hierfür wird kein Abstieg sämtlicher Hodgeorte behauptet. Ein algebraischer Zyklus würde sich über einer relativen Hilbert-/Chowkomponente der über \(\overline{\mathbf Q}\) definierten Familie ausbreiten. Eine solche Komponente, deren Bild den transzendenten Punkt enthält, dominiert die Basiskurve. Nach einem geeigneten Kurvenbasiswechsel ergäbe ihre nichtnull primitive invariante Projektion eine lokale flache Hodgeklasse auf einer offenen Menge, entgegen Abschnitt 1. Für rationale Zyklen kann man ein gemeinsames Parameterprodukt ihrer endlich vielen Komponenten und dann ein dominierendes irreduzibles Teilstück wählen. Der endliche Gruppenmittelungsprojektor und der primitive Projektor sind algebraisch und mit diesem Transport verträglich.

Alternativ liefert Saito–Schnell, Corollary 3, für eine absolute Hodgeklasse über einem \(\mathbf Q\)-generischen Basispunkt eine endlich étale dominierende Hodgeortskomponente; auch diese würde Abschnitt 1 widersprechen. Die Voraussetzung, dass eine beliebige rationale Hodgeklasse absolut Hodge oder algebraisch ist, ist damit aber nicht bewiesen. Insbesondere wurde in dieser Runde kein transzendenter Hodgeparameter gefunden.

## 7. Dwork-spezifischer Literaturabgleich

Jockers–Kotlewski–Kuusela [6], Appendix E.3, untersucht ausdrücklich die Spiegel-Sextik und das zugehörige Rang-fünf-Periodensystem. Dort werden häufige quadratische Faktoren lokaler Frobeniuspolynome beobachtet; eine persistente Faktorisierung außerhalb des Fermatpunktes wird nicht gefunden, und die betreffende Frage bleibt im Text offen. Das ist keine Nichtexistenzbehauptung.

Der modulare Hauptfall des Aufsatzes betrifft eine Hulek–Verrill-Vierfalt. Eine für unser verbliebenes Sextik-System anwendbare algebraische Korrespondenz wird in E.3 nicht konstruiert. In §5.2 ist der Übergang von persistenter Faktorisierung zu rationaler Hodgezerlegung als Annahme gekennzeichnet. §5.1 warnt außerdem ausdrücklich davor, einen durch die Funktionalgleichung erzwungenen linearen Faktor als rationale Hodgezerlegung auszulegen. Hier wird deshalb aus Frobeniusdaten kein Betti- oder Algebraizitätsschluss gezogen.

Der Recherchebefund betrifft diese tatsächlich geöffneten Primärquellen. Er ist keine vollständige negative Behauptung über die gesamte Literatur und begründet keinen Neuheitsanspruch.

## 8. Primärquellen mit überprüften Fundstellen

1. **E. Cattani, P. Deligne, A. Kaplan, _On the locus of Hodge classes_.** [Originaltext](https://arxiv.org/pdf/alg-geom/9402009), PDF-S. 2: Theorem 1.1 und Corollary 1.3; PDF-S. 1: Unterschied zwischen komplexer Algebraizität und Definitionskörperfrage.
2. **N. M. Katz, _Another Look at the Dwork Family_.** [Autor-PDF](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf), Theorem 8.6, PDF-S. 28–29 / Druck-S. 112–113: algebraische Monodromie, ausdrücklich sowohl auf der ursprünglichen als auch auf der deszendierten Basis.
3. **G. Baldi, B. Klingler, E. Ullmo, _On the distribution of the Hodge locus_.** [Autorenfassung v4](https://arxiv.org/pdf/2107.08838): Theorem 1.5, PDF-S. 4; Theoreme 3.1 und 3.3, PDF-S. 6; Conjecture 3.5, Theorem 3.9 und Remark 3.10, PDF-S. 7; Definitionen 4.13–4.15, PDF-S. 16. Der Unterschied atypisch/typisch und die Nullperiodendimension werden im Text ausdrücklich behandelt.
4. **B. Bakker, J. Tsimerman, _The Ax–Schanuel conjecture for variations of Hodge structures_.** [Autor-PDF](https://benjamin-bakker.github.io/hodge.ax.schanuel.pdf), PDF-S. 1–2: Definition schwacher Mumford–Tate-Bereiche und Theorem 1.1.
5. **M. Saito, C. Schnell, _Fields of definition of Hodge loci_.** [Autor-PDF](https://www.math.stonybrook.edu/~cschnell/pdf/papers/HL.pdf), PDF-S. 1–2: Theoreme 1–2, Corollary 3; PDF-S. 11: Beweis von Corollary 3 und Hinweise zur Ausbreitung algebraischer Zyklen.
6. **H. Jockers, S. Kotlewski, P. Kuusela, _Modular Calabi–Yau Fourfolds and Connections to M-Theory Fluxes_.** [arXiv:2312.07611v3](https://arxiv.org/pdf/2312.07611), Appendix E.3, Druck-S. 75–77 / PDF-S. 79–81; §§5.1–5.2, Druck-S. 48–50 / PDF-S. 52–54.

**Stand dieses begrenzten Audits:** Ein bewiesener globaler Endlichkeitssatz pro integraler Norm beziehungsweise Monodromiebahn ist hinzugekommen. Weder die Existenz weiterer invarianten Hodge-Linien noch ihre Algebraizität an sämtlichen besonderen Parametern ist damit erledigt. Die allgemeine Hodge-Vermutung bleibt unbewiesen.
