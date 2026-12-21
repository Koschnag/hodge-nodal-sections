# Hodge-Vermutung — manuelle Forschungsrunde R09

4. Dezember 2026. Fortsetzung der manuellen Periodenrechnung R05 und Abgleich mit den tatsächlich ausgeführten automatischen Runden R05–R08.

## Ergebnis und Beweisstatus

Die allgemeine rationale Hodge-Vermutung ist durch diesen Lauf weder bewiesen noch widerlegt. Der Lauf liefert drei abgegrenzte Ergebnisse:

1. Das geometrische Argument aus der automatischen Runde R08 für einen 720-dimensionalen primitiven algebraischen Unterraum der Dwork-Sextik wurde anhand der Primärsätze, durch zwei unabhängige mathematische Gegenprüfungen und mit einer neu implementierten Charakterzählung geprüft. Die ursprüngliche Charakterrechnung wurde ebenfalls ausgeführt. Es wurde keine Lücke gefunden.
2. Neu gegenüber dem bisherigen manuellen Protokoll ist ein analytischer Ausschluss für den gesamten rationalen Raum aus einer geometrisch markierten Klasse und ihrem Konifoldtransport: Auf dem ganzen Intervall \(0<\psi<1\) gibt es in diesem zweidimensionalen Raum keine nichtnull Hodgeklasse. Der Beweis kontrolliert einen Wronskian über eine positive Faltung und erfasst unendlich viele rationale Kombinationen zugleich.
3. Für das nächste quadratische Schnittbüschel sind sämtliche Singularitäten bei \(\lambda\ne0,\infty\) und ihre Ausnahmeparameter bestimmt. Sechs feste Knoten kommen schon in jeder allgemeinen Faser vor. Die zusätzliche Diskriminante, die Knotenzahlen und der besondere Fall \(\psi^6=1/4\) sind exakt hergeleitet und symbolisch geprüft. Ein neuer Algebraizitätssatz für die noch fehlenden 450 Dimensionen folgt daraus bislang nicht.

Zusätzlich ergibt sich aus dem bekannten Fermat-Fall und Andrés Deformationssatz: Der gesamte 1170-dimensionale durchgehend reine \((2,2)\)-Teil ist motiviert und absolut Hodge. Diese Aussage darf nicht mit Algebraizität gleichgesetzt werden.

Die neuen Herleitungen wurden von KI-Agenten gegengeprüft; ihre endlichen algebraischen Rechnungen sind reproduzierbar. Es handelt sich nicht um eine formale Verifikation durch Lean, Isabelle oder einen anderen Beweisassistenten, nicht um externes Peer Review und nicht um einen beanspruchten neuen Satz der Literatur.

## 1. Gemeinsame Ausgangslage

Wir untersuchen

\[
X_\psi=\left\{x_0^6+\cdots+x_5^6-6\psi x_0x_1x_2x_3x_4x_5=0\right\}
\subset\mathbf P^5,\qquad \psi^6\ne1.
\]

Die faserweise Diagonalgruppe ist

\[
G=\ker(\mu_6^6\xrightarrow{\prod}\mu_6)/\mu_6,\qquad |G|=1296.
\]

Die primitive vierte Kohomologie hat Rang 2605 und Hodgezahlen
\((1,426,1751,426,1)\). Davon ist der \(G\)-invariante Teil \(V\) vom Rang fünf, mit je einem Hodgegrad. Dieser variable Teil ist der Gegenstand der manuellen Periodenrechnung. Er ist von dem folgenden großen, durchgehend reinen Teil zu unterscheiden.

Am Fermatpunkt werden die primitiven Charaktervektoren durch

\[
a_i\in\{1,\ldots,5\},\qquad \sum_i a_i\equiv0\pmod6
\]

beschrieben. Auf \(G\) werden gemeinsame Verschiebungen aller Exponenten identifiziert. Der Hodgeindex eines zulässigen Fermatvektors ist \(\sum_i a_i/6-1\). Die faserweise Gruppenwirkung macht die jeweiligen Summen zu lokalen Untersystemen; die Hodgezahlen sind auf der glatten zusammenhängenden Basis konstant.

Genau 750 komplexe \(G\)-Charaktere tragen zusammen Rang 1170 und ausschließlich Typ \((2,2)\). Ihre Summe ist rational, weil sie unter Inversion, also unter der Galoisgruppe von \(\mathbf Q(\zeta_6)/\mathbf Q\), stabil ist.

| Muster bis auf gemeinsame Verschiebung und Permutation | Zahl der Charaktere | Rang pro Charakter | Gesamtrang | Durch R08 erfasst |
|---|---:|---:|---:|---|
| \((0,0,1,2,4,5)\) | 360 | 1 | 360 | ja |
| \((0,0,1,3,4,4)\) | 180 | 2 | 360 | ja |
| \((0,0,1,3,3,5)\) | 180 | 2 | 360 | nein |
| \((0,0,2,2,4,4)\) | 30 | 3 | 90 | nein |
| Summe | 750 | | 1170 | 720 |

Die 450 nicht erfassten Dimensionen sind dadurch nicht als nichtalgebraisch erwiesen. Auch die 1170 Dimensionen sind kein vollständiger Ersatz für sämtliche Hodgeklassen jeder besonderen Dwork-Faser.

Deshalb ist die jetzige Zusammenführung R09.

Die automatische R05 enthält die gesamte Charakterzerlegung und zusätzliche Periodenausschlüsse. R06 behandelt einen anderen rationalen Rang-vier-Block und behauptet einen modularen Ausschluss transzendenter Hodgeparameter; dieser spezielle modulare Beweis wurde in R09 nicht vollständig erneut geprüft. R07 bereitet die nodalen linearen Schnitte vor. Der für R09 verwendete R08-Trägersatz wurde vollständig neu auditiert; er hängt nicht vom modularen Schluss der R06 ab.

## 2. Geprüfter Algebraizitätsbeweis für 720 Dimensionen

### 2.1 Die besonderen linearen Schnitte

Für ein Koordinatenpaar \(i<j\) betrachten wir die Hyperflächen in \(X_\psi\)
\(Y_\lambda=X_\psi\cap\{x_i=\lambda x_j\}\). Für \(\psi\ne0\) lauten ihre Gleichungen in \(\mathbf P^4\)

\[
A t^6+u^6+v^6+w^6+s^6-Bt^2uvws=0,\quad
A=1+\lambda^6,\quad B=6\psi\lambda.
\]

Die Untergruppe \(K\subset G\), die \(\lambda\) festhält, ist durch \(\zeta_i=\zeta_j\) definiert und hat Ordnung 216. Bei \(A\ne0\) ist der Schnitt genau dann singulär, wenn

\[
(1+\lambda^6)^2=4\psi^6\lambda^6.
\]

Für \(\psi\ne0\), \(\psi^6\ne1\) gibt es zwölf solche Parameter je Paar. Jeder der Schnitte ist durch eine diagonale Skalierung \(K\)-äquivariant isomorph zu

\[
Y_*:\quad 2t^6+u^6+v^6+w^6+s^6-6t^2uvws=0.
\]

Diese Dreifalt hat 216 gewöhnliche Doppelpunkte. In der Karte \(s=1\) bilden sie die Gruppe

\[
\{(t,u,v,w)\in\mu_6^4:t^2uvw=1\},
\]

auf der \(K\) frei und transitiv wirkt. Der logarithmische Hessian hat Determinante 559872, also handelt es sich tatsächlich um Knoten.

### 2.2 Der Defekt und sein Charaktermodul

Die Auswertung von Formen vom Grad sieben auf den Knoten hat Rang 204. Diese Zahl wird ohne numerische Toleranz berechnet: Monomauswertungen sind Charaktere der endlichen Knotengruppe; ihre lineare Unabhängigkeit ist die Charakterorthogonalität. Die Defektformel für nodale Hypersurfaces [Q2, Proposition 3.7] ergibt

\[
\delta(Y_*)=216-204=12,\qquad b_4(Y_*)=13.
\]

In einer glatten Schnittfaser kommen 204 der 216 \(K\)-Charaktere in \(H^3\) vor. Die zwölf fehlenden Charaktere bilden eine Menge \(\mathcal M\), die den trivialen Charakter nicht enthält und unter Inversion stabil ist.

Die natürliche Spezialisierungssequenz [Q3, Gleichung (5)] gibt

\[
H^3(Y_{\rm sm})\longrightarrow\mathbf C[K]\longrightarrow
H^4(Y_*)\longrightarrow H^4(Y_{\rm sm})\longrightarrow0.
\]

Die gewählte \(K\)-äquivariante Glättung ist an den Knoten tatsächlich eine Glättung mit glattem Totalraum, da der veränderliche Monomterm dort nicht verschwindet. Die 216 lokalen Milnorbeiträge ergeben die reguläre Darstellung, weil die Knotenaktion frei transitiv ist. Folglich treten alle zwölf fehlenden Charaktere in \(H^4(Y_*)\) auf. Zusammen mit der trivialen Richtung erschöpfen sie wegen \(b_4=13\) den Raum.

### 2.3 Warum die vierte Homologie der Knotenfaser algebraisch ist

Blase die Knoten von \(Y_*\) auf. Die Auflösung \(\widehat Y_*\) ist glatt und projektiv; jede Ausnahmefläche ist \(\mathbf P^1\times\mathbf P^1\). Schwacher Lefschetz für die singuläre Hypersurface gibt \(H^2(Y_*,\mathbf Q)=\mathbf Qh\); siehe [Q2, Proposition 3.3] oder [Q3, Gleichung (1)].

Die Auflösungssequenz in gemischten Hodge-Strukturen enthält

\[
H^2(Y_*)\longrightarrow H^2(\widehat Y_*)\longrightarrow H^2(E).
\]

Die äußeren Räume haben ausschließlich Typ \((1,1)\). Das gilt daher auch für \(H^2(\widehat Y_*)\). Lefschetz \((1,1)\) erzeugt diesen Raum durch Divisoren. Poincaré-Dualität auf der glatten Dreifalt macht diese zu Flächenklassen in \(H_4(\widehat Y_*)\).

Wegen \(H_3(E)=0\) liefert das Auflösungsquadrat die Surjektion
\(H_4(\widehat Y_*)\twoheadrightarrow H_4(Y_*)\). Somit wird die gesamte rationale vierte Homologie von \(Y_*\) durch algebraische Flächen erzeugt. Hier wurde keine Poincaré-Dualität auf der singulären Dreifalt vorausgesetzt.

### 2.4 Der globale Trägerschluss

Der Basisort des linearen Büschels ist die glatte Fermatfläche
\(D=X_\psi\cap\{x_i=x_j=0\}\). Die Aufblasung
\(\widetilde X=\operatorname{Bl}_D X_\psi\) ist glatt und trägt den Morphismus
\(f:\widetilde X\to\mathbf P^1\). Seine Fasern sind die ursprünglichen \(Y_\lambda\): Auf jedem Schnitt ist \(D\) ein Cartierdivisor, sodass seine Aufblasung den Schnitt nicht verändert.

Entferne die zwölf nodalen sowie die sechs Parameter mit \(1+\lambda^6=0\); die übrigen Fasern sind glatt. Für jeden \(r\in\mathcal M\) verschwindet auf diesem offenen Basisteil \(O\)

\[
(R^qf_*\mathbf C)_r=0\quad\text{für alle }q.
\]

Außerhalb \(H^3\) ist die Kohomologie einer glatten Sextikdreifalt trivial als \(K\)-Darstellung oder null; in \(H^3\) fehlt \(r\) gerade. Die äquivariante Leray-Spektralsequenz gibt \(H^k(\widetilde X_O)_r=0\). Dualität auf der glatten offenen Vierfalt liefert \(H^{\rm BM}_4(\widetilde X_O)_r=0\). Eine eventuelle Inversion des Charakters ist unschädlich, weil \(\mathcal M=-\mathcal M\).

Die Borel–Moore-Lokalisierung erzwingt deshalb, dass der gesamte betreffende Teil von \(H_4(\widetilde X)\) aus den entfernten Fasern stammt. Der eigentliche Pushforward nach \(X_\psi\) ist surjektiv und äquivariant, da die Aufblasung Grad eins hat. Damit ist der Trägeranspruch für sämtliche betreffenden Homologieklassen bewiesen.

### 2.5 Die sechs übrigen singulären Fasern tragen nichts zum Zielraum bei

Für \(A=0\) ist der Torusteil \(Z\) durch ein Laurentpolynom mit fünf affin unabhängigen Exponenten gegeben. Sein Newtonpolytop ist vierdimensional; der Determinantentest ergibt 432. Die affine Unabhängigkeit beweist die Nichtdegeneriertheit aller Gesichtspolynome.

Danilov–Khovanskii [Q4, Proposition 3.9 und Remark 3.10] geben in genau dieser Situation den natürlichen Isomorphismus

\[
H^2((\mathbf C^*)^4,\mathbf C)\xrightarrow{\sim}H^2(Z,\mathbf C).
\]

Die \(K\)-Wirkung besteht aus Torustranslationen und ist auf der Toruskohomologie trivial. Daher ist auch \(H^{\rm BM}_4(Z)\) eine triviale Darstellung. Alle gesuchten nichttrivialen Charakteranteile auf der vollständigen Faser stammen also vom Rand.

Der Rand hat Dimension höchstens zwei. Seine vierte Homologie wird durch seine irreduziblen Flächenkomponenten erzeugt. Jede liegt in einem glatten Koordinatenschnitt von \(X_\psi\), einer Fermat-Sextikdreifalt. Deren vierte Homologie ist eindimensional; ihr Bild in \(X_\psi\) liegt in \(\mathbf Qh^2\). Somit haben die sechs Fasern \(A=0\) auf den gesuchten primitiven Charakteranteilen Bild null.

Übrig bleiben die nodalen Fasern. Nach Abschnitt 2.3 sind ihre Beiträge algebraisch.

### 2.6 Exakte Dimension des Bildes

Ein Paar erfasst primitive Dimension 120. Über alle 15 Paare sind es 540 verschiedene \(G\)-Charaktere mit Rangsumme 720, genau die ersten beiden Muster der Tabelle.

Die Lokalisierung beweist, dass alle diese Zielräume im Bild liegen. Umgekehrt enthält das nodale \(H_4\) außer dem ambienten Anteil genau die zwölf Defektcharaktere. Daher kann das primitive Bild keine anderen Charakterräume enthalten. Das beweist die exakte Dimension, nicht nur eine untere Schranke.

Die Bilder eigentlicher Pushforwards sind rational definiert. Ihr komplexer Bildraum ist die Komplexifizierung des rationalen Spanns algebraischer Flächenklassen. Damit ist der rationale Abstieg abgesichert.

Für \(\psi\ne0\) folgt der Satz aus dieser Geometrie. Bei \(\psi=0\) gilt die Algebraizität bereits aufgrund des bekannten Fermat-Satzes [Q5].

## 3. Alle 1170 reinen Klassen sind motiviert und absolut Hodge

Die primitive Polarisation ist auf dem gesamten rationalen reinen \((2,2)\)-Teil \(W\) positiv definit. Die Monodromie erhält zugleich ein Gitter. Als diskrete Untergruppe einer kompakten orthogonalen Gruppe ist sie endlich.

Nach einer endlichen étalen Überlagerung der glatten Parameterbasis ist \(W\) daher konstant. Die Überlagerung enthält einen Punkt über \(\psi=0\). Am Fermatpunkt ist jede Klasse in \(W\) algebraisch: [Q5, Theorem 1] gibt sogar eine explizite Basis aller 1751 primitiven rationalen Hodgeklassen der Fermat-Sextik.

Jede rationale Klasse aus \(W\) ist nach der Überlagerung eine globale flache Sektion. Andrés Deformationssatz [Q6, Théorème 0.5] überträgt ihre Motiviertheit vom Fermatpunkt auf alle Fasern. Nach [Q6, Proposition 2.5.1] sind motivierte Klassen absolut Hodge.

Dies ist eine Folgerung veröffentlichter Sätze. Sie erklärt die Reichweite des Transfers genau: Es fehlt weiterhin der Übergang von motivierten beziehungsweise absoluten Hodgeklassen zu algebraischen Klassen. Endliche Monodromie oder dieser Deformationssatz allein schließen diese Lücke nicht.

## 4. Neuer analytischer Ausschluss im Rang-fünf-System

Der folgende vollständige Beweis setzt die geometrisch rationale Klasse \(\alpha\) aus dem manuellen Lauf R05 voraus. Dort ist
\(\alpha=([Z]-[Z'])/216\), wobei \(Z,Z'\) die beiden Orbits von jeweils 108 Fermatebenen einer festen Paarung sind; \(\alpha^2=1/6\).

Für eine flache rationale Klasse \(a\in V\) gilt auf einer glatten Faser exakt

\[
a\text{ ist vom Typ }(2,2)
\quad\Longleftrightarrow\quad
Q(a,\omega_\psi)=\frac{d}{d\psi}Q(a,\omega_\psi)=0.
\]

Dies folgt aus den Hodgezahlen \((1,1,1,1,1)\), der Realität der Klasse und der in R05 nachgewiesenen nichtverschwindenden Higgsabbildung. Es genügt deshalb nicht, eine einzelne Periodennullstelle zu finden.

Der Beweis wurde als eigenständige Notiz entwickelt und folgt hier vollständig.

---

### Ergebnis

Wir verwenden die geometrisch markierte rationale Fermatklasse \(\alpha\) aus R05 und ihre tatsächliche Konifoldmonodromie \(T_0\alpha\) um \(\psi=1\). Konkret beginnt die bei null basierte Schleife \(\gamma_0\) entlang der reellen Strecke, läuft bis kurz vor eins, umkreist eins einmal in einem hinreichend kleinen Kreis und kehrt auf demselben Zugang zurück. Andere Singularitäten werden nicht umkreist. Ihre Orientierung ist wegen \(T_0^2=1\) für das Ergebnis unerheblich; ein anders monodromieveränderter Zugang ist dagegen nicht stillschweigend eingeschlossen. Die Abbildung \(w=\psi^6\) ist nahe \(\psi=1\) unverzweigt, sodass dieser Umlauf genau einen Umlauf um \(w=1\) erzeugt. Der Faktor \(\psi^2\) bleibt auf der geschlossenen Schleife unverändert.

Die gemeinsame Periodennormierung aus R05 lautet

\[
Q(\alpha,\omega_\psi)=cP_0(\psi),\qquad
Q(T_0\alpha,\omega_\psi)=cP_1(\psi),\qquad c\ne0,
\]

wobei \(P_1\) die analytische Fortsetzung von \(P_0\) entlang genau dieser geometrischen Schleife ist und

\[
P_0(\psi)=\psi^2\Phi(\psi^6),\qquad
\Phi(w)={}_5F_4\left(
\begin{matrix}\frac12,\frac12,\frac12,\frac12,\frac12\\
\frac23,\frac56,\frac76,\frac43
\end{matrix};w\right).
\]

**Satz.** Für jeden reellen Parameter \(0<\psi<1\) enthält

\[
\operatorname{span}_{\mathbf Q}(\alpha_\psi,(T_0\alpha)_\psi)
\]

keine nichtnull Hodgeklasse. Genauer gilt auf diesem ganzen Intervall

\[
\boxed{P_0P_1'-P_0'P_1>0.}
\]

Somit kann sogar keine nichtnull komplexe Linearkombination der beiden Perioden zugleich mit ihrer ersten Ableitung verschwinden. Dies ist ein neuer Ausschluss über den einzelnen Saatvektor aus R05 hinaus. Andere rationale Richtungen, andere Monodromiezugänge und nichtreelle Parameter werden nicht erfasst.

### 1. Die Reflexionsperiode als positive Faltung

Setze für \(x>0\)

\[
k_b(x)=e^{-(5/6-b)x}(1-e^{-x})^{b-1},
\qquad b\in\left\{\frac16,\frac13,\frac12,\frac23,\frac56\right\},
\]

und bezeichne Faltung auf der positiven Halbachse mit \(*\). Jeder Kern ist positiv und lokal integrierbar. Definiere

\[
\boxed{
D(\psi)=\frac1{18\pi^2}
\left(k_{1/6}*k_{1/3}*k_{1/2}*k_{2/3}*k_{5/6}\right)(-6\log\psi),
\quad0<\psi<1.
}
\tag{1}
\]

Dann lautet die exakte analytische Fortsetzungsformel

\[
\boxed{P_1(\psi)=P_0(\psi)-2D(\psi).}
\tag{2}
\]

Insbesondere gibt es in (2) keinen unbestimmten relativen Periodenfaktor.

#### Herleitung aus dem Euler-Sprung

Die Euler-Darstellung von R05 verwendet vier unabhängige Beta-Variablen mit ersten Parametern \(1/2\) und zweiten Parametern

\[
(\beta_1,\beta_2,\beta_3,\beta_4)
=\left(\frac16,\frac13,\frac23,\frac56\right),
\qquad\sum_j\beta_j=2.
\]

Nach \(U_j=-\log T_j\) besitzt \(U_j\) die Dichte

\[
h_j(u)=\frac{e^{-u/2}(1-e^{-u})^{\beta_j-1}}
{B(1/2,\beta_j)},\qquad u>0.
\]

Für die Faltungsdichte \(h=h_1*h_2*h_3*h_4\) gilt daher

\[
\Phi(w)=\int_0^\infty h(u)(1-we^{-u})^{-1/2}\,du.
\tag{3}
\]

Die positive Normierungskonstante ist exakt

\[
C_0=\prod_{j=1}^4B(1/2,\beta_j)^{-1}
=\frac1{18\pi^2}.
\tag{4}
\]

Für \(s>0\) klein hat (3) am Schnitt \(w=e^s>1\) den Sprung

\[
\Phi(e^s+i0)-\Phi(e^s-i0)
=2iJ(s),
\]

\[
J(s)=\int_0^s h(u)(e^{s-u}-1)^{-1/2}\,du>0.
\tag{5}
\]

Die lokalen Exponenten am Konifold sind \(0,1,2,3,3/2\). Somit lässt sich \(\Phi\) dort schreiben als

\[
\Phi(w)=A(w)+(1-w)^{3/2}B(w),
\tag{6}
\]

mit holomorphen \(A,B\). Der Sprung von (6) ist \(2i(w-1)^{3/2}B(w)\). Also ist \(J(s)=(e^s-1)^{3/2}B(e^s)\). Die Konifoldmonodromie lässt \(A\) fest und negiert den zweiten Summanden.

Zur Fortsetzung von (5) nach \(s=-x<0\) schreibe man die Faltung für \(h(u)\) über einen festen Simplex. Weil \(\sum\beta_j=2\), ist der insgesamt ausgeklammerte Faktor \(u^{\sum\beta_j-1}=u\). Deshalb gilt auf der entlang der oberen Halbebene fortgesetzten negativen Achse

\[
h(-v)=-C_0(a_{\beta_1}*a_{\beta_2}*a_{\beta_3}*a_{\beta_4})(v),
\]

\[
a_b(v)=e^{v/2}(e^v-1)^{b-1}>0.
\]

Die inverse Quadratwurzel in (5) liefert dort den Faktor \(-i\). Folglich

\[
iJ(-x)=C_0
(a_{\beta_1}*a_{\beta_2}*a_{\beta_3}*a_{\beta_4}*r)(x),
\qquad r(v)=(1-e^{-v})^{-1/2}.
\]

Der Verzweigungsanteil der ursprünglichen Periode ist
\(\psi^2(1-\psi^6)^{3/2}B(\psi^6)=e^{-x/3}iJ(-x)\).
Verteilt man \(e^{-x/3}\) auf die fünf Faltungsfaktoren, erhält man genau die fünf Kerne aus (1). Dies beweist (1)–(2) zunächst nahe \(\psi=1\).

#### Regularität und rigorose Fortsetzung auf das ganze Intervall

Schreibe jeden Kern als

\[
k_b(x)=x^{b-1}g_b(x),\qquad
g_b(x)=e^{-(5/6-b)x}
\left(\frac{1-e^{-x}}x\right)^{b-1}.
\]

Die Funktion \(g_b\) ist reell analytisch einschließlich bei null, wo \(g_b(0)=1\). In einer komplexen Umgebung jedes kompakten positiven Intervalls einschließlich null kann der benötigte holomorphe Logarithmus gewählt werden, weil \((1-e^{-x})/x\) dort keine Nullstelle hat.

Für die fünffache Faltung \(K\) folgt nach \(u_i=xt_i\)

\[
K(x)=x^{3/2}\int_{\Delta_4}
\prod_{i=1}^5t_i^{b_i-1}g_{b_i}(xt_i)\,dt,
\qquad \sum_i b_i=\frac52.
\]

Alle \(b_i>0\), deshalb ist das feste Dirichletgewicht auf dem Simplex integrierbar. Auf kompakten Parameterumgebungen sind die holomorphen übrigen Faktoren gleichmäßig beschränkt. Holomorphe Parameterintegration beweist somit Realanalytizität von \(K(x)\) für jedes \(x>0\), nicht lediglich beliebige Differenzierbarkeit. Zugleich ergibt sie die Asymptotik (7) am Ursprung.

Der geometrisch definierte Keim \(P_1\) besitzt auf dem einfach zusammenhängenden glatten Gebiet \(U\) aus R05 eine eindeutige holomorphe Fortsetzung. Daher ist

\[
E(\psi)=P_1(\psi)-P_0(\psi)+2D(\psi)
\]

auf dem zusammenhängenden Intervall \((0,1)\) reell analytisch. Die Euler-Sprungrechnung zeigt \(E=0\) auf einem offenen Teilintervall unmittelbar links von eins. Der Identitätssatz für reell analytische Funktionen liefert \(E\equiv0\) auf dem gesamten Intervall. Damit ist die globale Verwendung von (2) gerechtfertigt, ohne eine bloß glatte Fortsetzung als analytische Lösung vorauszusetzen.

#### Unabhängige Normierungskontrolle

Für \(x\downarrow0\) ist die Faltung in (1) asymptotisch

\[
D(e^{-x/6})\sim
\frac{\prod_{b=1/6,1/3,1/2,2/3,5/6}\Gamma(b)}
{18\pi^2\Gamma(5/2)}x^{3/2}
=\frac8{27\sqrt3}x^{3/2}.
\tag{7}
\]

Dies stimmt exakt mit dem hypergeometrischen Verzweigungskoeffizienten

\[
\frac{\Gamma(2/3)\Gamma(5/6)\Gamma(7/6)\Gamma(4/3)
\Gamma(-3/2)}{\Gamma(1/2)^5}
=\frac8{27\sqrt3}>0
\]

überein. Insbesondere sind Vorzeichen, Quadratwurzelphase und Faktor zwei in (2) konsistent. Die Identität \(P_1=P_0-2D\) folgt auch unabhängig von der Umlauforientierung, da der lokale Monodromieeigenwert \(-1\) ist.

### 2. Strikte Monotonie der Faltung

Zwei der fünf Kerne lassen sich explizit zusammenfalten:

\[
\boxed{
(k_{5/6}*k_{2/3})(x)
=B(5/6,2/3)(1-e^{-x})^{1/2}
{}_2F_1\left(\frac23,\frac23;\frac32;1-e^{-x}\right).
}
\tag{8}
\]

Dies folgt unmittelbar aus der Substitution \(t=e^{-u}\) im Faltungsintegral, anschließend aus dem Euler-Integral und der Pfaff-Transformation der Gaußschen hypergeometrischen Funktion. Alternativ lässt sich die rechte Seite durch binomische Entwicklung des Euler-Integrals direkt überprüfen.

Alle Koeffizienten der \({}_2F_1\)-Reihe in (8) sind positiv. Ihre Variable \(1-e^{-x}\) wächst strikt von null nach eins; auch der Vorfaktor \((1-e^{-x})^{1/2}\) wächst strikt. Die Funktion \(H=k_{5/6}*k_{2/3}\) erfüllt daher

\[
H(0)=0,\qquad H'(x)>0\quad(x>0).
\]

Ihre Ableitung ist am Ursprung lokal integrierbar, denn \(H(x)=x^{1/2}\) mal einer bei null analytischen Funktion. Insbesondere ist \(H\) auf jedem kompakten Intervall einschließlich null absolutstetig. Fasse die übrigen drei Kerne zu

\[
L=k_{1/6}*k_{1/3}*k_{1/2}
\]

zusammen. Da ihre Exponentenparameter sich zu eins summieren, zeigt dieselbe Simplexformel \(L(x)=x^0\ell(x)\), wobei \(\ell\) bei null analytisch ist. Somit ist \(L\) dort stetig, endlich und positiv, und für \(x>0\) ebenfalls strikt positiv. Aus \(H(0)=0\), der absoluten Stetigkeit und Fubini folgt die Ableitungsformel

\[
\frac{d}{dx}(H*L)(x)=(H'*L)(x)
=\int_0^x H'(u)L(x-u)\,du>0.
\]

Sie gilt zunächst als schwache Ableitung; die bewiesene Realanalytizität und die lokale Integrabilität des Integranden liefern die punktweise Identität für jedes \(x>0\). Die strikte Ungleichung folgt daraus, dass beide Faktoren im Inneren des Integrationsintervalls positiv sind. Damit folgt

\[
\frac{d}{dx}D(e^{-x/6})>0.
\]

Da \(dx/d\psi=-6/\psi<0\), erhalten wir den entscheidenden Schluss

\[
\boxed{D(\psi)>0,\qquad D'(\psi)<0\quad(0<\psi<1).}
\tag{9}
\]

### 3. Wronskian und Ausschluss sämtlicher Kombinationen dieses Raums

Die Reihe von \(P_0\) hat positive Koeffizienten und beginnt mit \(\psi^2\). Daher

\[
P_0(\psi)>0,\qquad P_0'(\psi)>0\quad(0<\psi<1).
\]

Mit (2) und (9) folgt

\[
\begin{aligned}
P_0P_1'-P_0'P_1
&=P_0(P_0'-2D')-P_0'(P_0-2D)\\
&=2(P_0'D-P_0D')>0.
\end{aligned}
\tag{10}
\]

Die Matrix aus den beiden Perioden und ihren ersten Ableitungen ist somit überall invertierbar. Für Konstanten \(a,b\), auch komplexe, können

\[
aP_0+bP_1=0,\qquad aP_0'+bP_1'=0
\]

nur bei \(a=b=0\) gleichzeitig gelten. R05 identifiziert diese beiden Gleichungen für rationale Klassen exakt mit der Hodgebedingung. Damit ist der Satz bewiesen.

### 4. Stärkere Beschreibung der einzelnen Periodennullstellen

Der Quotient

\[
\rho(\psi)=\frac{P_1(\psi)}{P_0(\psi)}
=1-\frac{2D(\psi)}{P_0(\psi)}
\]

hat nach (10) strikt positive Ableitung. Für \(\psi\uparrow1\) ergibt (7) \(D\to0\). Der Grenzwert von \(P_0\) ist endlich und positiv: In (3) ist \(h(u)\asymp u\) nahe null, weshalb der Integrand bei \(w=1\) dort von Ordnung \(u^{1/2}\) und integrierbar ist. Für \(u\ge1\) ist der zusätzliche Quadratwurzelfaktor beschränkt, und \(h\) ist eine Wahrscheinlichkeitsdichte. Dominierte Konvergenz liefert deshalb \(P_0(1^-)=\Phi(1)\in(0,\infty)\), also \(\rho(1^-)=1\).

Für \(\psi\downarrow0\) gilt \(P_0(\psi)\sim\psi^2\). Fixiere etwa \(\psi_*=1/2\). Wegen \(D'<0\) ist \(D(\psi)\ge D(\psi_*)>0\) für alle \(0<\psi\le\psi_*\). Daher \(D/P_0\to+\infty\) und \(\rho(0^+)=-\infty\). Für diesen Schluss wird weder die Existenz noch eine Berechnung eines endlichen Grenzwerts von \(D\) bei null benötigt.

Somit ist \(\rho:(0,1)\to(-\infty,1)\) streng monoton und bijektiv. Für eine reelle Kombination \(aP_0+bP_1\) mit \(b\ne0\) bedeutet dies:

- Falls \(-a/b<1\), existiert genau eine Periodennullstelle im Intervall.
- Falls \(-a/b\ge1\), existiert keine solche Nullstelle.
- Jede vorhandene Nullstelle ist einfach, denn dort ist die Ableitung \(bP_0\rho'\ne0\).

Insbesondere darf eine durch Numerik gefundene Nullstelle einer solchen Periode nicht als Hodgepunkt interpretiert werden: Die zweite Hodgegleichung scheitert dort zwingend.

### 5. Symmetrische radiale Folgerung

Setze \(\zeta=e^{2\pi i/6}\) und definiere die bei null basierte geometrische Schleife \(\gamma_j\) durch Rotation der gesamten oben festgelegten Schleife \(\gamma_0\): \(\gamma_j(t)=\zeta^j\gamma_0(t)\). Sie umkreist \(\zeta^j\) mit rotiertem Zugang. Sei \(T_{\zeta^j}\) ihre tatsächliche Betti-Monodromie. Diese geometrische Indexierung wird nicht ohne Prüfung mit einem beliebigen Companionindex identifiziert.

Die Isomorphie

\[
R_j:X_\psi\longrightarrow X_{\zeta^j\psi},\qquad
[x_0:x_1:\cdots:x_5]\longmapsto[\zeta^{-j}x_0:x_1:\cdots:x_5]
\]

erfüllt

\[
R_j^*\omega_{\zeta^j\psi}=\zeta^{-j}\omega_\psi,
\qquad R_j^*\alpha_{\zeta^j\psi}=(-1)^j\alpha_\psi.
\]

Die zweite Identität gilt an der Fermatfaser durch die Ebenenorbit-Parität und anschließend auf \(U\) durch die Natürlichkeit des flachen Transports. Die entsprechend rotierte Schleife liefert ebenso

\[
R_j^*\bigl((T_{\zeta^j}\alpha)_{\zeta^j\psi}\bigr)
=(-1)^j(T_0\alpha)_\psi.
\]

Folglich werden die Perioden beider Klassen mit demselben Faktor \((-1)^j\zeta^{-j}=\zeta^{2j}\) multipliziert. Schreibt man \(P_{[j]}=Q(T_{\zeta^j}\alpha,\omega)/c\), gilt exakt

\[
P_0(\zeta^j r)=\zeta^{2j}P_0(r),\qquad
P_{[j]}(\zeta^j r)=\zeta^{2j}P_1(r).
\]

Bei Ableitung nach der ursprünglichen komplexen Koordinate \(\psi\) ist der Faktor \(\zeta^j\), und der entsprechende Wronskian wird daher mit \(\zeta^{3j}=(-1)^j\) multipliziert. Er bleibt nichtnull. Damit gibt es auf dem Segment \(\psi=\zeta^j r\), \(0<r<1\), keine nichtnull Hodgeklasse im genau bezeichneten Raum

\[
\operatorname{span}_{\mathbf Q}
\bigl(\alpha_\psi,(T_{\zeta^j}\alpha)_\psi\bigr).
\]

Diese Folgerung schließt weiterhin keine zusätzlichen willkürlichen Betti-Richtungen aus.

### 6. Reichweite und Kontrolle

Der Ausschluss gilt für den gesamten rationalen zweidimensionalen Raum \(\operatorname{span}(\alpha,T_0\alpha)\), nicht nur für eine endliche Liste seiner Vektoren. Er gilt auf dem gesamten reellen offenen Intervall \((0,1)\), nicht nur an getesteten Punkten. Die vierfache Euler-Dichte, der Sprung, die Faltungsnormierung und das Monotonieargument wurden unabhängig von einem zweiten Agenten gegengeprüft.

Es wird weder eine Aussage über alle fünf rationalen Betti-Richtungen noch über nichtreelle Parameter oder beliebig monodromieveränderte Zugänge behauptet. Die allgemeine rationale Hodge-Vermutung bleibt ungelöst. Es gibt keinen Neuheitsanspruch gegenüber der mathematischen Literatur.

### Primärquelle und Grundlage

- F. Beukers und G. Heckman, *Monodromy for the hypergeometric function nFn−1*, Invent. Math. 95 (1989), 325–354, lokale Exponenten und Propositionen 2.8–2.10 für die Konifoldreflexion: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
- Geometrische Betti-Markierung, Picard–Fuchs-Gleichung und Saatperiode: der geprüfte lokale Bericht `hodge_r05_dwork_beweis.md`. Die neuen Euler- und Faltungsargumente sind oben vollständig hergeleitet.

---

## 5. Neuer quadratischer Träger: vollständige Singularitätenrechnung

Unabhängige exakte Rechnung, 4. Dezember 2026. Sei

\[
F_\psi=\sum_{i=0}^{5}x_i^6-6\psi\prod_{i=0}^{5}x_i,
\qquad q_\lambda=x_0x_1-\lambda x_2x_3,
\qquad Y_\lambda=V(F_\psi,q_\lambda)\subset\mathbf P^5,
\]

wobei \(\lambda\psi\ne0\) und \(t=\psi^6\ne1\). Setze \(L=\lambda^6\).

### Ergebnis

Die Singularitäten sind genau die folgenden Punkte, und **jeder einzelne ist ein gewöhnlicher Doppelpunkt**:

1. Sechs feste Punkte auf der Vertexgeraden \(x_0=x_1=x_2=x_3=0\), gegeben durch \(x_4^6+x_5^6=0\).
2. Genau 36 weitere Punkte, falls \(\lambda^6=1\), sämtlich auf \(x_4=x_5=0\) mit allen ersten vier Koordinaten ungleich null.
3. Toruspunkte genau für

   \[
   D(L,t)=\bigl(L^2+(6-16t)L+1\bigr)^2-16L(L+1)^2=0.
   \]

   Pro Lösung \((a,b)\) der unten angegebenen Gleichungen gibt es genau 216 Toruspunkte. Für \(t\ne1/4\) sind dies 216 Punkte auf jeder der 24 entsprechenden \(\lambda\)-Fasern. Für \(t=1/4\) gibt es sechs Fasern mit \(\lambda^6=-1\) und je 432 Toruspunkten, sowie zwölf weitere Fasern mit je 216 Toruspunkten.

Die Fälle 2 und 3 sind für die zugelassenen \(\psi\) disjunkt. Somit haben die Fasern insgesamt 6, 42, 222 beziehungsweise 438 Knoten; der letzte Wert tritt nur für \(t=1/4,\ L=-1\) auf. Es gibt keine weiteren Singularitäten am Koordinatenrand.

### Vollständige Randklassifikation

Die Quadrik \(Q_\lambda=V(q_\lambda)\) ist außerhalb ihrer Vertexgeraden glatt. Dort ist ein Punkt von \(Y_\lambda\) genau dann singulär, wenn

\[
\nabla F_\psi=\mu\nabla q_\lambda
\]

für ein \(\mu\in\mathbf C\) gilt.

**Vertex.** Die Gleichung von \(X_\psi\) auf der Vertexgeraden lautet \(x_4^6+x_5^6=0\) und hat sechs verschiedene Lösungen. Im Chart \(x_5=1\) ist an jeder davon \(\partial F_\psi/\partial x_4\ne0\). Nach Elimination von \(x_4\) sind \(x_0,x_1,x_2,x_3\) lokale Koordinaten auf \(X_\psi\), und die Gleichung von \(Y_\lambda\) lautet exakt

\[
x_0x_1-\lambda x_2x_3=0.
\]

Diese quadratische Form hat Rang vier; die sechs Punkte sind ODP.

**Mindestens eine der ersten vier Koordinaten ist null, aber der Punkt liegt nicht auf der Vertexgeraden.** Aus \(q_\lambda=0\) folgt, dass in jedem der Paare \((x_0,x_1)\) und \((x_2,x_3)\) mindestens eine Koordinate null ist. Daher verschwinden sämtliche ersten Ableitungen des Produktterms \(\prod_i x_i\). Aus der Gradientengleichung in den letzten beiden Koordinaten folgt \(x_4=x_5=0\). Eine nichtverschwindende Koordinate unter den ersten vier hat einen verschwindenden Partner: Die zugehörige Ableitung von \(q_\lambda\) ist null, jene von \(F_\psi\) ist jedoch \(6x_i^5\ne0\). Widerspruch. Dieser Fall liefert keine Singularitäten.

**Die ersten vier Koordinaten sind ungleich null, genau eine der letzten beiden ist null.** Die Ableitung von \(F_\psi\) nach dieser Nullkoordinate ist \(-6\psi\) mal dem Produkt der anderen fünf Koordinaten, also ungleich null. Die entsprechende Ableitung von \(q_\lambda\) ist null. Wieder ist Singularität ausgeschlossen.

**Die ersten vier Koordinaten sind ungleich null und \(x_4=x_5=0\).** Die Gradientengleichung, jeweils mit der entsprechenden Koordinate multipliziert, ergibt

\[
x_0^6=x_1^6=a,\qquad x_2^6=x_3^6=-a.
\]

Die sechste Potenz der Quadrikgleichung erzwingt \(L=1\). Umgekehrt wähle für \(L=1\) den Chart \(x_0=1\). Dann sind

\[
x_2^6=x_3^6=-1,\qquad x_1=\lambda x_2x_3,
\]

genau die gesuchten Punkte: 6 mal 6, also 36.

Zur Prüfung ihrer Nichtentartung setze \(x_2=\rho e^u,\ x_3=\sigma e^v\), mit \(\rho^6=\sigma^6=-1\), und eliminiere \(x_1=\lambda x_2x_3\). Weil \(L=1\), wird die lokale Gleichung

\[
(1+x_2^6)(1+x_3^6)+x_4^6+x_5^6
-6\psi\lambda x_2^2x_3^2x_4x_5=0.
\]

Ihr quadratischer Anteil ist

\[
36uv-6\psi\lambda\rho^2\sigma^2x_4x_5.
\]

Er ist nichtentartet. Die 36 Randpunkte sind somit ODP. Die Fallunterscheidung erschöpft den gesamten Koordinatenrand.

### Toruspunkte, Diskriminante und Anzahl

Normiere \(x_5=1\) und schreibe \(M=\prod_i x_i\). Die Gradientengleichung ist im Torus äquivalent zu

\[
\psi M=1,\qquad x_4^6=1,\qquad
x_0^6=x_1^6=a,\quad x_2^6=x_3^6=b,
\]

\[
a+b=2,\qquad a^2=Lb^2,\qquad t(ab)^2=1.
\]

Mit \(r=a/b\) folgt

\[
a=\frac{2r}{1+r},\quad b=\frac{2}{1+r},\quad
(1+r)^4-16tr^2=0,\quad L=r^2.
\]

Dabei sind \(r=0,-1\) ausgeschlossen. Elimination von \(r\) gibt exakt \(D(L,t)\). Die vier \(r\)-Wurzeln sind für \(t\ne0,1\) verschieden, denn die Diskriminante ihres Polynoms ist \(2^{20}t^3(t-1)\). Zwei verschiedene Wurzeln können denselben Wert \(r^2\) nur dann haben, wenn sie \(r\) und \(-r\) sind. Subtraktion der beiden Polynomgleichungen ergibt \(8r(r^2+1)=0\); folglich geschieht dies genau bei \(t=1/4,\ r=\pm i,\ L=-1\). Hier gilt

\[
D(L,1/4)=(L+1)^2(L^2-14L+1).
\]

Jede nichtverschwindende \(L\)-Wurzel hat sechs verschiedene \(\lambda\)-Wurzeln. Für festes \((a,b)\) können \(x_0^6=a,\ x_2^6=b,\ x_3^6=b\) unabhängig gewählt werden. Anschließend sind

\[
x_1=\lambda x_2x_3/x_0,\qquad
x_4=(\psi\lambda x_2^2x_3^2)^{-1}
\]

eindeutig bestimmt. Die übrigen sechsten Potenzen stimmen aufgrund der obigen Gleichungen. Dies liefert genau \(6^3=216\) Punkte. Die beiden \((a,b)\)-Lösungen bei \(L=-1,t=1/4\) sind verschieden und ergeben disjunkte Punktmengen.

Schließlich ist

\[
D(1,t)=256t(t-1)\ne0.
\]

Die Torussingulärfasern fallen also nie mit den zusätzlichen Randfasern \(L=1\) zusammen.

### Nichtentartung sämtlicher Torusknoten

Eliminiere \(x_1=\lambda x_2x_3/x_0\) im Chart \(x_5=1\). Logarithmische lokale Koordinaten \((u,v,w,z)\) für \((x_0,x_2,x_3,x_4)\), zentriert an einem der obigen Punkte, bringen \(F_\psi|_{Q_\lambda}\) in die Form

\[
a e^{6u}+a e^{-6u+6v+6w}
+b e^{6v}+b e^{6w}+e^{6z}+1
-6e^{2v+2w+z}.
\]

Wegen \(a+b=2\) lautet ihre Hesse-Matrix

\[
H=\begin{pmatrix}
72a&-36a&-36a&0\\
-36a&48&36a-24&-12\\
-36a&36a-24&48&-12\\
0&-12&-12&30
\end{pmatrix}.
\]

Eine direkte exakte Determinantenrechnung liefert

\[
\det H=1\,119\,744\,a(2-a)=2^9 3^7ab\ne0.
\]

Insbesondere erzeugt die doppelte \(L\)-Wurzel bei \(t=1/4\) **keine entarteten lokalen Singularitäten**: Es treffen lediglich zwei disjunkte Gruppen von je 216 ODP auf derselben Parameterfaser zusammen.

### Reichweite

Diese Rechnung klassifiziert die Singularitäten der angegebenen Fasern für endliche, von null verschiedene \(\lambda\). Sie behandelt nicht die zusätzlichen Grenzfasern \(\lambda=0,\infty\) und beweist keinen Leray- oder Lokalisierungsschritt. Insbesondere besitzen sämtliche betrachteten Fasern bereits sechs feste Singularitäten; ein Argument mit einer glatten offenen Faserfamilie benötigt zuerst eine geeignete Auflösung und die zugehörige Kontrolle der Kohomologie und Gruppenwirkung.

## 6. Zusätzliche exakte Kontrollen

### 6.1 Periodennormierung gegen die geometrische Schnittform

Die Faltungsdarstellung besitzt die Laplacetransform

\[
\mathcal L[D(e^{-x/6})](s)
=\frac1{18\pi^2}
\frac{\prod_{b\in\{1/6,1/3,1/2,2/3,5/6\}}\Gamma(b)
\ \Gamma(s)\Gamma(s+1/6)\Gamma(s+1/3)\Gamma(s+1/2)\Gamma(s+2/3)}
{\Gamma(s+5/6)^5}.
\]

Am Pol \(s=-1/3\) ergibt die Gamma-Rekursion zusammen mit der Reflexionsformel das Residuum \(16/3\). Es ist der Koeffizient von \(e^{-x/3}=\psi^2\) in der regulären Fermatentwicklung der bereits als Periodenlösung identifizierten Funktion \(D\). Daher besitzt \(P_1=P_0-2D\) den \(\psi^2\)-Koeffizienten

\[
1-2\cdot\frac{16}{3}=-\frac{29}{3}.
\]

Unabhängig ergibt die geometrische Gram-Matrix des manuellen Laufs R05

\[
\frac{Q(T_0\alpha,\alpha)}{Q(\alpha,\alpha)}
=\frac{-29/18}{1/6}=-\frac{29}{3}.
\]

Damit stimmt die Normierung der analytischen Konifoldfortsetzung mit der tatsächlichen markierten rationalen Klasse überein. Diese zusätzliche Kontrolle ersetzt nicht die Euler-Sprungherleitung; der Ausschlussbeweis hängt bereits von der dort exakt bestimmten Identität ab.

Die positive Zweierfaltung wurde außerdem über ihre Laplacetransform kontrolliert: Sowohl das Produkt der beiden Beta-Integrale als auch das Integral der angegebenen Gauß-Hypergeometrie ergeben

\[
\Gamma(5/6)\Gamma(2/3)
\frac{\Gamma(s)\Gamma(s+1/6)}{\Gamma(s+5/6)^2}.
\]

Dies kontrolliert insbesondere den relativen Faktor der Monotonieformel.

### 6.2 Quadratische Diskriminante

Für das im vorigen Abschnitt hergeleitete Polynom erhält die exakte Elimination

\[
\operatorname{Res}_r\bigl(r^2-L,(1+r)^4-16tr^2\bigr)=D(L,t).
\]

Die Diskriminante nach \(L\) ist

\[
\boxed{\operatorname{Disc}_L D=2^{32}t^3(t-1)(4t-1)^2.}
\]

Damit ist \(\psi^6=1/4\) unter den betrachteten glatten, von null verschiedenen Parametern der einzige Sonderfall für die Zahl der zusätzlichen Torussingulärfasern. Die größere Knotenzahl dort folgt aus zwei getrennten Knotengruppen auf derselben Faser; der lokale Hessian bleibt nichtentartet.

| Faserbedingung, \(\lambda\ne0,\infty\) | Feste Knoten | Zusätzliche Randknoten | Torusknoten | Summe |
|---|---:|---:|---:|---:|
| Allgemeiner Parameter | 6 | 0 | 0 | 6 |
| \(\lambda^6=1\) | 6 | 36 | 0 | 42 |
| Einfache Wurzel von \(D(\lambda^6,\psi^6)\) | 6 | 0 | 216 | 222 |
| \(\psi^6=1/4,\lambda^6=-1\) | 6 | 0 | 432 | 438 |

### 6.3 Tatsächlich ausgeführte Programme

Das Archiv enthält drei eigenständige Prüfprogramme:

- hodge_r09_pruefung.py: Resultante und Diskriminante, Faktorzerlegung im Sonderfall, Torus- und Rand-Hessians, exakte Phasenzählung, Ordnung des quadratischen Stabilisators, Gamma-Normierungen und Vergleich mit der Gram-Matrix. Benötigt SymPy; ausgeführt mit Version 1.14.0.
- r06m_counter_character_audit.py: neue unabhängige Implementierung der gesamten Charakterzählung und aller 15 Untergruppenrestriktionen über tatsächliche Gruppengeneratoren. Python-Standardbibliothek.
- hodge_auto_abgleich/hodge_r08_pencil.py: ursprüngliche exakte R08-Charakterrechnung, nochmals ausgeführt. Python-Standardbibliothek.

Alle drei Programme wurden mit Exitcode null ausgeführt. Die Ausgaben und die verwendeten Beweisnotizen sind im Reproduktionsarchiv enthalten. Die Programme kontrollieren endliche Identitäten und Dimensionen; die Aussagen über alle Parameter folgen aus den ausgeschriebenen analytischen und geometrischen Argumenten.

## 7. Was offen bleibt und was R10 bearbeiten soll

Der allgemeine Auftrag bleibt ein Beweis oder Gegenbeweis der rationalen Hodge-Vermutung. Weder die Ergebnisse dieser Familie noch eine vollständige Lösung sämtlicher ihrer Hodgeklassen würden automatisch alle glatten projektiven Varietäten erledigen.

Für die nächste Runde sind drei konkrete Aufgaben sinnvoll:

1. **Quadratische Träger:** Das Büschel \(x_0x_1=\lambda x_2x_3\) äquivariant auflösen. Dabei die sechs festen Knoten, den nichtglatten Basisort sowie die Grenzfasern \(\lambda=0,\infty\) einbeziehen. Anschließend die \(K'\)-Charaktere der Kohomologie einer allgemeinen aufgelösten Faser bestimmen. Erst wenn konkrete fehlende Charaktere in allen benötigten Graden nachgewiesen sind, kann die Lokalisierung aus dem linearen Fall angepasst werden. Ziel sind insbesondere die Muster \(001335\) und \(002244\) mit zusammen 450 Dimensionen.
2. **Variable Perioden:** Die nun ausgeschlossene Zweierfamilie nicht erneut numerisch absuchen. Stattdessen Kombinationen aus mindestens einer weiteren der geometrisch markierten Betti-Richtungen untersuchen und nach einer entsprechenden exakten Integral- oder Vorzeichenkontrolle suchen. Die Aussage auf sechs radialen Segmenten lässt andere komplexe Parameter und andere rationale Richtungen ausdrücklich offen.
3. **Historische Schlusskontrolle:** Vor einer weiteren Verwendung des modularen Ausschlusses aus der automatischen R06 dessen Abstiegs- und Nichtkonstanzargument vollständig unabhängig prüfen. Die hierfür benötigte Datei ist bereits vorhanden; dieser spezielle Beweis war nicht Voraussetzung der jetzigen Ergebnisse.

Ein Gegenbeispiel über den Rang-fünf-Block bräuchte weiterhin einen konkreten nichtnull rationalen Vektor \(n\), einen Parameter \(\psi_*\) und die exakten Nachweise

\[
\sum_jn_jP_j(\psi_*)=0,\qquad
\sum_jn_jP_j'(\psi_*)=0,\qquad
\psi_*\notin\overline{\mathbf Q}.
\]

Ein solches Tripel liegt nicht vor. Ein endlicher numerischer Suchlauf, eine einzelne Periodennullstelle oder die bisher fehlende Konstruktion eines Zyklus erfüllt diese Bedingungen nicht.

## Primärquellen

Die Herleitungen in den Abschnitten 2, 4 und 5 sind als eigene Ableitungen aus diesen Grundlagen ausgewiesen. Insbesondere behauptet keine der folgenden Quellen den hier untersuchten allgemeinen Gegenbeweis.

- **[Q1]** Clay Mathematics Institute, Hodge Conjecture, offizieller Problemstatus, am 4. Dezember 2026 geprüft: https://www.claymath.org/millennium/hodge-conjecture/
- **[Q2]** R. Kloosterman, Maximal families of nodal varieties with defect, Mathematische Zeitschrift 300 (2022), 1141–1156. Propositionen 3.3 und 3.7: https://link.springer.com/article/10.1007/s00209-021-02814-7
- **[Q3]** L. Maxim, L. Păunescu, M. Tibăr, Vanishing cohomology and Betti bounds for complex projective hypersurfaces. Gleichungen (1) und (5), Abschnitt 3.2: https://people.math.wisc.edu/~lmaxim/MPT.pdf
- **[Q4]** V. I. Danilov, A. G. Khovanskii, Newton polyhedra and an algorithm for computing Hodge-Deligne numbers, Math. USSR Izvestiya 29 (1987), 279–298. Proposition 3.9 und Remark 3.10, gedruckte Seite 289: https://www.math.toronto.edu/askold/1986-Izvestiya-5-english-s-Danilovym.pdf
- **[Q5]** A. P. Braun, H. Fortin, D. López García, R. Villaflor Loyola, More on G-flux and General Hodge Cycles on the Fermat Sextic, JHEP 06 (2024) 046. Theorem 1: https://arxiv.org/html/2401.00470v2
- **[Q6]** Y. André, Pour une théorie inconditionnelle des motifs, Publications Mathématiques de l'IHÉS 83 (1996), 5–49. Théorème de déformation 0.5 und Proposition 2.5.1: https://www.numdam.org/item/PMIHES_1996__83__5_0.pdf
- **[Q7]** F. Beukers, G. Heckman, Monodromy for the hypergeometric function nFn−1, Inventiones Mathematicae 95 (1989), 325–354. Lokale Exponenten und Konifoldreflexion; Levelts Theorem 3.5: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
- **[Q8]** N. Katz, Another look at the Dwork family. Insbesondere der in R05 verwendete Rang und die orthogonale Monodromie: https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf

### Eigene Arbeitsgrundlagen im Archiv

Der manuelle Bericht hodge_r05_dwork_beweis.md enthält die rationale Ebenenklasse, ihre Schnittzahlen, die exakte Periode und die gemeinsame Betti-Markierung. Die zwölf automatischen Dateien R05–R08 werden als unveränderte historische Quellen mitgeführt; die geprüfte lineare Trägerbrücke steht in hodge_r08_buendelbeweis.md. Die unabhängigen neuen Beweisnotizen und der aktualisierte gemeinsame Forschungsstand sind ebenfalls enthalten.
