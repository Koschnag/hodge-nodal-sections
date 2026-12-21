# R18: unabhängige Prüfung der numerischen Betti-Kandidaten

Stand: 5. Dezember 2026. Geprüft wurden `r18_betti_kandidaten.py` und die vollständig vorliegende Ausgabe `r18_betti_kandidaten_ergebnis.json`. Der große numerische Lauf wurde nicht wiederholt. Hinzu kommt eine andere, bei unendlich konvergierende Reihendarstellung für Kandidat 12 in `r18_barnes_bruecke.py`.

## Ergebnis

Die Markierung, die beiden Periodengleichungen, die Ableitungsformel, die Taylor-Fortsetzung und die drei exakten Normrechnungen sind konsistent. Die angegebenen Resultate sind starke numerische Kandidaten. Keiner der beiden numerischen Wege liefert einen Beweis exakten Verschwindens.

## 1. Markierung und Hodgebedingung

Die Spalten von `betti_coefficients()` sind die festgelegten Klassen \(\alpha,\beta_0,\ldots,\beta_3\). Für \(m=2\) ist der Rotationsfaktor \(\zeta^{(2-m)j}=1\); daher ist die im Programm verwendete Form \((\delta_{m2}-2(-1)^m d_m)\zeta^{(2-m)j}\) genau dieselbe wie \(\delta_{m2}-2(-1)^m d_m\zeta^{(2-m)j}\). Es liegt hier keine versehentliche Mitrotation des \(\alpha\)-Anteils vor.

Die fünf \(f_m\) besitzen die Anfangsentwicklung \(f_m(\psi)=\psi^m+O(\psi^{m+6})\). `period_jets()` benutzt die korrekte Ableitung

\[
\frac{d}{d\psi}(\psi^m H(\psi^6))
=m\psi^{m-1}H(\psi^6)+6\psi^{m+5}H'(\psi^6).
\]

Die rationale Rekonstruktion löst die vier reellen Gleichungen aus \(W=0\), \(W'=0\) bei festgelegtem ersten Koeffizienten. Dies ist genau die erforderliche Hodgebedingung für einen reellen rationalen Vektor, weil \(F^3\) von \(\omega,\nabla\omega\) aufgespannt wird. Die Rekonstruktion bleibt jedoch numerisch: `limit_denominator` wählt einen Kandidaten, statt Rationalität zu beweisen.

## 2. Zweige und Fortsetzung

Für Kandidat 12 liegt \(\psi^6>1\) auf dem Schnitt der üblichen hypergeometrischen Darstellung. Die Konjugation des von `mp.hyper` verwendeten unteren Randwerts wählt den oberen Randwert. Die unabhängige Taylor-Rechnung läuft von \(0\) oberhalb von \(\psi=1\) nach \(5/3\). Sie prüft damit tatsächlich dieselbe markierte Fortsetzung.

Für die Kandidaten 11 und 13 liegt das Argument \(\psi^6\) auf der negativen reellen Achse. Die Darstellung mit dem ausdrücklich vorangestellten Faktor \(\psi^m\) entspricht der radialen Fortsetzung der bei \(0\) normalisierten Lösungen. Die komplexen Werte von \(\psi\) werden im Programm beibehalten; sie wurden nicht durch Beträge ersetzt.

## 3. Ursprüngliche Differentialgleichung und Taylor-Verfahren

Die benutzte Gleichung lautet

\[
(1-\psi^6)y^{(5)}-15\psi^5y^{(4)}-65\psi^4y^{(3)}
-90\psi^3y''-31\psi^2y'-\psi y=0.
\]

Sie folgt durch Ausschreiben von

\[
\{\vartheta(\vartheta-1)(\vartheta-2)(\vartheta-3)(\vartheta-4)
-\psi^6(\vartheta+1)^5\}y=0,
\qquad\vartheta=\psi\frac{d}{d\psi},
\]

und Division durch \(\psi^5\), mit holomorpher Fortsetzung nach \(\psi=0\).

Das Programm speichert lokale Taylor-Koeffizienten, also die \(k\)-te Ableitung geteilt durch \(k!\). Deshalb sind sowohl die Anfangswerte `betti_coefficients()*v` als auch der Faktor \(\binom nk\) bei der Verschiebung korrekt. Die Rekursion isoliert jeweils den Koeffizienten der fünften Ableitung; die Grenzen reichen genau bis zum gewünschten Grad 180. Die Wegschritte haben höchstens ein Viertel des Abstands zur nächsten Singularität als Länge. Eine analytische Fehlerschranke wird damit nicht automatisch mitgeliefert und wird vom Programm auch nicht behauptet.

Die Ausgabe dokumentiert 21 Schritte und bei 90 Dezimalstellen \(|W|\simeq2.37\cdot10^{-88}\), \(|W'|\simeq2.14\cdot10^{-88}\). Diese Werte bestätigen den separaten hypergeometrischen Lauf im Rahmen der Arbeitspräzision. Der nicht verschwindende zweite Ableitungswert ist mit einer Hodgeklasse verträglich; die Hodgebedingung fordert nur die ersten beiden genannten Nullgleichungen.

## 4. Exakte Teile

Für das rationale Koordinatengitter \(\mathbf Z\alpha+\sum_{j=0}^3\mathbf Z\beta_j\), ohne Behauptung seiner Gleichheit mit dem gesättigten integralen Betti-Gitter, ergeben sich:

| Kandidat | Koordinaten | \(Q_{\rm geom}(v,v)\) | Cliffordnorm \(486Q_{\rm geom}\) |
|---|---|---:|---:|
| 11 | \((23,5,7,-2,2)\) | \(579/2\) | \(27^2\cdot193\) |
| 12 | \((157,28,20,-7,10)\) | \(1824\) | \(216^2\cdot19\) |
| 13 | \((109,7,-9,-9,7)\) | \(1075/18\) | \(15^2\cdot129\) |

Alle Koordinatenvektoren haben größten gemeinsamen Teiler eins. Die Normen und Quadratzerlegungen folgen exakt aus der gespeicherten rationalen Gram-Matrix. Die Zuordnung zu den drei reellen quadratischen Körpern wird erst bei bewiesener Hodgebedingung zu einer Aussage über Hodge-Endomorphismen des Spinsystems.

## 5. Zusätzliche unabhängige Kontrolle für Kandidat 12

Die Barnes-Herleitung in `r18_perioden_entscheidungen.md` führt den konkreten Vektor auf die zwei reinen Reihenbedingungen

\[
R(10^{-6})=(\lambda\partial_\lambda R)(10^{-6})=0,
\qquad R=3G_4-19\pi^2G_2+56\pi^4G_0,
\]

zurück. Hier wird direkt eine bei \(\lambda=0\) konvergierende Reihe mit Gammafaktoren ausgewertet, nicht `mp.hyper` über dessen Schnitt fortgesetzt. Bei 65 Dezimalstellen und 100 Termen wurden ungefähr \(5.83\cdot10^{-62}\) beziehungsweise \(4.68\cdot10^{-63}\) erhalten. Eine Vergleichsauswertung bei \(\psi=2\), wo die betreffende Periode nicht null ist, bestätigt zusätzlich Vorzeichen und Normierung der Barnesformel. Auch diese abschließenden Auswertungen sind gewöhnliche Gleitkommarechnungen.

**Freigabe:** Die Resultate dürfen als unabhängig überprüfte numerische Evidenz mit exakten Normdaten berichtet werden. Die Formulierung „bewiesener rationaler Hodgepunkt“ ist durch diese Dateien nicht gedeckt.
