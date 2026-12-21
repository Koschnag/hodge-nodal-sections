# Grad mindestens 28 und ein garantierter Schnitt mit Diagonaltranslaten

6. Dezember 2026. Für die neu konstruierte Kegelschnittfläche auf \(X_{10}\) ergeben sich zwei globale Folgerungen. Sie betreffen die markierte Hilbert-Kurve und tatsächliche Schnittmengen der Bildfläche. Die projizierte Norm \(D(Z)\) bleibt offen. Fläche · Birationalität der Inzidenz

**Die Bildkurve \(\Gamma\subset\mathbf P^1_d\times\mathbf P^1_a\) hat in der Segre-Einbettung Grad mindestens 28.** Wie in Notiz 8291 werden Monome \((d-2)^i a^j\) in der charakteristischen-17-Entwicklung bis zur Ordnung 209 betrachtet. Für jedes \(m=1,\ldots,26\) hat die \(210\times(m+1)(28-m)\)-Matrix zum Kasten \(0\le i\le m,\ 0\le j\le27-m\) vollen Spaltenrang. Die 26 Ränge lauten
\[
 54,78,100,120,138,154,168,180,190,198,204,208,210,
 210,208,204,198,190,180,168,154,138,120,100,78,54 .
\]
Eine unabhängige Rechnung fand diese Werte aus den archivierten Koeffizienten; eine zweite Ausführung in PARI/GP berechnete sämtliche Ränge sowie die sieben formalen Identitäten erneut. Zur Übertragung auf Charakteristik null entwickelt man unmittelbar am markierten Zahlkörperpunkt mit \(T=d-d(\mathrm{Markierung})\); die Einheit des fix-\(d\)-Minors garantiert Ganzheit und dieselbe Reduktion der Koeffizienten. Wäre der Bigrad \((u,v)\) der irreduziblen Bildkurve von Summe höchstens 27, so läge er wegen \(u,v\ge1\) in mindestens einem der 26 geprüften Kästen. Das gäbe eine lineare Abhängigkeit auch auf dem lokalen Keim. Folglich ist \(u+v\ge28\). Das ist der Grad der \((d,a)\)-Bildkurve. Ausführbarer vollständiger PARI-Nachweis · Abstieg der Koordinaten und Gradargument

**Für eine explizite Sammlung von Diagonaltranslaten ist \(Z\cap\rho Z\) nicht leer.** Wähle sechste Einheitswurzeln \(z,w\ne1\) und setze \(\rho=\mathrm{diag}(z,z^{-1},w,w^{-1},1,1)\). Die involutive Abbildung \(\rho\tau\), \(\tau=(0\,1)(2\,3)\), fixiert den linearen Raum \(P=\{x_0=z x_1,\ x_2=w x_3\}\simeq\mathbf P^3\) punktweise. Wegen \(\tau Z=Z\) ist \(Z\cap P\subset Z\cap\rho Z\). Die projektive Dimensionsformel in \(\mathbf P^5\) und \(\dim Z=2\) garantieren \(Z\cap P\ne\varnothing\), auch wenn ein Rand oder eine Überschusskomponente beteiligt ist.

Auf der affinen Konikkarte lässt sich dieser Teil der Schnittmenge berechnen. Setze \(u=(z+1)/(z-1),\ v=(w+1)/(w-1),\ N=e-ac,\ J=vd-cu\). Die beiden linearen Bedingungen im Bild werden zu \(s^2-us+a=0,\ e+c s^2=vd s\). Für \(J\ne0\) sind sie zusammen äquivalent zu
\[
 s=N/J,\qquad N^2-uNJ+aJ^2=0.
\]
Eine Nullstelle dieser expliziten Funktion auf der richtigen geometrischen Kurve mit gültigen Nennern bestimmt damit einen Schnittpunkt. Bei \(z=w=-1\) gilt stattdessen \(N=0,\ s^2=-a\). Die vierstelligen Koeffizientenzahlen aus der endlichen Faser oder eine einzelne nichtleere Schnittmenge bestimmen die vollständige Summe der Schnittzahlen über die Diagonalgruppe nicht. Isoliertheit, Vielfachheiten, Beiträge anderer Schnittpunkte und der Grad von \(Z\) bleiben die nächsten Rechenaufgaben. Drei Gleichungen für eine weitere Diagonaltranslate
