# Eine explizite Kegelschnittfläche auf der Dwork-Sextik bei k=10

6. Dezember 2026. Sei \(X\subset\mathbf P^5\) durch \(F=\sum x_i^6-10M=0\), \(M=\prod x_i\), gegeben. Im offenen Koordinatentorus schneidet man \(X\) mit
\[
 x_0x_3-x_1x_2-x_0x_2=0,\qquad
 27\prod_{i=0}^2(x_{2i}^6+x_{2i+1}^6)-1000M^3=0.
\]
Der reduzierte projektive Abschluss dieses Torusortes ist eine geometrisch irreduzible, über \(\mathbf Q\) definierte algebraische Fläche \(Z\). Sie ist von glatten Kegelschnitten überstrichen. Ihr diagonalinvarianter primitiver Projektor verschwindet. Die Gleichungen geben damit einen exakten geometrischen Test für den Suchlauf. Komponenten auf den Koordinatenhyperflächen werden beim Abschluss vom Torus aus verworfen.

## Konstruktion

Schreibe die paarweise verbundenen Koordinaten als \([u:r_1u:v:r_2v:w:r_3w]\), \(A_i=1+r_i^6\), \(R=r_1r_2r_3\). Für die Ebene mit diesen Verhältnissen gilt
\[
 F|_{\Pi}=A_1u^6+A_2v^6+A_3w^6-10R u^2v^2w^2 .
\]
Auf \(A_1A_2A_3=(10R/3)^3\) setze \(a^3=A_2/A_1,\ b=10R/(3A_1a)\). Dann ist \(b^3=A_3/A_1\). Für eine primitive dritte Einheitswurzel \(\omega\) ist \(F|_\Pi\) das Produkt von \(A_1\) und den drei Kegelschnitten
\[
 Q_j=u^2+\omega^j a v^2+\omega^{-j} b w^2,\quad j=0,1,2.
\]
Das folgt aus der kubischen Identität für \(U^3+V^3+W^3-3UVW\). Auf dem offenen Torus sind alle \(A_i,a,b\) von null verschieden. Jeder einzelne \(Q_j\) hat Rang drei.

Für \(r_1=t,\ r_2=t+1,\ r_3=z\) erhält man
\[
 27(1+t^6)(1+(t+1)^6)(1+z^6)=1000t^3(t+1)^3z^3.
\]
Der Punkt \(t=2\) ergibt \(949z^6-160z^3+949=0\), \(13a^3=146,\ b=4z/(13a)\). Beide Gleichungen haben eine einfache Nullstelle mit \(z=a=5\bmod17\). Hensels Lemma liefert einen gemeinsamen zahlkörperwertigen Punkt mit dieser Reduktion. Auf dem Torus bestimmen die Koordinatenverhältnisse die Ebene. Verschiedene \(t\) liefern verschiedene aufspannende Ebenen und damit verschiedene glatte Kegelschnitte. Die Inzidenz über der Parameterkurve hat Dimension zwei. Ihr projektives Bild hat ebenfalls Dimension zwei.

## Geometrische Irreduzibilität und Projektor

Über \(\mathbf C(t)\) sei \(A=1+t^6,\ B=1+(t+1)^6,\ q=1000t^3(t+1)^3/(27AB)\). Schreibe \(W=z^3\). Die Gleichung \(W^2-qW+1=0\) definiert eine quadratische Funktionenkörpererweiterung. Tatsächlich sind \(1000t^3(t+1)^3\pm54AB\) beide vom Grad zwölf, teilerfremd und quadratfrei. SymPy bestätigte die drei ggT vom Grad null. Eine unabhängige PARI-Rechnung benutzte \(v=t(t+1)\), \(AB=P(v)=v^6+2v^3+9v^2+6v+2\). Die Polynome \(27P\pm500v^3\) sind einzeln quadratfrei, zueinander teilerfremd und bei \(v=-1/4\) von null verschieden. Somit hat \(q^2-4\) einfache Nullstellen.

Es gilt auch \(\gcd(A,B)=1\). Über jeder Nullstelle von \(A\) hat der quadratische Funktionenkörper zwei Stellen. An ihnen sind die Bewertungen von \((W,B/A)\) gleich \((+1,-1)\) und \((-1,-1)\), denn \(q\) hat dort einen einfachen Pol und das Produkt der beiden Wurzeln ist 1. Die Determinante ist \(-2\bmod3\). Die Kummerklassen von \(W,B/A\) sind somit unabhängig. Die Erweiterung durch \(z^3=W,\ a^3=B/A\) hat Grad neun über dem quadratischen Körper. Die gesamte offene Parameterkurve der markierten Kegelschnitte ist geometrisch irreduzibel. Über ihr ist die generische Faser der Inzidenz ein geometrisch irreduzibler glatter Kegelschnitt. Die drei Entscheidungen für \(a\) liefern bei festem \(t,z\) alle drei Faktoren \(Q_j\). Somit ist der Torusort aus den drei Eingangsgleichungen genau das Bild der Kegelschnittinzidenz, und sein reduzierter Abschluss ist irreduzibel.

Die Koordinatenvertauschung \((x_4\,x_5)\) schickt \(z\) auf \(1/z\), behält \(a\) und ersetzt \(b\) durch \(b/z^2\). Sie stabilisiert also \(Z\) selbst. Auf der diagonalinvarianten primitiven Kohomologie operieren Koordinatenvertauschungen nach ihrem Vorzeichen, wie an den invarianten Residuen mit Zählern \(M^j\) und der alternierenden Volumenform zu sehen ist. Der Projektor kommutiert mit der Vertauschung. Dies ergibt \(e[Z]=-e[Z]=0\), also \(D(Z)=0\).

## Lokale Hilbert-Geometrie der Kegelschnitte

Lässt man \(r_1,r_2\) unabhängig variieren, so bestimmen die beiden oben benutzten einfachen Nullstellen \(r_3,a\) lokal étale. Die eigentliche Ebene eines glatten Kegelschnitts rekonstruiert alle drei \(r_i\), der normierte Faktor rekonstruiert \(a\). Das Bild im Hilbert-Schema der Kegelschnitte auf \(X\) hat deshalb lokale Dimension mindestens zwei. Der Umgebungsraum glatter ebener Kegelschnitte in \(\mathbf P^5\) ist glatt von Dimension \(9+5=14\). Die Bedingung für die enthaltene Sextik nimmt Werte in \(H^0(Q,\mathcal O_Q(6))\) der Dimension 13 an. Für fünf unabhängige Änderungen der quadratischen Gleichung liefert die Linearisierung das Produkt mit der Restquartik modulo \(Q\); für die neun Änderungen der Ebene erhält man lineare Formen mal die drei senkrechten Ableitungen von \(F\), ebenfalls modulo \(Q\).

Das exakte Zertifikat berechnet über \(\mathbf F_{17}\) am Punkt \((a,z,b)=(5,5,16)\) einen Minor der Größe zwölf mit Wert \(4\bmod17\). Folglich hat das Differential am zahlkörperwertigen Punkt Rang mindestens zwölf. Die lokale Dimension von mindestens zwei erzwingt Tangentialdimension zwei. Somit ist dieser Hilbert-Punkt glatt von Dimension zwei. Diese Dimensionsaussage betrifft die Familie aller Kegelschnitte in einer Umgebung des markierten Kegelschnitts. Die über \(r_2=r_1+1\) definierte Fläche benutzt eine Kurve darin. Reproduzierbares Zertifikat

Für den konstruktiven Suchzweig ist eine zusätzliche, speziell bei \(k=10\) vorhandene Komponente mit eigener Klasse besonders interessant. Die Gleichung der mitgeführten ebenen Kegelschnitte funktioniert im Parameter \(k\) weiter. Ein neuer Versuch soll die Komponente, ihren tatsächlich vertauschten Partner und einen unabhängig berechenbaren Schnitt- oder Periodenwert angeben. Für nicht vollständige Durchschnitte bleibt die Formel des vollständigen Durchschnitts an ihre Voraussetzungen gebunden. Residuenformel und Positivkontrolle
