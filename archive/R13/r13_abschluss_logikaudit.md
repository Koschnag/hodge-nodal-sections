# R13 — Begrenzter Schlussaudit: alle 1170 reinen Dimensionen, alle glatten Parameter

4. Dezember 2026. Abschlussprüfung der logischen Übergänge in den bereits ausgeführten Rang- und Geometriebeweisen; keine weitere Forschung oder Neuberechnung der Perioden.

## Urteil

**Die Beweiskette ist gültig:** Für jedes \(\psi\in B=\mathbf A^1_\mathbf C\setminus\mu_6\) ist der rationale primitive Summand \(W_{\mathrm{pur},\psi}\) vom Rang 1170 algebraisch erzeugt. Die Aussage umfasst ausdrücklich \(\psi=0\) und \(\psi^6=32/27\). Die unten formulierte Brücke mit Fermatebenen schließt den im alten Rang-720-Satz ausgeschlossenen Nullparameter separat.

Die genaue \(S_3\)-Standarddarstellung des neuen Rang-360-Blocks gilt auf der ursprünglichen Basis \(B\), ohne zusätzliche Rang-eins-Verdrillung oder nichttriviale Monodromie auf einem Multiplizitätsraum. Eine Präzisierung ist nötig, falls die beiden neuen Parametercover gemeinsam beschrieben werden: Ihr Faserprodukt ist nicht zusammenhängend vom Grad 48; sie teilen eine quadratische Teilüberdeckung. Eine Zusammenhangskomponente vom Grad 24 genügt vollständig.

## 1. Rationale Dimension und komplexe Charakterrechnung

Alle Ausgangsvektoren sind Klassen tatsächlicher algebraischer Flächen beziehungsweise deren primitive Anteile
\([Z]-2h^2\). Sie liegen in rationaler Bettikohomologie. Auch ein mit komplexen konstanten Koeffizienten definierter Automorphismus einer komplexen Faser wirkt auf ihrer rationalen singulären Kohomologie rational. Damit sind sämtliche verwendeten \(G\)-, \(S_6\)- und Fermatdiagonaltranslate rationale Klassen.

Für ihren rationalen Spann \(A_\mathbf Q\) gilt

\[
\dim_\mathbf Q A_\mathbf Q
=\dim_\mathbf C(A_\mathbf Q\otimes_\mathbf Q\mathbf C).
\]

Die Residuenformel identifiziert die Komplexifizierung der tatsächlichen Zyklusklasse mit dem berechneten Jacobipolynom. Ein nichtnull universeller Vergleichsfaktor ändert keinen Rang. Die Charakterprojektoren werden ausschließlich benutzt, um den komplexen Rang dieses bereits rational definierten Spanns zu bestimmen. Aus einem einzelnen komplexen Projektor wird keine rationale Klasse abgeleitet.

Die vier Muster \(001245,001344,002244,001335\) sind unter Galoiskonjugation der sechsten Einheitswurzeln stabil. Ihre Summenprojektoren liegen daher in \(\mathbf Q[G]\), und die entsprechenden Räume sind rationale Unterlokalsysteme. Ein solcher rationaler Projektor ist eine rationale Linearkombination von tatsächlichen \(G\)-Automorphismen und erhält somit den Raum algebraischer Zyklusklassen. Die vier Muster sind disjunkt; ihre Ränge addieren sich zu \(360+360+90+360=1170\).

## 2. Gemeinsame Überdeckung und Transport zu jedem Parameter

Für den neuen Rang-90-Block genügt der zusammenhängende étale Grad-acht-Cover

\[
s_j^2=\zeta^{2j}\psi^2-1\qquad(j=0,1,2).
\]

Für den neuen Rang-360-Block genügt der étale Galoisabschluss des kubischen Covers \(c^3-3\psi^2c-2=0\). Er hat Gruppe \(S_3\) und Grad sechs. Beide sind über dem gesamten \(B\), einschließlich null und \(\psi^6=32/27\), étale.

Man bildet ihr Faserprodukt und wählt die Zusammenhangskomponente durch die konkret benutzten Zweige über null. Diese Komponente ist endlich étale und surjektiv auf \(B\): Das Bild einer nichtleeren Komponente ist wegen Étaleness offen und wegen Endlichkeit abgeschlossen; die Basis ist zusammenhängend. Jeder Zielparameter hat daher ein Urbild. Auf dieser Komponente existieren alle benötigten Flächenfamilien gleichzeitig. Ihre flachen Klassen behalten sämtliche am Fermatpunkt bewiesenen linearen Relationen und Unabhängigkeiten.

**Präzisierung des Covergrades.** Es gilt

\[
\prod_{j=0}^2(\zeta^{2j}\psi^2-1)=\psi^6-1.
\]

Das Diskriminantenquadrat des kubischen Covers ist somit bereits im Grad-acht-Cover enthalten. Der Schnitt der beiden Galoisfunktionenkörper hat genau Grad zwei: Er ist eine Zweierpotenz-Erweiterung und zugleich eine Galoisuntererweiterung einer \(S_3\)-Erweiterung; die einzige mögliche nichttriviale gemeinsame Quotientengruppe ist \(C_2\). Die gemeinsame Zusammenhangskomponente hat daher Grad \(8\cdot6/2=24\). Es wird keine unabhängige Produktmonodromie \((C_2)^3\times S_3\) behauptet.

Für den alten Rang-720-Raum ist kein gemeinsamer Deformationscover erforderlich: Sein bereits geprüfter Trägerbeweis liefert die Algebraizität faserweise für alle \(\psi\ne0\) in \(B\). Der Nullparameter wird im nächsten Abschnitt unmittelbar behandelt.

## 3. Separater elementarer Abschluss am Fermatpunkt

Die gültigen Fermatlifts der beiden alten Muster sind, bis auf Permutation,

\[
(1,2,3,3,4,5),\qquad
(1,1,2,4,5,5),\qquad
(1,2,2,4,4,5).
\]

Jedes Tupel lässt sich in drei Paare mit Summe sechs zerlegen: im ersten Fall \((1,5),(2,4),(3,3)\), im zweiten \((1,5),(1,5),(2,4)\), im dritten \((1,5),(2,4),(2,4)\).

Für eine solche Paarung wähle die Fermatebene mit Gleichungen \(x_i=\rho x_j\), jeweils \(\rho^6=-1\). Sie liegt in der Fermatsextik. Für ein einzelnes Paar ist

\[
x^6+y^6=(x-\rho y)
\sum_{k=0}^5\rho^k x^{5-k}y^k,
\]

und direktes Differenzieren ergibt

\[
\det\operatorname{Jac}\!\left(x-\rho y,
\sum_{k=0}^5\rho^k x^{5-k}y^k\right)
=6\sum_{r=0}^4\rho^{r+1}x^{4-r}y^r.
\]

Alle Koeffizienten sind nicht null. Das Produkt der drei Paardeterminanten repräsentiert nach derselben vollständigen-Schnitt-Residuenformel die primitive Ebenenklasse und hat nichtnull Komponente in jeder Fermatcharakterlinie mit \(a_i+a_j=6\) für die gewählte Paarung. Die volle Fermatdiagonalgruppe trennt diese verschiedenen Charakterlinien. Ihr endlicher Orbit rationaler Ebenenklassen enthält deshalb im komplexen Spann alle oben genannten Linien. Der rationale Projektor auf die zwei alten \(G\)-Muster erhält Algebraizität und isoliert genau den Rang-720-Raum.

Damit ist der alte Raum auch bei \(\psi=0\) algebraisch erzeugt. Der Abschluss benötigt keine pauschale Behauptung über sämtliche Hodgeklassen beliebiger Fermatvarietäten. Die beiden neuen Räume sind am Fermatpunkt bereits durch ihre eigenen Flächen und Rangrechnungen realisiert.

## 4. Die Zusatzdegeneration bei \(\psi^6=32/27\)

Hier bleibt \(X_\psi\) glatt, und das kubische Parametercover bleibt étale. Die zweite Flächenfamilie bleibt ein flacher relativer vollständiger Schnitt. Ihr Fundamentalkörper besitzt im glatten totalen Raum eine globale gewöhnliche Klasse in \(H^4\). Flatheit macht den Basisparameter zum Nichtnullteiler; der reguläre Gysin-Pullback ist deshalb der schematische Faserzyklus mit seinen Vielfachheiten. Die Kompatibilität der Zyklusklasse mit Gysin zeigt, dass dieser Faserzyklus dieselbe flach transportierte Bettiklasse repräsentiert.

Eine Veränderung der Singularitäten der Trägerflächen kann daher keinen der bewiesenen Ränge reduzieren. Normalität, unveränderter Knotentyp und simultane Auflösung sind für diesen Schritt nicht erforderlich.

## 5. Kein zusätzlicher Twist im Rang-360-Monodromiemodul

Seien \(c_1,c_2,c_3\) die markierten Wurzeln und \(\gamma_i=[Z_{c_i}]-2h^2\). Die geometrische Zyklusidentität gibt \(\gamma_1+\gamma_2+\gamma_3=0\). Für jede Schleife \(\ell\) in \(B\) gilt exakt

\[
T_\ell\gamma_i=\gamma_{\sigma_\ell(i)},
\]

wobei \(\sigma_\ell\in S_3\) die Wurzelpermutation bezeichnet. Es tritt kein zusätzliches Vorzeichen auf: Die Flächenfamilie ist über dem kubischen Cover global definiert, ihr komplex orientierter Fundamentalzyklus liefert eine globale integrale flache Klasse. Jede Schleife, die den jeweiligen Wurzelzweig fixiert, fixiert diese Klasse.

Die konstanten, fasererhaltenden Automorphismen \(\rho\in\langle G,S_6\rangle\) kommutieren mit dem Paralleltransport. Also gilt für alle übersetzten Flächen zugleich

\[
T_\ell(\rho\gamma_i)=\rho\gamma_{\sigma_\ell(i)}.
\]

Insbesondere wirkt der Kern der Wurzelpermutation trivial auf dem gesamten von diesen Klassen erzeugten Raum. Der volle Raum ist daher ein \(S_3\)-äquivarianter Quotient von

\[
\bigoplus_\rho \mathbf Q^3/\mathbf Q(1,1,1).
\]

Die drei-dimensionalen Permutationsräume werden hier wirklich ohne Zeichen verdrillt; \(S_3\) permutiert nur den Wurzelindex und lässt den Index \(\rho\) fest. Halbeinfachheit über \(\mathbf Q\) und Rang 360 liefern exakt \(\mathrm{Std}_{S_3}^{\oplus180}\). Es kann weder eine zusätzliche Rang-eins-Monodromie aus \(\pi_1(B)\) noch eine weitere Wirkung auf einem Multiplizitätsraum auftreten. Diese Aussage betrifft die Erzeuger unter \(G\) und \(S_6\); die für den Rangbeweis unnötigen \(\eta\)-Twists werden nicht hineingemischt.

## Abschluss

Es bleibt kein Einwand gegen die Aussage, dass \(W_{\mathrm{pur},\psi}\) für jeden glatten endlichen Parameter algebraisch ist und Rang 1170 besitzt. Der Beweis verwendet ausdrücklich den alten geprüften Rang-720-Satz, die neue Rang-90-Konstruktion und die neue Rang-360-Konstruktion. Die separate Fermatbrücke und die gemeinsame étale Überdeckung schließen die betreffenden Quantoren sauber. Die Aussage bleibt auf diesen reinen Summanden beschränkt.
