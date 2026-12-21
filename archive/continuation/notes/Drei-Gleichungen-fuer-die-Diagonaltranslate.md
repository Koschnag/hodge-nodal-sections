# Drei Gleichungen für den Schnitt mit einer Diagonaltranslate

Auf \(X_{10}\) betrachte die explizite Kegelschnittfläche \(Z\) aus [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) und die nichttriviale Diagonaltransformation \(\rho=\operatorname{diag}(-1,1,-1,1,1,1)\). Ihr Produkt ist eins. Für die geometrische Schnittrechnung \(Z\cdot\rho Z\) lässt sich auf einer offenen Karte der Kegelschnittparameterraum vollständig eliminieren. Zusammen mit der birationalen Inzidenz reduziert sich der dortige Schnitt auf drei rationale Gleichungen auf einem Produkt zweier Kurven. Konstruktion · Generischer Grad eins

Benutze auf der ersten Kurve die Koeffizienten \(a,e,d,c,g,f,i,h\), auf der zweiten dieselben mit Strich; die Kegelschnittparameter seien \(s,t\). Setze
\[
 u=\frac{e-d'a}{d'-c},\quad v=\frac{e'-d a'}{d-c'},\qquad
 B=g+fu,\ C=i+hu,\ B'=g'+f'v,\ C'=i'+h'v.
\]
Auf der offenen Karte mit endlichen Parametern, \((d'-c)(d-c')BB'\ne0\) und bei Bedarf auf den Koordinatentorus eingeschränkt, ist der Schnitt äquivalent zu
\[
 B C'-C B'=0,\qquad
 u(B')^2-B^2(a'+v)^2=0,\qquad
 (a+u)^2(B')^2-B^2v=0 .
\]

Tatsächlich verlangt die Gleichheit der Bildpunkte \(q(s)=\lambda\rho q'(t)\). Summen und Differenzen der ersten beiden Koordinatenpaare geben \(a+s^2=-\lambda t,\ s=-\lambda(a'+t^2)\), \(e+c s^2=-\lambda d't,\ d s=-\lambda(e'+c't^2)\). Also gelten \(s^2=u,\ t^2=v,\ \lambda=B/B'\) und die drei Gleichungen. Umgekehrt gewinnt man aus jeder Lösung auf dieser Karte **eindeutig**
\[
 \lambda=B/B',\qquad s=-\lambda(a'+v),\qquad t=-(a+u)/\lambda .
\]
Die beiden letzten Gleichungen garantieren beim Einsetzen die richtigen Quadrate; die erste erzwingt die noch fehlende sechste Koordinate. Damit sind die Hin- und Rückrichtungen regulär auf den angegebenen offenen Mengen. Das liefert auch die lokalen Gleichungen für Schnittmultiplizitäten auf dem Parameterprodukt. Der algebraische Identitätstest mit unabhängigen symbolischen Variablen ist nachgerechnet. Reproduzierbare SymPy-Prüfung

Diese Formeln geben die offene Inzidenz auf **fest gewählten** geometrischen Kurven. Die acht modulo 17 einzeln gehobenen Kegelschnitte mit \(d=2\) sind nicht alle derselben geometrischen Kurve zugeordnet. Ihre 56 verschiedenen torischen Bildpunkte über \(\mathbf F_{17}\) enthalten kein Paar \(x,\rho x\). Das ist ein endlicher Kontrollwert an dieser einen Faser. Für die globale algebraische Schnittzahl fehlen die Länge des gesättigten Ideals auf der richtigen Komponente, mögliche nicht eigentliche Schnitte, Beiträge außerhalb der Karte, die eventuelle Endpunkt-Doppelzählung der normierten Parametrisierung und die weiteren Diagonaltranslaten. Das glatte Hilbert-Bild erlaubt beim generischen Vorwärtsschieben die Multiplizität eins; an außergewöhnlichen Punkten sind die lokalen Beiträge weiterhin zu prüfen. Markierte Faser · Globaler Gradnachweis

Für einen integralen geometrischen Flächenzyklus der projektiven Sextik lautet die Zielrechnung
\[
 D(Z)=720\left(\sum_{\gamma\in G}Z\cdot\gamma Z-216(\deg Z)^2\right),\qquad |G|=1296.
\]
Ein einzelner Beitrag kann deshalb für sich die Positivität nicht entscheiden. Der arithmetische Normtest und die Verfahren für vollständige Durchschnitte beziehungsweise bestimmte Determinantenflächen liefern eigene Kontrollen mit anderen Voraussetzungen. Normtest · Alternativer Determinantentest
