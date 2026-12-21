# R16 — Arithmetik der invarianten Hodgekurve, globale Endlichkeit und vollständiger Ebenenausschluss

**Abgeschlossen am 5. Dezember 2026.** Dieser manuelle Lauf setzt R14 fort und integriert den inzwischen abgeschlossenen automatischen Lauf R15. Die allgemeine rationale Hodge-Vermutung ist weiterhin nicht gelöst; ein Gegenbeispiel wurde nicht gefunden. Die folgenden Resultate sind innerhalb dieser Arbeit ausgeschriebene und unabhängig geprüfte Herleitungen beziehungsweise Anwendungen bekannter Sätze. Eine neue Priorität gegenüber der Forschungsliteratur wird nicht beansprucht.

## 1. Was in dieser Runde hinzugekommen ist

Der stärkste neue arithmetische Schluss betrifft die markierte Kurve der möglichen invarianten Hodge-Linien. Sie erfüllt **keine nichttriviale Polynomgleichung mit algebraischen Koeffizienten**. Der Nachweis verwendet einen exakt berechneten transzendenten Laurentkoeffizienten, dessen Transzendenz aus einem bekannten Satz über Gammawerte folgt. Zusätzlich wurde bewiesen: Jede fest vorgegebene algebraische Polynomkurve trifft diese Hodgekurve auf dem reellen Parameterintervall nur endlich oft.

Eine zweite Aussage ist global auf der komplexen Parameterkurve: Bei jeder festen Schranke der primitiven integralen Selbstschnittzahl existieren nur endlich viele invariante Hodgeparameter. Das folgt aus Cattani–Deligne–Kaplan und einem kurzen Fermatjet-Argument. Insbesondere besitzt die gesamte Monodromiebahn unserer bereits algebraisch konstruierten Fermatklasse nur endlich viele globale Hodgeparameter.

Geometrisch ist der gesamte lineare Flächenansatz abgeschlossen: Außerhalb der Fermatfaser enthält keine endliche Dwork-Sextik eine lineare Ebene. Bei Fermat gibt es genau 3240 solche Ebenen. Darüber hinaus können dominante flache Flächenfamilien nur eine verschwindende primitive invariante Gesamtklasse liefern.

Der automatische Lauf R15 hatte unabhängig davon den rationalen Koordinatennormausschluss von R14 erheblich verschärft. Sein Ergebnis bis Norm 1000 wurde gelesen, mit dem Hauptstand abgeglichen und durch erneute Ausführung der exakten Intervallrechnung bestätigt. Die neue Runde setzt nicht einfach diese Suchgrenze höher.

## 2. Die Familie und der verbleibende Rest der Vermutung

Untersucht wird

\[
X_\psi:\quad \sum_{i=0}^{5}x_i^6-6\psi x_0x_1x_2x_3x_4x_5=0
\quad\subset\mathbf P^5_\mathbf C,
\qquad B=\mathbf A^1_\mathbf C\setminus\mu_6.
\]

Die Faser ist für \(\psi\in B\) glatt. Mit

\[
G=\ker(\mu_6^6\xrightarrow{\prod}\mu_6)/\mu_6,
\qquad e_G=\frac1{1296}\sum_{g\in G}g^*
\]

hat der primitive invariante Teil

\[
V_\mathbf Q=(R^4\pi_*\mathbf Q)_{\rm prim}^{G}
\]

Rang fünf und Hodgeprofil \((1,1,1,1,1)\). Seine reelle \((2,2)\)-Richtung ist eindimensional; eine rationale Hodgeklasse darin muss keineswegs existieren.

Der in R14 nachgelesene Motivsatz von Chatzistamatiou, Theorem 2.3 zusammen mit Proposition 1.2, erledigt alle nichtinvarianten rationalen Hodgeklassen jeder glatten Faser: Eine algebraische Korrespondenz verschiebt sie zu rationalen \((1,1)\)-Klassen, die nach Lefschetz durch Divisoren repräsentiert werden. Der Rücktransport liefert algebraische Flächen. Deshalb bleibt in dieser Familie ausschließlich die gegebenenfalls vorhandene primitive invariante rationale Hodge-Linie offen. Dies ist eine Anwendung veröffentlichter Mathematik, kein hier neu entdeckter Motivsatz. [1]

Ein Resultat für diese spezielle eindimensionale Familie würde die allgemeine Hodge-Vermutung noch nicht beweisen. Umgekehrt würde ein tatsächlich nichtalgebraischer rationaler Hodgevektor in einer einzigen ihrer glatten Fasern bereits ein Gegenbeispiel liefern.

## 3. Abgleich mit R15: der zertifizierte Ausschluss bis Norm 1000

Die geometrisch markierte rationale Basis aus R05/R14 heißt

\[
(\alpha,\beta_0,\beta_1,\beta_2,\beta_3),\qquad
L=\mathbf Z\alpha\oplus\bigoplus_{j=0}^{3}\mathbf Z\beta_j.
\]

\(L\) ist ein monodromiestabiles rationales Koordinatengitter. Es wurde nicht mit dem gesättigten integralen Betti-Gitter identifiziert. Auf \(I=(0,1)\) ist die reelle invariante Hodge-Linie eindeutig normiert als

\[
H(\psi)=A(\psi)\alpha+C(\psi)\beta_0+\beta_3,
\]

wobei \(C:I\to(-\infty,-1)\) strikt fallend und bijektiv ist. Die zugrunde liegenden Periodenformeln und die geometrische Markierung wurden in den vorherigen Runden hergeleitet.

R15 beweist mit rationalen Intervallen

\[
A(\psi)>\frac{97}{2}.
\]

Für einen primitiven ganzzahligen Koordinatenvektor \((a,b,0,0,d)\) auf einer rationalen Hodge-Linie darf \(d\ge1\) angenommen werden. Setze \(u=-b-d\ge1\). Die tatsächliche Schnittform liefert

\[
18Q=3a^2-1152d^2+3u^2+(58a-1152d)u.
\]

Unter \(Q\le1000\) erzwingt die neue Schranke \(d=1\), \(49\le a\le79\), \(1\le u\le7\). Die exakte Enumeration dieses bewiesenermaßen vollständigen Bereichs ergibt 77 Kandidaten. Für die sechs tatsächlich vorkommenden Werte \(C=b\) schließen strikte Intervallrechnungen jeweils sämtliche ganzzahligen \(A=a\) aus:

| \(C\) | Bewiesenes offenes Intervall für \(A\) | Ausgeschlossene Kandidaten |
|---:|:---:|---:|
| \(-2\) | \((73,74)\) | 25 |
| \(-3\) | \((56,57)\) | 19 |
| \(-4\) | \((51,52)\) | 14 |
| \(-5\) | \((49,50)\) | 10 |
| \(-6\) | \((48,49)\) | 6 |
| \(-7\) | \((48,49)\) | 3 |

Die geometrische Rotation überträgt dies auf alle sechs offenen radialen Segmente \(\zeta_6^j(0,1)\). Der Satz betrifft die Norm des primitiven Erzeugers in \(L\). Beliebige rationale Skalierung, tatsächliche integrale Betti-Normen, Zyklusgrade und Parameter außerhalb dieser Segmente werden damit nicht beschränkt.

Die R15-Rechnung enthält ausschließlich ganze Zahlen, rationale Zahlen und nach außen gerundete Intervalle. Der automatische Lauf dokumentiert zusätzlich eine unabhängige Gamma-Einschließung. In R16 wurden der Hauptalgorithmus und seine strikten Fehlergrenzen gelesen und der Hauptintervalllauf erfolgreich reproduziert. Die höherdimensionalen Galoiszählungen aus R15 werden mit ihrem ursprünglichen Prüfstatus übernommen; sie wurden hier nicht erneut berechnet.

## 4. Neue rationale Koordinaten für die Hodge-Linie

Führe die Koordinaten

\[
p=\frac{-C-1}{1-C},\qquad
z=\frac{A-\frac{29}{3}(C+1)}{1-C}
\tag{1}
\]

ein. Dies ist eine über \(\mathbf Q\) definierte birationale Transformation mit Umkehrung

\[
C=-\frac{1+p}{1-p},\qquad
A=\frac{2z-\frac{58}{3}p}{1-p}.
\tag{2}
\]

Auf \(I\) läuft \(p\) strikt von null bis eins. Eine rationale Hodge-Linie ist somit exakt ein Punkt

\[
p\in\mathbf Q\cap(0,1),\qquad z(p)\in\mathbf Q.
\tag{3}
\]

Das ist eine Rationalitätsbedingung in der bereits geometrisch festgelegten Betti-Basis. Eine nachträgliche transzendente Änderung dieser Basis wird nicht vorgenommen.

Die Perioden aus R11–R14 haben die Form

\[
f_m(\psi)=\psi^m H_m(\psi^6),\qquad
H_m(t)=\sum_{n\ge0}
\frac{((m+1)/6)_n^5}
{\prod_{j=1}^{5}((m+1+j)/6)_n}\,t^n.
\]

Mit \(P=f_2\), \(D=\sum_{m=0}^4(-1)^m d_mf_m\), \(B=P-2D\), \(N=B(-\psi)\) gelten die bekannten Wronskianformeln für \(A,C\). Die Gamma-Reflexion und -Duplikation reduzieren die fünf positiven Konstanten auf

\[
\tau=d_1=\frac{3\Gamma(1/3)^6}{4\pi^3},\qquad
d_0=\frac{\tau^2}{18},\quad d_2=\frac{16}{3},\quad
d_3=\frac8\tau,\quad d_4=\frac4{3\tau^2}.
\tag{4}
\]

Diese Identitäten folgen durch Einsetzen der Reflexions- und Duplikationsformeln in die zuvor geometrisch bestimmten Gammawerte. Sie wurden auch symbolisch mit formalen Symbolen für \(\pi\) und \(\Gamma(1/3)\) geprüft. [3]

Setze

\[
u=\frac{d_0f_0+d_4f_4}{P},\qquad
v=\frac{d_1f_1+d_3f_3}{P}.
\]

Aus \(B/P=-29/3-2u+2v\) und \(N/P=-29/3-2u-2v\) ergeben die beiden Periodenbedingungen unmittelbar

\[
p=\frac{v'}{u'},\qquad z=2(v-pu).
\tag{5}
\]

Die vollständige unabhängige Kontrolle mit den ursprünglichen Wronskiandeterminanten steht in der Periodennotiz.

## 5. Ein transzendenter Koeffizient verhindert jede algebraische Relation

Nur als Rechenhilfe setzen wir \(x=\psi/\tau\) und \(\kappa=\tau^6\). Die arithmetischen Koordinaten bleiben \(p,z\) aus (1). Die ersten Hypergeometriekoeffizienten sind exakt

\[
\left(\frac1{720},\frac4{315},\frac{81}{2240},
\frac{64}{945},\frac{625}{6048}\right).
\]

Daraus folgen

\[
\begin{aligned}
u&=\frac1{18x^2}+\frac43x^2-\frac{701\kappa}{362880}x^4+O(x^8),\\
v&=\frac1x+8x-\frac{473\kappa}{20160}x^5+O(x^7),\\
p&=9x-72x^3+216x^5+
\left(\frac{963\kappa}{2240}-1728\right)x^7+O(x^9).
\end{aligned}
\]

Insbesondere ist \(p'(0)=9/\tau\ne0\), sodass die lokale Umkehrung holomorph ist. Reiheninversion und (5) liefern

\[
\boxed{
z(p)=\frac9p+\frac{16}{9}p+\frac{40}{729}p^3
+\frac{368640-7\kappa}{34012224}p^5+O(p^7).
}
\tag{6}
\]

Die Rechnung wurde auf mehreren Wegen kontrolliert: aus den Periodendeterminanten, mit einer separaten symbolischen Reiheninversion und durch eine unabhängige Koeffizientenformel. Der nichtverschwindende Faktor vor \(\kappa\) ist jeweils exakt \(-7/34012224\).

**Bekannte arithmetische Eingabe.** Nesterenkos Corollary 5 in *Modular functions and transcendence questions* beweist insbesondere die algebraische Unabhängigkeit von \(\pi\) und \(\Gamma(1/3)\). Der Artikel weist für diese Zweier-Aussage bereits auf Chudnovskys frühere Arbeit hin. Damit ist

\[
\kappa=\left(\frac34\right)^6
\frac{\Gamma(1/3)^{36}}{\pi^{18}}
\]

transzendent: Eine algebraische Gleichung für diesen Quotienten würde eine nichttriviale algebraische Relation zwischen den beiden unabhängigen Zahlen erzeugen. Der Satz wurde im Original, Corollary 5 auf Seite 1321, überprüft. [4]

**Satz 1.** Der Keim \(z(p)\) ist nicht algebraisch über \(\overline{\mathbf Q}(p)\). Die markierte Hodgekurve erfüllt keine nichtnull Relation \(R(A,C)=0\) mit \(R\in\overline{\mathbf Q}[U,V]\).

**Beweis.** Der Keim

\[
w(p)=\frac{z(p)-9/p-(16/9)p-(40/729)p^3}{p^5}
\]

ist holomorph bei null und hat nach (6) einen transzendenten konstanten Wert. Wäre \(z\) algebraisch, wäre auch \(w\) algebraisch. Nach Beseitigung der Nenner gäbe es ein nichtnull \(P(p,Y)\in\overline{\mathbf Q}[p,Y]\) mit \(P(p,w(p))=0\). Teile die höchste gemeinsame Potenz von \(p\) aus. Dann ist \(P(0,Y)\ne0\). Auswertung bei null würde \(w(0)\) algebraisch machen, ein Widerspruch. Die birationale Transformation (1)–(2) überträgt den Schluss auf \(A,C\). \(\square\)

Dieser Satz verbietet eine algebraische Parametrisierung der gesamten Kurve über algebraischen Zahlen. Er verbietet **keinen einzelnen rationalen Punkt**. Auch Nichtalgebraizität über dem größeren Körper \(\mathbf C(p)\) wurde damit nicht bewiesen.

## 6. Jede feste algebraische Bedingung lässt nur endlich viele Schnittpunkte zu

**Satz 2.** Für jedes feste nichtnull \(R\in\overline{\mathbf Q}[U,V]\) ist

\[
\{\psi\in(0,1):R(A(\psi),C(\psi))=0\}
\]

endlich.

**Beweis.** Auf dem offenen Intervall ist die eingesetzte Funktion analytisch und nach Satz 1 nicht identisch null. Im Inneren sind ihre Nullstellen isoliert. Es bleiben mögliche Häufungen an den Endpunkten zu prüfen.

Bei \(\psi=0\) sind die Perioden holomorph, während \(A,C\) Quotienten ihrer Wronskiandeterminanten sind. Diese sind meromorph. Bei \(\psi=1\) erfüllt das Periodensystem

\[
\left(\partial_\psi^5-\psi(\psi\partial_\psi+1)^5\right)f=0.
\]

Die beiden höchsten Koeffizienten sind \(1-\psi^6\) und \(-15\psi^5\). Die Stelle ist regulär singulär, mit Indizialpolynom

\[
-3\rho(\rho-1)(\rho-2)(\rho-3)(2\rho-3).
\]

Entscheidend zusätzlich zu diesen Exponenten ist die bereits geometrisch bewiesene lokale Monodromie: die Picard–Lefschetz-Spiegelung \(T_0\) erfüllt \(T_0^2=1\). Auf der Doppelüberdeckung \(\xi=\sqrt{1-\psi}\) werden die Perioden daher einwertig. Reguläre Singularität liefert moderates Wachstum; die Perioden und ihre Ableitungen sind meromorph in \(\xi\). Folglich sind auch \(A,C\) und \(R(A,C)\) dort meromorph.

Ein nichtnull meromorpher Keim kann keine gegen seinen Mittelpunkt häufenden Nullstellen haben. Beide Endpunkte sind somit ausgeschlossen; auf dem verbleibenden kompakten inneren Intervall gibt es ebenfalls nur endlich viele Nullstellen. \(\square\)

Das Ergebnis erfasst auch eine feste algebraisch beschriebene unendliche Menge rationaler Richtungen mit unbeschränkten Normen. Es ist keine Endlichkeit aller rationalen Hodgepunkte: Die Vereinigung über alle unterschiedlichen Polynome ist weiterhin unbeschränkt. Auch die endlich vielen Schnittpunkte eines gegebenen Polynoms wurden hier nicht effektiv bestimmt.

**Zusatz: Uniformität bei festem Grad.** Für jeden festen Gesamtgrad \(D\) existiert sogar eine gemeinsame endliche Schranke \(N(D)\) für diese Schnittzahl, unabhängig von den algebraischen Koeffizienten von \(R\). In der Koordinate \(\xi=\sqrt{1-\psi}\) entfernt man die endlich vielen Randpole mit einem für Grad \(D\) festen Faktor. Die eingesetzten Monome bilden dann einen endlichdimensionalen Raum holomorpher Funktionen auf einer Umgebung von \([0,1]\). Gemeint ist der tatsächliche Bildraum; ein möglicher komplexer Relationskern wird herausquotientiert. Auf seiner kompakten Einheitssphäre enthält keine Funktion unendlich viele Nullstellen am Intervall. Rouchés Satz gibt um jede solche Funktion eine lokale gemeinsame Nullstellenschranke; eine endliche Überdeckung macht sie uniform. Satz 1 stellt sicher, dass ein nichtnull Polynom mit algebraischen Koeffizienten keine Nullfunktion liefert. Dieser Existenzbeweis berechnet \(N(D)\) nicht und liefert keine gemeinsame Schranke über alle Grade.

Die Periodennotiz enthält außerdem eine getrennte Normrechnung:

\[
\frac{Q(H,H)}{(1-C)^2}
=\frac{z^2}{6}+\frac{16}{27}p^2-16.
\]

Diese normierte Funktion ist strikt fallend und strikt konvex, von unendlich bis \(32/9\). Die unnormierte Funktion \(Q(H,H)\) wächst dagegen an beiden Enden gegen unendlich. Aus der Konvexität der ersten Normierung wird keine unbewiesene Eindeutigkeit des Minimums der zweiten abgeleitet.

## 7. Global endlich viele Hodgeparameter bei beschränkter integraler Norm

Verwende jetzt das tatsächliche integrale lokale System

\[
\Lambda=V_\mathbf Q\cap(R^4\pi_*\mathbf Z/{\rm tors}).
\]

Es ist nicht mit \(L\) gleichzusetzen. Die Schnittform \(Q\) ist auf reellen invarianten \((2,2)\)-Klassen positiv. Nach Tate-Twist um zwei liegt eine polarisierte integrale Variation vom Gewicht null vor.

**Fermatjet-Lemma.** Keine nichtnull flache invariante Klasse ist auf einer nichtleeren offenen Parametermenge überall vom Typ \((2,2)\).

Zum Beweis genügt die holomorphe Vierform \(\omega_\psi=\operatorname{Res}(\Omega/F_\psi)\). Ihre ersten fünf Ableitungen bei Fermat sind

\[
\left.\nabla_{\partial_\psi}^{j}\omega_\psi\right|_0
=6^j j!\operatorname{Res}
\frac{(x_0\cdots x_5)^j\Omega}{F_0^{j+1}},
\qquad j=0,\ldots,4.
\]

Die Monome sind im Jacobiring \(\mathbf C[x_0,\ldots,x_5]/(x_0^5,\ldots,x_5^5)\) nichtnull. Die fünf unterschiedlichen Hodgegrade machen sie unabhängig; sie bilden eine Basis des invarianten Raums. Eine flache Hodgeklasse auf einer offenen Menge hätte identisch verschwindende Paarung mit \(\omega\). Analytische Fortsetzung und fünf Ableitungen erzwingen Orthogonalität gegen diese ganze Basis. Nichtentartung der Schnittform macht die Klasse null.

**Satz 3.** Für jedes feste \(K\) ist die Menge der Paare

\[
(\psi,v),\qquad v\in\Lambda_\psi,\quad
v\text{ vom Typ }(2,2),\quad 0<Q(v,v)\le K,
\]

endlich.

Cattani–Deligne–Kaplan, Theorem 1.1, liefert für die Hodgevektoren mit Norm höchstens \(K\) einen algebraischen Raum, endlich über \(B\). Entfernt man die Nullsektion, könnte eine positive dimensionale Komponente nur die Basiskurve dominieren. Lokal entstünde dann eine nichtnull flache Hodgeklasse, entgegen dem Jet-Lemma. Alle verbleibenden Komponenten sind nulldimensional; wegen des endlichen Typs gibt es nur endlich viele Punkte. [2]

Diese Aussage gilt auf der gesamten komplexen glatten Basis, auch für Folgen, die sich entfernten Singularitäten oder unendlich nähern könnten. Eine feste Normschranke lässt keine solche unendliche Folge zu. Falls insgesamt unendlich viele invariante rationale Hodgeparameter existieren, müssen die Normen ihrer primitiven integralen Erzeuger unbeschränkt sein.

Für die explizite Fermatklasse gilt

\[
\alpha=\frac{[Z]}{108}-\frac{h^2}{6},\qquad
108\alpha=[Z]-18h^2\in\Lambda_0,\qquad
Q(108\alpha)=1944.
\]

Hier ist \(Z\) ein Orbit von 108 Fermatebenen. Die ganze Monodromiebahn hat daher nur endlich viele globale Hodgeparameter. Fermat gehört dazu; die sechs offenen radialen Segmente sind bereits durch R14/R15 ausgeschlossen. Andere mögliche Parameter dieser endlichen Menge sind damit noch nicht bestimmt.

Eine endliche algebraische Punktmenge über \(\mathbf C\) muss nicht über \(\overline{\mathbf Q}\) definiert sein. CDK liefert hier insbesondere keinen automatischen Beweis, dass alle diese Parameter algebraische Zahlen sind. Diese Trennung steht bereits ausdrücklich in der Einleitung des Originalartikels. [2]

## 8. Vollständiger Ausschluss linearer Ebenen außerhalb Fermat

**Satz 4.** Für jeden endlichen komplexen Parameter gilt

\[
X_\psi\text{ enthält eine lineare }\mathbf P^2
\quad\Longleftrightarrow\quad\psi=0.
\]

Der Ausschluss benötigt keine Glattheit. Sämtliche Ebenen auf \(X_0\) sind die gepaarten Fermatebenen; ihre Zahl beträgt \(15\cdot6^3=3240\).

Eine Ebeneneinbettung wäre durch sechs lineare Formen \(\ell_i\) auf einem dreidimensionalen Raum gegeben, die zusammen Rang drei haben und

\[
\sum_{i=0}^{5}\ell_i^6=6\psi\prod_{i=0}^{5}\ell_i
\tag{7}
\]

erfüllen.

**Erstes elementares Lemma.** Höchstens sieben sechste Potenzen paarweise nichtproportionaler Linearformen sind unabhängig. Man schränkt auf einen generischen Zweierraum ein, auf dem die Formen zu \(a_i(s+t_i t)\) mit verschiedenen \(t_i\) werden. Die ersten Koeffizienten bilden eine Vandermondematrix mit nichtverschwindender Determinante.

Wäre eine \(\ell_i\) null, verschwände das Produkt. Nach Gruppierung proportionaler Formen müsste jede Koeffizientensumme der sechsten Potenzen null sein. Jede Gruppe benötigte mindestens zwei Elemente. Bei höchstens fünf nichtnull Formen gäbe es höchstens zwei Richtungen, entgegen Rang drei.

Für \(\psi\ne0\) gruppiere deshalb die sechs nichtnull Formen als

\[
\sum_j A_jL_j^6=c\prod_jL_j^{m_j},\qquad c\ne0.
\]

Die Richtungen mit \(A_j\ne0\) heißen aktiv. Einschränkung auf eine aktive Gerade \(L_j=0\) und das Potenzenlemma zeigen: Die aktive Geradenanordnung darf keinen Punkt besitzen, durch den genau zwei aktive Geraden gehen. Ein solcher Punkt würde eine nichtnull einzelne Potenz ohne mögliche Auslöschung liefern. Inaktive Geraden ändern dieses Argument nicht.

**Zweites elementares Lemma.** Höchstens sechs komplexe Geraden ohne gewöhnliche Doppelpunkte müssen durch einen gemeinsamen Punkt gehen. Andernfalls wähle einen \(m\)-fachen Punkt mit \(m\ge3\) und eine Gerade außerhalb dieses Büschels. An ihren \(m\) verschiedenen Schnittpunkten mit dem Büschel wird jeweils mindestens eine weitere Gerade benötigt. Jede weitere Gerade kann nur einen dieser Punkte abdecken. Daher wären mindestens \(2m+1\ge7\) Geraden nötig.

Folglich liegen alle aktiven Formen in einem Zweierraum. Die linke Seite hängt von höchstens zwei Variablen ab. Auch jeder Faktor rechts muss davon abhängen: Der Grad des nichtnull Produktes in einer ergänzenden dritten Variable ist die Summe der entsprechenden nichtnegativen Faktorgrade. Links ist dieser Grad null. Damit liegen auch sämtliche inaktiven Faktoren im Zweierraum. Der Gesamtrang wäre höchstens zwei, ein Widerspruch.

Bei \(\psi=0\) erzwingt das erste Lemma mindestens zwei Elemente pro Proportionalitätsgruppe. Rang drei lässt bei sechs Formen ausschließlich \(2+2+2\) zu. Dies ergibt genau die Paarungen

\[
x_{i_1}=\rho_1x_{j_1},\quad
x_{i_2}=\rho_2x_{j_2},\quad
x_{i_3}=\rho_3x_{j_3},\qquad \rho_\nu^6=-1.
\]

Die 15 Paarungen und jeweils \(6^3\) Quotienten ergeben die behauptete Zahl. Eine Aussage über die Reduziertheit des Ebenen-Hilbertschemas wird nicht benötigt. Der vollständige Beweis einschließlich aller Nullform- und Auslöschungsfälle wurde separat gegengeprüft.

## 9. Welche Zykluskonstruktionen weiterhin möglich bleiben

Das Jet-Lemma hat eine konkrete geometrische Konsequenz. Ist \(\mathcal S\) eine flache Flächenfamilie auf einem nichtkonstanten glatten Kurvencover der Dworkbasis, so bilden ihre Fundamentalzyklen eine flache Betti-Klasse. Bei konstantem Grad \(d\) gilt deshalb überall

\[
e_G[\mathcal S_c]-\frac d6h^2=0.
\]

Dies kontrolliert auch singuläre Flächenfasern innerhalb glatter Dworkfasern sowie dominante Komponenten relativer Hilbertschemata. Der reguläre Gysin-Pullback identifiziert die spezialisierte globale Zyklusklasse mit dem Faserzyklus einschließlich seiner Vielfachheiten.

**Die Beschränkung auf den Gesamtzyklus ist wesentlich.** Zerfällt eine besondere Faser in mehrere Flächen, können einzelne Komponenten nichtnull invariante Projektionen besitzen, die sich in der Gesamtsumme aufheben. Solche tatsächlich speziellen Komponenten bleiben ein möglicher Konstruktionsweg. Das Ebenenargument schließt außerdem keine höhergradigen Flächen aus.

Für die Gegenbeweisrichtung bleibt das bereits frühere Kriterium präzise: Eine nichtnull rationale invariante Hodgeklasse an einem bewiesen transzendenten Parameter wäre nicht algebraisch. Eine algebraische Darstellung würde über einer relativen Hilbert-/Chowkomponente der über \(\overline{\mathbf Q}\) definierten Familie ausbreiten. Eine Komponente, deren Bild den transzendenten Parameter enthält, dominiert die Basiskurve und widerspricht nach Basiswechsel dem Jet-Lemma. In R16 wurde kein solcher Parameter gefunden.

Der Literaturabgleich prüft außerdem, warum ein direkter Verweis auf geometrische Zilber–Pink- oder Ax–Schanuel-Sätze die verbleibende Existenzfrage nicht erledigt. Die hier relevanten besonderen Stellen sind atypische Punkte mit Periodendimension null; die einschlägigen Endlichkeitssätze für positive Periodendimension erfassen sie nicht. Die konkrete Dimensionsrechnung und die tatsächlich geprüften Aussagen stehen in der Literaturnotiz. [5]

## 10. Prüfstatus und nächster konkreter Schritt

In diesem manuellen Lauf wurden drei neue exakte Programme tatsächlich erfolgreich ausgeführt: die unabhängige R16-Hauptprüfung, die Periodenprüfung und die Zyklusprüfung. Originalausgaben und Zertifikate liegen bei. Die allgemeine Transzendenzaussage, der CDK-Satz und die analytischen/geometrischen Beweise werden nicht als maschinell formalisiert ausgegeben. Die symbolischen Programme überprüfen die angegebenen algebraischen Schnittstellen; unabhängige mathematische Audits kontrollieren die Schlussketten.

Die nächsten Untersuchungen sollten zwei konkrete Fragen verfolgen:

1. Eine **spezielle nichtlineare Flächenkomponente** konstruieren und ihre primitive \(G\)-Mittelung nachweislich ungleich null berechnen. Eine über die ganze Basis transportierte Gesamtfamilie kann dies nicht leisten.
2. Die endlichen Hodgeparametermengen fester Monodromiebahnen tatsächlich identifizieren oder einen exakten Rationalitätssatz für einzelne Werte \(z(p)\) beweisen. Ein weiterer Koeffizient oder eine höhere numerische Suchgrenze allein entscheidet diese Wertefrage nicht.

Die verbleibende Lücke ist somit klar: Es wurde weder die Existenz einer neuen invarianten rationalen Hodge-Linie außerhalb Fermat bewiesen noch für alle denkbaren solchen Linien ein algebraischer Flächenvertreter konstruiert. Die neuen Aussagen grenzen den Suchraum ein und schließen konkrete Ansätze; sie sind kein allgemeiner Beweis und kein Gegenbeweis.

## Quellen und Dateien

1. A. Chatzistamatiou, *First coniveau notch of the Dwork family and its mirror*, Theorem 2.3 und Proposition 1.2. [Original](https://arxiv.org/pdf/0804.2472).
2. E. Cattani, P. Deligne, A. Kaplan, *On the locus of Hodge classes*, Theorem 1.1, Corollary 1.3 und Einleitung. [Original](https://arxiv.org/pdf/alg-geom/9402009).
3. NIST Digital Library of Mathematical Functions, Gamma-Reflexion und -Duplikation. [DLMF §5.5](https://dlmf.nist.gov/5.5).
4. Yu. V. Nesterenko, *Modular functions and transcendence questions*, Sbornik: Mathematics 187:9 (1996), 1319–1348, Corollary 5, S. 1321. [DOI](https://doi.org/10.1070/SM1996v187n09ABEH000158). Im Original nachgelesen; die frühere Zweier-Aussage von Chudnovsky ist auf S. 1322 eingeordnet.
5. G. Baldi, B. Klingler, E. Ullmo, *On the distribution of the Hodge locus*, Theorem 1.5, §3.1 und Conjecture 3.5. [Original](https://arxiv.org/pdf/2107.08838).
6. Griffiths' Residuenbeschreibung, die geometrische Betti-Markierung und lokale Monodromie: ausführliche Quellen und Beweise in den erhaltenen R05–R14-Unterlagen. [Griffiths 1966](https://publications.ias.edu/sites/default/files/residuecalci.pdf); [Katz, Another Look at the Dwork Family](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf).

Die vertiefenden Beweise und Audits heißen r15_perioden_normkurve.md, r15_invarianten_literatur.md, r15_invariante_zyklen.md und die zugehörigen Auditdateien. Ihr historischer Arbeitspräfix bleibt r15; sie gehören sämtlich zum manuellen Abschluss R16. Die automatische R15 liegt getrennt und unverändert bei. Die R14-Reproduktion erhält die vollständigen älteren Grundlagen.
