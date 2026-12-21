# Welche Hyperebenen überhaupt eine Fläche für die invariante Klasse tragen können

6. Dezember 2026. **Für die Dwork-Sextik \(X:\sum_{i=0}^5x_i^6=10\prod_{i=0}^5x_i\) in \(\mathbf P^5_\mathbf C\) gilt:** Ist eine algebraische Fläche \(Z\subset X\) in einer Hyperebene mit höchstens drei von null verschiedenen Koeffizienten enthalten, dann verschwindet die Projektion ihrer Klasse auf \(H^4_{\rm prim}(X,\mathbf Q)^G\). \(G\) ist die produkt-eins Gruppe diagonaler sechster Einheitswurzeln modulo projektiver Skalierung. Ein Kandidat mit nichtverschwindender Projektion kann also in keiner solchen Hyperebene liegen.

Für ein oder zwei Koeffizienten ist das bereits separat bewiesen. Für drei Koeffizienten und transversalen Schnitt mit der Fermatkurve liegt ebenfalls ein Beweis vor. Hier werden sämtliche Tangenten an die Fermatkurve hinzugefügt. Binomiale Schnitte · Höhere torische Kontakte

## Dasselbe Glättungspolynom für sämtliche Singularitäten

Schreibe \(L(a,b,c)=0\) mit drei von null verschiedenen Koeffizienten. Setze \(S=a^6+b^6+c^6,\ B=abc\) und bezeichne die Basisgerade in \(\mathbf P^2\) mit \(\ell\). Wie in der Diskriminantenrechnung gibt es zwei Arten von Singularitäten des dreidimensionalen Schnittes \(Y\): kritische Punkte mit drei von null verschiedenen freien Koordinaten und die Punkte mit allen drei freien Koordinaten null über einer Fermattangenz. Eine Fermattangente an \(B=0\) hätte einen verschwindenden Koeffizienten in \(L\). An den Punkten der \(\mathbf P^4\) mit allen Basiskoordinaten null und \(\sum y_i^6=0\) ist die zentrale Faser glatt, da mindestens eine freie sechste Potenz nichtverschwindende Ableitung hat. Alle Singularitäten des hier behandelten Schnitts liegen also in \(B\ne0\). Vollständige Elimination

Wir glätten durch \(F-\tau B^2=0\). Dieser Ausdruck ist homogen vom Grad sechs. An jeder Singularität ist \(B^2\) eine Einheit und der Gesamtraum glatt. Kleine Fasern sind außerhalb der isolierten kritischen Punkte nach Kompaktheit glatt. In einem lokalen affinen Basischart mit \(B\ne0\) wählen wir eine holomorphe Kubikwurzel und schreiben die freien Koordinaten als \(y_i=B^{1/3}x_i\). Die Untergruppe \(K=\{(\xi_1,\xi_2,\xi_3)\in\mu_6^3:\prod\xi_i=1\}\) wirkt diagonal auf den \(x_i\). Die Gleichung der Familie ist exakt
\[
  P(x)+g(t)=\tau,\qquad P=x_1^6+x_2^6+x_3^6-10x_1x_2x_3,\quad g=S/B^2 .
\]
Die Funktion \(g\) auf \(\ell\) ist nicht konstant. Sonst hätte \(S=cB^2\) an den Nullstellen von \(B\) mehrfache Nullstellen oder wäre identisch null. Beides widerspricht der Glattheit der Fermatkurve und dem Ausschluss einer Randtangente für ein rein trinomisches \(L\); eine glatte ebene Sextik enthält keine Gerade.

An einem torischen kritischen Punkt von \(P\) ist seine Hesse-Matrix invertierbar. Der frühere Beweis mit Monodromie und Hermite-Interpolation gilt für diese Glättung wortgleich auf der Ebene der Grenzwerte: Die lokale Gleichung ist die Summe dreier Quadrate und eines Basisterms der Kontaktordnung. Bei der globalen Doppelpolform \(P_7\Omega/(F-\tau B^2)^2\) liefert der Nenner im affinen Basischart den Faktor \(B^{-4}\). Die drei freien Koordinaten liefern in der Volumenform zusammen den Faktor \(B\), da die Terme mit einem weiteren Basisdifferential wegfallen. Insgesamt entsteht die Einheit \(B^{-3}\). Die Verzweigungsschranke für die torischen Kontakte bleibt \(\sum(m_i-1)\le7\), auch wenn über dem Wert \(g=0\) zusätzliche Verzweigung liegt. Die Fixlinien der torischen Orbits werden mit denselben Septik-Jets getroffen. Perioden- und Interpolationsbeweis

## Der lokale Beitrag einer Fermattangente

Liegt \(q=(a,b,c)\) auf \(S=0\) und \(abc\ne0\), ist der quadratische Term entlang einer Tangente \(q+tv\) gleich \(15\sum q_i^4v_i^2\). Die Bilinearform mit Diagonale \(q_i^4\) ist nicht ausgeartet. Die Tangentialbedingung ist \(v\in q^\perp\), und \(q\) selbst ist isotrop. Die induzierte Form auf dem eindimensionalen Quotienten \(q^\perp/\mathbf Cq\) ist nicht ausgeartet. Für jede tatsächliche Tangentenrichtung ist der quadratische Term daher ungleich null. Die Vorrechnung lieferte die richtige Binomialentwicklung und die Invarianz unter \(v\mapsto v+s q\); die Quotientenrechnung schließt den allgemeinen Fall.  im Original

Weil \(g\) am Berührpunkt genau Ordnung zwei hat, ist es nach analytischem Wechsel des Basisparameters \(v^2\). Der kritische Punkt mit allen freien Variablen null hat somit die \(K\)-äquivariante lokale Glättung \(P(x)+v^2=\tau\), wobei \(K\) auf \(v\) trivial wirkt.

**Der \(K\)-invariante Teil der Milnorfaser von \(P\) hat Rang zwei.** Sei \(\alpha=5/3\). Die drei kritischen Gleichungen lauten \(x^5=\alpha yz\) und zyklisch. Ihre projektiven Homogenisierungen vom Grad fünf haben keine Lösung im Unendlichen. Jede affine Lösung mit einer Nullkoordinate ist der Ursprung. An den übrigen Punkten hat das Produkt \(w=xyz\) einen der drei Werte \(\alpha\zeta\), \(\zeta^3=1\), und \(x^6=y^6=z^6=\alpha^2\zeta\). Je Produkt gibt es 36 Lösungen. Der Logarithmus-Hesseblock \(36hI-6hJ\) mit \(h=x^6\) zeigt ihre Einfachheit. Bézout zählt insgesamt \(5^3\) Lösungen mit Vielfachheiten. Die Länge der lokalen Jacobi-Algebra am Ursprung und damit die Milnorzahl ist also \(125-108=17\).

Die lokale Milnorfaser \(M\) ist homotopieäquivalent zu einer Einpunktvereinigung von 17 Zweisphären und hat Eulerzahl 18. Unter den 36 Elementen von \(K\) fixieren 15 von der Identität verschiedene Elemente genau eine Koordinatenachse. Jedes dieser Elemente fixiert sechs Punkte der kleinen Milnorfaser. Die übrigen 20 nichttrivialen Elemente haben keine Fixpunkte. Die endliche Aktion ist triangulierbar. Der gemittelte Lefschetz-Charakter, gleich dem Mittel der Eulerzahlen der Fixmengen, ergibt
\[
       1+\dim H_2(M,\mathbf C)^K=(18+15\cdot6)/36=3 .
\]

**Die Monodromie auf diesem zweidimensionalen Raum hat nur den Eigenwert \(+1\).** Ein expliziter Torus liefert eine nichttriviale feste Klasse. Schreibe den lokalen Faserwert als \(t=\epsilon e^{i\theta}\), \(0<\epsilon\ll1\), und \(\rho=\epsilon^{1/3}\). Setze \(x=\rho X,\ y=\rho Y,\ z=\rho Z\), mit \(|X|=|Y|=1\). Die Gleichung lautet
\[
       \epsilon(X^6+Y^6+Z^6)-10XYZ=e^{i\theta}.
\]
Der implizite Funktionensatz gibt gleichmäßig über dem kompakten Winkeltorus eine eindeutige Lösung \(Z=-e^{i\theta}/(10XY)+O(\epsilon)\) auf dem zugehörigen lokalen Ast. Damit erhält man in jeder kleinen Faser einen orientierten Zweitorus. Die Gruppe \(K\) erhält ihn und seine Orientierung. Die Torusfamilie schließt sich bei \(\theta=2\pi\), also ist die Homologieklasse monodromiefest. Sie ist nicht null: Die Periode der holomorphen Residuenform \(dx\wedge dy/\partial_zP\) konvergiert auf diesen Tori bis auf Orientierungswahl gegen \(-(2\pi i)^2/10\). Das folgt aus \(\rho^{-2}\partial_zP=-10XY+O(\epsilon)\).

Die Seifertform auf \(H_2(M,\mathbf C)\) ist nicht ausgeartet und unter der linearen Wirkung von \(K\), die \(P\) erhält, invariant. Ihre Einschränkung auf \(W=H_2(M,\mathbf C)^K\) ist ebenfalls nicht ausgeartet: Für \(w\in W\) stimmt die Paarung gegen ein beliebiges \(v\) mit der Paarung gegen dessen \(K\)-Mittel überein. Aus der Seifert-Monodromie-Relation \(L(Tu,v)=(-1)^3L(v,u)\) folgt \(\det(T|_W)=(-1)^{3\dim W}=1\). Wegen der vorhandenen festen Klasse und \(\dim W=2\) sind beide Eigenwerte \(+1\). Ein möglicher Jordanblock ist für den folgenden Schluss unschädlich. [Hertling, Milnorgitter und Seifertform](https://www.numdam.org/article/AIF_2011__61_7_2643_0.pdf)

Nach dem natürlichen Satz von Sebastiani–Thom wirkt die Monodromie der quadratischen Suspension auf dem \(K\)-invarianten verschwindenden \(H^3\) mit den beiden Eigenwerten \(-1\). Der reduzierte \(H^0\) der zwei Punkte \(v^2=t\) trägt die Vorzeichenwirkung der Monodromie und die triviale Wirkung von \(K\). Insbesondere ist \(T-1\) hier invertierbar, auch bei einem Jordanblock. [Sebastiani–Thom und die Verbindung der Milnorfasern](https://www.numdam.org/article/CM_1991__80_1_1_0.pdf)

## Schluss für die Flächenklasse

In der natürlichen Spezialisierungsfolge ist der Verbindungspfeil \(\partial:V\to H^4(Y)\) auf \((T-1)V\) null. Die lokalen \(K\)-invarianten Beiträge sämtlicher Fermattangenten liegen ganz in diesem Bild. Von den torischen Orbits blieben allein die geraden Fixlinien, die durch die globalen Septikformen getroffen werden. Bei der Auswertung auf diesen Linien dürfen dieselben Formen an den Fermatpunkten beliebige Werte haben, da \(\partial\) deren gesamte invariante lokale Komponente ohnehin tötet. Daher verschwindet \(\partial\) auf \(V^K\). Es folgt \(H^4(Y,\mathbf C)^K\simeq H^4(Y_\tau,\mathbf C)^K=\mathbf C h^2\). Die \(K\)-gemittelte Homologieklasse jeder enthaltenen Fläche schiebt in ein Vielfaches von \(h^2\) auf \(X\) vor. Weil \(K\subset G\), verschwindet ihre primitive \(G\)-invariante Projektion. [Spezialisierungsfolge](https://www.numdam.org/item/10.5802/aif.3486.pdf)

Die Familie mit vier oder mehr verwendeten Koordinaten und Flächen ohne eine sie enthaltende Hyperebene bleiben offen. Der Satz konstruiert keinen Zyklus für die gesuchte Klasse. Er liefert eine notwendige Bedingung für ihre Suche auf dieser Sextik; die allgemeine Hodge-Vermutung bleibt offen.
