# Eine Fläche aus einer expliziten 2-Isogenie auf der Dwork-Sextik

Für \(X_{10}=\{\sum x_i^6=10\prod x_i\}\) konstruieren wir eine zusätzliche algebraische Fläche über eine Kurve vom Geschlecht eins. Ihr vollständig beschriebener Graph und auch seine irreduziblen Urbildkomponenten haben \(D=0\). Die Rechnung erklärt, an welcher Stelle eine auf \(k=10\) beschränkte Komponente nötig ist. Sie setzt die elliptischen Graphen aus Notiz 8139 fort. Alle folgenden Formeln betreffen Charakteristik null.

## Gleichungen und Graph

Auf dem Torus des endlichen Quotienten durch die diagonale Gruppe \(G\) sind \(y_i=x_i^6/\prod x_j\), \(\sum y_i=k\), \(\prod y_i=1\). Die ersten drei Koordinaten haben Summe \(A\) und Produkt \(T\); die übrigen haben Summe \(B=k-A\) und Produkt \(1/T\). Das geordnete Tripel mit Summe \(A\) und Produkt \(T\) entspricht birational
\[
E(A,T):Y^2+AXY+TY=X^3,\quad
(y_1,y_2,y_3)=(-T/X,-Y/X,A+(T+Y)/X).
\]

Setze \(t=s^2(2s+1)\). Auf \(E(1,t)\) liegt der Zweiteilungspunkt mit \(X=-s^2,\ Y=-(X+t)/2\). Mit \(U=X+s^2,\ Y_c=Y+(X+t)/2\) ergibt sich
\[
Y_c^2=U(U^2+aU+b),\qquad a=1/4-3s^2,\quad b=s^3(3s+1).
\]
Die Zweierisogenie mit Kern \(\{O,(0,0)\}\) in diesen Koordinaten lautet
\[
 V=U+a+b/U,\qquad W=Y_c(1-b/U^2),\qquad W^2=V(V^2-2aV+a^2-4b).
\]
Die Abbildung setzt sich auf den glatten projektiven Kurven fort und hat generisch Grad zwei, wie bereits die quadratische Gleichung für \(U\) bei festem \(V\) zeigt. Das Bild des Dreiteilungspunkts \(X=Y=0\) ist der Wendepunkt \(V_0=(s+1/2)^2,\ W_0=-s(2s+1)^2/2\) mit Tangentensteigung \(m=-(6s+1)/2\). Die Translation \(X'=V-V_0,\ Y'=W-W_0-mX'\) ergibt das Tate-Modell \(E(A',t')\) mit
\[
 A'=-(6s+1),\qquad t'=-s(2s+1)^2.
\]

Nimm \(h=(6s+1)/(s(2s+1))\), \(A+B=10,\ AB=h\). Die beiden Tripel erhält man aus einem allgemeinen Punkt von \(E(1,t)\) und seinem Isogeniebild in \(E(A',t')\) mittels der obigen Rückabbildung. Man multipliziert das erste Tripel mit \(A\), das zweite mit \(B/A'\). Das Gesamtprodukt ist \(t\,t'\,(h/A')^3=1\); die Gesamtsumme ist 10. Das beschreibt die sechs Koordinaten des Flächenzyklus rational über der Basiskurve. Die Gleichung \((A-B)^2=100-4h\) ist birational zu
\[
 z^2=s(2s+1)(50s^2+19s-1).
\]
Ihre vier Verzweigungspunkte sind verschieden, wie auch \(19^2+200=561\) zeigt. Die glatte projektive Basiskurve hat Geschlecht eins. Die Konstruktion liefert über ihr eine irreduzible elliptisch gefaserte Fläche. Ihr Bild ist zweidimensional, da die Summen und Produkte der Tripel den Basisparameter generisch zurückgewinnen und das erste Tripel den elliptischen Punkt bestimmt. Der Abschluss im Quotienten ist eine algebraische Fläche. Das Urbild ihres offenen Torusteils unter der endlichen Überdeckung und sein Abschluss ergeben effektive Flächenzyklen auf \(X_{10}\).

## Die Schnittzahl für den ganzen Graphen und seine Urbildkomponenten

Lasse nun \(k\) in \(A+B=k\) variieren. Mit \(T=A^3t\) erfüllt die Basis die eliminierte Gleichung
\[
 B^3T^2-(h^2-9h+54)T+A^3=0,\quad h=AB,\qquad
 s=(TB^2-3A)/(2A(9-h))
\]
auf einem dichten offenen Teil. Die Diskriminante in \(T\) ist \((h-9)^2(h^2-4h+36)\). Für \(k=10\) hat \(h^2-4h+36\) als Polynom in \(A\) vier einfache Nullstellen; die Basis ist geometrisch irreduzibel. Ihre Gleichung hat bei \(k=10\) für jedes \(A\) nur endlich viele \(T\). Die drei Koeffizienten können nicht zugleich verschwinden.

Im relativen projektiven Abschluss der Graphkonstruktion gibt es über dem generischen Punkt dieser speziellen Basiskurve genau den konstruierten Graphen. Dort arbeiten wir im offenen Modell glatter elliptischer Kurven, und die Isogenie ist ein relativer Morphismus. Weitere zweidimensionale Bestandteile der Spezialisierung im Quotiententorus liegen deshalb über endlich vielen \((A,T)\). Jede solche Komponente ist die ganze Produktfaser. Tatsächlich ist die ebene Kubik \(xy(A-x-y)=T\) für \(T\ne0\) geometrisch irreduzibel: bei einer Reduktion müsste ein Geradenfaktor auftreten. Auf einer affinen Geraden können die drei linearen Funktionen \(x,y,A-x-y\) nur dann konstantes Produkt ungleich null haben, wenn alle drei konstant sind. Die unendliche Gerade teilt den homogenisierten Ausdruck ebenfalls nicht. Das Argument gilt auch für singuläre Kubiken.

Die Klasse der gesamten spezialisierten Familie hat im primitiven invarianten Teil Bild null. Auf dem offenen glatten Parametersatz liefert eine projektive Familie algebraischer Zyklen eine flache Klasse vom Typ (2,2). Die infinitesimale Periodenabbildung der Dwork-Schar wirkt in der zugehörigen Griffiths-Graduierung durch Multiplikation mit \(-M\) bis auf einen von null verschiedenen Faktor, \(M=\prod x_i\). Die invariante (2,2)-Gerade ist von \(M^2\) erzeugt und \(M^3\ne0\), denn \(M^4\) erzeugt den Sockel. Dort gibt es also keine nichtverschwindende flache Klasse dieses Typs. Die Zyklusklasse der gesamten Spezialisierung ist die Spezialisierung dieser flachen Klasse in der glatten eigentlichen Dwork-Familie. Hier kann man den Abschluss des Gesamturbildes im glatten projektiven \(X\) nehmen und über dem lokalen Parameterring die Spezialfaser als Zyklus mit Multiplizitäten verwenden. Griffiths-Darstellung und Hesse-Rechnung

Eine ganze Produktfaser ist unter der ungeraden Vertauschung der ersten beiden Koordinaten stabil. Die Gruppe \(G\) permutiert die irreduziblen Urbildkomponenten einer irreduziblen Untervarietät des Quotiententorus transitiv, da die Überdeckung dort ein endlicher \(G\)-Torsor ist. Nach Anwendung von \(e\) haben sie alle dasselbe Bild. Die Stabilität der Gesamtfaser erzwingt deshalb für jede dieser übrigen Komponenten Bild null. Am projektiven Rand von \(X\) liegt jede weitere Fläche in einer der glatten Fermatdreifaltigkeiten \(x_i=0\). Nach schwachem Lefschetz hat eine Divisorklasse dort rational die Gestalt \(c h\); ihr Vorschub hat Gestalt \(c h^2\) und wird von \(e\) getötet. Übrig bleiben die Urbildkomponenten des Hauptgraphen mit positiver Multiplizität. Ihre \(e\)-Bilder sind ebenfalls gleich. Also verschwindet jedes einzeln.

Damit ist die Konstruktion einer Flächenfamilie auf \(X_{10}\) bewiesen und ihre Ziel-Schnittzahl bestimmt. Der nächste Existenzversuch muss einen besonderen Bestandteil liefern, der von dieser Spezialisierungsrechnung nicht erfasst wird. Für eine allgemeine Varietät können die Größengleichungen der Hodge-Teile, die infinitesimale Periodenabbildung sowie die Randklassen anders sein; diese drei Schritte sind bei einer Übertragung erneut zu prüfen.

## Verifikation und Quellen

SymPy 1.13.3 prüfte beide Weierstraßgleichungen, die rationale Isogenie, die Translation, die Produktidentität, die beiden Basisgleichungen und die quadratfreien Verzweigungsdivisoren exakt. Das gleiche Skript prüfte die Detektorwerte an den beiden bekannten Flächen und an der Fermatebene. Der erste Lauf brach bei einem ggT-Test ab, der über den ganzen Zahlen auch den konstanten Inhalt 4 erfasste. Revision 2 prüft den Grad des normierten ggT über \(\mathbf Q\). Beide Läufe sind archiviert. Eine unabhängige mathematische Gegenprüfung hat auch die Kontrolle der Randkomponenten nachvollzogen. Ausgeführte Revision 2 · Erste Testfassung · [Zweierisogenie, §6.1](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-families-of-k3-surfaces-with-real-multiplication/26D90B781A518CB95969B4473C8852C8).
