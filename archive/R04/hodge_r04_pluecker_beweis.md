# Hodge-Vermutung: R04 — Die zusätzliche Scroll-Richtung bleibt algebraisch

Stand: 4. Dezember 2026. Fortsetzung der Forschungsrunden R01–R03.

## Ergebnis und genaue Reichweite

Die in R03 nachgewiesene zusätzliche Hodge-Tangente ist im folgenden expliziten Fall tatsächlich integrierbar. Entlang der neuen Richtung wird die Klasse durch eine andere algebraische Fläche vertreten.

**Lokale Aussage.** Für die unten angegebene glatte quartische Vierfalt \(X_\tau\), \(\tau=1/100\), mit der balancierten Scrollfläche \(S_\tau\) ist der lokale analytische Hodge-Keim der markierten Klasse \(\alpha=[S_\tau]\) glatt, reduziert und von Kodimension 15 im 125-dimensionalen projektiven Quartikenraum. Jede nahe Klasse auf diesem Keim ist algebraisch. Außerhalb des lokalen Scrollzweigs liefert die Konstruktion eine vollständige Durchschnittsfläche Y vom Typ (2,2,2), für die

\[
\alpha=[Y]-h^2,\qquad
\beta:=\alpha-h^2=[Y]-2h^2.
\]

Die unmittelbar ausgeschriebenen Y sind singulär. Auf derselben glatten Vierfalt gibt es durch Variation in der gleichen Familie von Ebenen einer glatten Quadrik auch glatte vollständige Durchschnittsflächen derselben Klasse; diese sind K3-Flächen.

Damit liefert dieser konkrete lokale Versuch **kein Gegenbeispiel** zur rationalen Hodge-Vermutung. Die allgemeine Vermutung und beliebige andere Hodgeklassen der betreffenden Vierfalten werden nicht entschieden.

Dies ist eine ausgearbeitete eigene Spezialfallableitung aus bekannten Methoden, unabhängig gegengeprüft und durch exakte Rechnungen kontrolliert. Es wird keine erstmalige Entdeckung und keine formale Verifikation durch einen Beweisassistenten behauptet.

## 1. Ausgangsgeometrie und ein expliziter Glattheitsbereich

Setze \(w=(0,0,2,0,1,4)\). Für \(\tau\ne0\) ist \(S_\tau\) das Bild des Standardscrolls
\(\mathbb P^1\times\mathbb P^1\), eingebettet durch \(\mathcal O(1,2)\), unter \(x_i=\tau^{w_i}y_i\).
Schreibe

\[
\begin{aligned}
a&=x_0x_2-\tau^2x_1^2,&
b&=x_0x_4-\tau x_1x_3,\\
c&=x_0x_5-\tau^3x_1x_4,&
d&=\tau x_1x_4-x_2x_3,\\
e&=x_1x_5-\tau x_2x_4,&
f&=x_3x_5-\tau^2x_4^2.
\end{aligned}
\]

Die sechs Quadriken definieren \(S_\tau\) und erfüllen identisch

\[
\boxed{af-\tau be+cd=0.}
\]

Weiter seien

\[
B=x_0^2+x_4^2,\qquad
D=x_2^2+x_3^2,\qquad
E=x_1^2+x_5^2
\]

und

\[
F_\tau=bB-dD+eE.
\]

Diese Quartik enthält \(S_\tau\). Sie ist

\[
\begin{aligned}
F_\tau={}&x_0x_4(x_0^2+x_4^2)
+x_2x_3(x_2^2+x_3^2)
+x_1x_5(x_1^2+x_5^2)\\
&-\tau\{x_1x_3(x_0^2+x_4^2)
+x_1x_4(x_2^2+x_3^2)
+x_2x_4(x_1^2+x_5^2)\}.
\end{aligned}
\]

**Glattheitsbeweis über C.** Auf der komplexen Einheitssphäre führt die unitäre Transformation
\(u=(r+s)/\sqrt2,\ v=(r-s)/\sqrt2\) jeden Block
\(rs(r^2+s^2)\) in \((u^4-v^4)/2\) über. Für die Summe der drei Blöcke gilt daher

\[
\|\nabla F_0\|
=2\left(\sum_{i=0}^5|z_i|^6\right)^{1/2}
\ge\frac13
\quad\text{bei }\sum_i|z_i|^2=1.
\]

Der Koeffizient von \(-\tau\) ist eine Summe von sechs Monomen vom Grad vier. Für jedes solche Monom ist die Norm seines Gradienten auf der Einheitssphäre höchstens vier: Die Norm ist höchstens die Summe der Beträge der partiellen Ableitungen, und deren Exponenten summieren sich zu vier. Somit

\[
\|\nabla F_\tau\|\ge\frac13-24|\tau|.
\]

Insbesondere ist \(X_\tau=(F_\tau=0)\) für \(|\tau|<1/72\) glatt. Wir verwenden \(\tau=1/100\).
Für die später verwendete Familie \(F_\tau-uBE\) gilt sogar

\[
\|\nabla(F_\tau-uBE)\|
\ge\frac13-24|\tau|-16|u|.
\]

Bei \(\tau=1/100\) genügt \(|u|<7/1200\). Dies zertifiziert ausdrücklich einen komplexen Glattheitsbereich, nicht nur einen Test auf reelle Punkte.

## 2. Die Plücker-Konstruktion

Für sechs Variablen definiere

\[
\operatorname{Pf}(z)
=z_{12}z_{34}-z_{13}z_{24}+z_{14}z_{23}.
\]

Dies ist die Plücker-Gleichung der glatten Quadrik
\(\operatorname{Gr}(2,4)\subset\mathbb P^5\).
Die exakte Identität

\[
\boxed{
\operatorname{Pf}\bigl(a,\tau(b-uE),c-\tau uD,d,e-uB,f\bigr)
=\tau u(F_\tau-uBE)
}
\]

folgt durch Ausmultiplizieren aus \(af-\tau be+cd=0\).
Für \(\tau u\ne0\) enthält

\[
X_{\tau,u}=(F_\tau-uBE=0)
\]

daher die Fläche

\[
Y_{\tau,u}
:\quad a=b-uE=c-\tau uD=0.
\]

Sie ist eine echte vollständige Durchschnittsfläche dreier Quadriken und hat Grad acht.

**Warum die drei Gleichungen wirklich Kodimension drei haben.**
Ein gemeinsamer projektiver Nullpunkt aller sechs Quadriken in der Pfaffian-Darstellung wäre ein Singulärpunkt von \(X_{\tau,u}\): Alle Ableitungen ihrer quadratischen Kombination würden dort verschwinden. Bei glattem \(X_{\tau,u}\) gibt es einen solchen Punkt also nicht. Die sechs Quadriken definieren damit einen Morphismus

\[
\varphi:\mathbb P^5\longrightarrow\mathbb P^5,
\qquad \varphi^*\mathcal O(1)=\mathcal O(2).
\]

Dieser Morphismus ist endlich. Eine positive dimensionale Faser enthielte eine projektive Kurve, auf der das ample Bündel \(\mathcal O(2)\) zugleich trivial wäre. Da die star-Gleichungen \(z_{12}=z_{13}=z_{14}=0\) eine Ebene in der Plückerquadrik definieren, ist ihr Urbild rein zweidimensional. Drei Gleichungen von Kodimension drei im regulären Polynomring bilden eine reguläre Folge. Das beweist die CI-Aussage.

Die speziell ausgeschriebene Fläche ist singulär, zum Beispiel bei
\([0:0:0:0:1:0]\). Für das algebraische Klassenzertifikat ist ihre Glattheit nicht erforderlich.

## 3. Der entscheidende Klassenübergang

Sei \(\Pi=(x_0=x_1=0)\simeq\mathbb P^3\). Für \(u=0\) definieren die drei star-Minoren \(a,b,c\) nicht mehr nur eine Fläche: Ihr Träger ist \(S_\tau\cup\Pi\).
Es muss deshalb der flache Abschluss der Flächen \(Y_{\tau,u}\), \(u\ne0\), betrachtet werden.

Die erforderliche Aussage über seinen **Grenzzyklus** lautet

\[
\boxed{[Y_{\tau,0}]=[S_\tau]+[X_\tau\cap\Pi].}
\]

Hier ist keine unbewiesene Identität des gesamten Grenzschemas gemeint. Mögliche eingebettete Strukturen entlang der Schnittkurve sind für diese Kohomologieaussage unerheblich.

**Beweis an den generischen Punkten.**

Außerhalb \(\Pi\) definieren die drei star-Minoren den glatten Scroll regulär in Kodimension drei. Die gestörten drei Gleichungen bilden dort eine flache lokale Deformation; der Scroll erscheint im Grenzzyklus mit Multiplizität eins.

Auf \(\Pi\setminus S_\tau\) hat die aus den übrigen Spalten gebildete 2×3-Matrix Rang zwei. Auf einem Gebiet, wo ein entsprechender Minor invertierbar ist, lösen zwei der gestörten star-Gleichungen die beiden Normalvariablen zu \(\Pi\) als Vielfache von u. Die Plücker-Identität zeigt, dass die dritte Gleichung nach Division durch u und durch eine Einheit genau

\[
F_\tau|_\Pi+O(u)=0
\]

ist. Der restliche Grenzflächenzyklus ist folglich \(X_\tau\cap\Pi\) mit seiner Schnittmultiplizität.

Der Scroll hat Grad vier, der lineare Schnitt ebenfalls Grad vier. Ihre Summe erschöpft den Grad acht des vollständigen Durchschnitts; weitere Flächenkomponenten sind ausgeschlossen.

Im expliziten Beispiel ist

\[
F_\tau|_\Pi
=x_2\bigl(x_3(x_2^2+x_3^2)-\tau x_4x_5^2\bigr),
\]

ein reduzierter Quartikflächenzyklus für \(\tau\ne0\). Er besteht aus einer Ebene und einer kubischen Fläche. Seine Kohomologieklasse ist \(h^2\).

Somit gilt unter lokalem Paralleltransport in der glatten Vierfaltfamilie

\[
[Y_{\tau,u}]=[S_\tau]+h^2.
\]

Für die markierte Scrollklasse und ihren primitiven Anteil erhalten wir

\[
\boxed{
\alpha_u=[Y_{\tau,u}]-h^2,\qquad
\beta_u=[Y_{\tau,u}]-2h^2.
}
\]

Beide sind algebraische Zyklenklassen. Die erlaubten Differenzen sind wesentlich: Die Hodge-Vermutung verlangt keine effektive Darstellung einer beliebigen Klasse.

## 4. Die Familie verlässt tatsächlich die Scroll-Inzidenz

Eine algebraische Familie allein könnte innerhalb des bereits bekannten Scrollzweigs liegen. Deshalb wurde die Transversalität separat und exakt geprüft.

Wechsle zu Standardscroll-Koordinaten \(x_i=\tau^{w_i}y_i\) und teile \(F_\tau\) durch \(\tau\).
Seien \(q_{ij}\) die sechs Minoren von

\[
\begin{pmatrix}
y_0&y_1&y_3&y_4\\
y_1&y_2&y_4&y_5
\end{pmatrix}.
\]

Setze

\[
A=y_0^2+\tau^2y_4^2,\quad
B'=\tau^4y_2^2+y_3^2,\quad
C=y_1^2+\tau^8y_5^2.
\]

Dann ist die Ausgangsquartik

\[
F=q_{13}A-\tau q_{23}B'+\tau^3q_{24}C.
\]

Wähle \(Q_{13}=-\tau^3C,\ Q_{14}=-\tau B',\ Q_{24}=-A\), die anderen Q gleich null.
Es gilt

\[
\operatorname{Pf}(q+\epsilon Q)
=\epsilon F+\epsilon^2G,\qquad
G=-\tau^3AC.
\]

Diese Familie entspricht nach einer nichtverschwindenden Skalierung des Deformationsparameters der Familie aus Abschnitt 2.

In den Scrollparametern

\[
y=(s_0t_0^2,s_0t_0t_1,s_0t_1^2,
s_1t_0^2,s_1t_0t_1,s_1t_1^2)
\]

definiere

\[
\ell_\tau(H)=
\tau^5[s_0^4t_0^6t_1^2]H+
[s_0^4t_0t_1^7]H.
\]

Die Klammern bezeichnen Koeffizienten von Monomen. Direkte Ableitung liefert

\[
\ell_\tau(y_j\partial_iF|_S)=0
\quad(0\le i,j\le5),
\]

aber

\[
\boxed{\ell_\tau(G|_S)=-\tau^8\ne0.}
\]

Zur Nachprüfung genügen am Rand \(s_1=0\) die drei Ableitungen

\[
\partial_3F=-y_0^2y_1+\tau^5y_2^3,\quad
\partial_4F=y_0^3-\tau^5y_1y_2^2-\tau^3y_1^2y_2,\quad
\partial_5F=\tau^3y_1^3.
\]

Alle anderen relevanten Beiträge verschwinden am Rand. Die beiden ausgewählten Koeffizienten heben sich nach Multiplikation mit \(y_0,y_1,y_2\) jeweils auf.

Projektive Koordinatenänderungen spannen sämtliche 29 eingebetteten Scroll-Tangentialrichtungen auf, da der balancierte Scroll eine offene PGL-Bahn mit Stabilisatordimension sechs besitzt. Das Funktional beweist somit, dass G nicht im Tangentialraum der Scroll-Inzidenz liegt.

Die unabhängige Matrixkontrolle bei \(\tau=1/100\) bestätigt exakt

\[
\operatorname{rang}M_{45\times36}=29,\qquad
\operatorname{rang}(M\mid G|_S)=30.
\]

Das Funktional nimmt dort den Wert \(-1/10^{16}\) an.

## 5. Der gesamte lokale Hodge-Keim an der geprüften Stelle

Aus R03 werden zwei bereits begründete Zahlen verwendet:

- Der lokale Scroll-Inzidenzzweig C ist glatt von Dimension 109.
- Die Ableitung der 21 Hodge-Periodengleichungen der markierten Klasse hat Rang 15. Ihr gemeinsamer Tangentialraum im projektiven Quartikenraum hat daher Dimension 110.

Die Konstruktion aus Abschnitt 2 lässt sich lokal mit C variieren. Balancierte Scrolls bilden eine offene PGL-Bahn, also können ihre Minorquadriken q(c) holomorph gewählt werden. Die Abbildung

\[
(Q_{ij})\longmapsto d\operatorname{Pf}_{q(c)}(Q)
\]

ist auf \(H^0(I_{S_c}(4))\) surjektiv, weil die sechs Minorquadriken das Scrollideal erzeugen. Sie hat konstanten Rang 81 und besitzt lokal eine holomorphe Rechtsinverse. Eine vorgegebene Lösung Q am Ausgangspunkt lässt sich durch Addition einer holomorphen Kernsektion beibehalten.

Damit entsteht eine holomorphe Familie

\[
\Phi:C\times\Delta\longrightarrow
\{\text{glatte Quartiken}\},
\qquad
(c,u)\longmapsto F(c)+u\,\operatorname{Pf}(Q(c)).
\]

Ihre Werte liegen im Hodge-Keim: Bei \(u=0\) ist die Klasse \([S_c]\) algebraisch; bei \(u\ne0\) liefert der bewiesene Grenzzyklus die Darstellung \([Y_{c,u}]-h^2\).
Alle Klassen werden in einer einfach zusammenhängenden lokalen Umgebung markiert, sodass keine Monodromie-Verwechslung entsteht.

Wegen der geprüften Transversalität hat \(d\Phi\) am Ausgangspunkt Rang 110. Ihr Bild ist dort ein glatter 110-dimensionaler analytischer Keim M.

Wähle 15 Periodengleichungen mit unabhängigen Ableitungen. Ihr gemeinsamer Nullraum ist nach dem impliziten Funktionensatz ein glatter 110-dimensionaler Keim M₀. Es gilt M⊂M₀. Die Parametrisierung hat auf M₀ invertierbares Differential, also sind beide Keime gleich. Die übrigen sechs Periodengleichungen verschwinden auf M und deshalb identisch auf M₀.

Folglich ist der vollständige Hodge-Keim glatt und reduziert von Kodimension 15. Die Familie \(\Phi\) überdeckt ihn lokal; jede markierte Klasse auf diesem Keim hat die oben angegebene algebraische Darstellung.

**Gültigkeitsbereich:** die konkret geprüfte Quartik mit \(\tau=1/100\) und eine offene Umgebung dieser Stelle in der Scroll-Inzidenz. Eine Ausweitung auf jede Quartik mit Scroll oder alle globalen Hodge-Komponenten wird hier nicht behauptet.

## 6. Glatte K3-Repräsentanten auf den neuen Fasern

Für \(u\ne0\) gibt die basispunktfreie Sechsergruppe von Quadriken aus Abschnitt 2 einen endlichen Morphismus \(\varphi:\mathbb P^5\to\mathbb P^5\), mit

\[
X_{\tau,u}=\varphi^{-1}(Q^4),
\qquad Q^4=\operatorname{Gr}(2,4).
\]

Eine der beiden zusammenhängenden Familien maximaler Ebenen auf \(Q^4\) ist durch \(\mathbb P^3\) parametrisiert: Zu einer festen Geraden \(\ell\subset\mathbb C^4\) gehören alle zweidimensionalen Unterräume, die \(\ell\) enthalten. Diese bilden eine Ebene.

Die Inzidenz U dieser Ebenen über \(Q^4\) ist ein glatter \(\mathbb P^1\)-Bündelmorphismus nach \(Q^4\). Daher ist

\[
X_{\tau,u}\times_{Q^4}U
\]

glatt. Die Projektion nach dem Parameterraum \(\mathbb P^3\) ist dominant. Generische Glattheit in Charakteristik null liefert eine glatte Urbildfläche für eine allgemeine Ebene der gewählten Familie.

Die Urbilder sind vollständige Durchschnitte dreier Quadriken. Alle Ebenen derselben Familie besitzen dieselbe Zyklusklasse; ihre Urbilder ebenfalls. Für die Flachheit kann außerdem verwendet werden: Der endliche Morphismus zwischen den glatten gleichdimensionalen projektiven Räumen ist flach; die zugehörigen Urbildfamilien sind somit flach.

Eine glatte CI vom Typ (2,2,2) in \(\mathbb P^5\) hat nach Adjunktion triviales kanonisches Bündel und nach der Koszulauflösung \(H^1(\mathcal O)=0\), also ist sie eine K3-Fläche. Sie ersetzt die singuläre zuerst ausgeschriebene CI, ohne ihre Kohomologieklasse zu ändern.

Kontrolle:

\[
\deg Y=8,\quad
[Y]^2=([S]+h^2)^2=20+8+4=32,\quad
([Y]-2h^2)^2=16.
\]

Dies stimmt auch mit \(c_2(N_{Y/X})=4H^2\) aus der Normalfolge der CI überein.

## 7. Unabhängige exakte Periodenkontrollen

Vor der geometrischen Konstruktion wurde der Scroll flach zu vier Ebenen degeneriert.
Bei \(\tau=0\) ist das Ideal

\[
I_0=(x_0x_2,x_0x_4,x_0x_5,x_2x_3,x_1x_5,x_3x_5).
\]

Die vier Koordinatenebenen haben Indexmengen
\(\{0,1,3\},\{1,3,4\},\{1,2,4\},\{2,4,5\}\).
Ihr simplizialer Komplex hat f-Vektor (1,6,9,4), also Hilbertserie

\[
\frac{1+3z}{(1-z)^3},
\]

genau die des Scrolls. Die sechs gewichteten Minoren geben deshalb eine flache Familie: Jeder graduierte Teil über \(\mathbb Q[\tau]\) hat generischen Rang gleich seiner Faserdimension bei null, also keine \(\tau\)-Torsion; außerhalb null ist die Familie diagonal trivialisiert.

Nach einem rationalen linearen Koordinatenwechsel ist \(8F_0\)

\[
F_{\rm diag}=-z_0^4+z_1^4-z_2^4+z_3^4-z_4^4+z_5^4.
\]

Die Ebenen besitzen die drei Paarzeichen +++, −++, −−+, −−−.
Setze \(A_i=z_{2i}^2+z_{2i+1}^2,\ B_i=z_{2i}z_{2i+1}\).
Das Zykluspolynom der Summe der vier Ebenen, bis auf einen gemeinsamen nichtverschwindenden Faktor, ist

\[
P=B_0A_2(A_1+B_1)+A_0B_2(A_1-B_1)+2B_0B_1B_2.
\]

Es folgt aus den Jacobideterminanten der vollständigen Durchschnittsdarstellungen der einzelnen Ebenen. Relative Vorzeichen sind dabei mitgeführt.

Im Jacobianring
\(R=\mathbb Q[z_0,\ldots,z_5]/(z_0^3,\ldots,z_5^3)\)
wurde ausgeführt:

| Kontrolle | Umfang | Ergebnis |
|---|---:|---:|
| Multiplikation \(P:R_4\to R_{10}\) | 21×90 | Rang 15 |
| Maclean-Form auf dem 75-dimensionalen Kern | alle 2850 symmetrischen Basispaare | null |
| Kubischer Rest nach quadratischer Elimination | alle 73150 symmetrischen Basistripel | null |
| Plücker-Transversalität bei \(\tau=1/100\) | rationale 45×36-Matrix und Zusatzspalte | Rang 29→30 |

Die Periodenreduktion wurde separat implementiert. Für ein Monom \(z^e\) mit Polordnung k gilt bei \(e_i\ge3\)

\[
I(e,k)=\frac{e_i-3}{4s_i(k-1)}I(e-4e_i^{\rm basis},k-1),
\quad s_i=(-1)^{i+1};
\]

bei \(e_i=3\) ist der Wert null. Endgültige Monome vom Hodge-Typ ungleich (2,2) paaren zu null mit dem Zyklus; in Polordnung drei wird die Soclepaarung mit P verwendet. Diese Termination und Hodge-Typ-Aussage betreffen das diagonale Fermat-Modell.

Nur zusätzlich wurden einige Richtungen vierter Ordnung geprüft; daraus wird kein vollständiges quartisches Nullzertifikat behauptet. Nach der geometrischen Integration wurden weitere optionale Taylorprüfungen eingestellt.

Die Nullwerte am Zentralmodell allein hätten keinen Nullwert bei \(\tau\ne0\) bewiesen. Die allordentliche Integration an den glatten Scrollstellen folgt aus der algebraischen Konstruktion der Abschnitte 2–5.

## 8. Konsequenz für die Gegenbeweis-Suche

Der frühere Versuch konnte nur ausschließen, dass eine bestimmte Scrollfläche mitdeformiert. Jetzt wurde ein anderer algebraischer Vertreter konstruiert. Damit ist die konkrete lokale Gegenbeweisidee an der geprüften Stelle beendet.

Ein allgemeineres Ausschlusskriterium für sämtliche algebraischen Vertreter lässt sich aus einem Spreadargument ableiten.
Sei \(\mathcal X\to B\) glatt projektiv über \(\overline{\mathbb Q}\), B glatt von Dimension n, \(b\in B(\mathbb C)\), und \(\alpha\) eine rationale Hodgeklasse in der Faser.
Setze

\[
d=\operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(b),
\quad
\theta_\alpha(v)=\operatorname{KS}(v)\mathbin{\lrcorner}\alpha
\in H^{p-1,p+1}(X_b),
\quad r=\operatorname{rang}\theta_\alpha.
\]

\(\theta\) ist die infinitesimale Hodge-Bedingung; es ist NICHT die volle Gauss–Manin-Ableitung einer flachen Sektion, die definitionsgemäß null wäre.

Dann gilt die notwendige Bedingung

\[
\boxed{\alpha\text{ algebraisch}\ \Longrightarrow\ d+r\le n.}
\]

**Beweis.** Eine hypothetische endliche rationale Zyklendarstellung bestimmt einen Punkt z eines endlichen Produkts relativer Hilbert-Schemata über \(\overline{\mathbb Q}\).
Sei V die \(\overline{\mathbb Q}\)-Zariski-Hülle von b und T die entsprechende Hülle von z. Dann \(\dim V=d\), und T→V ist dominant. Die beiden Punkte sind jeweils \(\overline{\mathbb Q}\)-generisch auf ihren Hüllen. In Charakteristik null liegt z deshalb im glatten Morphismuslokus, b im glatten Lokus von V. Eine lokale analytische Sektion verbreitet alle beteiligten Zyklen gleichzeitig über V. Ihre rationale Klassenrelation bleibt beim Paralleltransport erhalten. Also \(T_bV\subseteq\ker\theta_\alpha\), und \(d\le n-r\). Dieser Beweis erlaubt beliebige Grade, Nenner, Vorzeichen und singuläre Vertreter.

Auf einer Kurve würde bereits ein transzendenter Basispunkt mit einer rationalen Hodgeklasse und \(\theta_\alpha\ne0\) einen Gegenbeweis liefern. Ein solcher Datensatz wurde nicht gefunden.

Die Scrollklasse ist für diese arithmetische Strategie ungeeignet: Sie ist algebraisch, also absolut Hodge. Delignes Principle B bewahrt diese Eigenschaft beim Hodge-Transport. Voisins Lemma 1.4 zeigt, dass bereits schwach absolute Klassen Hodge-Loci über \(\overline{\mathbb Q}\) haben. Ein isolierter Schnitt mit einer über \(\overline{\mathbb Q}\) definierten Kurve ist dann ein \(\overline{\mathbb Q}\)-Punkt. Die Suche müsste eine neue Klasse außerhalb dieses Hindernisses finden.

## 9. Quellen und Reproduktion

Die Plücker-Konstruktion, das Koeffizientenfunktional, der lokale Keimschluss und das Spreadkriterium sind oben als eigene Ableitungen ausgeführt. Benutzte allgemeine Theorie:

- Buchweitz–Flenner, A Semiregularity Map for Modules and Applications to Deformations, insbesondere Corollary 4.12, Lemma 4.13 und §8:
  https://www.cambridge.org/core/services/aop-cambridge-core/content/view/712BFB5F73E0C38B4B32206699B0277F/S0010437X03100413a.pdf/div-class-title-a-semiregularity-map-for-modules-and-applications-to-deformations-div.pdf
- Duque Franco–Villaflor Loyola, On fake linear cycles inside Fermat varieties, §6, Theorem 6.1 nach Maclean:
  https://arxiv.org/pdf/2112.14818
- Voisin, Hodge loci and absolute Hodge classes, Lemma 1.4:
  https://arxiv.org/pdf/math/0605766
- Voisin, Hodge loci, Lemma 5.8 (Principle B), sowie die Darstellung des Hilbert-Spreadarguments:
  https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeloci.pdf
- Saito–Schnell, Fields of definition of Hodge loci, Theoreme 1–2:
  https://www.math.stonybrook.edu/~cschnell/pdf/papers/HL.pdf
