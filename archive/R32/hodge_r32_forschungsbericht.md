# R32-M — Allgemeine Koniken: lineare Gewichte, lokale Starrheit und vollständige monomiale Symmetrie

**Stand: 5. Dezember 2026.** Abgeschlossene Forschungsiteration nach R31-M. Keine allgemeine Lösung der rationalen Hodge-Vermutung, keine externe Begutachtung, keine formale Beweisassistentenprüfung und kein Anspruch auf wissenschaftliche Priorität.

## 1. Was dieser Lauf tatsächlich erreicht

Der Übergang zum allgemeinen Konikansatz wurde ausgeführt. Es wurde keine neue Konikfamilie mit trivialem Stabilisator gefunden, und ihr allgemeiner Ausschluss wurde nicht bewiesen. Vier konkrete Teilaufgaben sind abgeschlossen:

1. **Die Symmetriegrenze aus R31 ist entfernt.** Jede glatte, den Koordinatentorus treffende Konik über dem nichtkonstanten generischen Parameter mit nichttrivialem Stabilisator in der gesamten projektiven monomialen Gruppe \(G=(\mu_5)^3\rtimes S_5\) ist ein Phasenbild einer schon in R31 erfassten Konik. Genauer enthält jeder solche Stabilisator eine Involution. Genau **425 Involutions-Fixorte** reichen aus, um alle diese Symmetriefälle zu beschreiben.
2. **Der allgemeine offene Ansatz ist erheblich reduziert.** Nach einer veröffentlichten Idee von Mustaţă werden Koordinatenskalierungen linear rekonstruiert. Auf einem ausdrücklich angegebenen Rangbereich verbleiben **sechs determinantal formulierte Gleichungen in sieben Formparametern**. Die Rückgewinnung von \(\eta^5\) ist eine explizite rationale Funktion.
3. **Ein vollständiger lokaler Deformationstest ist positiv entschieden.** An zwei exakten modularen Punkten sind die elf beliebigen Ebenen- und Konikrichtungen durch eine invertierbare Jacobi-Matrix kontrolliert. Der damit bewiesene charakteristisch-null lokale Zweig behält seine Doppeltranspositionssymmetrie; dort existiert kein übersehener symmetriebrechender Zweig.
4. **Ein endlicher Test ist vollständig durchgeführt.** Im angegebenen offenen Formchart über \(\mathbf F_7\) wurden sämtliche Formen und sämtliche relevanten Kernelgewichte erfasst. Alle zwanzig verbleibenden Parameterrepräsentanten besitzen eine ungerade Transpositionssymmetrie. Achtzehn davon liegen auf einem Rangabfall, den eine bloße Rechnung im generischen Rangbereich übersehen würde.

Die allgemeine rationale Hodge-Vermutung, die Algebraizität von \(v_{11}\) und die globale Frage nach Koniken mit trivialem monomialem Stabilisator bleiben offen. Frühere Hodge-Periodenbehauptungen werden hier nicht erneut zertifiziert.

## 2. Definitionen und vorhandene Abhängigkeiten

Wie zuvor betrachten wir

\[
Y_\eta:\quad \sum_{i=1}^{5}z_i^5-5\eta\prod_{i=1}^{5}z_i=0
\subset\mathbf P^4,
\]

über dem tatsächlichen Grundkörper

\[
K=\mathbf C(s),\qquad \eta(s)=\frac{ks^5-1}{5s^6},\qquad
k\in\mathbf C^\times,\qquad F=\overline K.
\]

Der Parameter ist nichtkonstant. Sei \(U\) der Koordinatentorusanteil von \(Y_\eta\), und

\[
\pi:U\to N,\qquad y_i=s z_i^5/\prod_jz_j,\qquad
N=\{\sum y_i=k-s^{-5},\ \prod y_i=s^5\}.
\]

Alle Chowgruppen haben rationale Koeffizienten.

Die neue lineare Algebra, die lokalen Hilbert-Rechnungen und die endliche Enumeration setzen keinen früheren Hodge-Nachweis voraus. Der Schluss über den abgestiegenen Zyklusspann übernimmt dagegen ausdrücklich R31 und dessen R24-/R28-/R29-/R30-Abhängigkeiten. Diese älteren Sätze wurden in diesem Lauf nicht vollständig erneut geprüft.

## 3. Alle monomialen Stabilisatoren sind erfasst

### 3.1 Richtige projektive Gruppe

Die für festes \(\eta\) erlaubte Phasengruppe lautet

\[
H=\{(\zeta_1,\ldots,\zeta_5)\in\mu_5^5:
\prod\zeta_i=1\}/\mu_5\simeq(\mathbf Z/5)^3.
\]

Die Quotientierung nach gemeinsamen Skalaren ist wesentlich. Setze

\[
G=H\rtimes S_5,\qquad |G|=125\cdot120=15000.
\]

Es wird keine Aussage benötigt, dass dies bei jedem besonderen Quintikparameter die volle abstrakte Automorphismengruppe ist.

**Satz.** Eine glatte Konik über dem nichtkonstanten generischen Parameter, die den Koordinatentorus trifft und einen nichttrivialen \(G\)-Stabilisator besitzt, wird von einer Involution in \(G\) fixiert. Jede solche Involution ist \(H\)-konjugiert zu einer Transposition oder Doppeltransposition.

### 3.2 Gemischte Elemente der Ordnung zwei oder drei

Identifiziere

\[
H=\{w\in\mathbf F_5^5:\sum w_i=0\}/\langle(1,1,1,1,1)\rangle.
\]

Für ein Element \(g=(w,\sigma)\) der Primordnung \(p=2\) oder \(3\) gilt

\[
N_\sigma w:=\sum_{j=0}^{p-1}\sigma^j w=0.
\]

Weil \(p\) in \(\mathbf F_5\) invertierbar ist, liefert

\[
b=-p^{-1}\sum_{j=0}^{p-1}j\sigma^j w
\]

die Identität \(b-\sigma b=w\). Folglich ist

\[
(b,1)^{-1}(w,\sigma)(b,1)=(0,\sigma).
\]

Die Konik ist also ein erlaubtes Phasenbild einer unter einer reinen Permutation invarianten Konik. Bei Ordnung drei liefert das R31-Argument sogar eine tatsächlich fixierende ungerade Transposition; nach Rückkonjugation liegt damit auch im ursprünglichen Stabilisator eine Involution.

### 3.3 Gemischte Fünferzyklen

Ein Element, dessen Permutationsteil ein Fünferzyklus ist, hat für einen determinanteneins Diagonallift die fünfte Potenz \(I\). Seine fünf Eigenpunkte haben sämtlich nichtnull Koordinaten. Nach Skalierung sind diese fünfte Einheitswurzeln, also

\[
z_i^5=1,\qquad \prod_i z_i=\theta\in\mu_5.
\]

An einem solchen Punkt ist die Quintikgleichung \(5-5\eta\theta\). Ein Fixpunkt kann daher nur bei \(\eta^5=1\) auf der Quintik liegen.

Jeder nichttriviale Automorphismus einer glatten Konik \(\mathbf P^1\) von Ordnung fünf hat Fixpunkte. Eine punktweise Fixierung der Konik ist wegen der eindimensionalen Umgebungs-Eigenräume ebenfalls ausgeschlossen. Über dem nichtkonstanten generischen Parameter gibt es folglich keine solche invariant bleibende Konik.

Hier wurde eine mögliche Falle ausdrücklich vermieden: Gemischte Fünferzyklen sind nicht alle phasenkonjugiert zum reinen Fünferzyklus. Für einen festen Zyklus gibt es fünf entsprechende Konjugationsklassen. Die korrekte notwendige Bedingung ist \(\eta^5=1\), nicht stets \(\eta=1\).

### 3.4 Reine Phasen der Ordnung fünf

Wenn eine Koordinate identisch auf einer Konik verschwindet, ist ihr Torusstück leer. Andernfalls kann eine nichttriviale Phase nicht punktweise wirken. Nach Diagonalisierung ihrer Wirkung auf \(\mathbf P^1\) sind alle fünf Koordinatenformen nichtnull Vielfache eines der drei Monome \(X^2,XY,Y^2\).

Alle drei Gruppen sind besetzt, weil eine glatte Konik eine Ebene aufspannt. Die determinanteneins Bedingung erzwingt für ihre Größen genau

\[
(n_0,n_1,n_2)=(1,3,1)\quad\text{oder}\quad(2,1,2).
\]

Im ersten Fall könnte der einzelne nichtnull Koeffizient von \(X^{10}\) in der Quintikidentität nicht verschwinden. Im zweiten Fall haben die Koordinaten nach Umordnung die Form

\[
(aX^2,bX^2,cXY,dY^2,eY^2),\qquad abcde\neq0.
\]

Die Quintikbedingung ist exakt

\[
(a^5+b^5)X^{10}
+(c^5-5\eta abcde)X^5Y^5
+(d^5+e^5)Y^{10}=0.
\]

Daher bestehen zwei paarweise fünfte-Potenz-Auslöschungen. Nach einer Phase liegt die Konik in der Ebene
\(z_1+z_2=z_4+z_5=0\) und ist eine der I0-Koniken. Sie besitzt die tatsächliche Doppeltranspositionssymmetrie \((12)(45)\). Dieser Fall ist bereits von R24/R31 erfasst.

Der Satz von Cauchy macht diese Primordnungsfälle erschöpfend.

### 3.5 Genau 425 Fixorte und Konsequenz für Chow

Die exakte Gruppenrechnung ergibt:

| Involutionstyp in \(G\) | Anzahl |
|---|---:|
| Projektion auf eine Transposition | 50 |
| Projektion auf eine Doppeltransposition | 375 |
| Gesamt | 425 |

Zusätzliche Dreierzyklus-Fixorte sind nicht nötig: Jede solche Konik liegt bereits auf einem Involutions-Fixort.

Damit stimmt die Menge der glatten, den Torus treffenden Koniken mit nichttrivialem \(G\)-Stabilisator genau mit der in R31 erfassten Menge aus Permutationssymmetrie und ihren Phasenbildern überein. Für die jeweiligen rationalen Quotientenklassenspannen folgt

\[
W_G=W_{\mathrm{sym}},\qquad
\boxed{W_G^{\operatorname{Gal}(F/K)}=0}.
\]

Die zweite Gleichung verwendet den benannten R31-Satz. Es wird weder \(W_G=0\) noch die Leere seines geometrischen Komplements behauptet.

Das Programm full_monomial_symmetry_verify.py prüft die Projektivquotient-Gruppe, 925 relevante Elemente der Ordnung zwei oder drei samt Konjugationen, 3000 gemischte Fünferzyklen und ihre 15000 Eigenpunkte sowie die notwendigen Koordinatenidentitäten. Die geometrischen Darstellungsargumente sind ausgeschrieben, nicht formal maschinenverifiziert.

## 4. Allgemeine Koniken mit sieben Formparametern

### 4.1 Übernommene Forschungsidee und eigener konkreter Ansatz

Mustaţă, Proposition 1.1 in [Singular plane sections and the conics in the Fermat quintic threefold](https://arxiv.org/pdf/2111.01588), verwendet lineare Rekonstruktion der Koordinatenskalierungen aus Koordinatennullstellen. Diese Idee wird hier übernommen. Unsere konkrete Koeffizientenmatrix und die folgende lokalisierte Determinantenform wurden eigenständig abgeleitet und geprüft.

Auf dem offenen Bereich mit zehn verschiedenen Koordinatennullstellen verwenden wir

\[
f_1=XY,\qquad f_2=(X-Y)(X-\ell Y),\qquad
f_i=X^2+b_iXY+d_iY^2,\quad i=3,4,5.
\]

Die sieben Formparameter sind
\((\ell,b_3,d_3,b_4,d_4,b_5,d_5)\).
Die ursprünglichen Koordinaten sind \(Q_i=a_i f_i\), mit \(a_i\neq0\).

Die Normierung beruht auf \(\mathrm{PGL}_2\), gemeinsamer Skalierung und der Wahl zweier quadratfreier Koordinatenformen mit disjunkten Nullstellen. Auf dem erklärten Zehn-Punkte-Bereich sind auch die führenden Koeffizienten der übrigen Formen nichtnull, weil ihr Wert am als \(\infty\) normierten Nullpunkt von \(Q_1\) nicht verschwinden darf. Außerhalb dieses Bereichs sind weitere Charts nötig.

Die Formen spannen eine Ebene genau dann, wenn
\((d_3,d_4,d_5)\neq(\ell,\ell,\ell)\).
Im ursprünglichen R31-Chart wird bereits \(d_3\neq\ell\) vorausgesetzt.

### 4.2 Exakte lineare Gleichung und Rückgewinnung des Parameters

Bilde in der Zeilenreihenfolge \(X^{10-j}Y^j\), \(j=0,\ldots,10\), die Matrix

\[
M=[f_1^5,\ldots,f_5^5,-f_1f_2f_3f_4f_5].
\]

Für

\[
\lambda_i=a_i^5,\qquad \mu=5\eta\prod_i a_i
\]

ist die ursprüngliche Quintikidentität genau

\[
M(\lambda_1,\ldots,\lambda_5,\mu)^t=0.
\]

Umgekehrt wählt man über einem algebraischen Abschluss fünfte Wurzeln \(a_i^5=\lambda_i\). Dann rekonstruiert

\[
\eta=\frac{\mu}{5\prod_i a_i},\qquad
\boxed{\eta^5=\frac{\mu^5}{5^5\prod_i\lambda_i}}
\]

eine tatsächliche Lösung. Über einem kleineren Grundkörper können die fünften Wurzeln eine endliche Erweiterung verlangen. Die Formel für \(\eta^5\) ist unter gemeinsamer Skalierung des Kernelvektors invariant.

Da \(f_1^5=X^5Y^5\), hat die erste Spalte nur den Eintrag 1 in Zeile 5. Schreibe \(M=[e_5\mid N]\), und entferne Zeile 5 aus \(N\), um eine \(10\times5\)-Matrix \(B\) zu erhalten. Spaltenoperationen geben exakt

\[
\boxed{\operatorname{rank}M=1+\operatorname{rank}B.}
\]

### 4.3 Sechs Gleichungen auf einem Rangbereich

Sei \(\operatorname{rank}B=4\), und seien alle Gewichte sowie \(\mu\) nichtnull. Dann sind die ersten vier Spalten von \(B\) bereits unabhängig: Die Kernelrelation mit \(\mu\neq0\) drückt die fünfte Spalte durch sie aus.

Wähle deshalb vier Zeilen \(R\) mit

\[
\Delta=\det B_{R,\{0,1,2,3\}}\neq0.
\]

Für \(j=0,\ldots,4\) setze

\[
v_j=(-1)^j\det(B_R\text{ ohne Spalte }j).
\]

Dann gilt \(B_Rv=0\), \(v_4=\Delta\), und für jede der sechs übrigen Zeilen \(s\)

\[
B_s v=\det\begin{pmatrix}B_R\\B_s\end{pmatrix}.
\]

Die sechs Bedingungen \(B_sv=0\) sind daher eine exakte lokalisierte Form aller maximalen Minoren. Nach Invertierung von \(\Delta\) erzeugen sie dasselbe Determinantenideal. Dies folgt unmittelbar durch Lösung der ersten vier Spalten; die fünfte muss in jeder verbleibenden Zeile dieselbe Linearkombination sein.

Die Rekonstruktion ist

\[
(\lambda_2,\lambda_3,\lambda_4,\lambda_5,\mu)=v,\qquad
\lambda_1=-N_5v.
\]

Auf dem offenen Bereich mit nichtnull \(\lambda_i\) ist dies äquivalent zur ursprünglichen Gleichung. Es reichen \(\binom{10}{4}=210\) mögliche Zeilenwahlen; die letzte Spalte muss nicht als alternative Pivotspalte verwendet werden.

**Grenze:** Der Bereich \(\operatorname{rank}B\le3\) ist nicht enthalten. Dort hat der projektive Kernel positive Dimension, und die Gewichte dürfen nicht durch einen einzigen Kofaktorvektor ersetzt werden. Die spätere Enumeration zeigt konkret, dass dies keine verzichtbare Ausnahme ist.

### 4.4 Nichtleere, reguläre Teststelle

Über \(\mathbf F_{17}\) liegt die bekannte symmetrische Konik auf der Formteststelle

\[
(\ell,b_3,d_3,b_4,d_4,b_5,d_5)
=(5,12,14,6,15,3,9).
\]

Für die vier Koeffizientenzeilen \(R=(0,1,2,3)\) sind

\[
\Delta=12,\quad v=(8,12,16,15,12),\quad\lambda_1=2.
\]

Der vollständige Kernelvektor ist also
\(2(1,4,6,8,16,6)\), und die rekonstruierte Größe ist
\(\eta^5=5=3^5\pmod{17}\).

Die sechs Restgleichungen haben dort Jacobi-Rang 6. Nach Ergänzung um die Ableitung der rationalen Funktion \(\eta^5\) ist die \(7\times7\)-Determinante

\[
\boxed{9\pmod{17}}.
\]

Die Ableitung lautet
\((16,14,0,0,11,5,4)\).
Ein Tangentenvektor der sechs Gleichungen ist
\((16,5,9,12,4,1,0)\), an dem \(d(\eta^5)=1\).
Diese Werte wurden durch eine unabhängige Gegenrechnung bestätigt.

Damit ist nicht bloß eine erwartete Dimensionszählung gegeben: An dieser Teststelle ist der Formenraum glatt eindimensional und \(\eta^5\) ein lokaler Parameter. Die entsprechende étale offene Situation besitzt auch charakteristisch-null Punkte. Diese Teststelle gehört weiterhin zur bekannten symmetrischen Familie; sie liefert keine neue unsymmetrische Konik.

seven_shape_system.json enthält die vollständige Matrix und die determinantal definierten sechs Gleichungen. linear_weights_verify.py prüft die Rekonstruktion, alle offenen Bedingungen und die exakten modularen Ableitungen ohne numerische Differenzen.

## 5. Vollständiger lokaler Test auf Symmetriebruch

### 5.1 Alle elf Deformationsrichtungen

Eine allgemeine lokale Ebenennormierung lautet

\[
z=(u,v,w,au+bv+cw,du+ev+fw).
\]

Eine allgemeine monische Konik darin hat die Gleichung

\[
Q=w^2+q_0u^2+q_1uv+q_2v^2+q_3uw+q_4vw.
\]

Die sechs Ebenen- und fünf Konikparameter beschreiben einen vollständigen offenen Hilbertchart. Es wurde keine Symmetrie vorgeschrieben. Eine glatte Konik spannt eine eindeutige Ebene auf; eine Parametrisierung von \(\mathbf P^1\) muss hier nicht mehr quotientiert werden.

Division von \(\sum z_i^5-5\eta\prod z_i\) durch das monische \(Q\), als Polynom in \(w\), liefert elf Restkoeffizienten: sechs ohne \(w\) und fünf mit genau einer Potenz \(w\). Sie sind Polynome über \(\mathbf Z[\eta]\).

An einem Punkt mit \(F=QC\) ist die Ableitung modulo \(Q\)

\[
\delta F-C\,\delta Q.
\]

Ihre elf Spalten erfassen somit sämtliche beliebigen Ebenen- und Konikrichtungen, nicht nur den früheren invarianten Ansatz.

### 5.2 Exakte Punkte und Determinanten

Der Hauptpunkt liegt modulo 17 bei \(\eta=3\):

\[
z=(u,v,w,13u+4v+w,16u+6v+6w),
\]

\[
Q=w^2-5u^2+8uv+8uw-8v^2-vw.
\]

Die ursprüngliche Quintik wird von \(Q\) geteilt, die Konik ist glatt, und \(\eta^5\neq1\). Der vollständige feste-\(\eta\)-Jacobi-Test ergibt

\[
\boxed{\det J=6\pmod{17}}.
\]

Derselbe Punkt besitzt im R31-Binärformenchart die Parameter

\[
(c,\ell,A_3,B_3,C_3,A_4,B_4,C_4,A_5,B_5,C_5)
=(3,7,4,1,-7,-1,3,-8,8,-3,-1).
\]

Dort ergibt die unabhängige Ableitung aller elf ursprünglichen Koeffizientengleichungen die Determinante \(4\pmod{17}\). Alle fünf Diskriminanten und alle zehn paarweisen homogenen Resultanten sind nichtnull. Der Punkt liegt also wirklich im Zehn-Punkte-Bereich. Die Formteststelle aus §4.4 entsteht aus derselben Parametrisierung durch \(X\leftrightarrow Y\).

Ein zweiter Punkt aus dem früheren R27-Ansatz bei \(\eta=2\) modulo 13 liefert ebenfalls einen nichtnull vollständigen Jacobi-Determinantenwert \(4\pmod{13}\). Er hat Koordinatentangenten und wird nicht als Zehn-Punkte-Teststelle verwendet.

### 5.3 Warum daraus eine Aussage in Charakteristik null folgt

Über \(\operatorname{Spec}\mathbf Z_{(p)}[\eta]\) liegen elf Gleichungen in elf Hilbertparametern vor. Eine am angegebenen Punkt invertierbare Jacobi-Determinante macht den Morphismus dort étale, nach dem [Jacobi-Kriterium, Stacks Project Tag 02GU, (8)](https://stacks.math.columbia.edu/tag/02GU).

Weil Ausgangs- und Zielrestkörper beide \(\mathbf F_p\) sind, ist der vervollständigte lokale Ring über der Basis

\[
\mathbf Z_p[[t]],\qquad \eta=\eta_0+t.
\]

Die Parameter besitzen eine eindeutige formale Fortsetzung. Die étale Umgebung hat auch charakteristisch-null Punkte und dominiert eine nichtleere offene Menge der Parameterbasis. Es handelt sich also nicht um die ungeprüfte Übertragung eines zufälligen modularen Zahlenbefunds.

Die Doppeltransposition \((12)(34)\) fixiert den angegebenen Spezialpunkt und wirkt auf dem vollständigen relativen Hilbertschema über der Basis. Sie muss wegen Eindeutigkeit der formalen Fortsetzung den gesamten lokalen Zweig fixieren. Die Fixgleichungen verschwinden in der Vervollständigung und daher im lokalen Ring. Der entsprechende charakteristisch-null lokale Zweig liegt folglich im Symmetrie-Fixort.

**Lokaler Schluss:** An diesen Punkten existiert keine zusätzliche infinitesimale oder höherordentliche symmetriebrechende Verzweigung. Der Test beweist weder, dass alle Punkte der früheren Komponente regulär sind, noch dass andere Komponenten oder besondere Verzweigungspunkte fehlen.

Das Programm berechnet zusätzlich Hensel-Zeugen bis \(p^3\) und prüft dort die ursprünglichen Gleichungen und die erhaltene Symmetrie. Die Aussage für alle Ordnungen beruht auf dem étalen Argument, nicht auf einer Extrapolation dieser endlichen Zeugen.

## 6. Vollständige Enumeration des angegebenen Charts über \(\mathbf F_7\)

### 6.1 Exakte Reichweite

Untersucht werden ausschließlich \(\mathbf F_7\)-rationale Formen im oben angegebenen monischen Chart, mit zehn verschiedenen geometrischen Koordinatennullstellen und dreidimensionalem Formenspann. Insbesondere sind die Nullstellen der normierten ersten beiden Formen schon in \(\mathbf F_7\); damit ist dies nicht die Menge sämtlicher über \(\mathbf F_7\) definierten Koniken.

Die letzten drei Formen werden als ungeordnete Dreiermenge enumeriert, also bis auf deren Koordinatenpermutation. Gezählt werden Form-/Gewichtsrepräsentanten, nicht projektive Koniken modulo aller Reparametrisierungen.

Der Algorithmus berechnet den vollständigen Kernel von \(B\). Bei Rang drei werden alle projektiven Kernelvektoren mitgenommen. Weil die fünfte Potenz auf \(\mathbf F_7^\times\) bijektiv ist, lassen sich die nichtnull Gewichte eindeutig zu Koordinatenskalierungen zurückgewinnen.

### 6.2 Tatsächliche Ergebnisse

| Stufe | Anzahl |
|---|---:|
| Zulässige \(\ell\)-Werte | 5 |
| Ungeordnete Dreiermengen vor dem gemeinsamen Wurzeltest | 14625 |
| Formen mit zehn verschiedenen Nullstellen und Rang drei | 13197 |
| Davon \(\operatorname{rank}B=5\) | 13099 |
| Davon \(\operatorname{rank}B=4\) | 92 |
| Davon \(\operatorname{rank}B=3\) | 6 |
| Projektive Kernelgewichte mit allen \(\lambda_i,\mu\neq0\) | 38 |
| Davon bei glattem Quintikparameter \(\eta^5\neq1\) | 20 |

Von den zwanzig letzten Repräsentanten stammen **achtzehn aus Rang \(B=3\)** und nur **zwei aus Rang \(B=4\)**. Jeder besitzt eine ausdrücklich geprüfte ungerade Transposition als Stabilisator. Vierzehn haben reinen Permutationsstabilisator der Ordnung 4, sechs der Ordnung 8. Alle vollständigen festen-\(\eta\)-Jacobi-Matrizen haben Rang 10.

Sämtliche zwanzig Originalidentitäten, Diskriminanten, Resultanten und Rangbedingungen wurden nach der Enumeration noch einmal mit unabhängiger SymPy-Algebra überprüft. Für jede gefundene ungerade Transposition ist die induzierte Ebenenmatrix im Ergebnis enthalten.

### 6.3 Keine verborgenen relativen Phasen — aber keine komplexe Nichtexistenzaussage

Bei einer über \(\mathbf F_7\) parametrisierten glatten Konik liegen die Nullstellen der quadratischen Koordinatenformen in \(\mathbf P^1(\mathbf F_{49})\). Ein monomialer Stabilisator permutiert diese Menge. Drei verschiedene Nullstellen bestimmen seine induzierte Möbius-Abbildung daher bereits über \(\mathbf F_{49}\).

Nach Wahl einer Matrix über diesem Körper sind die Proportionalitätsfaktoren zwischen den transformierten Koordinatenquadriken ebenfalls dort definiert. Ein gemeinsamer projektiver Skalar kürzt sich in ihren Quotienten heraus. Die relativen Phasen liegen deshalb in

\[
\mu_5\cap\mathbf F_{49}^\times=\{1\},
\]

da \(5\) teilerfremd zu 48 ist. Der geometrische monomiale Stabilisator ist in diesem Bereich somit bereits der reine Permutationsstabilisator. Diese geometrische Argumentation benutzt keine Übertragung der früheren Chow-Sätze auf endliche Körper.

Der Scan findet keinen unsymmetrischen Punkt und keinen Punkt mit invertierbarer vollständiger fester-\(\eta\)-Jacobi-Matrix dieses Charts. **Daraus folgt keine Nichtexistenz über \(\mathbf C\).** Nicht erfasst sind höhere Restkörper, andere Normierungscharts oder charakteristisch-null Komponenten ohne solche rationalen Spezialisierungen. Jacobi-Rang 10 allein beweist weder Singularität noch eine zusätzliche reduzierte Familie; ein positivdimensionaler glatter Ort und nichtreduzierte Strukturen sind dadurch nicht entschieden.

## 7. Konkrete Fixgleichungen und nächster abgeschlossener Test

Die Datei involution_fixed_loci.json enthält alle 425 Involutionen als Permutation und projektive Phasenexponenten. involution_fixed_loci.py stellt eine exakte Funktion zur Erzeugung der Fixgleichungen bereit.

Im vollständigen Hilbertchart sei

\[
E=\begin{pmatrix}
1&0&0\\0&1&0\\0&0&1\\a&b&c\\d&e&f
\end{pmatrix}.
\]

Für eine monomiale Matrix \(g\) sei \(T\) der obere \(3\times3\)-Block von \(gE\). Die Ebene ist genau dann invariant, wenn die sechs unteren Einträge von \(gE-ET\) verschwinden. Die Konik ist zusätzlich invariant, wenn

\[
Q(Tx)=\gamma Q(x)
\]

gilt, wobei \(\gamma\) der \(w^2\)-Koeffizient von \(Q(Tx)\) ist. Die fünf übrigen Koeffizienten liefern fünf weitere Fixgleichungen. Auf einer invarianten Ebene ist \(T\) automatisch invertierbar; auf dem Konikfixort ist deshalb auch \(\gamma\neq0\). Der Generator behandelt die fünften Einheitswurzeln modulo \(\Phi_5\) und wurde an der bekannten fixierten Konik sowie an einer nichtfixierenden Transposition geprüft.

**Die Entfernung dieser Fixorte aus dem allgemeinen Konikideal wurde noch nicht berechnet.** Die Beschreibungen sind vollständig vorbereitet, aber die Sättigung ist kein abgeschlossenes Ergebnis.

Der nächste konkrete Test soll den **charakteristisch-null Rangabfall \(\operatorname{rank}B\le3\)** mit nichtnull Gewichten bearbeiten. Das nichtverschwindende Gewicht \(\mu\) muss dabei erhalten bleiben; ein einzelner generischer Kofaktorvektor ist unzulässig. Gesucht ist ein Beweis, dass jeder solcher glatte generische Konikpunkt in einem der 425 Fixorte liegt, oder eine tatsächlich außerhalb liegende dominante Komponente. Hierfür stehen die Matrix, die offenen Wurzelbedingungen, die Fixgleichungen und sechs konkrete modulare Rangabfallmuster zur Verfügung.

Danach bleibt der Rang-vier-Bereich mit seinen Zeilencharts, sofern er nicht parallel global entschieden wird. Ein neuer nichtnull abgestiegener Chowbeitrag wäre selbst bei einer unsymmetrischen Konikfamilie noch gesondert über dem tatsächlichen \(\eta(s)\)-Basiswechsel nachzuweisen. Tangenz-, gemeinsame-Wurzel- und andere Grenzcharts dürfen nicht als automatisch erledigt gelten.

## 8. Tatsächlicher Prüfstand und Quellenentscheidung

Vier abschließende Programme wurden durch den Hauptlauf erfolgreich ausgeführt:

- full_monomial_symmetry_verify.py: vollständige endliche Gruppenchecks und Koordinatenidentitäten zum Symmetriesatz.
- linear_weights_verify.py: vollständige Matrix, Rekonstruktion und reguläre Zehn-Punkte-Teststelle samt exakten Ableitungen.
- general_deformation_verify.py: zwei vollständige Hilbert-Jacobi-Matrizen, unabhängiger Binärformenchart und Hensel-Zeugen.
- finite_shape_scan.py: vollständige erklärte \(\mathbf F_7\)-Enumeration einschließlich Rangabfällen und unabhängiger Kontrollen aller Ergebnisrepräsentanten.

Zusätzlich wurde der Fixgleichungsgenerator ausgeführt und seine Konvention geprüft. Er ist eine Vorbereitung des nächsten Idealschritts, keine gelöste Komponentenklassifikation.

Drei parallele Agenten lieferten algebraische Rechnungen, Literaturprüfung und unabhängige Reichweitenkontrollen. Der Sieben-Parameter-Kofaktorbeweis und seine Ableitungswerte wurden zusätzlich unabhängig gegengeprüft. Alle endgültigen Rechnungen verwenden exakte Arithmetik. Eine frühere Ausgabe scheiterte nur an der JSON-Serialisierung von SymPy-Ganzzahlen; die finale Version verwendet explizite Python-Ganzzahlen. Ein Umgebungscheck zeigte, dass Singular, Sage, Magma und python-flint hier nicht verfügbar waren; es wird kein Lauf dieser Systeme behauptet. Nicht abgeschlossene oder explorative R32-Programme sind nicht im Reproduktionspaket. Das zusätzlich erhaltene ursprüngliche R31-A-Archiv ist als gesonderte historische Quelle gekennzeichnet.

Die wesentlichen neu geprüften Primärquellen sind:

- [Mustaţă, arXiv:2111.01588](https://arxiv.org/pdf/2111.01588), Proposition 1.1, für die lineare Rekonstruktionsidee.
- [Walcher, arXiv:1201.6427](https://arxiv.org/pdf/1201.6427), §3.1 und §§3.6–4, für Ansatz und Grenzen bestehender Symmetrieuntersuchungen. Sein Hinweis auf mögliche Symmetriebrüche motiviert die Prüfung aller Hilbertrichtungen; er wird nicht als Chow-Satz verwendet.
- [Stacks Project, Tag 02GU](https://stacks.math.columbia.edu/tag/02GU), für das lokal étale Jacobi-Kriterium.
- [Reznick, arXiv:1903.11569](https://arxiv.org/pdf/1903.11569), als möglicher Ansatz bei Potenzrelationen. Ein Resultat über vier binäre Formen wird nicht ungeprüft auf unsere fünf Formen mit Produktterm übertragen.

In den konsultierten Quellen wurde kein verwendbarer globaler Vollständigkeitssatz für alle allgemeinen Koniken gefunden. Das ist ein begrenzter Recherchebefund, keine Behauptung, dass ein solcher Satz in der gesamten Literatur nicht existiert.

## 9. Ergebnis für das Gesamtziel

Vor dem Fortschreiben wurde außerdem der parallel entstandene Zweig **R31-A** abgeglichen. Dieser ging noch von Version 17 aus und enthält dieselbe vollständige Randklassifikation \(a_1=0\), die R31-M bereits übernommen und erweitert hat: exakt dasselbe quadratfreie Polynom vierten Grades in \(\eta^5\), dieselbe Ausschließung nichtkonstanter Parameter und eine vollständige Rückrekonstruktion. Das ist eine zusätzliche separat ausgeführte Rechnung, kein weiterer neuer Ausschluss. Der eigenständige Bericht und sein Original-Reproduktionsarchiv bleiben im neuen Paket erhalten; die ältere Zweigkopie ersetzt die weiter fortgeschrittene kanonische Version nicht.

Der Vergleich der Formeln ist explizit: \(c_A=\chi_M\), \(L_A=m_M\), \(J_A=\beta_M\), \(E_A=d_M\), \(H_A=1/D_M\). Der quadratische Faktor des A-Zweigs ist der Faktor \(Q_2/640\) aus R31-M, sein ausgeschlossener linearer Faktor entspricht \(L=(9\chi-1)/8\). Die zusätzliche Resultante vom Grad 21 ist ein anderer Prüfansatz, keine stärkere Klassifikation. Ihr ursprüngliches Laufprotokoll bleibt erhalten; dieser zusätzliche historische Lauf wurde in R32 nicht erneut ausgeführt.

Der dort vorgeschlagene Test involutionsinvarianter rationaler Raumkubiken bleibt eine offene alternative Forschungsrichtung. Für die unmittelbare Fortsetzung haben die jetzt konkret beschriebenen allgemeinen Koniken, insbesondere \(\operatorname{rk}B\le3\), Vorrang. R31-A hat weder die Raumkubiken klassifiziert noch einen neuen Chow-Beitrag konstruiert.

Die Symmetriesuche ist nun für die gesamte erklärte monomiale Gruppe abgeschlossen. Der allgemeine Ansatz besitzt eine konkrete kleinere Gleichungsform, einen vollständig geprüften lokalen Test und einen endlichen Test, der vor dem Übergehen der Rangabfälle warnt. Das globale Komplement der Symmetriefixorte ist weiterhin unklassifiziert.

Es wurde kein allgemeiner Hodge-Beweis, kein Gegenbeweis und kein algebraischer Vertreter von \(v_{11}\) gefunden. Keine Zeitpläne wurden geändert, keine neuen Automationen angelegt und keine Ergebnisse extern veröffentlicht.
