# R19 — Ein konkreter geometrischer Versuch auf der Faser ψ = 5/3

## Ergebnis und Reichweite

Untersucht wird

\[
X_{5/3}:\quad \sum_{i=0}^5x_i^6-10\prod_{i=0}^5x_i=0.
\]

Der Ansatz ergibt tatsächlich zerfallende Konikschnitte, eine Hilfsparameter-Diskriminante mit Quadratsklasse **19** und ein explizites K3-Modell. Die entscheidenden Flächen liefern dennoch keine nichtnull primitive \(G\)-invariante Klasse:

1. Eine ganze neue Einparameterfamilie linearer \(\mathbf P^3\)-Schnitte ist irreduzibel. Das wird für alle \(\psi\ne0\), \(\psi^6\ne1\) bewiesen, nicht durch einen endlichen Scan. Die generischen Lagen haben sechs verschiedene Koordinatenrichtungen und waren durch den Vier-Richtungen-Satz aus R17 nicht erfasst.
2. Der zugehörige Rang-eins-Determinantalansatz liefert eine integral definierte Fläche vom Grad 18, ein endliches Cover vom Grad 12 einer glatten K3-Fläche und die exakte Klasse \(3h^2\). Auch bei \(\psi=5/3\) zerfällt diese Fläche nicht.

Kein allgemeiner Quadrikenausschluss, kein neuer nichtnull invarianter Hodgezyklus, keine Asai-Korrespondenz und kein Neuheitsanspruch werden daraus abgeleitet.

## 1. Die konkrete P³-Familie und ihre plausiblen Hebelagen

Für \(\kappa\in\mathbf C\) sei

\[
L_\kappa=V\bigl(x_3-x_4-\kappa(x_0-x_1),\,
x_3-x_5-\kappa(x_0-x_2)\bigr)\simeq\mathbf P^3.
\]

Eine Parametrisierung ist

\[
[x:y:z:t]\longmapsto
[x:y:z:\kappa x+t:\kappa y+t:\kappa z+t].
\tag{1.1}
\]

Für \(\kappa\ne0\) sind die sechs Koordinatenformen paarweise nichtproportional. Die Familie ist durch die gleichzeitige Permutation beider Dreierblöcke symmetrisch. Ihr Abschluss bei \(\kappa=\infty\) ist durch Vertauschen der beiden Blöcke zum Fall \(\kappa=0\) äquivalent.

Setze

\[
S=x^6+y^6+z^6,\qquad P=xyz,
\]

und bezeichne das eingeschränkte Sextikpolynom mit \(F_{\kappa,\psi}(x,y,z,t)\). Die ersten beiden transversalen Koeffizienten sind exakt

\[
F_0:=F_{\kappa,\psi}|_{t=0}
=(1+\kappa^6)S-6\psi\kappa^3P^2,
\tag{1.2}
\]

\[
F_1:=\left.\frac{\partial F_{\kappa,\psi}}{\partial t}\right|_{t=0}
=6\kappa^5(x^5+y^5+z^5)
-6\psi\kappa^2P(xy+xz+yz).
\tag{1.3}
\]

Die Wahl \(\psi=5/3\) hat in diesem Ansatz eine konkrete Besonderheit. Bei \(\kappa^3=3\) oder \(\kappa^3=1/3\) gilt

\[
F_0=(1+\kappa^6)\bigl(x^6+y^6+z^6-3x^2y^2z^2\bigr).
\]

Mit einer primitiven dritten Einheitswurzel \(\omega\) zerfällt der zweite Faktor in drei glatte Koniken:

\[
Q_j=x^2+\omega^j y^2+\omega^{2j}z^2,
\quad j=0,1,2,
\qquad
F_0=(1+\kappa^6)Q_0Q_1Q_2.
\tag{1.4}
\]

Das liefert reproduzierbare **Kurven** auf \(X_{5/3}\), beispielsweise durch die Ideale

\[
I(C_{\kappa,j})=
\bigl(x_3-\kappa x_0,\ x_4-\kappa x_1,\ x_5-\kappa x_2,\
x_0^2+\omega^j x_1^2+\omega^{2j}x_2^2\bigr).
\tag{1.5}
\]

Eine plausible Frage ist, ob ein Faktor aus (1.4) in Richtung \(t\) zu einer Quadrikfläche in \(X_{5/3}\cap L_\kappa\) gehoben werden kann. Der folgende Satz entscheidet diese Frage und sämtliche übrigen \(\kappa\)-Lagen derselben Familie.

## 2. Vollständiger Irreduzibilitätssatz für diese P³-Familie

**Satz A.** Für \(\psi\ne0\), \(\psi^6\ne1\) und jedes \(\kappa\in\mathbf P^1\) ist \(X_\psi\cap L_\kappa\) eine reduzierte irreduzible Sextikfläche. Deshalb enthält dieser Schnitt keine echte Quadrik-, Kubik- oder andere Flächenkomponente. Seine Klasse auf der glatten Vierfalt ist \(h^2\), mit verschwindendem primitivem \(G\)-Mittelwert.

### 2.1 Der reguläre Ebenenschnitt

Zunächst sei \(A=1+\kappa^6\ne0\). Setze

\[
\lambda=\frac{6\psi\kappa^3}{A},\qquad
F_0=A(S-\lambda P^2).
\]

Die ebene Sextik \(S-\lambda P^2=0\) ist glatt, falls \(\lambda^3\ne27\). Denn eine Singularität kann keine Nullkoordinate haben, wie die drei partiellen Ableitungen unmittelbar zeigen. Bei nichtnull Koordinaten erzwingen sie

\[
3x^6=3y^6=3z^6=\lambda P^2,
\]

und nach Multiplikation \(\lambda^3=27\). Eine glatte ebene Kurve ist irreduzibel: Zwei positive-gradige Komponenten würden sich schneiden und dort eine Singularität erzeugen.

Eine Faktorisierung \(F_{\kappa,\psi}=GH\) in positive homogene Grade würde bei \(t=0\) eine Faktorisierung von \(F_0\) liefern. Kein Faktor kann auf \(t=0\) identisch verschwinden, da \(t\) das nichtnull \(F_0\) nicht teilt. Deshalb ist \(F_{\kappa,\psi}\) in diesem Fall irreduzibel.

### 2.2 Der kritische Ebenenschnitt: der erste Jet verhindert jede Trennung

Bleibt \(\lambda=3\eta\), \(\eta^3=1\). Es gilt

\[
F_0=A\prod_{j=0}^2Q_j,
\qquad
Q_j=x^2+\omega^j y^2+\omega^{2j}\eta z^2.
\tag{2.1}
\]

Diese Koniken sind glatt und paarweise verschieden. Je zwei schneiden sich in vier verschiedenen Punkten ohne Nullkoordinaten, und es gibt keinen dreifachen Schnittpunkt. Das folgt auch durch die endliche Abbildung

\[
[x:y:z]\longmapsto[X:Y:Z]=[x^2:y^2:\eta z^2],
\]

unter der die Koniken zu drei verschiedenen Geraden mit nichtkonkurrenter Anordnung werden; über deren Schnittpunkten ist die Abbildung unverzweigt.

An jedem dieser Schnittpunkte kann projektiv so normiert werden, dass

\[
x^6=y^6=z^6=1,\qquad P^2=\eta^{-1}.
\]

Deshalb vereinfacht sich (1.3) dort zu

\[
F_1=6\kappa^2(\kappa^3-\psi\eta^{-1})
\left(\frac1x+\frac1y+\frac1z\right).
\tag{2.2}
\]

Der Vorfaktor ist nichtnull. Hier ist \(\kappa\ne0\), und die kritische Beziehung lautet für \(u=\kappa^3\)

\[
u^2-2\psi\eta^{-1}u+1=0.
\]

Wäre auch \(u=\psi\eta^{-1}\), so wäre \(\psi^2\eta^{-2}=1\), also \(\psi^6=1\), im Widerspruch zur Voraussetzung.

Unter den vier Schnittpunkten eines beliebigen Konikenpaars gibt es mindestens einen mit nichtnull Klammer in (2.2). Nach Fixieren von \(x\ne0\) unterscheiden sich die vier Punkte durch die beiden unabhängigen Vorzeichen von \(y,z\). Die vier Werte \(1/x\pm1/y\pm1/z\) können nicht alle null sein: Ihre Summe ist \(4/x\ne0\).

Angenommen, \(F=GH\) wäre dennoch reduzibel. Da \(F_0\) das reduzierte Produkt dreier irreduzibler Koniken ist, teilen \(G_0,H_0\) diese drei Faktoren in zwei nichtleere Teilmengen. Wähle je eine Konik aus verschiedenen Teilmengen. An sämtlichen Schnittpunkten dieses Paars wäre

\[
F_1=G_1H_0+G_0H_1=0.
\]

Das widerspricht dem gerade gefundenen Schnittpunkt mit \(F_1\ne0\). Somit ist auch in sämtlichen kritischen Lagen das ganze Sextikpolynom irreduzibel.

Für die besonders einfachen Lagen \(\psi=5/3,\kappa^3=3\) ergeben sich bereits die folgenden exakten Gegenwerte:

| Konikenpaar | Schnittpunkt \([x:y:z]\) | Wert von \(F_1\) |
|---|---|---|
| \(Q_0,Q_1\) | \([1:-\omega^2:\omega]\) | \(-16\kappa^2\omega\) |
| \(Q_0,Q_2\) | \([1:-\omega:\omega^2]\) | \(-16\kappa^2\omega^2\) |
| \(Q_1,Q_2\) | \([1:1:1]\) | \(24\kappa^2\) |

Bei \(\kappa^3=1/3\) wechseln diese drei Werte ihr Vorzeichen. Alle sind nichtnull.

### 2.3 Der degenerierte Ebenenschnitt mit κ⁶ = −1

Jetzt ist

\[
F_0=-6\psi\kappa^3x^2y^2z^2\ne0.
\]

Bei einer Faktorisierung \(F=GH\) müssten wegen eindeutiger Faktorisierung

\[
G_0=\gamma x^ay^bz^c,\qquad
H_0=\gamma'x^{2-a}y^{2-b}z^{2-c}
\]

gelten, mit nichtnull Konstanten \(\gamma,\gamma'\) und Exponenten aus \(\{0,1,2\}\). An jedem der drei Koordinateneckpunkte hat (1.3) den Wert \(6\kappa^5\ne0\). Deshalb dürfen \(G_0,H_0\) dort nicht gleichzeitig verschwinden.

Am Eckpunkt \([1:0:0]\) verlangt dies \((b,c)=(0,0)\) oder \((2,2)\). Die anderen beiden Eckpunkte verlangen die entsprechenden Bedingungen an \((a,c)\) und \((a,b)\). Zusammen folgt, dass alle drei Exponenten null oder alle drei gleich zwei sind. Dann hätte einer der beiden homogenen Faktoren Grad null. Das widerspricht der angenommenen echten Faktorisierung.

Damit sind alle endlichen \(\kappa\) erledigt. Der Fall \(\infty\) folgt durch Vertauschen der Dreierblöcke aus \(\kappa=0\). Irreduzibilität impliziert hier Reduziertheit. Da der Schnitt durch zwei Hyperflächen vom Grad eins entsteht, ist seine Klasse \(h^2\). \(\square\)

## 3. Warum das Feld Q(√19) im Ansatz tatsächlich erscheint

Die kritischen Lagen \(\lambda^3=27\) erfüllen bei \(\psi=5/3\), mit \(u=\kappa^3\),

\[
27(1+u^2)^3-1000u^3=0.
\]

Die exakte Faktorisierung lautet

\[
(u-3)(3u-1)
\underbrace{(9u^4+30u^3+118u^2+30u+9)}_{f(u)}.
\tag{3.1}
\]

Für den quartischen Faktor ergibt sich

\[
\operatorname{disc} f=108591840000=75600^2\cdot19.
\tag{3.2}
\]

Der Zusammenhang ist auch ohne große Diskriminantenrechnung sichtbar. Die beiden nichtreellen Kubikwurzelzweige führen über \(\mathbf Q(\omega)\) auf quadratische Gleichungen, deren Radikanden proportional zu \(25\omega-9\) und \(25\omega^2-9\) sind. Ihr Produkt ist

\[
(25\omega-9)(25\omega^2-9)=49\cdot19.
\]

Somit enthält der Zerfällungskörper dieses Hilfspolynoms \(\mathbf Q(\sqrt{19})\). Das ist eine exakte Eigenschaft der konstruierten Konikparameter. Sie identifiziert weder dieses Hilfsfeld mit einem Endomorphismenfeld eines Motivs noch eine Korrespondenz mit der vermuteten Asai-Zerlegung. Satz A schließt gerade auch diese feldpassenden Hebelagen vollständig aus.

## 4. Ein expliziter determinantal definierter Flächenversuch

Betrachte die Segre-Dreifalt

\[
\Sigma=\mathbf P^2\times\mathbf P^1\hookrightarrow\mathbf P^5,
\qquad
([p_0:p_1:p_2],[a:b])\mapsto
[ap_0:ap_1:ap_2:bp_0:bp_1:bp_2].
\]

Sie wird durch die drei Zweierminoren der Matrix

\[
\begin{pmatrix}x_0&x_1&x_2\\x_3&x_4&x_5\end{pmatrix}
\]

definiert. Das konkrete projektive Ideal des Flächenversuchs auf \(X_{5/3}\) ist daher

\[
\boxed{I_Y=(F_{5/3},\ x_0x_4-x_1x_3,\ x_0x_5-x_2x_3,\ x_1x_5-x_2x_4).}
\tag{4.1}
\]

Allgemein lautet seine Gleichung auf \(\mathbf P^2\times\mathbf P^1\)

\[
Y_\psi:\quad (a^6+b^6)S(p)-6\psi a^3b^3P(p)^2=0,
\quad S(p)=\sum p_i^6,\quad P(p)=p_0p_1p_2.
\tag{4.2}
\]

Die Koniken aus §1 sind zerfallende Fasern dieses Flächenmodells. Ein Zerfall von \(Y_{5/3}\) selbst hätte zusätzliche Flächenkomponenten liefern können. Auch dieser Ansatz lässt sich vollständig entscheiden.

### 4.1 Die Fläche zerfällt auf keiner glatten Nicht-Fermat-Faser

**Satz B.** Für \(\psi\ne0\), \(\psi^6\ne1\) ist \(Y_\psi\) integral.

**Beweis.** Arbeite zunächst über dem Funktionenkörper \(K=\mathbf C(\mathbf P^2)\) und setze \(r=a/b\). Die Gleichung ist

\[
S r^6-6\psi P^2r^3+S=0.
\]

Als quadratisches Polynom in \(v=r^3\) hat sie bis auf den Quadratfaktor vier die Diskriminante

\[
D=9\psi^2P^4-S^2=-(S-3\psi P^2)(S+3\psi P^2).
\tag{4.3}
\]

Die beiden ebenen Sextiken rechts sind glatt und irreduzibel: Das Glattheitskriterium aus §2.1 würde eine Singularität nur bei \(\psi^6=1\) zulassen. Sie sind wegen \(\psi\ne0\) verschieden. Daher hat \(D\) an jeder der beiden Primdivisoren ungerade Bewertung und ist kein Quadrat in \(K\). Die Gleichung in \(v\) definiert also eine quadratische Körpererweiterung \(E/K\).

Sei \(\alpha\) eine ihrer Wurzeln. Sie ist kein Kubus in \(E\). Das sieht man an der Primdivisor \(S=0\): Dort ist \(P\) generisch nichtnull. Setzt man \(\beta=S\alpha\), so lautet die Gleichung

\[
\beta^2-6\psi P^2\beta+S^2=0.
\]

Modulo \(S\) besitzt sie die zwei verschiedenen Wurzeln \(0\) und \(6\psi P^2\). Die beiden Henselzweige haben Bewertungen \(v(\beta)=2\) und \(0\), also \(v(\alpha)=1\) und \(-1\). Kuben besitzen an jeder diskreten Stelle durch drei teilbare Bewertungen. Somit ist \(T^3-\alpha\) über \(E\) irreduzibel.

Für eine Wurzel \(r\) ist \(K(r)\supset K(r^3)=E\) und daher \([K(r):K]=3\cdot2=6\). Das ursprüngliche Sextikpolynom ist irreduzibel über \(K\). Seine Koeffizienten \(S,-6\psi P^2,S\) haben keinen gemeinsamen Primteiler; Gauss' Lemma beziehungsweise die entsprechende lokale Betrachtung auf \(\mathbf P^2\) liefert die globale Irreduzibilität. Es entstehen keine vertikalen Flächenkomponenten: Eine ganze \(\mathbf P^1\)-Faser kann nur über \(S=P=0\) liegen, einer endlichen Punktmenge. In Charakteristik null ist der generische Faserpunkt reduziert. Als Cartierdivisor auf der glatten Segre-Dreifalt ist \(Y_\psi\) Cohen–Macaulay und hat keine eingebetteten assoziierten Komponenten; daraus folgt die Reduziertheit überall. \(\square\)

### 4.2 Exakte Klasse und G-Mittelung

Die Segre-Dreifalt hat Grad drei, denn für die Hyperflächenklassen \(A,B\) beider Faktoren gilt

\[
\int_{\mathbf P^2\times\mathbf P^1}(A+B)^3=3.
\]

Ihr properer Schnitt mit \(X_\psi\) hat deshalb auf \(X_\psi\) die Klasse

\[
\boxed{[Y_\psi]=3h^2,\qquad \deg Y_\psi=18.}
\tag{4.4}
\]

Satz B verhindert zusätzliche Flächenkomponenten, deren Einzelklassen anders sein könnten. Der primitive gemittelte Anteil ist somit exakt

\[
e_G[Y_\psi]-\frac{18}{6}h^2=0.
\]

## 5. Das tatsächliche K3-Modell und die Grenze der Korrespondenz

Die endliche Potenzabbildung

\[
q_i=p_i^2,\qquad[U:V]=[a^3:b^3]
\]

sendet \(Y_\psi\) auf die Fläche

\[
K_\psi:\quad
(U^2+V^2)(q_0^3+q_1^3+q_2^3)-6\psi UVq_0q_1q_2=0
\quad\subset\mathbf P^2\times\mathbf P^1.
\tag{5.1}
\]

Die Abbildung ist endlich vom generischen Grad \(4\cdot3=12\). Die Identität nach Einsetzen ist im Begleitprogramm exakt geprüft. Die Vertauschung der beiden Dreierblöcke auf \(X_\psi\) entspricht hier der Involution \([U:V]\mapsto[V:U]\).

Für die betrachteten Parameter ist (5.1) eine glatte K3-Fläche. Zum Glattheitsnachweis: Bei \(UV=0\) ist die Fermatkubik in den \(q\)-Koordinaten glatt. Bei \(U^2+V^2=0\) verhindert entweder eine nichtnull \(q\)-Ableitung oder eine nichtnull Basisableitung eine Singularität. Im verbleibenden Bereich ergibt die Hessekubik eine Singularität nur bei

\[
\left(\frac{2\psi u}{1+u^2}\right)^3=1,
\qquad u=U/V.
\]

Damit auch die Basisableitung verschwindet, müsste \(u^2=1\) gelten; zusammen erzwingt dies \(\psi^6=1\). Dieser Fall ist ausgeschlossen. Adjunktion für den Bigrad \((3,2)\) liefert \(K_{K_\psi}\simeq\mathcal O\), und die Standardsequenz des Divisors auf \(\mathbf P^2\times\mathbf P^1\) mit Künneth ergibt \(H^1(K_\psi,\mathcal O)=0\). Das beweist die K3-Aussage.

**Die geometrische Korrespondenz ist vorhanden, ihr Grad reicht für das Hodgeziel aber nicht aus.** Der Graph der beiden Abbildungen

\[
K_\psi\longleftarrow Y_\psi\hookrightarrow X_\psi
\]

hat Dimension zwei und Kodimension vier in \(K_\psi\times X_\psi\). Er bildet daher \(H^2(K_\psi)\) in \(H^6(X_\psi)\) ab. Auf \(H^0(K_\psi)\) entsteht in \(H^4(X_\psi)\) genau die bereits berechnete Fläche \(3h^2\). Eine zusätzliche Divisorklasse auf der K3-Fläche würde durch diese konkrete Korrespondenz eine Kurvenklasse auf \(X_\psi\) liefern. Ein Transfer \(H^2(K_\psi)\to H^4(X_\psi)\) wäre eine andere Korrespondenz von Dimension drei und ist hier nicht konstruiert.

## 6. Reproduktion und Konsequenz

`r19_zyklen_versuch.py` prüft die Einschränkung und den ersten Jet, die drei Konikfaktorisierungen, sämtliche ausdrücklich aufgeführten nichtnull Jetwerte, die kritische Parameterfaktorisierung und ihre Diskriminante, die beiden Eliminationsidentitäten sowie die Segre-/K3-Substitution. `r19_zyklen_zertifikat.json` dokumentiert die Ergebnisse. Der Prüflauf endete mit Exitcode null und ausschließlich exakten bestandenen Assertions.

Der Wert des Versuchs liegt in der abgeschlossenen Entscheidung eines konkreten geometrischen Ansatzes auf der gewählten Faser: Die Konikfasern und das Feld \(\sqrt{19}\) sind tatsächlich sichtbar, und ein explizites K3-Modell existiert. Trotzdem liefern weder die untersuchte P³-Familie noch die determinantal definierte Fläche den fehlenden primitiven invarianten Zyklus. Andere P³-Lagen, andere determinantal definierte Flächen und höherdimensionale Korrespondenzen bleiben durch diese Beweise unentschieden.
