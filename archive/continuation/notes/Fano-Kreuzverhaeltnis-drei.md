# Fano-Kurve der Dwork-Sextik bei beweglichem Kreuzverhältnis

Für \(X_{10}\) erhält man auf dem offenen Fano-Schema explizite Gleichungen, die auch abseits des früheren Schnitts mit \(\nu=-1\) funktionieren. Beim geordneten Schnitt \(\nu=3\) ergeben sie genau **51 840 verschiedene komplexe Geraden** mit sechs verschiedenen Koordinatennullstellen und der unten gewählten Markierung. Die Parameter vor der Wahl der sechsten Wurzeln bilden einen einzigen arithmetischen Orbit vom Grad 40. Das gibt weitere explizite Punkte auf Kurven, die algebraische Flächen überstreichen. Die Schnittzahl dieser Flächen mit dem Projektor ist offen. Früherer Schnitt · Lokale Fano-Geometrie

## Offene Gleichungen

Fixiere die geordneten sechs Koordinatennullstellen bei \(0,1,\nu,a,b,\infty\), und schreibe \(s=a+b,\ t=ab\). Sei
\[
 d(z)=z(z-1)(z-\nu)(z^2-sz+t)=\sum_{j=0}^5 d_jz^j .
\]
Setze außerhalb \(0\le j\le5\) die \(d_j\) gleich null und definiere
\[
 m_i=(-1)^i d_{6-i}/{6\choose i}\ (0\le i\le5),\qquad
 E=m_5+\sum_{j=0}^4d_jm_j ,
\]
\[
 N(z)=\sum_{i=0}^4m_i\sum_{\ell=i+1}^5 d_\ell z^{\ell-i-1},\qquad
 c_\infty=d_0+\sum_{j=0}^4d_jm_{j+1}.
\]
Auf dem offenen Teil \(\mathrm{disc}(d)c_\infty\ne0\) ist die gesuchte Parameterkurve durch
\[
 E=0,\qquad K=10^6 c_\infty\,\mathrm{Res}_z(d,N)-\mathrm{Res}_z(d,d')=0
\]
gegeben. Die fünf endlichen Gewichte sind \(c_r=N(r)/d'(r)\). In der Identität \(d(z)=\sum_r c_r(z-r)^6+c_\infty\) bestimmen die Momente 0 bis 4 diese Gewichte durch Lagrange-Interpolation. Die Rekursion aus \(d(r)=0\) liefert \(E=0\) als Bedingung für den fünften Moment und danach \(c_\infty\). Die zweite Gleichung fordert exakt \(\prod c_i=10^{-6}\). Dies sind globale Gleichungen für diesen offenen markierten Modellteil. Randkonfigurationen sind gesondert zu behandeln.

## Exakter Schnitt bei \(\nu=3\)

Eliminiere \(s\) aus \(E,K\). Der primitive positiv normierte Anteil der Resultante in \(t\) ist ein einziges irreduzibles, separables Polynom \(P_{20}\) vom Grad 20, mit Multiplizität eins. Der Eliminationsterm von \(\mathrm{disc}(d)c_\infty\) ist dazu teilerfremd. Der Leitkoeffizient von \(E\) in \(s\) ist eine von null verschiedene Konstante. Der Rest von \(K\) modulo \(E\) ist linear in \(s\), sein führender Koeffizient ist in \(\mathbf Q[t]/(P_{20})\) invertierbar. Somit gewinnt man \(s\) für jede der 20 Wurzeln eindeutig als Quotient der Restkoeffizienten zurück. Im Skript werden alle 21 Koeffizienten von \(P_{20}\) in absteigender Reihenfolge ausgegeben.

In diesem Zahlkörper nehme man \(a,b\) als die beiden Nullstellen von \(z^2-sz+t\). Die Eliminierung für \(a\) ergibt über \(\mathbf Q\) ein irreduzibles Polynom vom Grad 40. Es gibt also genau 40 geordnete Konfigurationen. Die Diskriminante \(s^2-4t\) hat zwar quadratische Norm nach \(\mathbf Q\), ist im Zahlkörper selbst kein Quadrat. Diese Unterscheidung ist für die Suche nach echten Komponenten wichtig.

Wähle sechste Wurzeln \(\lambda_r^6=c_r,\lambda_\infty^6=c_\infty\) mit \(10\prod\lambda_i=1\). Eine Gerade ist unmittelbar gegeben durch
\[
 [X:Y]\longmapsto[\,\lambda_0 X:\lambda_1(X-Y):\lambda_\nu(X-3Y):
 \lambda_a(X-aY):\lambda_b(X-bY):\lambda_\infty Y\,].
\]
Für jede Konfiguration gibt es \(6^5/6=1296\) Wahlen modulo gemeinsamer Skalierung. Die drei fest markierten Nullstellen \(0,1,\infty\) lassen keine weitere Reparametrisierung zu. Damit ergeben sich \(40\cdot1296=51840\) Geraden. Das von sieben Gleichungen in der achtdimensionalen Grassmannschen Varietät definierte Fano-Schema enthält durch jede eine positive-dimensionale Komponente. Eine projektive Parameterkurve darauf erzeugt durch ihre Geraden eine algebraische Fläche. Verschiedene Punkte können derselben Kurve angehören.

## Beweisstatus und nächster konstruktiver Schritt

SymPy 1.13.3 und PARI/GP 2.17.2 haben die Resultante unabhängig berechnet. PARI hat im Algebraquotienten über dem Grad-20-Körper das Vandermondesystem der Originalgleichung erneut gelöst und alle Koeffizienten der binären Sextik sowie das Gewichtsprodukt exakt geprüft. In einem ersten ungesicherten GP-Entwurf war ein Bezeichner durch eine eingebaute Funktion belegt; das interaktive GP lief nach den Fehlern weiter. Die gespeicherte Prüfung verwendet eine Funktion mit Fehlerabbruch, kontrolliert den Prozessstatus sowie die Ausgabe und beendet sich erfolgreich. PARI/GP-Skript · SymPy-Gegenrechnung

Für die positive Existenzfrage ist jetzt die Faktorisierung des *beweglichen* Modells über \(\overline{\mathbf Q}(\nu)\) und sein Verhältnis zur benachbarten \(k\)-Faser relevant. Eine arithmetisch irreduzible Faser bei festem rationalem Kreuzverhältnis entscheidet weder die geometrische Monodromie der Kurve noch \(D\) ihrer Bildfläche. Nur ein unterschiedener Bestandteil mit unabhängig belegter Schnittzahl kann das Ziel erreichen. Als Methodenvergleich wurden die expliziten Regelflächen der Dwork-Quintik und deren Parameterkurven herangezogen. [Candelas, de la Ossa, van Geemen und van Straten](https://arxiv.org/abs/1206.4961).
