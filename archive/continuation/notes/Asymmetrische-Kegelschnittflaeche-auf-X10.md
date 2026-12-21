# Eine asymmetrische algebraische Kegelschnittfläche auf X₁₀ mit offener projizierter Norm

6. Dezember 2026. Auf der glatten Dwork-Sextik \(X_{10}=\{\sum_{j=0}^5 x_j^6=10\prod_{j=0}^5x_j\}\subset\mathbf P^5\) konstruieren wir eine algebraische Fläche \(Z\), die eine eindimensionale Familie glatter Kegelschnitte überstreicht. Am angegebenen Kegelschnitt hat das Hilbert-Schema die erwartete Dimension eins und ist glatt. Alle zwölf Koordinatennullstellen sind verschieden. Bis auf beliebige diagonale Koordinatenskalierung ist die einzige mögliche nichttriviale Koordinatenpermutation am markierten Kegelschnitt die gerade Doppeltransposition \((0\,1)(2\,3)\). Die Zahl \(D(Z)\) bleibt offen. Der Stabilisator der gesamten Fläche kann größer als der Stabilisator eines Kegelschnitts sein.

## Gleichungen und Wahl der Komponente

Verwende den affinen Parameter \(s\) auf \(\mathbf P^1\) und homogenisiere die folgenden sechs Polynome auf Grad zwei:
\[
\begin{aligned}
 q_0&=a+s+s^2,& q_1&=a-s+s^2,\\
 q_2&=e+ds+cs^2,& q_3&=e-ds+cs^2,\\
 q_4&=g+fs^2,& q_5&=i+hs^2 .
\end{aligned}
\]
Die sieben Koeffizientengleichungen
\[
 [s^{2j}]\left(\sum_{\nu=0}^5q_\nu^6-10\prod_{\nu=0}^5q_\nu\right)=0,\qquad 0\le j\le6,
\]
definieren eine Kurve lokal am nun markierten Punkt im Raum der acht Koeffizienten \((a,e,d,c,g,f,i,h)\). Die ungeraden Koeffizienten verschwinden identisch. Bei \(p=17\) erfüllt der Punkt \((9,2,2,1,12,3,15,6)\) die sieben Gleichungen. Die Matrix der Koeffizienten aller \(q_\nu\) hat Rang drei, mit einem Minor \(3\bmod17\). Die Formen spannen also alle binären Quadriken auf. Die Abbildung \([s:t]\mapsto[q_0:\ldots:q_5]\) hat keine Basispunkte und bettet \(\mathbf P^1\) als glatten ebenen Kegelschnitt ein.

Für \(a=9\) ist die Jacobi-Determinante der sieben Gleichungen nach \((e,d,c,g,f,i,h)\) gleich \(15\bmod17\). Die ganzzahlige Faser mit \(a=9\) ist an diesem Punkt étale über \(\mathbf Z_{(17)}\). Hensels Lemma hebt ihn zu einer eindeutigen Lösung in dieser Restklasse in \(\mathbf Z_{17}\). Die Lösung ist algebraisch über \(\mathbf Q\), weil sie in der nulldimensionalen étalen offenen Menge der Faser liegt. Einen Einbettungsort des so markierten Zahlkörpers in \(\mathbf C\) wählt man fest. Modulo \(17^4=83521\) lautet die Lösung
\[
 (9,28698,11273,31910,66227,20522,18188,23823).
\]
Jeder der sieben ganzzahligen Residuenwerte ist an diesem Vektor durch \(83521\) teilbar. Für die Variation von \(a\) ergibt sich als Tangente modulo \(17\) der Vektor \((1,1,15,5,8,3,2,8)\). Hensel-Rechnung mit drei Liftstufen

Wieder mit variablem \(a\) sei \(B\) die eindeutige geometrisch irreduzible Komponente der sieben Gleichungen durch den gewählten glatten Zahlkörperpunkt. \(Z\) ist der reduzierte projektive Abschluss der über dem nicht ausgearteten offenen Teil von \(B\) parametrisierten Kegelschnitte. Das ist eine explizite Spezifikation einer einzelnen geometrischen Komponente durch Gleichungen und eine einfache Restklasse. Die Normierung \(q_0=a+s+s^2\) beseitigt die stetige Parameterfreiheit. Im Detail muss jede Umparametrisierung zweier gleich eingegebener Kegelschnitte die auf beiden durch \((0\,1)(2\,3)\) induzierte Involution \(s\mapsto-s\) zentralisieren. Sie hat also die Form \(s\mapsto\lambda s\) oder \(s\mapsto\lambda/s\). Die festgelegten Koeffizienten von \(s\) und \(s^2\) in \(q_0\) bestimmen in jeder dieser beiden Möglichkeiten die Skalierung und \(\lambda\), solange \(a\ne0\). Die Familie hat daher endliche Fasern über ihrem Hilbert-Bild. Ihre eindimensionale Bildkurve parametrisiert wirklich verschiedene Kegelschnitte und überstreicht eine irreduzible Fläche.

## Kontrolle im vollen Hilbert-Schema

In den 18 Koeffizienten beliebiger sechs binärer Quadriken sind die 13 Gleichungen die Koeffizienten der Identität für \(F(q_0,\dots,q_5)\). Die Spalten des Differentials sind die Koeffizientenvektoren der 18 Polynome
\[
 s^b\left(6q_\nu^5-10\prod_{\mu\ne\nu}q_\mu\right),\qquad 0\le\nu\le5,\quad b=0,1,2.
\]
In der oben angegebenen Restklasse hat der aus den ersten 13 Spalten gebildete Minor Determinante \(1\bmod17\). Derselbe Minor ist am Zahlkörperpunkt von null verschieden. Dort ist der Raum parametrisierter eingebetteter Kegelschnitte von Dimension \(18-13=5\) glatt. Der Übergang zum eingebetteten Bild teilt die freie Umparametrisierung \(\mathrm{PGL}_2\) und die gemeinsame Skalierung der sechs Formen heraus. Bei allen glatten Kegelschnitten ist diese Darstellung lokal ein glatter Parameterraum der Relativdimension vier. Also ist das Hilbert-Schema am markierten Punkt glatt von Dimension eins. Das bisherige gepaarte Beispiel lag dagegen auf einer zweidimensionalen Hilbert-Komponente. Volles Differential und Rangzertifikat · Gepaarte Kegelschnitte

## Kontrolle der markierten Koordinatensymmetrien

Für zwei binäre Quadriken \(u=A+Bs+Cs^2,\ v=A'+B's+C's^2\) setze \(\delta(u)=B^2-4AC\). Bei verschiedenen einfachen Nullstellenpaaren ist
\[
 J(u,v)=\frac{(BB'-2AC'-2CA')^2}{\delta(u)\delta(v)}
\]
invariant unter Umparametrisierung und unabhängigen Skalierungen von \(u,v\). Die sechs Diskriminanten modulo 17 sind \(16,16,13,13,9,14\). Die Matrix \(J\) ist
\[
\begin{pmatrix}
1&9&15&8&4&7\\9&1&8&15&4&7\\15&8&1&9&15&5\\
8&15&9&1&15&5\\4&4&15&15&1&12\\7&7&5&5&12&1
\end{pmatrix}.
\]
Kein Eintrag außerhalb der Diagonalen ist eins. Zwei binäre Quadriken mit von null verschiedener Diskriminante und gemeinsamer Nullstelle hätten \(J=1\). Somit sind alle zwölf Koordinatennullstellen verschieden, auch nach Hebung. Die Prüfung aller 720 Permutationen lässt genau die Identität und \((0\,1)(2\,3)\) zu. Jede monomiale Stabilisierung des markierten Kegelschnitts in Charakteristik null müsste diese rationalen Paarinvarianten und damit ihre angegebenen Reduktionen erhalten. Die Doppeltransposition wird tatsächlich von \(s\mapsto-s\) realisiert. Dieser Test schließt einen punktweisen ungeraden Symmetriezwang am markierten Kegelschnitt aus. Vollständige Restklassenprüfung · Suchprogramm

## Offene Beweisverpflichtungen

Die Familie benötigt für \(D(Z)>0\) einen globalen Nachweis. Zuerst muss man die geometrische Komponente \(B\) unter den durch Koordinatenpermutationen induzierten Korrespondenzen verfolgen. Eine Permutation kann einen markierten Kegelschnitt auf einen anderen Kegelschnitt derselben Familie schicken. Für die eigentliche Normrechnung kann man aus der Inzidenz den Grad, den Grad der Abbildung auf ihre Bildfläche sowie die Gesamt-Schnittzahlen mit den Diagonaltranslaten bestimmen, einschließlich nicht eigentlicher Schnittkomponenten. Alternativ genügt eine exakt normalisierte nichtverschwindende Periode der projizierten Klasse. Die glatten lokalen Gleichungen lassen auch \(k\) in der Umgebung von 10 variieren. Ob diese einzelne globale Bildkomponente eine mitgeführte Klasse oder eine zusätzliche Klasse auf der speziellen Faser liefert, bleibt zu prüfen. Aus dem lokalen Lift, der vermiedenen ungeraden Punktsymmetrie und der glatten Komponente folgt jeweils noch keine positive Norm.
