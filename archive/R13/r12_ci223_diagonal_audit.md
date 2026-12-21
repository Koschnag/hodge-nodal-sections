# R12 — Unabhängiger Audit der (2,2,3)-Flächen: Rang 90 und exakte endliche Monodromie

4. Dezember 2026. Zweitprüfung des neuen Flächenansatzes von `r12_quadratic_pushforward.md` und der zusätzlichen Diagonaltransportidee. Es wurde ein eigener symbolischer und charaktertheoretischer Prüflauf erstellt; der bisherige Hauptstatus wird durch diese Datei nicht geändert.

## 1. Geprüftes Ergebnis

**Der Schluss auf 90 zusätzliche algebraische primitive Dimensionen ist gültig.** Entscheidend ist, die drei verschiedenen gedrehten Parameterfamilien tatsächlich in die feste Dworkfaser zu transportieren. Der Orbit einer einzigen Familie unter der fasererhaltenden Gruppe \(G\) und \(S_6\) hat nur Rang 30. Die drei transportierten Familien haben dagegen zusammen exakt Rang 90 und erzeugen den gesamten zuvor fehlenden reinen Musterblock \(002244\).

Dieser Raum \(W\) besitzt darüber hinaus die explizite rationale Zerlegung

\[
W=W_0\oplus W_1\oplus W_2,\qquad \operatorname{rk}W_j=30,
\]

mit Monodromiebild genau \((\mathbf Z/2)^3\). Eine kleine Schleife um \(\psi=\pm\zeta^{-j}\) wirkt mit \(-I\) auf \(W_j\) und mit \(+I\) auf den beiden anderen Summanden. Die Summanden sind paarweise orthogonal für die Polarisation.

In Verbindung mit dem bereits geprüften 720-dimensionalen algebraischen Raum ergibt dies einen algebraischen primitiven Raum von Dimension **810**. Die beiden Räume haben disjunkte \(G\)-Charaktermuster. Vom durchgehend reinen Raum der Dimension 1170 bleiben damit 360 Dimensionen des Musters \(001335\) durch diese Konstruktionen noch nicht realisiert. Eine Aussage über alle variablen Hodgekomponenten oder die allgemeine Hodge-Vermutung folgt daraus nicht.

## 2. Gleichung, Flächenschema und relative Flatheit

Setze \(I=(0,2,4)\), \(J=(1,3,5)\),

\[
Q_I=\sum_{i\in I}x_i^2,\qquad Q_J=\sum_{j\in J}x_j^2,
\quad A=x_0x_2x_4,\quad B=x_1x_3x_5.
\]

Für ein Tripel \((u,v,w)\) sei

\[
R(u,v,w)=u^4+v^4+w^4-u^2v^2-u^2w^2-v^2w^2.
\]

Aus der Identität für drei Kuben folgt exakt

\[
F_\psi=Q_I R_I+Q_J R_J+
3(A-\kappa B)(A-\kappa^{-1}B),
\qquad \kappa+\kappa^{-1}=2\psi. \tag{1}
\]

Damit liegt

\[
S_\kappa=\{Q_I=Q_J=A-\kappa B=0\}\subset X_\psi. \tag{2}
\]

Die beiden Dreivariablenquadriken sind irreduzibel. Der Quotient nach \((Q_I,Q_J)\) ist der Koordinatenring des Produkts zweier geometrisch irreduzibler Quadrikkegel und deshalb ein Integritätsring. Darin ist \(A-\kappa B\) für jedes \(\kappa\ne0\) nicht null: Die zwei Terme haben verschiedene Bigrade bezüglich der zwei Variablentripel. Die drei Gleichungen bilden deshalb eine reguläre Folge. Das Schema ist ein vollständiger Schnitt vom Multigrad \((2,2,3)\), von reiner Dimension zwei und Grad zwölf.

Die Reduziertheit lässt sich unabhängig von einem Computeralgebrasystem prüfen. Auf dem Quadrikkegel eines nichtnull Tripels sind \(dQ\) und \(d(uvw)\) linear unabhängig. Wäre \(d(uvw)=\lambda dQ\), gäbe die Eulergleichung \(3uvw=2\lambda Q=0\). Bei genau einer Nullkoordinate ist \(d(uvw)\) in dieser Richtung nicht null, während \(dQ\) dort null ist; bei zwei Nullkoordinaten erzwingt \(Q=0\) schon das Nulltripel. Folglich ist (2) überall glatt, wo beide Tripel nicht null sind.

Die einzigen möglichen Singularitäten sind daher

\[
x_I=0,\ Q_J=B=0
\quad\text{oder}\quad
x_J=0,\ Q_I=A=0.
\]

Es sind je sechs, insgesamt zwölf Punkte. Sie sind tatsächlich gewöhnliche Doppelpunkte der Fläche: Im nichtnull Tripel lösen die unabhängigen Gleichungen \(Q\) und \(uvw\) zwei lokale Koordinaten; übrig bleibt die nichtentartete Dreivariablenquadrik im verschwindenden Tripel. Insbesondere ist der vollständige Schnitt generisch glatt. Ein vollständiger Schnitt ist Cohen–Macaulay und hat keine eingebetteten Komponenten; generische Reduziertheit impliziert hier Reduziertheit.

Die relative Flatheit braucht keine Vermutung über Deformationen von Hodgeklassen. Die Basis \(\mathbf G_{m,\kappa}\) wird durch \(\kappa=t^3\) endlich étale überdeckt. Nach diesem Wechsel ist die gesamte Flächenfamilie explizit trivial:

\[
S_1\times\mathbf G_{m,t}\longrightarrow
\{(S_{t^3},t)\},\qquad
([u_I:u_J],t)\longmapsto([t u_I:u_J],t). \tag{3}
\]

Die inverse Skalierung ist regulär, weil \(t\ne0\). Flatheit steigt entlang dieser treuflachen Überdeckung ab. Auch die zwölf Singularpunktsektionen bleiben einzeln fest. Alternativ kann man sie relativ aufblasen und erhält nach demselben Basiswechsel eine triviale Familie glatter Auflösungen. Der relative Fundamentalzyklus und sein Pushforward in die glatte Dworkfamilie definieren daher lokal konstante rationale Bettiklassen. Die Singularität der Trägerflächen beeinträchtigt diesen Schluss nicht.

Da \(\deg S_\kappa=12\) und \(\int_{X_\psi}h^4=6\), lautet ihre primitive Klasse

\[
\gamma_\kappa=[S_\kappa]-2h^2. \tag{4}
\]

Dies ist weiterhin eine rationale algebraische Klasse. Als unabhängige Konsistenzprüfung ergibt die reguläre Einbettung in eine glatte Dworkfaser

\[
c(N_{S/X})=\frac{(1+2h)^2(1+3h)}{1+6h}
=1+h+10h^2,
\]

also \([S]^2=120\) und \(\gamma^2=96\). Die Konormalsequenz ist entlang der Fläche surjektiv, weil sonst aus (1) \(dF_\psi=0\) folgen würde. Diese Schnittzahl ist für den Rangbeweis nicht nötig, bestätigt aber die Nichttrivialität und die primitive Korrektur.

## 3. Unabhängige Fermat-Residuenrechnung

Der verwendete externe Satz ist Villaflor Loyola, *Periods of complete intersection algebraic cycles*, Theorem 1.1: Für einen vollständigen Schnitt mit einer Darstellung \(F=\sum f_i g_i\) beschreibt \(\det\operatorname{Jac}(f_1,g_1,\ldots,f_3,g_3)\) die primitive Klasse unter der Griffiths-Residuenabbildung, bis auf den expliziten universellen nichtnull Faktor. Der Satz verlangt keine Glattheit des vollständigen Schnitts; die glatte umgebende Hyperfläche und das vollständige Schnittideal sind hier gegeben. Der Primärtext wurde geöffnet und geprüft.

Für ein Tripel gilt direkt

\[
\det\operatorname{Jac}(Q,R,uvw)
=-12(u^2-v^2)(u^2-w^2)(v^2-w^2). \tag{5}
\]

Schreibe \(V_I\) und \(V_J\) für die beiden Produkte rechterhand ohne \(-12\). Die lineare Umformung der letzten beiden Zeilen und die Umordnung der Variablen ergeben

\[
\det\operatorname{Jac}
(Q_I,R_I,Q_J,R_J,A-\kappa B,3(A-\kappa^{-1}B))
=-432(\kappa-\kappa^{-1})V_IV_J. \tag{6}
\]

Am Fermatpunkt wählen wir \(\kappa=i\). Dann ist dies

\[
P=-864i\,V_I V_J. \tag{7}
\]

Der eigene direkte \(6\times6\)-Determinantenlauf reproduziert (7). Es gibt genau 36 Monome, jedes mit Koeffizient \(864i\) oder \(-864i\). Jedes Exponententupel ist eine Permutation von \((0,0,2,2,4,4)\). Kein Exponent überschreitet vier; deshalb fällt im Fermat-Jacobiring \(\mathbf C[x]/(x_0^5,\ldots,x_5^5)\) kein Term weg.

## 4. Woher Rang 30 kommt und warum er nicht Rang 90 ist

Die volle Fermatdiagonalgruppe ist

\[
H=\mu_6^6/\mu_6,
\]

die fasererhaltende Dworkgruppe ist ihr Unterverband

\[
G=\ker(H\xrightarrow{\prod}\mu_6).
\]

Ein Residuenmonom mit Exponenten \(b\) trägt den \(H\)-Charakter \(a=b+(1,\ldots,1)\). Die 90 Permutationen von \((0,0,2,2,4,4)\) entsprechen 90 verschiedenen gültigen Fermatcharakteren; ihre \(a\)-Exponenten sind Permutationen von \((1,1,3,3,5,5)\).

Bei Einschränkung auf \(G\) werden \(a\) und \(a+t(1,\ldots,1)\) gleich. Genau drei gültige Fermatexponenten gehören zu jedem dieser \(G\)-Charaktere: die Verschiebungen um null, zwei und vier. Somit sind es 30 \(G\)-Charaktere, jeder mit drei Fermatlinien.

Der Orbit von (7) unter \(S_6\) besteht bis auf globale Vorzeichen aus den zehn Produkten \(V_{I'}V_{J'}\), wobei \(I'\sqcup J'\) eine ungeordnete Aufteilung in zwei Dreierblöcke ist. In jedem der 30 dreidimensionalen \(G\)-Räume haben die Einschränkungen dieser zehn Vektoren Rang genau eins. Dies wurde als eigene exakte rationale Matrixrechnung ausgeführt. Die \(G\)-Wirkung skaliert diesen einen Vektor nur. Daher ist

\[
\dim\langle G,S_6\rangle\gamma_i=30. \tag{8}
\]

Die 90 verschiedenen Monome allein hätten diesen Rang nicht bewiesen: Ohne die zusätzliche volle Diagonalwirkung sind die drei Monomrichtungen je Charakter gekoppelt.

## 5. Die zusätzliche Diagonalwirkung wird durch echte Familien realisiert

Sei \(\zeta=e^{2\pi i/6}\) und

\[
g=(\zeta,1,1,1,1,1).
\]

Für jedes \(j\) gilt die exakt nachgerechnete Gleichung

\[
F_\psi(g^jx)=F_{\zeta^j\psi}(x). \tag{9}
\]

Also bildet \(g^j\) die Faser \(X_{\zeta^j\psi}\) auf \(X_\psi\) ab. Die richtige Parameterwahl für die zu transportierende Fläche ist daher

\[
\kappa_j+\kappa_j^{-1}=2\zeta^j\psi. \tag{10}
\]

Die drei Werte \(j=0,1,2\) genügen. Betrachte die gemeinsame Überlagerung

\[
\widetilde B:
\quad s_j^2=\zeta^{2j}\psi^2-1\quad(j=0,1,2),
\qquad \psi^6\ne1,
\]

und setze

\[
\kappa_j=\zeta^j\psi+s_j.
\]

Das Produkt \((\zeta^j\psi+s_j)(\zeta^j\psi-s_j)=1\) zeigt, dass \(\kappa_j\) überall invertierbar ist und (10) erfüllt. Die drei quadratischen Funktionen haben disjunkte einfache Nullstellenpaare \(\{\pm\zeta^{-j}\}\). Ihre Quadratklassen sind unabhängig in \(\mathbf C(\psi)^\times/\mathbf C(\psi)^{\times2}\): An einem Nullpunkt eines einzelnen Faktors hätte jedes Produkt, das diesen Faktor enthält, eine ungerade Bewertung. Die gemeinsame Überlagerung ist deshalb zusammenhängend vom Grad acht und hat Gruppe \((\mathbf Z/2)^3\). Über \(B\) ist sie endlich étale. Am Fermatpunkt wird ein Basispunkt mit allen \(s_j=i\) gewählt, sodass alle \(\kappa_j=i\) sind.

Auf dieser gemeinsamen Basis liegen die tatsächlichen Familien

\[
Z_{j,\psi}=g^j S_{\kappa_j}\subset X_\psi. \tag{11}
\]

Ihre \(G\)- und \(S_6\)-Translate sind ebenfalls algebraische Familien. Es ist dabei gleichwertig, die Permutation vor oder nach \(g^j\) anzubringen: Die beiden Diagonalmatrizen \(\sigma g^j\sigma^{-1}\) und \(g^j\) haben dasselbe Koordinatenprodukt, sodass ihr Quotient in \(G\) liegt.

Bei \(\psi=0\) sind (11) genau die vollen zusätzlichen Fermatdiagonaltransporte \(g^jS_i\). Auf einem der drei Fermatmonome eines festen \(G\)-Charakters wirkt \(g\), je nach Pullback-/Pushforwardkonvention, mit \(\zeta^{b_0+1}\) oder dem Kehrwert. Die drei \(b_0\)-Werte sind null, zwei, vier; die drei Eigenwerte sind verschieden. Für einen nichtnull Vektor aus (8) sind alle drei Komponenten nichtnull. Seine drei Bilder unter \(1,g,g^2\) haben somit eine invertierbare Vandermondematrix.

Der eigene Prüflauf kontrolliert dies für alle 30 Charakterräume. Jeder erhält nun Rang drei, insgesamt

\[
30\cdot3=90. \tag{12}
\]

Alle dafür benutzten geometrischen Zyklusklassen sind rational. Die komplexen Charakterprojektoren dienen ausschließlich der Rangrechnung. Daher ist der Rang des rationalen Spanns ebenfalls 90; aus einem einzelnen komplexen Projektor wird keine Rationalität behauptet.

Auf der zusammenhängenden Überlagerung sind sämtliche Klassen flach. Ihre linearen Relationen und ihre Unabhängigkeit bleiben beim Paralleltransport erhalten. Der Rang ist damit auf jeder glatten Faser exakt 90, auch an besonderen komplexen Parametern. Da jeder Basispunkt ein Urbild auf \(\widetilde B\) hat, genügt dies für die Algebraizität auf jeder ursprünglichen Faser. Ein Abstieg der einzelnen Flächenschemata auf die ursprüngliche Basiskurve ist dafür nicht nötig.

Der \(G\)-Musterblock ist selbst ein paralleler direkter Summand der Kohomologie. Alle anderen Komponenten dieser Klassen verschwinden am Fermatpunkt und deshalb überall. Die erzeugten 90 Dimensionen sind also genau der gesamte reine Musterblock \(002244\).

## 6. Exakte Monodromie: drei rationale Vorzeichenräume

Für \(\kappa\ne\kappa^{-1}\) gibt (1) die Zyklusidentität in der glatten Dworkfaser

\[
[S_\kappa]+[S_{\kappa^{-1}}]
=[X_\psi\cap\{Q_I=Q_J=0\}]=4h^2. \tag{13}
\]

Die Faktoren sind verschieden und erscheinen mit Multiplizität eins. Daher gilt mit (4)

\[
\gamma_{\kappa^{-1}}=-\gamma_\kappa. \tag{14}
\]

Die \(j\)-te Deckinvolution \(s_j\mapsto-s_j\) ersetzt \(\kappa_j\) durch \(\kappa_j^{-1}\), lässt aber die beiden anderen \(\kappa_k\) fest. Sie wirkt somit auf dem gesamten von der \(j\)-ten Familie und ihren \(G\)-/\(S_6\)-Translaten erzeugten Rang-30-Raum mit \(-I\). Dieser Raum ist rational und, da der Decktausch nur das gemeinsame Vorzeichen ändert, als Unterlokalsystem schon auf \(B\) wohldefiniert. Nenne ihn \(W_j\).

Die Vandermonderechnung aus §5 beweist am Basispunkt

\[
W_0\oplus W_1\oplus W_2=W.
\]

Die Gleichung gilt daher für die ganzen lokalen Systeme. Um eine einfache Nullstelle \(\psi=\pm\zeta^{-j}\) wechselt nur \(s_j\) das Vorzeichen. Folglich ist die Monodromiematrix auf \(W\) genau

\[
T_j|_{W_j}=-I,\qquad T_j|_{W_k}=I\quad(k\ne j). \tag{15}
\]

Diese drei Vorzeichenwechsel sind unabhängig und jeder wirkt auf einem nichtnull Summanden. Das Monodromiebild ist deshalb **genau** \((\mathbf Z/2)^3\), mit jeder der drei Koordinatencharaktere in Multiplizität 30. Eine Schleife um unendlich wirkt trivial, entsprechend den geraden Polordnungen der drei quadratischen Funktionen dort.

Für \(u\in W_j\), \(v\in W_k\) mit \(j\ne k\) bewahrt \(T_j\) die Polarisation, aber

\[
Q(u,v)=Q(T_ju,T_jv)=Q(-u,v)=-Q(u,v).
\]

Also sind die drei Summanden paarweise orthogonal. Ihre Polarisationen sind positiv definit, weil der gesamte Raum rein vom Typ \((2,2)\) ist.

## 7. Präziser Gesamtfortschritt und Grenzen

Die bisher realisierten 720 Dimensionen tragen die Muster \(001245\) und \(001344\). Die neue Charakterrechnung ergibt ausschließlich \(002244\); die Summenräume sind disjunkt. Somit werden für jede glatte nichtnull Dworkfaser nun 810 primitive Dimensionen algebraisch erzeugt. Am Fermatpunkt ist derselbe neue Raum ebenfalls explizit konstruiert; die Algebraizität der bisherigen Summanden ist dort durch den bekannten Fermatfall gesichert.

Der Beweis hat keine Lücke der Form „am Fermatpunkt algebraisch, deshalb überall algebraisch“: Es liegen ausdrücklich Familien der benötigten Zyklen auf einer gemeinsamen endlichen étalen Überlagerung vor. Ebenso wird der Rang 30 aus der fasererhaltenden Symmetrie nicht mit 90 verwechselt; die zusätzliche Rangsteigerung wird durch drei konkret transportierte Parameterfamilien und 30 exakte Vandermondetests belegt.

Die allgemeine Hodge-Vermutung, der verbleibende reine Rang-360-Block und die variablen Hodgepunktfragen bleiben offen. Der zusätzliche Satz betrifft genau den hier bezeichneten Rang-90-Block.

## Reproduktion und Quelle

`python r12_ci223_diagonal_audit.py` erzeugt `r12_ci223_diagonal_audit_output.json`. Der Lauf ist beendet; sämtliche Assertions sind bestanden. Er prüft die Polynomzerlegung, den dreivariablen und den vollständigen sechsdimensionalen Jacobideterminanten, die Fermatmonome, die zehn Tripelpartitionen, sämtliche 30 ursprünglichen Ränge eins, sämtliche 30 erweiterten Ränge drei, die Disjunktheit vom alten Musterraum und die Schnittzahlkontrolle. Die Flatheits-, Überlagerungs- und Monodromieargumente sind die vorstehenden mathematischen Beweise; sie werden nicht als maschinenformalisiert bezeichnet.

Geöffnete Primärquelle: Roberto Villaflor Loyola, *Periods of complete intersection algebraic cycles*, arXiv:1812.03964v5, 30. März 2021, Theorem 1.1; veröffentlichte Fassung in *Manuscripta Mathematica*, DOI 10.1007/s00229-021-01290-x. https://arxiv.org/pdf/1812.03964

Der Rest dieses Audits ist eine explizite eigene Prüfung der vorliegenden Gleichungen und der finiten Charakterdarstellung. Ein Neuheitsanspruch gegenüber der gesamten Literatur wird nicht erhoben.
