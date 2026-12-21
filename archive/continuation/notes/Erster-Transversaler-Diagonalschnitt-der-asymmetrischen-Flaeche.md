# Ein nach Charakteristik null gehobener Diagonalschnitt mit Multiplizität eins

6. Dezember 2026. Sei \(Z\) die explizite asymmetrische Kegelschnittfläche auf \(X_{10}\) aus [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md). Für eine bestimmte nichttriviale Diagonaltranslate liefert die doppelte universelle Kegelschnittinzidenz auf **derselben markierten geometrischen Hilbert-Komponente** einen isolierten torischen Schnittpunkt mit lokaler Länge \(1\) in Charakteristik null. Die beiden beteiligten Kegelschnitte sind verschieden. Damit liegt ein positiver Einzelbeitrag zur Schnittrechnung für \(Z\) vor. Der Wert von \(D(Z)\) bleibt offen. Definition der Fläche · Birationalität der universellen Inzidenz

## Restklassenpunkt

Schreibe \(\mathbf F_{289}=\mathbf F_{17}[\beta]/(\beta^2-3)\) und \(\zeta=9+2\beta\); dann gilt \(\zeta^3=-1,\ \zeta^6=1\). Setze
\[
 \rho=\operatorname{diag}(1,\zeta,\zeta^{-1},\zeta,\zeta^{-1},1)\in G .
\]
Im algebraischen Lift bezeichnet \(\zeta\) die zu dieser Restklasse gehörende sechste Einheitswurzel. Beide Ausgangskegelschnitte sind in Charakteristik 17 durch denselben glatten Hilbertpunkt \((a,e,d,c,g,f,i,h)=(9,2,2,1,12,3,15,6)\) markiert. Nimm die verschiedenen Parameter \(s=5+7\beta,\ t=5-7\beta\). Für die sechs quadratischen Formen aus [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) ist
\[
 x=q(s)/q_0(s)=(1,6+8\beta,1+10\beta,11+9\beta,11+8\beta,7).
\]
Mit \(y=q(t)/q_0(t)\) gilt \(x=\rho y\), und sämtliche Koordinaten sind Einheiten. Das Differential von \(F\) nach \(x_4\) im Chart \(x_0=1\) hat am Bildpunkt den Wert \(12+16\beta\ne0\). Die Koordinaten \(x_1,x_2,x_3,x_5\) sind daher étale lokale Koordinaten des Vierfaltigkeitspunktes.

## Transversalität und Hebung

Auf den beiden normierten Inzidenzflächen sind \((d,s)\) und \((d',t)\) lokale Parameter. Die Ableitung des achtstelligen Koeffizientenvektors der Kurve nach \(d\) ist an der Markierung \((8,8,1,6,13,7,16,13)\) modulo 17. Gleichsetzen der vier angegebenen normierten Bildkoordinaten, jeweils logarithmisch differenziert, liefert einen \(4\times4\)-Minor mit Determinante \(9\). Also haben die beiden lokal parametrisierten Bildzweige Rang zwei, und ihre Tangentialebenen spannen den vierdimensionalen Tangentialraum von \(X\) auf.

Als unabhängigen Test verwenden wir alle 18 Variablen in der Reihenfolge
\[
 (a,e,d,c,g,f,i,h,s,\quad a',e',d',c',g',f',i',h',t).
\]
Es gibt je sieben Gleichungen für die beiden Kegelschnitte. Sie werden bei \(s=0,\ldots,6\) ausgewertet; die sieben Quadrate modulo 17 sind verschieden. Hinzu kommen die vier Gleichungen \(q_j(s)q'_0(t)-\rho_j q'_j(t)q_0(s)=0\) für \(j=1,2,3,5\). Ihre vollständige Jacobi-Matrix hat Determinante \(9+12\beta\ne0\). Die ausgelassene Bildkoordinate ist in der betrachteten étalen Umgebung durch \(F\) eindeutig festgelegt. Das wurde auch an allen sechs Koordinaten eine Restklassenstufe höher kontrolliert. Vollständiges, ausgeführtes PARI-Zertifikat

Über dem unverzweigten quadratischen 17-adischen Ganzheitsring hebt Hensels Lemma die Lösung eindeutig. Der invertierbare Minor definiert einen nulldimensionalen étalen Ort bei festem \(\zeta\); der gehobene Punkt ist über einem Zahlkörper definiert. Modulo 289 gilt
\[
 \zeta=145+19\beta,\quad d=70+153\beta,\quad d'=70+136\beta,
 \quad s=73+24\beta,\quad t=73-24\beta .
\]
Insbesondere ist \(d-d'=17\beta\ne0\bmod289\). Die beiden gehobenen Kegelschnitte sind also als Punkte der Hilbert-Kurve verschieden. Da beide an derselben glatten Restklassenmarkierung beginnen, liegen sie auf demselben geometrischen Zweig wie die ursprüngliche Zahlkörpermarkierung. Man kann dies im glatten formalen Residuenrohr mit \(d\) als Parameter sehen: Nach jeder endlichen Erweiterung der Konstanten ist die vervollständigte ausgezeichnete Umgebung ein Potenzreihenring in einem Parameter. Jede endliche globale Zerlegung in geometrische Komponenten kann in dieser Umgebung nur eine davon enthalten. Die Wahl einer gemeinsamen Einbettung des resultierenden Zahlkörpers in \(\mathbf C\) liefert einen charakteristisch-null-Schnitt auf der markierten Komponente.

Der normierte Kurvenparameter ist zur Hilbert-Kurve an dieser Stelle étale, da die intrinsische Funktion \(d\) auf dem Normchart ein lokaler Parameter ist. Die volle Jacobi-Determinante bleibt eine Einheit. Der Punkt in der doppelten universellen Hilbert-Inzidenz hat somit Länge eins. Gleiche Bildkegelschnitte nach der Translation wären mit den beiden unabhängigen Fasertangenten und der vollen Transversalität unvereinbar. Der Frobenius der quadratischen Restklassenerweiterung vertauscht die beiden geordneten Daten und schickt \(\rho\) nach \(\rho^{-1}\). Das liefert keinen zweiten Zähler im selben Summanden.

## Beitrag zur gesuchten Projektornorm

Die universelle Inzidenz hat über \(Z\) generischen Grad eins. Der isolierte geordnete Punkt trägt zur verfeinerten Schnittrechnung für die beiden Abbildungen in \(X_{10}\) genau \(+1\) bei. Über seinem Bild können zusätzliche Urbilder oder andere lokale Zweige liegen. Auch weitere Schnittpunkte, Überschusskomponenten und Randbeiträge können zur ganzen algebraischen Schnittzahl gehören. Für \(D(Z)\) benötigt man weiterhin den Grad von \(Z\) und die gesamte Summe der Schnittzahlen aller \(1296\) Diagonaltranslaten nach Abzug des Hyperplanenanteils. Die Untergrenze 28 betrifft die \((d,a)\)-Bildkurve. Grad der Parameterkurve und weitere Schnittkonstruktion · Globaler Normtest
