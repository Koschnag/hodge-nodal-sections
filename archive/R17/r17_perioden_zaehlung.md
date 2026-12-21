# R17 — Komplexe Nichtalgebraizität und subpolynomiale Zählung rationaler Hodge-Linien

## 1. Ergebnis und Einordnung

Die markierte reelle Hodgekurve aus R16 ist sogar **über C nicht algebraisch**. Der stärkere Beweis benutzt Katz' veröffentlichten Monodromiesatz und eine explizite dominante Abbildung aus der orthogonalen Grassmannvarietät. Er benötigt den in R16 berechneten transzendenten Laurentkoeffizienten nicht. Die R16-Rechnung bleibt richtig und gibt eine explizite arithmetische Kontrolle; sie war für diesen strukturellen Schluss aber schwächer als der bereits vorhandene Monodromiesatz.

Aus der komplexen Nichtalgebraizität, der geprüften meromorphen Endpunktfortsetzung und dem bekannten Satz von Pila–Wilkie folgt:

\[
\boxed{N(H)\ll_\varepsilon H^\varepsilon
\qquad\text{für jedes }\varepsilon>0.}
\tag{1}
\]

Hier zählt N(H) **verschiedene rationale invariante Hodge-Linien beziehungsweise die zugehörigen Parameter** auf 0<ψ<1, deren primitiver Koordinatenvektor höchstens Projektivhöhe H besitzt. Es werden nicht alle ganzzahligen Vielfachen dieser Vektoren gezählt.

Für die geometrische Norm Q des primitiven Erzeugers im rationalen Koordinatengitter L ergibt sich außerdem

\[
\boxed{M(K)\ll_\varepsilon K^\varepsilon.}
\tag{2}
\]

Die Aussagen übertragen sich mit den festgelegten geometrischen Rotationen auf die Vereinigung der sechs offenen radialen Segmente. Sie sind Anwendungen veröffentlichter allgemeiner Sätze auf unser System, kein beanspruchter neuer allgemeiner Zählsatz. Weder ein effektiver Wert der Konstanten noch die Existenz oder Nichtexistenz zusätzlicher rationaler Hodge-Linien folgt daraus.

## 2. Voraussetzungen aus dem bisherigen Stand

Sei

\[
B=\mathbf A^1_\mathbf C\setminus\mu_6,\qquad
V_\mathbf Q=(R^4\pi_*\mathbf Q)_{\rm prim}^{G}.
\]

Die Variation hat Rang fünf und Hodgeprofil (1,1,1,1,1). Q ist ihre nichtentartete symmetrische Polarisationsform. Auf der universellen Überlagerung wird das lokale System mittels flachen Transports mit einem festen quadratischen Raum V_C identifiziert.

Die drei geometrisch festgelegten rationalen Klassen α,β₀,β₃ spannen einen festen Raum

\[
S_\mathbf Q=\langle\alpha,\beta_0,\beta_3\rangle.
\]

Seine Gramform ist

\[
Q|_S=\frac1{18}
\begin{pmatrix}
3&-29&-29\\
-29&3&579\\
-29&579&3
\end{pmatrix},
\qquad
\det(Q|_S)=-\frac{512}{81}\ne0.
\tag{3}
\]

Insbesondere sind sowohl S_C als auch S_C^\perp nichtentartet, von Dimension drei beziehungsweise zwei.

Auf I=(0,1) lautet die einzige reelle Hodge-Linie

\[
[H_\psi]=[A(\psi)\alpha+C(\psi)\beta_0+\beta_3]\in\mathbf P(S_\mathbf R).
\tag{4}
\]

C ist strikt fallend und bildet I bijektiv auf (−∞,−1) ab. Die Wronskiandeterminanten aus R11–R16 berechnen A und C. Nach der Koordinate ξ=√(1−ψ) besitzen beide Funktionen eine gemeinsame meromorphe Fortsetzung auf eine komplexe Umgebung von [0,1]; auf dem offenen reellen Intervall liegen keine Pole. Am Fermatende sind die Perioden holomorph. Am Konifoldende benutzt die Fortsetzung reguläre Singularität und die tatsächliche Relation T₀²=I. Resonante Indizialexponenten allein würden nicht genügen.

**Primäre Monodromieeingabe.** Katz, *Another Look at the Dwork Family*, Theorem 8.6, Druckseiten 112–113, bestimmt die Zariski-Abschließung der Monodromie ausdrücklich sowohl für die ursprüngliche Familie auf A¹−μ_d als auch für die deszendierte Familie. Mit n=d=6 und W=(1,…,1) ist sie O(V_C,Q). Der Zusammenhangsteil SO(V_C,Q) genügt bereits für den folgenden Beweis. Es wird keine unzulässige Irreduzibilitätsübertragung vor und nach einem Kummer-Basiswechsel benötigt. [1]

## 3. Die Hodgekurve als Projektion einer isotropen Ebene

Die holomorphe Vierform ω und ihre Gauß–Manin-Ableitung spannen auf I

\[
U_\psi=\langle\omega_\psi,\nabla_{\partial_\psi}\omega_\psi\rangle
=F^3V_{\psi,\mathbf C}.
\]

Die Dimension beträgt zwei; dies folgt hier auch aus dem nichtverschwindenden Wronskian der Einschränkungen auf S. Wegen Q(F³,F³)=0 ist U_ψ eine isotrope Zweiebene. In einem nichtentarteten fünfdimensionalen quadratischen Raum ist eine solche Ebene maximal isotrop.

Es gibt eine rationale Abbildung

\[
\phi:\operatorname{OG}(2,V_\mathbf C,Q)\dashrightarrow\mathbf P(S_\mathbf C),
\qquad
U\longmapsto\mathbf P(S_\mathbf C\cap U^\perp).
\tag{5}
\]

Sie ist auf der offenen Menge definiert, auf der die Einschränkung der beiden linearen Q-Bedingungen auf S Rang zwei besitzt. Dort ist der Kern eindimensional. In Koordinaten wird φ durch die drei 2×2-Minoren dieser Restriktionsmatrix gegeben.

Auf dem reellen Intervall stimmen die beiden Bedingungen mit den Periodenbedingungen für (4) überein. Somit ist φ(U_ψ)=[H_ψ].

Für nichtreelle Parameter ist φ(U_ψ) lediglich die **holomorphe Fortsetzung dieser markierten Kurve**. Es wird nicht behauptet, dass sie dort die reelle Hodge-(2,2)-Linie beschreibt. Diese Unterscheidung ist für den Beweis unschädlich: Eine auf I geltende Polynomrelation setzt sich auf die holomorphe Fortsetzung fort.

## 4. Dominanz der Projektion

Die Abbildung φ ist dominant. Tatsächlich wird jede nichtisotrope Linie [v] in P(S_C) getroffen.

Wähle zu einem solchen v eine komplexe orthonormale Basis e₂,e₃ von S∩v^\perp und e₄,e₅ von S^\perp. Eine Normierung von v ist für den Schluss nicht relevant. Dann ist

\[
U=\langle e_2+i e_4,\ e_3+i e_5\rangle
\]

isotrop: Beide Erzeuger haben Norm 1+i²=0 und sind orthogonal. Für s∈S lauten die Bedingungen Q(s,U)=0 genau Q(s,e₂)=Q(s,e₃)=0. Daher

\[
S\cap U^\perp=\mathbf C v,\qquad \phi(U)=[v].
\]

Die nichtisotropen Linien bilden das Komplement einer Kegelschnittkurve in P(S_C), also eine Zariski-offene dichte Teilmenge. Damit ist die Dominanz bewiesen.

## 5. Monodromie schließt jede komplexe Polynomrelation aus

**Satz A.** Für kein nichtnull Polynom R∈C[X,Y] gilt R(A(ψ),C(ψ))=0 auf I. Äquivalent ist der Zariski-Abschluss der markierten Kurve in P(S_C) die ganze projektive Ebene.

**Beweis.** Angenommen, eine solche Relation existiert. Homogenisiere R zu einem nichtnull homogenen Polynom R_h auf S. Die Beziehung

\[
R_h(\phi(U_\psi))=0
\]

gilt zunächst auf einem offenen Stück des holomorphen Periodenkeims. Nach Beseitigung der durch die rationalen Minoren auftretenden Nenner ist dies eine holomorphe Identität, die sich auf der zusammenhängenden universellen Überlagerung fortsetzt. Punkte, an denen φ nicht definiert ist, verursachen keine neue Relation: Die homogene Minorenform ist dort gegebenenfalls null und die Identität bleibt gültig.

Fixiere ψ_*∈I und einen Lift. Analytische Fortsetzung längs jeder Schleife liefert somit

\[
R_h(\phi(\gamma U_{\psi_*}))=0
\]

für jedes Monodromieelement γ, für das φ definiert ist. Ob die Deckkonvention γ oder γ⁻¹ ergibt, ändert die Bahn nicht.

Nach Katz ist die Monodromiegruppe Zariski-dicht in O(V_C,Q). Die orthogonale Grassmannvarietät OG(2,5) ist homogen unter SO(V_C,Q). Deshalb ist die Bahn ΓU_{ψ_*} Zariski-dicht in OG(2,5). Ihre Schnittmenge mit dem Definitionsbereich von φ bleibt dicht; wegen Dominanz von φ ist ihr Bild Zariski-dicht in P(S_C).

Damit müsste R_h auf der ganzen P(S_C) verschwinden. Das widerspricht R_h≠0. □

Dies ist eine eigenständige projektinterne Herleitung aus einem bekannten Monodromiesatz. Der Beweis macht weder eine Aussage zur Rationalität einzelner Punkte noch zur Algebraizität einzelner Hodgeklassen. Die früher berechnete transzendente p⁵-Koeffiziente ist hierfür nicht erforderlich.

## 6. Definierbarkeit auf dem gesamten offenen Segment

Betrachte

\[
\mathcal C=\{(A(\psi),C(\psi)):0<\psi<1\}\subset\mathbf R^2.
\]

Die Endpunktfortsetzung aus Abschnitt 2 macht diese Menge in der o-minimalen Struktur R_an definierbar. Der Schluss gilt für das ganze offene Segment, nicht nur für kompakte Teilintervalle:

In der Koordinate ξ=√(1−ψ) sind A und C meromorph auf einer Umgebung von [0,1]. Nach Verkleinerung der Umgebung haben sie dort nur mögliche Randpole. Ein Polynom h(ξ)=ξ^m(1−ξ)^m entfernt beide Pole. Die Funktionen hA und hC sind auf einer Umgebung des kompakten Intervalls reell analytisch; ihre eingeschränkten Graphen gehören definitionsgemäß zu R_an. Auf 0<ξ<1 ist h≠0. Division durch h und Projektion des gemeinsamen Graphen sind definierbare Operationen. Daher ist C definierbar, obwohl ihre affinen Koordinaten unbeschränkt werden können.

Der algebraische Teil C^alg im Sinn von Pila–Wilkie ist leer. Denn ein positiver dimensionaler verbundener semialgebraischer Teil von C enthielte einen nichttrivialen semialgebraischen Bogen. Da C eine analytische Kurve mit streng monotoner zweiter Koordinate ist, würde dieser Bogen ein offenes Parameterstück liefern. Ein semialgebraischer Bogen in R² liegt in einer nichtnull reellen algebraischen Kurve. Deren Polynomrelation würde durch den analytischen Identitätssatz auf ganz I gelten, entgegen Satz A.

## 7. Pila–Wilkie und die richtige Höhe

**Literatureingabe.** Pila–Wilkie, *The rational points of a definable set*, Theorem 1.8 der Autorenfassung, liefert für jede definierbare Menge X und jedes ε>0

\[
N(X\setminus X^{alg},T)\le c(X,\varepsilon)T^\varepsilon.
\]

Die Höhe in Definition 1.3 ist koordinatenweise: Für einen gekürzten Bruch a/b mit b>0 gilt H(a/b)=max(|a|,b); für Tupel wird das Maximum genommen. Definition 1.5 beschreibt den algebraischen Teil als Vereinigung positiver dimensionaler verbundener semialgebraischer Teilmengen. Der Satz wird auch für unbeschränkte definierbare Mengen formuliert. [2]

Da C^alg leer ist, folgt unmittelbar die subpolynomiale Schranke für sämtliche rationalen Punkte von C mit dieser Höhe.

Für die geometrische Anwendung verwenden wir das feste monodromiestabile rationale Koordinatengitter

\[
L=\mathbf Z\alpha\oplus\mathbf Z\beta_0\oplus
\mathbf Z\beta_1\oplus\mathbf Z\beta_2\oplus\mathbf Z\beta_3.
\]

Dieses L wird nicht als gesättigtes integrales Betti-Gitter identifiziert. Wähle den eindeutigen primitiven Vertreter einer rationalen Linie mit positiver letzter Koordinate. Auf dem betrachteten Intervall hat er die Form

\[
v=a\alpha+b\beta_0+d\beta_3,\qquad
a,b,d\in\mathbf Z,\quad \gcd(a,b,d)=1,\quad d>0.
\]

Dann A=a/d und C=b/d. Seine Projektivhöhe sei

\[
H_{\rm proj}([a:b:d])=\max(|a|,|b|,d).
\]

Nach Kürzen der beiden einzelnen Brüche sind ihre jeweiligen Zähler und Nenner höchstens H_proj. Deshalb gilt

\[
H_{\rm aff}(A,C)\le H_{\rm proj}([a:b:d]).
\]

Die Pila–Wilkie-Abschätzung für die größere affine Punktmenge liefert also auch

\[
N(H):=
\#\{\psi\in I:\text{invariante rationale Hodge-Linie},
\ H_{\rm proj}\le H\}
\le c_\varepsilon H^\varepsilon.
\tag{6}
\]

Die strikte Monotonie von C verhindert, dass verschiedene Parameter denselben Punkt (A,C) liefern.

## 8. Übergang von der Höhe zur geometrischen Norm

Dieser Schritt verwendet eine zusätzliche bewiesene Schranke und setzt Höhe nicht mit Norm gleich.

Für die Hodge-Linie gelten aus R13/R15

\[
C<-1,\qquad A+C>61/3,\qquad A>97/2.
\]

Damit sind b<−d, a>|b| und a>d. Folglich ist H_proj=a. Mit u=−b−d>0 ergibt die geometrische Gramform

\[
18Q(v,v)=3a^2-1152d^2+3u^2+(58a-1152d)u.
\tag{7}
\]

Aus a>(97/2)d folgen

\[
58a-1152d>1661d>0,\qquad d<2a/97.
\]

Somit

\[
18Q(v,v)>
\left(3-\frac{4608}{9409}\right)a^2
=\frac{23619}{9409}a^2,
\]

also insbesondere

\[
\boxed{Q(v,v)>\frac{23619}{169362}H_{\rm proj}^2
>\frac19H_{\rm proj}^2,\qquad
H_{\rm proj}<3\sqrt{Q(v,v)}.}
\tag{8}
\]

Setze M(K) gleich der Zahl der Parameter mit einer rationalen Hodge-Linie, deren **primitiver L-Erzeuger** Norm höchstens K hat. Mit (6), angewandt mit Exponent 2ε, folgt

\[
M(K)\le N(3\sqrt K)\ll_\varepsilon K^\varepsilon.
\tag{9}
\]

Auf der Vereinigung der sechs offenen radialen Segmente multipliziert sich die Konstante höchstens um sechs, wenn die jeweils geometrisch transportierte Markierung verwendet wird.

Die Aussage zählt keine beliebigen integralen Vielfachen. Schon an einem einzigen Hodgepunkt würden die Vielfachen einer festen Klasse bis Norm K in Größenordnung √K anwachsen. Ebenso liefert (9) weder eine globale komplexe Zählung noch eine Schranke für die algebraische Höhe des Parameters ψ.

## 9. Grenzen und Nutzen für die nächste Runde

Die neue Schranke sagt, dass mögliche rationale Richtungen mit wachsender Höhe sehr dünn verteilt sind. Sie sagt nicht, dass die Menge leer oder endlich ist. Die Konstanten c_ε werden hier nicht berechnet. Deshalb kann aus dem Satz keine neue konkrete Suchgrenze oder garantierte Laufzeit abgeleitet werden.

Auch der R16-Normsperre bis 1000 fügt diese Runde keinen neuen gefundenen oder ausgeschlossenen einzelnen Punkt hinzu. Ihr struktureller Gewinn ist eine asymptotische Einschränkung für alle Höhen und Normen auf dem angegebenen Gebiet. Für einen Beweis oder Gegenbeweis der Hodge-Vermutung fehlen weiterhin exakte Existenz-/Nichtexistenz- oder Algebraizitätsaussagen zu einzelnen besonderen Klassen.

Im Literaturvergleich ist die wichtigste Einordnung: Katz und Pila–Wilkie stellen wesentlich stärkere allgemeine Werkzeuge bereit, als eine reine numerische Kandidatensuche. Die hier bewiesene Kombination ist ein überprüfbarer Anwendungsschritt. Eine Neuheit gegenüber sämtlichen früheren Anwendungen wird nicht behauptet.

## 10. Exakte Schnittstellenkontrolle und Primärquellen

r17_perioden_zaehlung.py prüft die tatsächliche Gramform, Nichtentartung von S und S^\perp, die explizite isotrope Ebene im komplexen orthonormalen Modell, die Restriktionsränge, die exakte Normidentität und die rationale Höhen-Norm-Konstante. Das Ergebnis steht in r17_perioden_zaehlung_zertifikat.json. Die allgemeinen Monodromie-, Definierbarkeits- und Zählsätze werden dadurch nicht formalisiert.

1. N. M. Katz, *Another Look at the Dwork Family*, Theorem 8.6, Druckseiten 112–113 / PDF-Seiten 28–29. [Autoren-PDF](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf). Der Satz nennt ausdrücklich ursprüngliche und deszendierte Familie und identifiziert die differentialgaloissche Gruppe mit der Zariski-Abschließung der Monodromie.
2. J. Pila, A. J. Wilkie, *The rational points of a definable set*, Duke Mathematical Journal 133 (2006), 591–616. [Autorenfassung](https://eprints.maths.manchester.ac.uk/942/1/The_rational_points.pdf), Definitionen 1.3 und 1.5, Theorem 1.8; R_an in §1. [Publikationsnachweis](https://eprints.maths.manchester.ac.uk/942/).
3. Projektinterne Grundlagen: r15_perioden_normkurve.md und beide R16-Audits für die Wronskianformeln, die globale Endpunktfortsetzung und die Grenzen der alten Nichtalgebraizitätsaussage; hodge_auto_r15/hodge_r15_forschungsbericht.md für A>97/2; R14-Gram- und Monodromienachweis.
