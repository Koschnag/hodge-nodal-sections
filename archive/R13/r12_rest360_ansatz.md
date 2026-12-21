# R13 — Der restliche reine 360er-Block durch explizite gemischte (2,2,3)-Flächen

4. Dezember 2026. Der Dateipräfix `r12_*` ist der historische Arbeitspräfix: Während dieser manuellen Rechnung wurde die automatische Runde R12 abgeschlossen. Der vorliegende neue 360er-Beweis gehört deshalb zum manuellen Bericht **R13**.

## 1. Ergebnis und Reichweite

**Satz.** Für jede glatte Faser
\[
X_\psi=\left\{F_\psi:=x_0^6+\cdots+x_5^6-6\psi x_0x_1x_2x_3x_4x_5=0\right\}
\subset\mathbf P^5,\qquad \psi^6\ne1,
\]
ist der ganze rationale primitive Musterblock \(001335\), von Rang \(360\), durch algebraische Flächenklassen erzeugt.

Eine explizite erzeugende Menge erhält man aus den folgenden Flächen und ihren fasererhaltenden Diagonal- und Koordinatenpermutationsbildern:
\[
\boxed{
\begin{aligned}
x_0^2-cx_1x_2&=0,\\
x_3^2+x_4^2+x_5^2&=0,\\
x_1^3+x_2^3+i\sqrt3
   \left(x_3x_4x_5-\psi x_0x_1x_2\right)&=0,
\end{aligned}
\qquad c^3-3\psi^2c-2=0.}
\tag{1}
\]
Es werden alle drei Wurzeln \(c\) zugelassen; am Fermatpunkt genügen zwei, um die zwei Richtungen jedes vorkommenden Diagonalcharakters zu trennen.

Zusammen mit den getrennt bewiesenen 720 alten algebraischen Dimensionen und dem neuen 90er-Block \(002244\) sind damit alle **1170 durchgehend reinen primitiven \((2,2)\)-Dimensionen** dieser Dworkfamilie algebraisch. Hierfür sind die drei Charakterträger disjunkt.

Dies ist eine Aussage über einen bestimmten direkten Summanden einer bestimmten Vierfaltigkeitsfamilie. Die variablen Hodgekomponenten, insbesondere der Rang-5-invariante Raum, werden dadurch nicht erledigt. Eine Lösung der allgemeinen Hodge-Vermutung folgt daraus nicht.

## 2. Die exakte Faktorisierung

Setze
\[
U=x_1^3+x_2^3,\quad T=x_0x_1x_2,\quad V=x_3x_4x_5
\]
und
\[
\begin{aligned}
q_0&=x_0^2-cx_1x_2,\\
q_1&=x_3^2+x_4^2+x_5^2,\\
q_2&=U+i\sqrt3(V-\psi T),\\
g_0&=x_0^4+c x_0^2x_1x_2
            +(c^2-3\psi^2)x_1^2x_2^2,\\
g_1&=x_3^4+x_4^4+x_5^4
            -x_3^2x_4^2-x_3^2x_5^2-x_4^2x_5^2,\\
g_2&=U-i\sqrt3(V-\psi T).
\end{aligned}
\tag{2}
\]
Direkte Multiplikation gibt ohne jede Parameterannahme
\[
\boxed{F_\psi-q_0g_0-q_1g_1-q_2g_2
      =(c^3-3\psi^2c-2)x_1^3x_2^3.}
\tag{3}
\]
Daher gilt auf der Kurve
\[
\mathcal C:\quad c^3-3\psi^2c-2=0
\tag{4}
\]
die Darstellung \(F_\psi=\sum q_i g_i\), und (1) liegt tatsächlich in \(X_\psi\).

Die algebraische Anpassung \(c=c(\psi)\) ist entscheidend. Würde man die Fermatbedingung \(c^3=2\) über die ganze Familie unverändert festhalten, bliebe der Term \(-3\psi^2c\,x_1^3x_2^3\) übrig. Gleichung (4) beseitigt genau diesen Rest.

Die Diskriminante von (4) als Polynom in \(c\) lautet
\[
\operatorname{disc}_c(c^3-3\psi^2c-2)=108(\psi^6-1).
\tag{5}
\]
Außerdem ist \(c\ne0\). Somit ist \(\mathcal C\to
B:=\mathbf A^1\setminus\{\psi:\psi^6=1\}\) endlich étale vom Grad drei. Es kommt keine zusätzliche Ausschlussmenge glatter Dworkfasern hinzu.

## 3. Vollständiger Schnitt, Reduziertheit und Flatheit

### 3.1 Reguläre Folge auf jeder Faser

Für jedes \(c\ne0\) ist \(q_0\) eine nichtentartete Dreivariablenquadrik. Dasselbe gilt für \(q_1\) im anderen Variablentripel. Beide Quadriken sind irreduzibel. Ihre affinen Kegel sind geometrisch integral; das Produkt ist integral. Deshalb ist
\[
\mathbf C[x_0,\ldots,x_5]/(q_0,q_1)
\]
ein Integritätsring.

Darin ist \(q_2\) nicht null: Der Punkt
\([0:1:0:0:0:0]\) liegt auf \(q_0=q_1=0\), und dort ist \(q_2=1\).
Folglich ist \(q_2\) ein Nichtnullteiler im Quotienten. Die drei Gleichungen bilden auf jeder Faser eine reguläre Folge. Das Flächenschema
\[
Z_{\psi,c}:=V(q_0,q_1,q_2)
\]
ist ein vollständiger Schnitt vom Multigrad \((2,2,3)\), von reiner Dimension zwei und Grad zwölf.

### 3.2 Die Flächen sind reduziert

Auf dem Kegel \(q_1=0\) sind die Differentiale \(dq_1\) und \(dV\) an jedem vom Ursprung verschiedenen Punkt linear unabhängig. Denn eine Abhängigkeit \(dV=\lambda\,dq_1\) würde durch die Eulergleichung zunächst \(V=0\) erzwingen. Genau eine Koordinate wäre dann null, und in dieser Richtung wäre \(dV\ne0\), während \(dq_1=0\). Zwei Nullkoordinaten erzwingen auf \(q_1=0\) bereits den Ursprung.

Auf dem offenen Teil von \(Z_{\psi,c}\), wo beide Variablentripel nicht null sind, sind deshalb \(dq_0,dq_1,dq_2\) unabhängig: \(dq_0\ne0\) liegt im ersten Tripel, und die Anteile von \(dq_1,dq_2\) im zweiten Tripel sind \(dq_1,i\sqrt3\,dV\). Dieser offene Teil ist glatt.

Die ausgelassenen Achsenabschnitte sind endlich. Für das erste Nulltripel erhält man \(q_1=V=0\) in \(\mathbf P^2\). Für das zweite Nulltripel erhält man
\[
q_0=U-i\sqrt3\psi T=0
\]
in der anderen \(\mathbf P^2\). Die dortige Kubik verschwindet nicht identisch auf der irreduziblen Quadrik, wie derselbe Punkt \([0:1:0]\) zeigt. Die beiden projektiven Kurvenschnitte sind also endlich.

Somit ist jede zweidimensionale Komponente generisch glatt. Ein vollständiger Schnitt ist Cohen–Macaulay und besitzt keine eingebetteten Komponenten; generische Reduziertheit impliziert Reduziertheit. Dieser Beweis gilt auch bei den glatten Dworkparametern \(\psi^6=32/27\), wo sich einzelne Singularpunkte der Trägerflächen verändern können.

Am Fermatpunkt sind die zwölf Achsenpunkte genau zwölf gewöhnliche Doppelpunkte. Im ersten Tripel sind auf \(q_0=0\) die Differentiale \(dq_0,dU\) außerhalb des Ursprungs unabhängig: Eine Abhängigkeit erzwingt \(U=0\); dann sind \(x_1,x_2,x_0\) alle nicht null, und die \(x_0\)-Komponente schließt die Abhängigkeit aus. Zusammen mit der oben bewiesenen entsprechenden Aussage für \(q_1,V\) löst man am jeweiligen Achsenpunkt zwei lokale Koordinaten. Übrig bleibt die nichtentartete Quadrik im verschwindenden Tripel. Glattheit der Fläche wird für die Residuenformel ohnehin nicht verlangt.

### 3.3 Flatheit und horizontale Zyklusklassen

Die relative Familie über \(\mathcal C\) ist flach. Dies folgt bereits aus der faserweise regulären Folge; hier eine konkrete lokale Begründung.

Über einem lokalen diskreten Bewertungsring \(A\) der glatten Basiskurve ist
\[
R=A[x_0,\ldots,x_5]/(q_0,q_1)
\]
frei über \(A[x_1,x_2,x_4,x_5]\), mit Basis
\(1,x_0,x_3,x_0x_3\): Beide Quadriken sind monisch in \(x_0^2\) beziehungsweise \(x_3^2\). Insbesondere ist \(R\) flach über \(A\). Sei \(t\) ein lokaler Parameter. Aus
\(t r=q_2s\) in \(R\) folgt nach Reduktion modulo \(t\), dass
\(\bar q_2\bar s=0\). Der Faserring ist ein Integritätsring und \(\bar q_2\ne0\); also ist \(s=t s_1\). Wegen der Torsionsfreiheit von \(R\) folgt \(r=q_2s_1\). Somit hat \(R/(q_2)\) keine \(t\)-Torsion und ist über dem DVR flach. Die zugehörige projektive Familie ist ebenfalls flach.

Die relativen Flächen sind echte algebraische Zyklen in der glatten, projektiven Dworkfamilie nach diesem Basiswechsel. Ihre Bettiklassen bilden daher flache ganzzahlige Abschnitte. Man kann dies auch mit dem relativen Fundamentalzyklus und der Kompatibilität seiner Klasse mit Faserschnitten formulieren. Es wird keine variationale Hodge-Vermutung benutzt: Die Zyklen sind auf der ganzen Basis bereits durch (1) konstruiert.

Für die primitiven Klassen gilt
\[
\gamma_{\psi,c}:=[Z_{\psi,c}]-2h^2,
\tag{6}
\]
denn \(\deg Z_{\psi,c}=12\) und \(\int_{X_\psi}h^4=6\).
Auch (6) ist eine rationale algebraische Klasse.

## 4. Fermatklasse aus der Jacobi-Determinante

Der einzige für die folgende Klassenidentifikation benötigte externe spezielle Satz ist Villaflor Loyola, *Periods of Complete Intersection Algebraic Cycles*, Theorem 1.1. Für einen vollständigen Schnitt \(Z=V(f_1,f_2,f_3)\) in einer glatten Sextik-Vierfaltigkeit mit \(F=\sum f_i g_i\) ergibt er
\[
[Z]-\frac{\deg Z}{6}h^2
=-\frac13\operatorname{res}\!
\left(\frac{\det\operatorname{Jac}(f_1,g_1,f_2,g_2,f_3,g_3)\,\Omega}{F^3}\right)^{2,2}.
\tag{7}
\]
Der Satz verlangt keine Glattheit von \(Z\). Der Primärtext erklärt die Reduktion auf glatte vollständige Schnitte durch Deformation; Theorem 1.1 und Proposition 5.1 wurden im Original geprüft.

Bei \(\psi=0\) und \(c^3=2\) setze
\[
\Delta=(x_3^2-x_4^2)(x_3^2-x_5^2)(x_4^2-x_5^2)
\]
und
\[
R_c=x_0(x_0^2+c x_1x_2)(x_1^3-x_2^3)\Delta.
\tag{8}
\]
Zwei direkte Dreierdeterminanten liefern
\[
\begin{aligned}
\det\operatorname{Jac}_{x_0,x_1,x_2}(q_0,g_0,U)
 &=-18c\,x_0(x_0^2+c x_1x_2)(x_1^3-x_2^3),\\
\det\operatorname{Jac}_{x_3,x_4,x_5}(q_1,g_1,V)
 &=-12\Delta.
\end{aligned}
\tag{9}
\]
Die Ersetzung von \(U,V\) durch
\(U+i\sqrt3 V,U-i\sqrt3 V\) hat Determinante
\(-2i\sqrt3\). Die benötigte Zeilenumordnung ist gerade. Daher
\[
\boxed{P_c:=
\det\operatorname{Jac}(q_0,g_0,q_1,g_1,q_2,g_2)
=-432i\sqrt3\,c R_c.}
\tag{10}
\]
Der beigefügte Prüflauf berechnet zusätzlich die volle \(6\times6\)-Determinante unabhängig von dieser Blockzerlegung und bestätigt (10).

Im Fermat-Jacobiring
\[
\mathbf C[x_0,\ldots,x_5]/(x_0^5,\ldots,x_5^5)
\tag{11}
\]
überleben alle 24 Monome von (10). Keines hat einen Exponenten über vier, jedes hat Gesamtgrad zwölf. Sie geben somit nichtnull \((2,2)\)-Residuenlinien.

## 5. Charakterträger und der ganze Rang 360

### 5.1 Die zwei Diagonalgruppen werden unterschieden

Am Fermatpunkt wirkt die volle Diagonalgruppe
\[
H=\mu_6^6/\mu_6.
\]
Auf jeder Dworkfaser wirkt hingegen nur
\[
G=\{(\lambda_0,\ldots,\lambda_5)\in\mu_6^6:
       \lambda_0\cdots\lambda_5=1\}/\mu_6.
\tag{12}
\]
Ein Residuenmonom \(x^e\Omega/F_0^3\) trägt den vollen Fermatcharakter
\(a=e+(1,\ldots,1)\). Zwei solche Charaktere werden auf \(G\) gleich genau dann, wenn ihre Tupel modulo sechs um eine gemeinsame Konstante verschoben sind.

Die Charakterrechnung verwendet \(H\) nur zur Zerlegung der Fermatkohomologie. Alle geometrischen Translates im Erzeugungsbeweis liegen in \(G\rtimes S_6\), also in der tatsächlichen Automorphismengruppe jeder festen Dworkfaser.

### 5.2 Größe des Zielblocks ohne Numerik

Betrachte das Muster
\[
b=(0,0,1,3,3,5)\pmod6.
\]
Es hat \(6!/(2!2!)=180\) verschiedene Permutationen. Keine nichttriviale gemeinsame Verschiebung erhält dessen Multimenge; daher repräsentieren diese Permutationen genau 180 verschiedene \(G\)-Charaktere.

Für jeden dieser Charaktere gibt es exakt zwei volle Fermat-Lifts mit allen Einträgen in \(\{1,\ldots,5\}\): die Verschiebungen um zwei und vier. Ihre sortierten Tupel lauten
\[
(1,2,2,3,5,5),\qquad(1,1,3,4,4,5).
\tag{13}
\]
Beide haben Summe 18, also Hodgegrad \((2,2)\). Der entsprechende \(G\)-isotypische Raum hat daher am Fermatpunkt Dimension zwei; der ganze Musterblock hat Dimension \(180\cdot2=360\).

Die zugrunde liegenden \(G\)-Projektoren kommutieren mit Paralleltransport. Die Summe über dieses permutative Muster ist außerdem unter Galoiskonjugation der sechsten Einheitswurzeln stabil: Negation des Musters ist wieder eine Permutation davon. Der Block ist somit ein rationales Unterlokalsystem.

### 5.3 Was eine einzelne Fläche trifft

Der erste Faktor von \(cR_c\) hat vier Monome:
\[
c x_0^3x_1^3-c x_0^3x_2^3
+c^2x_0x_1^4x_2-c^2x_0x_1x_2^4.
\tag{14}
\]
Die Vandermonde \(\Delta\) liefert die sechs signierten Permutationen der Exponenten \((4,2,0)\).

Die 24 Gesamtmonome zerfallen in zwölf \(G\)-Charakterpaare. Jedes Paar enthält genau die beiden Fermat-Lifts seines Charakters. Nach geeigneter Anordnung der beiden Residuenbasisvektoren ist der Koeffizientenvektor, bis auf denselben nichtnull Gesamtfaktor und ein Paarvorzeichen,
\[
v_c=(c,-c^2).
\tag{15}
\]
Dies folgt bereits aus (14): Die gemeinsame Verschiebung der sechs Monomexponenten um \(-2\) modulo sechs verbindet einen Term vom Grad eins in \(c\) mit einem Term vom Grad zwei in \(c\). Bei den letzten drei Exponenten ist dies ein Dreierzyklus, der das Vandermondevorzeichen erhält; bei den ersten drei kehrt sich das Vorzeichen um.

### 5.4 Die zweite kubische Wurzel trennt beide Richtungen

Sei \(\omega^2+\omega+1=0\), \(\omega\ne1\). Am Fermatpunkt sind \(c,\omega c,\omega^2c\) die drei Wurzeln von \(c^3=2\), und alle drei Flächen sind tatsächlich durch (1) definiert.

In jedem der zwölf getroffenen \(G\)-Charakterräume liefern die ersten beiden Flächen die Matrix
\[
\begin{pmatrix}
c&\omega c\\
-c^2&-\omega^2c^2
\end{pmatrix},
\qquad
\det=-c^3\omega(\omega-1)\ne0.
\tag{16}
\]
Damit sind **beide** Dimensionen jedes dieser Charakterräume erzeugt. Die Charakterprojektoren dürfen hier über \(\mathbf C\) verwendet werden: Für eine endliche abelsche Gruppe gehört die Projektion eines Vektors zum komplexen linearen Spann seiner \(G\)-Translate.

Koordinatenpermutationen transportieren einen dieser Charaktere auf jeden der 180 Charaktere des Musters. Folglich enthält der komplexe Spann der geometrischen Klassen
\[
\{g\,\sigma\,\gamma_{0,c_j}:
   g\in G,\ \sigma\in S_6,\ j=1,2,3\}
\tag{17}
\]
den ganzen 360-dimensionalen Block. Umgekehrt haben alle Klassen ausschließlich diesen Charakterträger, wie (10)–(14) zeigen. Der Rang ist genau 360.

Alle Klassen in (17) sind rationale, sogar ganzzahlige primitive Bettiklassen. Deshalb hat ihr rationaler Spann ebenfalls Dimension 360 und ist genau der rationale Zielblock. Es wird nicht behauptet, dass ein einzelner komplexer Charakterprojektor eine rationale Klasse liefert; die Projektoren dienen nur zur Rangberechnung der tatsächlich rationalen geometrischen Klassen.

## 6. Transport auf jede glatte Faser

Gehe zu einer gemeinsamen endlichen étalen Überdeckung \(\widetilde B\to B\), auf der alle drei Wurzeln \(c_1,c_2,c_3\) markiert sind. Auf dieser Basis existieren alle drei Familien (1), und ebenso sämtliche in (17) verwendeten \(G\)- und Permutationstranslates.

Ihre Klassen sind nach §3 flach. Daher bleiben alle linearen Relationen und der Rang 360 auf jeder zusammenhängenden Komponente von \(\widetilde B\) erhalten. Eine solche Komponente, die über dem Fermatpunkt liegt, bildet surjektiv auf die zusammenhängende Basis \(B\) ab. Die Unabhängigkeit erreicht damit jede glatte ursprüngliche Dworkfaser.

Der Musterblock selbst ist durch die konstanten \(G\)-Projektoren ein paralleler direkter Summand. Die Komponenten unserer Klassen in allen anderen Blöcken verschwinden am Fermatpunkt und deshalb überall. Die erzeugten algebraischen Klassen sind auf jeder Faser genau der Zielblock, nicht nur irgendein 360-dimensionaler Unterraum.

Damit ist der Satz aus §1 bewiesen.

## 7. Zusätzliche exakte Zyklusrelation

Die drei kubischen Wurzeln erfüllen
\[
c_1+c_2+c_3=0,\quad
c_1c_2+c_1c_3+c_2c_3=-3\psi^2,\quad
c_1c_2c_3=2.
\]
Daraus folgt die weitere Identität
\[
F_\psi=q_1g_1+q_2g_2+
       \prod_{j=1}^3(x_0^2-c_jx_1x_2).
\tag{18}
\]
Die Gleichungen \(q_1,q_2\) sind dabei unabhängig von \(c_j\). Somit zerfällt der vollständige Schnitt
\(X_\psi\cap V(q_1,q_2)\) in die drei Flächen \(Z_{\psi,c_j}\). Die Flächen sind reduziert; zwei verschiedene Faktoren haben keine gemeinsame Flächenkomponente, denn deren gemeinsame Nullstellen erzwingen \(x_0=0,x_1x_2=0\), woraus nach \(q_1=q_2=0\) höchstens Kurven entstehen. Die Faktoren erscheinen mit Multiplizität eins.

Daher gilt bereits für algebraische Zyklusklassen
\[
[Z_{\psi,c_1}]+[Z_{\psi,c_2}]+[Z_{\psi,c_3}]=6h^2,
\qquad
\boxed{\gamma_{\psi,c_1}+\gamma_{\psi,c_2}+\gamma_{\psi,c_3}=0.}
\tag{19}
\]
Am Fermatpunkt bestätigt dies direkt
\(\sum c_j=\sum c_j^2=0\) in (15). Die dritte Wurzel liefert somit eine geometrisch erklärte Relation; sie erzeugt keine dritte Dimension in einem zweidimensionalen Charakterraum.

Als unabhängiger Grad- und Normalisierungscheck erhält man aus der regulären Einbettung in \(X_\psi\)
\[
c(N_{Z/X})=
\frac{(1+2h)^2(1+3h)}{1+6h}
=1+h+10h^2+\cdots,
\]
also \([Z]^2=120\) und \(\gamma^2=96\). Die reguläre Einbettung folgt lokal aus (3): Da \(X_\psi\) glatt ist, können auf \(Z\) nicht alle \(g_i\) gleichzeitig verschwinden; ein invertierbares \(g_i\) eliminiert eine der drei Gleichungen. Dieser Schnittzahlcheck ist für den Rangbeweis nicht erforderlich.

## 8. Exakte Reproduktion

Ausführen:
```bash
python r12_rest360_ansatz.py
```

Der Lauf benutzt nur exakte SymPy-Arithmetik. Er kontrolliert die Polynomidentität (3), die Diskriminante (5), beide Dreierdeterminanten und zusätzlich die volle Sechserdeterminante (10), alle 24 Monome und zwölf Charakterpaare, den symbolischen Determinanten (16), alle 180 Zielcharaktere und 360 gültigen Fermat-Lifts sowie die Disjunktheit zu den bisherigen Mustern.

Er schreibt `r12_rest360_zertifikat.json`. Der ausgeführte Lauf endete mit Exitcode null und `all_exact_assertions_passed: true`. Die geometrischen Argumente zu regulärer Folge, Reduziertheit, Flatheit und Transport stehen im Text; sie werden nicht durch die symbolischen Assertions ersetzt.

## 9. Primärquellen und Abgrenzung eigener Rechnung

1. Roberto Villaflor Loyola, **Periods of Complete Intersection Algebraic Cycles**, arXiv:1812.03964v5, 30. März 2021; veröffentlicht in *Manuscripta Mathematica* 167 (2022), 765–792. Theorem 1.1 liefert (7); Einleitung und Proposition 5.1 behandeln die Deformation der vollständigen Schnitte. Primärtext: https://arxiv.org/pdf/1812.03964 .
2. Andreas P. Braun, Hugo Fortin, Daniel López García, Roberto Villaflor Loyola, **More on G-flux and General Hodge Cycles on the Fermat Sextic**, arXiv:2401.00470v2, 26. Februar 2024. Die Aoki–Shioda-Quadrik in Gleichung (2.15) motiviert den ersten Faktor von (1); die Fermat-Residuenklassen sind dort in Abschnitt 3 beschrieben. Primärtext: https://arxiv.org/html/2401.00470v2 .
3. Die konkrete Deformation (1)/(4), die Identität (3), die Flachheitsprüfung und der Mehrwurzel-Rangbeweis (14)–(17) sind die hier vollständig dokumentierte Rechnung. Es wird kein Anspruch erhoben, ihre Neuheit gegenüber der gesamten mathematischen Literatur festgestellt zu haben.

Die Folgerung auf die zusammen 1170 algebraischen primitiven Dimensionen verwendet zusätzlich die getrennten Beweise des alten 720er-Blocks sowie des neuen 90er-Blocks. Diese Note erledigt genau den zuvor offenen 360er-Block.
