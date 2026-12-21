# Zwei explizite Flächen mit nichtverschwindender primitiver Klasse auf der Sextik

6. Dezember 2026. **Positiver Existenzbeweis.** Auf der glatten Dwork-Sextik \(X_{10}\subset\mathbf P^5\) konstruieren wir zwei über \(\mathbf Q\) definierte, geometrisch integrale Flächen \(Z_3\) und \(Z_{1/3}\). Die algebraische Klasse \([Z_3]-[Z_{1/3}]\) ist primitiv und hat Selbstschnitt \(384\). Beide Flächen werden durch explizite Abbildungen von Produkten algebraischer Kurven erreicht. Für die vom Forschungsprojekt gesuchte diagonalinvariante primitive Komponente ergibt die Symmetrieprüfung null. Ziel und Projektor

## Gleichungen und Idealzertifikat

Schreibe die Koordinaten als \(x,y,z,u,v,w\). Setze
\[
 q=x^2+y^2+z^2,\quad q'=u^2+v^2+w^2,\quad P=xyz,\quad Q=uvw,\quad
 A=x^4+y^4+z^4-x^2y^2-y^2z^2-z^2x^2
\]
und definiere \(A'\) mit \(u,v,w\). Die Sextikform erfüllt die Polynomidentität
\[
 F=qA+q'A'+(3P-Q)(P-3Q).
\]
Für \(\lambda=3,1/3\) liegt also \(Z_\lambda=V(q,q',P-\lambda Q)\) auf \(X_{10}\). Lean 4.31.0 hat diese Identität über einem beliebigen kommutativen Ring geprüft. Vollständiges Lean-Zertifikat

Auf dem offenen Teil \(PQ\ne0\) projiziert \(Z_\lambda\) auf die beiden Richtungskegelschnitte \(q=q'=0\) in je einer \(\mathbf P^2\). Bei vorgegebenen Richtungen löst ihr relatives Skalierungsverhältnis eine Kubikwurzelgleichung. Die Kegelschnitte sind über \(\mathbf C\) projektive Geraden. Das Produkt der drei Koordinaten hat auf jedem genau sechs einfache Nullstellen. Auf dem Produkt der Richtungskegelschnitte hat die rechte Seite der Kubikwurzelgleichung längs einer allgemeinen Faser über einer solchen Nullstelle Bewertung \(1\) oder \(-1\), bis auf Vielfache von drei aus der Wahl lokaler Trivialisierungen. Sie kann kein Kubus im Funktionenkörper sein. Damit ist der offene Teil geometrisch irreduzibel und generisch glatt.

Bei \(P=Q=0\) ergeben sich nur die 36 Geraden zwischen den sechs Koordinatennullstellen jeder der beiden Koniken und ihre Endpunkte. Dieser Rand enthält keine weitere Flächenkomponente. Die drei Gleichungen haben die erwartete Kodimension drei in \(\mathbf P^5\); sie bilden einen vollständigen Durchschnitt. Dieser ist rein zweidimensional, ohne eingebettete Komponenten und generisch reduziert. Damit ist \(Z_\lambda\) geometrisch integral und hat Grad \(2\cdot2\cdot3=12\). Die folgende Rechnung gilt auch an seinen singulären Punkten.

## Selbstschnitt und Projektor

Die Einbettung \(Z_\lambda\subset X_{10}\) ist regulär von Kodimension zwei. Tatsächlich drückt das Idealzertifikat \(F\) durch die drei lokalen Erzeuger des Ideals aus. An jedem Punkt von \(Z_\lambda\) ist \(dF\ne0\), weil \(X_{10}\) glatt ist. Mindestens einer der drei Koeffizienten ist an diesem Punkt eine Einheit. Man kann den entsprechenden Erzeuger durch \(F\) ersetzen und erhält in \(X_{10}\) die zwei restlichen Gleichungen als reguläre Folge. Mit \(h=c_1(\mathcal O(1))\) ist somit
\[
 c(N_{Z_\lambda/X})=(1+2h)^2(1+3h)/(1+6h),\qquad c_2=10h^2 .
\]
Die Selbstschnittformel für eine reguläre Einbettung gibt
\[
  \langle[Z_\lambda],[Z_\lambda]\rangle
       =\int_{Z_\lambda}10h^2=120,\qquad
  \langle[Z_\lambda],h^2\rangle=12,\qquad
  \langle h^2,h^2\rangle=6 .
\]
Sie erfordert keine Glattheit von \(Z_\lambda\). [Fulton, Intersection Theory, Korollar 6.3](https://doi.org/10.1007/978-1-4612-1700-8) · [Stacks Project, Schnitt an einer regulären Einbettung](https://stacks.math.columbia.edu/tag/0FV9)

Die primitive Klasse \([Z_\lambda]-2h^2\) hat daher Quadrat \(96\). Primitivität folgt aus Orthogonalität zu \(h^2\), da \(H^6(X,\mathbf Q)=\mathbf Q h^3\). Der gemeinsame Schnitt der beiden Quadriken auf \(X\) besteht im Flächenzyklus genau aus \(Z_3+Z_{1/3}\) mit Multiplizität eins. Daher
\[
       [Z_3]+[Z_{1/3}]=4h^2,\qquad
       ([Z_3]-[Z_{1/3}])^2=384 .
\]
Das Vertauschen von \(x,y\) erhält jede Fläche. Diese ungerade Koordinatenpermutation tötet beide Klassen nach Anwendung des Signaturprojektors, der auf dieser Sextik die diagonalinvariante primitive Richtung auswählt. Die positive Selbstschnittzahl der vollen primitiven Klasse beantwortet folglich eine andere Frage als die noch offene positive Schnittzahl ihres Projektorbildes.

## Eine explizite Korrespondenz aus einem Produkt von Kurven

Die Kurve \(C\subset\mathbf P^3\) mit \(a^2+b^2+c^2=0,\ abc=r^3\) ist eine glatte zyklische Dreifachüberlagerung der Richtungskonik. Lokal liegt an jedem der sechs einfachen Verzweigungspunkte eine Gleichung \(r^3=t\) in einem Basisparameter vor. Außerhalb dieser Punkte ist die Überlagerung étale. Riemann–Hurwitz ergibt Geschlecht vier.

Auf \(C\times C\) liefert die folgende Abbildung einen konkreten Transfer, über einem Zahlkörper mit einer Kubikwurzel von \(\lambda\):
\[
 ((a,b,c,r),(d,e,f,s))\longmapsto
 [\,\sqrt[3]{\lambda}\,s a:
    \sqrt[3]{\lambda}\,s b:
    \sqrt[3]{\lambda}\,s c:
    r d:r e:r f\,].
\]
Die Produkte der ersten und letzten drei Koordinaten stehen im Verhältnis \(\lambda\). Die einzigen Basispunkte sind die 36 Paare mit \(r=s=0\). Dort erzeugen die sechs Koordinaten lokal das Ideal \((r,s)\), da auf jedem Kegelschnitt wenigstens eine Richtungskomponente ungleich null ist. Einmaliges Aufblasen dieser Punkte ergibt eine glatte projektive Fläche \(W\) und einen Morphismus \(f_\lambda:W\to Z_\lambda\). Über zwei allgemeinen Richtungen haben die beiden Kurven zusammen neun Punkte, die Zielüberlagerung hat drei; genau die drei gleichzeitigen Phasendrehungen liefern dasselbe Ziel. Daher gilt als Zyklus \((f_\lambda)_*[W]=3[Z_\lambda]\).

Sogar eine Dominanz durch das Produkt konkreter Fermatkurven lässt sich hinschreiben. Auf der affinen Konikparametrisierung \((a,b,c)=(t^2-1,i(t^2+1),2t)\) ist \(abc=2it(t^4-1)\). Für die Fermatkurve \(U^{12}+V^{12}=1\) setze
\[
       t=U^3,\qquad r=\sqrt[3]{-2i}\,U V^4 .
\]
Dann ist \(r^3=2it(t^4-1)\). Der nichtkonstante rationale Kurvenpfeil setzt sich auf den glatten projektiven Kurven fort. Ein allgemeines Paar \((t,r)\) hat drei Möglichkeiten für \(U\) und je vier für \(V\), also Grad zwölf. Das Produkt zweier solcher Fermatkurven dominiert jede \(Z_\lambda\) durch eine rationale Abbildung vom generischen Grad \(12^2\cdot3=432\). Der Abschluss ihres Graphen gibt eine algebraische Korrespondenz. Damit liegen für diese primitiven Klassen eine tatsächliche Quelle, konkrete Abbildungen und ein nachgerechneter Bildzyklus vor. Der positive Existenznachweis für den besonderen diagonalinvarianten Summanden und der allgemeine Beweis bleiben offen.
