# Die Hyperebenen \(x_i=r x_j\) der Dwork-Sextik

6. Dezember 2026. **Für jede komplexe algebraische Fläche \(Z\) in \(X_{10}\cap\{x_i=r x_j\}\) verschwindet die Projektion ihrer Klasse nach \(V=H^4_{\rm prim}(X_{10},\mathbf Q)^G\).** Hier ist \(X_{10}\subset\mathbf P^5\) die glatte Sextik \(\sum x_i^6=10\prod x_i\) und \(G=\ker(\mu_6^6\to\mu_6)/\mu_6\) ihre diagonale Symmetriegruppe. \(r\in\mathbf P^1(\mathbf C)\) ist beliebig. Der Satz erfasst auch nichtlineare Flächen und die Ausnahmeparameter mit singulären Schnitten. Der Beweis entstand bei der Suche nach einem Zyklus für die eindimensionale primitive invariante \((2,2)\)-Richtung. Fixflächen und Schnittkriterium

## Die Ausnahmeparameter

Durch Umnummerieren genügen \(x_0=r x_1,\ u=x_1,\ v_j=x_{j+1}\) für \(1\le j\le4\). Für \(r=0,\infty\) ist der Schnitt eine glatte Fermat-Dreifaltigkeit. Andernfalls lautet der Schnitt \(Y\subset\mathbf P^4\)
\[
 A u^6+\sum_{j=1}^4 v_j^6-Du^2v_1v_2v_3v_4=0,\qquad A=1+r^6,\quad D=10r .
\]
Für \(A\ne0\) ist ein singulärer Punkt nur im Torus möglich. Im Chart \(u=1\) ergeben die Ableitungen \(v_j^6=A/2\) für alle vier Indizes und \(D\prod v_j=3A\). Die notwendige und hinreichende Bedingung ist
\[
 4D^6=6^6 A^2 .
\]
Mit \(w=r^6\) lautet sie \(729(1+w)^2=62500w\). Ihre zwei Lösungen sind \(((125\pm28\sqrt{19})/27)^2\); ihr Produkt ist 1. Somit gibt es für dieses Koordinatenpaar zwölf nichtverschwindende Parameter mit Torusknoten. Ein Vertauschen der beiden Koordinaten ersetzt \(r\) durch \(1/r\), und eine diagonale Symmetrie kann \(r\) mit jeder sechsten Einheitswurzel multiplizieren. Alle zwölf Schnitte sind dadurch einem mit positivem reellem \(r\) äquivalent, unter Erhaltung des Unterraums \(V\).

Bei jedem dieser Parameter bilden die Singularitäten einen freien transitiven Orbit von
\[
 K=\{\operatorname{diag}(1,1,\zeta_1,\ldots,\zeta_4):\,\zeta_i^6=1,\,\prod\zeta_i=1\}\subset G .
\]
Es sind \(6^3=216\) Punkte. Die Hesse-Matrix im lokalen Logarithmus der vier Toruskoordinaten ist \(18A I-3A J\), mit der Einsmatrix \(J\). Ihre Eigenwerte sind \(6A,18A,18A,18A\). Alle Punkte sind gewöhnliche Doppelpunkte.

Für jeden glatten Schnitt ist \(H^2(Y,\mathbf Q)=\mathbf Qh|_Y\) nach schwachem Lefschetz. Da jede Fläche auf \(Y\) ein Divisor ist, ist ihre nach \(X_{10}\) geschobene Klasse ein Vielfaches von \(h^2\). [Schwacher Lefschetz, Satz 1](https://www.math.purdue.edu/~patel471/inltv21Feb.pdf)

## Die 216 Knoten

Wähle einen positiven reellen Vertreter und glätte \(Y\) zu \(Y_\tau\) durch Ersetzen von \(F\) durch \(F-\tau u^6\). Die Familie ist \(K\)-äquivariant und eigentlich. In einer hinreichend kleinen punktierten Scheibe ist die Faser glatt, wie die obige quadratische Diskriminantenbedingung zeigt. Der Gesamtraum ist glatt, denn an jedem Knoten ist \(u\ne0\), andernorts ist schon die Zentralfaser glatt. Für die isolierten kritischen Punkte ergibt das allgemeine Dreieck der nahen und verschwindenden Zyklen die exakte Folge
\[
 H^3(Y_\tau,\mathbf C)\longrightarrow
 \bigoplus_{x\ {\rm Knoten}}\widetilde H^3(M_x,\mathbf C)
 \longrightarrow H^4(Y,\mathbf C)\longrightarrow H^4(Y_\tau,\mathbf C)\longrightarrow0 .
\]
Hier ist \(M_x\) die lokale Milnorfaser. Die konkrete Glättung ist durch die genannten Glattheitsprüfungen gerechtfertigt. [Maxim, Păunescu und Tibăr, Spezialisierungsfolge (1.5)](https://www.numdam.org/item/10.5802/aif.3486.pdf)

Jeder lokale Raum ist eindimensional; aufgrund der freien transitiven Wirkung hat die direkte Summe einen eindimensionalen \(K\)-invarianten Teil. Die globale holomorphe Dreiform
\[
 \omega_\tau=\operatorname{Res}\frac{u\Omega}{F-\tau u^6}
\]
ist \(K\)-invariant. \(\Omega\) bezeichnet die übliche projektive Volumenform in fünf homogenen Koordinaten. Wegen der Adjunktion ist der lineare Zähler der richtige Grad. Über den positiven reellen Koordinaten liegt ein Knoten mit \(v_j=(A/2)^{1/6}\). Dort ist die reelle Hesse-Matrix positiv definit. Für kleines \(\tau>0\) ist die reelle Niveaumenge um das Minimum eine verschwindende Dreisphäre. Im Chart \(u=1\) ist die Einschränkung von \(\omega_\tau\) deren reelle Gelfand–Leray-Volumenform. Bei der Randorientierung hat sie auf der verbundenen Sphäre konstantes Vorzeichen und verschwindet nirgends. Ihr Integral ist also ungleich null.

Damit ist der linke Pfeil auf dem eindimensionalen invarianten Ziel surjektiv. Invariantenbildung ist in Charakteristik null exakt. Folglich ist \(H^4(Y,\mathbf C)^K\cong H^4(Y_\tau,\mathbf C)^K\) eindimensional, da die glatte Dreifaltigkeit nach Lefschetz und Dualität \(b_4=1\) hat. Über den Universalkoeffizientensatz und das endliche Gruppenmittel folgt dieselbe Dimension für \(H_4(Y,\mathbf Q)^K\). Dort erzeugt wegen ihres positiven Grades die Hyperplaneschnittfläche. Ihr Bild auf \(X_{10}\) ist \(h^2\). Für jeden Flächenzyklus kann man vor der \(G\)-Mittelung bereits über \(K\) mitteln, weshalb die primitive Komponente verschwindet.

Als unabhängiger kombinatorischer Befund hat die Auswertung homogener Formen vom Grad 7 auf den 216 Knoten Rang 204. Im Chart \(u=1\) werden die Monome zu Charakteren des Knotentorsors bis auf von null verschiedene Faktoren. Zwei Exponentenvektoren bestimmen denselben Charakter genau dann, wenn sie sich modulo 6 um ein konstantes Vierertupel unterscheiden. Von den 216 Charakteren haben 204 einen Repräsentanten vom Gesamtgrad höchstens 7. Die zwölf verbleibenden erscheinen erstmals bei Grad 8. Das triviale Gewicht ist bereits bei Grad 0 vertreten. Diese Rechnung ist für den Beweis oben entbehrlich, aber unmittelbar reproduzierbar:

~~~python
from itertools import product
from collections import Counter
minimal = {}
for a in product(range(6), repeat=4):
    key = tuple((x-a[-1]) % 6 for x in a[:3])
    minimal[key] = min(sum(a), minimal.get(key, 99))
assert Counter(minimal.values()) == {0:1, 1:4, 2:10, 3:20, 4:34, 5:48, 6:51, 7:36, 8:12}
~~~

## Die sechs Parameter \(r^6=-1\)

Hier ist \(A=0\). Der einzige singuläre Punkt von \(Y\) ist der Scheitel \([1:0:0:0:0]\), wie die partiellen Ableitungen zeigen. Das Polynom ist als quadratisches Polynom in \(u\) irreduzibel. Die Funktion \(\sum v_j^6/(D\prod v_j)\) hat an \(v_1=0\) Polordnung eins und ist kein Quadrat, Zähler und Nenner sind teilerfremd. Die Hyperfläche ist normal, da sie ein vollständiger Schnitt ist und nur diesen isolierten singulären Punkt hat.

Die Involution \(\iota:u\mapsto-u\) ist die Einschränkung von \(\operatorname{diag}(-1,-1,1,1,1,1)\in G\). Auf dem offenen Teil \(\prod v_j\ne0\) ist die Projektion auf \([v_1:\dots:v_4]\) ein endlicher flacher Doppelüberzug des dreidimensionalen Torus. Nach Normieren etwa mit \(v_4=1\) bestimmt die Gleichung \(u^2\) eindeutig. Für einen Weil-Divisor \(Z\) zieht der vorgeschobene Divisor auf diesem Torus zu \(Z+\iota Z\) zurück, einschließlich der Verzweigungsvielfachheit. Die Divisorenklassengruppe des Torus ist null. Auf ganz \(Y\) unterscheidet sich die Summe daher um einen Hauptdivisor von einer Linearkombination der vier Randdivisoren.

Jeder Randdivisor \(v_j=0\) ist integral und reduziert, ein Kegel über einer glatten Fermat-Kurve in \(\mathbf P^2\). Als Cartier-Divisor hat er Klasse \(\mathcal O_Y(1)\). Also ist \((Z+\iota Z)/2\) in \(\mathrm{Cl}(Y)_{\mathbf Q}\) ein rationales Vielfaches der Hyperplanenklasse. Nach Vorschieben in \(X_{10}\) und \(G\)-Mittelung bleibt nur ein Vielfaches von \(h^2\). Damit sind auch diese sechs Ausnahmen erfasst.

**Offene Beweisfrage.** Eine Fläche mit nichtverschwindender invarianten primitiven Klasse muss die gesamte Familie dieser Hyperebenen meiden, in dem Sinne, dass sie in keiner von ihnen enthalten ist. Andere Hyperebenen, nichtlineare Träger und die rationale Existenz der Zielklasse bleiben zu untersuchen. Für eine konkrete Fläche steht der signierte Selbstschnitt aus der verlinkten Vorarbeit als Test zur Verfügung. Ein positiver Test würde für diesen Summanden der Sextik einen algebraischen Zyklus liefern. Die allgemeine rationale Hodge-Vermutung umfasst alle glatten komplexen projektiven Varietäten und alle Kodimensionen. [Offizielle Problemfassung](https://www.claymath.org/millennium/hodge-conjecture/)
