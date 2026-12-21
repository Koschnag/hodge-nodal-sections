# Ein algebraischer Graph zwischen zwei verschiedenen K3-Flächen

6. Dezember 2026. Für ein sehr allgemeines Paar elliptischer K3-Flächen aus der unten angegebenen zehnparametrigen Familie liefert die klassische Zweierisogenie die einzige transzendente rationale Hodge-Richtung auf ihrem Produkt. Ihr Graph hat auf diesem Summanden Selbstpaarung 24. Ein einziger integraler ampler Divisor lässt sich so wählen, dass seine Auflösung alle 103 rationalen Hodge-Klassen vom Typ \((2,2)\) auf dem Produkt erkennt. Die Isogenie und die Beschreibung der Familie stammen von van Geemen und Sarti. Der folgende Beweis kombiniert sie mit dem gemeinsamen Divisor.

## Die beiden Flächen und ihr Graph

Sei \(a\in H^0(\mathbf P^1,\mathcal O(4))\), \(b\in H^0(\mathbf P^1,\mathcal O(8))\) sehr allgemein über \(\mathbf C\). Die Formen \(b,a^2-4b\) haben einfache, voneinander verschiedene Nullstellen. Auf einer affinen Karte lauten die minimal aufgelösten Weierstraßmodelle
\[
 S:\ y^2=x(x^2+ax+b),\qquad S':\ Y^2=X(X^2-2aX+a^2-4b).
\]
Auf der dichten offenen Menge \(x\ne0\) ist der gesuchte Graph durch
\[
 t'=t,\qquad X=x+a+b/x,\qquad Y=y(1-b/x^2)
\]
gegeben. Die zweite Gleichung der Modelle folgt aus \(X-a=x+b/x\) und \(Y^2=X(x-b/x)^2\). Die Koordinate \(x\) erfüllt über dem Bild die quadratische Gleichung \(x^2-(X-a)x+b=0\). Die nichttriviale Faservertauschung \((x,y)\mapsto(b/x,-by/x^2)\) zeigt den Grad zwei. Die rationale Abbildung \(f:S\dashrightarrow S'\) und der Abschluss \(\Gamma\subset S\times S'\) ihres Graphen sind über dem Koeffizientenkörper der Gleichungen definiert.

Die beiden K3-Flächen haben für sehr allgemeine Parameter Picardzahl zehn. Es gibt je acht singuläre Fasern von Typ \(I_2\) und acht vom Typ \(I_1\). Die Familie füllt zehn Dimensionen des zugehörigen Periodenbereichs. Daher gilt sehr allgemein \(\operatorname{End}_{\rm Hdg}(T(S))=\mathbf Q\). Tatsächlich müsste jede feste nichtskalare rationale Matrix die Periodengerade als Eigenlinie erhalten. Ihre endlich vielen echten Eigenräume enthalten die offene Menge der glatten, den projektiven Raum aufspannenden Periodenquadrik nicht. Es gibt nur abzählbar viele rationale Matrizen. Die übergangene Ausnahmemenge kann bei Spezialisierungen zusätzliche Endomorphismen oder Divisorklassen enthalten. [Van Geemen und Sarti, §4.1 und Proposition 4.2](https://arxiv.org/pdf/math/0602015#page=19)

## Weshalb der Graph die zusätzliche Klasse liefert

Für eine Auflösung des Graphen seien \(p:\widetilde S\to S\) die birationale Projektion und \(g:\widetilde S\to S'\) der Morphismus vom Grad zwei. Die Klassen \(g^*T(S')\) sind orthogonal zu den \(p\)-ausnahmsweisen Kurven sowie zu den von \(S\) zurückgezogenen Divisoren. Das folgt mittels Projektionsformel, weil die Bildklassen dieser Kurven Divisorklassen oder null sind. Somit identifiziert \(p^*\) die Wirkung \(f^*=p_*g^*\) auf den transzendenten Teilen mit \(g^*\). Für \(v,w\in T(S')\) gilt \((f^*v,f^*w)_S=2(v,w)_{S'}\). Beide transzendenten Teile haben Rang zwölf, und \(f^*\) ist ein rationaler Hodge-Isomorphismus mit Ähnlichkeitsfaktor zwei. Wäre \(S'\) zu \(S\) isomorph, erhielte man auf \(T(S)\) einen rationalen Skalar \(\lambda\) mit \(\lambda^2=2\). Also sind die beiden Flächen als komplexe K3-Flächen verschieden.

Sei \(u\) die \(T(S)\otimes T(S')\)-Komponente von \([\Gamma]\). Die rationalen Projektoren auf die beiden Néron–Severi-Räume lassen sich aus Divisorbasis und inverser Schnittmatrix durch algebraische Korrespondenzen bilden. Die übrigen Künneth-Komponenten der Graphklasse sind ebenfalls durch Punkte und Divisoren algebraisch darstellbar. Damit ist \(u\) ein explizit beschriebener rationaler algebraischer Zyklus modulo diesen Erzeugern. Aus der Ähnlichkeit folgt
\[
 (u,u)=\operatorname{Tr}\big((f^*)^\dagger f^*|_{T(S')}\big)=2\cdot12=24.
\]
Weil \(\operatorname{End}_{\rm Hdg}(T(S))=\mathbf Q\), erzeugt \(f^*\) die volle rationale Hom-Gruppe von \(T(S')\) nach \(T(S)\). Die gemischten Terme \({\rm NS}\otimes T\) enthalten keine rationalen Hodge-Klassen. Die beiden Punktfaktoren, 100 Divisorprodukte und die Graphklasse bilden folglich eine Basis der 103 rationalen \((2,2)\)-Klassen.

## Ein gemeinsamer Divisor

Auf jeder Fläche lässt sich eine rationale Divisorbasis durch glatte sehr ample Kurven wählen. Sehr ample Klassen enthalten hinreichend positive Verschiebungen einer Basis und spannen den rationalen Néron–Severi-Raum auf. Sei \(W\) die reduzierte Vereinigung ihrer 100 Produkte, der beiden Punktfaktoren und des Graphabschlusses. Für ein sehr amples \(H\) und hinreichend großes \(m\) ist \(\mathcal I_W(mH)\) global erzeugt. Das System trennt Punkte und erste Richtungen außerhalb \(W\) für hinreichend großes \(m\) (äquivalent auf der Aufblasung von \(\mathcal I_W\) mit relativ amplem \(\mathcal O(1)\)). Ein allgemeines Mitglied \(D\) ist nach Bertini integral und außerhalb von \(W\) glatt. Es hat keine feste divisoriale Komponente, weil \(W\) Kodimension zwei hat. An einem allgemeinen glatten Punkt jeder der endlich vielen Komponenten von \(W\) liefert die globale Erzeugung sämtliche Konormalrichtungen. Ein allgemeines Mitglied ist dort regulär.

Für eine Auflösung \(\pi:\widetilde D\to D\), die über dem glatten Ort ein Isomorphismus ist, sind die strikten Transformierten der 103 Flächen Divisoren mit den ursprünglichen Bildzyklen. Ihre Gysinbilder erzeugen also den angegebenen Hodge-Raum. Die Paarung auf diesem Raum ist nichtausgeartet. Die beiden Punktfaktoren bilden eine hyperbolische Ebene, das Tensorprodukt der beiden Néron–Severi-Formen ist nichtausgeartet und der übrige Erzeuger hat Norm 24 und ist orthogonal zu den anderen Summanden. Die Projektionsformel zeigt, dass der Rückzug auf \(\widetilde D\) auf allen 103 rationalen Hodge-Klassen injektiv ist.

Die Konstruktion wählt \(D\) und die Kurven über \(\mathbf C\). Sie macht keine Aussage über die Picardzahl eines fest gewählten Zahlenbeispiels. Auf \(X_{10}\) liegt bisher keine Korrespondenz vor, die diesen Graphen auf die gesuchte Klasse überträgt. Vorangegangener K3-Quadratfall · Graph einer Symmetrie der Ordnung vier
