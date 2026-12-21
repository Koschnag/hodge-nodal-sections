# R16 — Unabhängiger Schlussaudit des Ebenenausschlusses

Arbeitspräfix R15. Geprüft wurde die vollständige Notiz `r15_invariante_zyklen.md`, insbesondere Abschnitte 2–7. Es wird kein Neuheitsanspruch erhoben.

## Bestätigtes Ergebnis

Für **jedes** \(\psi\ne0\) enthält

\[
\sum_{i=0}^{5}x_i^6-6\psi\prod_{i=0}^{5}x_i=0
\quad\subset\mathbf P^5_\mathbf C
\]

keine linear eingebettete \(\mathbf P^2\). Glattheit wird für diesen Satz nicht benötigt. Bei \(\psi=0\) sind sämtliche geometrischen Ebenen die gepaarten Fermatebenen; ihre Zahl ist 3240. Der Beweis kontrolliert alle linearen Parametrisierungen, nicht nur einen Koordinatengraphen.

## Die kritischen Brücken

**1. Unabhängigkeit und Nullformen.** Für \(k\le7\) verschiedene Richtungen sind die sechsten Potenzen der betreffenden Linearformen unabhängig. Die in der Notiz gewählte generische zweidimensionale Restriktion ist gültig: Nach Wahl von \(v\) mit \(L_i(v)\ne0\) sind die Formen \(L_i(v)L_j-L_j(v)L_i\) nichtnull. Ein \(w\) außerhalb ihrer endlich vielen Kerne existiert und erzeugt verschiedene Vandermondeparameter. Insbesondere wird keine reelle Geometrie vorausgesetzt.

Ist eine der sechs Parametrisierungsformen null, so verbleiben höchstens fünf nichtnull Formen mit Summe ihrer sechsten Potenzen null. Nach Gruppierung proportionaler Formen muss jede Koeffizientensumme einzeln verschwinden. Dafür benötigt jede Gruppe mindestens zwei Formen, sodass höchstens zwei Richtungen verbleiben. Das widerspricht dem Rang drei einer Ebeneneinbettung. Der Nullformenfall ist somit sowohl für \(\psi=0\) als auch für \(\psi\ne0\) erledigt.

**2. Aktive Richtungen und Restriktion.** Bei \(\psi\ne0\) ist das Produkt aller sechs nichtnull Formen nichtnull. Daher kann die linke Seite nicht ausschließlich aus inaktiven Gruppen bestehen. Nach Restriktion auf eine aktive Gerade treten höchstens fünf andere aktive Richtungen auf. Ihre eingeschränkten binären Formen sind nichtnull und werden erneut nach Proportionalität gruppiert. Ein gewöhnlicher Doppelpunkt der aktiven Anordnung würde genau eine Gruppe mit genau einem nichtnull Summanden erzeugen, die nicht auslöschen kann.

Das Argument bleibt gültig, wenn zusätzliche inaktive Geraden durch diesen Punkt laufen: Sie liefern links keinen Summanden. Folglich ist der Doppelpunktbegriff richtig auf die **aktive** Anordnung bezogen. Zwei aktive Geraden sind damit ausgeschlossen; eine einzige aktive Richtung ist bereits eindimensional.

**3. Das Geradenlemma.** Bei mindestens drei aktiven Geraden ohne Doppelpunkte wäre ein nichtvollständiger \(m\)-facher Schnittpunkt \(P\) durch \(m\ge3\) Geraden möglich. Jede Gerade \(L\) außerhalb dieses Büschels trifft diese \(m\) Geraden in verschiedenen Punkten und benötigt an jedem eine weitere Nichtbüschelgerade. Eine solche weitere Gerade kann nur einen dieser Punkte abdecken. Daher wären mindestens \(2m+1\ge7\) Geraden nötig. Bei höchstens sechs ist das unmöglich. Alle aktiven Formen spannen also höchstens einen zweidimensionalen Raum auf.

**4. Rückschluss auf inaktive Faktoren.** Der verbleibende Schritt darf nicht übersprungen werden, weil die inaktiven Formen zunächst außerhalb dieses Zweiraums liegen könnten. Die UFD-Begründung der Notiz schließt sie korrekt ein: Ein nichtnull homogenes binäres Polynom zerfällt über \(\mathbf C\) in lineare Faktoren innerhalb desselben Zweiraums. Jeder Faktor des rechten Produktes muss zu diesen Faktoren proportional sein.

Es gibt außerdem einen noch kürzeren Kontrollbeweis: Ergänze eine Basis des aktiven Zweiraums durch eine dritte Variable \(z\). Links ist der \(z\)-Grad null. Der \(z\)-Grad des nichtnull Produktes rechts ist wegen der Integrität des Polynomrings die Summe der \(z\)-Grade aller Faktoren. Jeder Grad ist nichtnegativ; also ist jeder Faktor unabhängig von \(z\). Damit liegen auch alle inaktiven Formen im Zweiraum. Der Rang-drei-Widerspruch ist vollständig.

**5. Fermatklassifikation.** Bei \(\psi=0\) muss jede Richtungsgruppe mindestens zwei Elemente besitzen. Rang drei erfordert mindestens drei Gruppen. Sechs Formen erzwingen deshalb genau drei unabhängige Zweiergruppen. Ihre Skalare erfüllen paarweise \(c_i^6+c_j^6=0\). Das sind genau die angegebenen Fermatebenen. Die Proportionalitätsgruppen bestimmen die Paarung eindeutig; die Zählung \(15\cdot6^3=3240\) enthält daher keine Doppelzählung durch alternative Paarungen.

## Jet- und Familienaussage

Auch Abschnitte 6–7 sind bestätigt. Die fünf Fermatjets der holomorphen Vierform sind durch die nichtnull Monome \(M^j\), \(0\le j\le4\), gegeben. Ihre Hodgefiltrationsgrade unterscheiden sich; Projektion auf den jeweils niedrigsten auftretenden graduierten Quotienten beweist ihre Unabhängigkeit, ohne eine rationale Monombasis vorauszusetzen. Sie spannen den komplexifizierten invarianten Rang-fünf-Raum. Ein auf einer offenen Menge flacher Hodgevektor annihiliert nach holomorpher Fortsetzung alle fünf Jets und ist wegen der nichtentarteten Paarung null.

Auf einem nichtkonstanten glatten Kurvencover ist eine flache Flächenfamilie in der glatten Dworkfamilie eine flache Betti-Zyklussektion. Die in den Vorarbeiten geprüfte globale Zyklusklasse mit regulärem Gysin-Pullback gilt auch bei singulären Flächenfasern. Die primitive Gruppenmittelung verschwindet deshalb auf einer nichtleeren offenen Menge und durch Flachheit überall. Für eine dominante Hilbertkomponente ist die Reduktion auf eine normalisierte, durch den gegebenen Punkt verlaufende und die Basis dominierende Kurve zulässig.

Der eingeschränkte Quantor am Schluss der Notiz ist wesentlich und richtig: Kontrolliert wird die spezialisierte **Gesamtsumme mit Vielfachheiten**. Einzelne neu auftretende Flächenkomponenten können nichtnull invariante Projektionen besitzen, die sich in dieser Summe aufheben. Der Satz schließt solche isolierten Komponenten nicht aus.

## Reproduktion

Das vorhandene Programm wurde unabhängig unverändert ausgeführt:

```text
python r15_invariante_zyklen.py
Exitcode 0
all_exact_assertions_passed: true
geometric_fermat_planes: 3240
invariant_jets_rank: 5
known_R05_alpha_squared: 1/6
```

Die endlichen Tests sind Reproduktionskontrollen; die allgemeinen Aussagen folgen aus den ausgeschriebenen Argumenten. Es wurde keine logische Lücke gefunden. Der Ausschluss linearer Ebenen beweist weder das Fehlen anderer algebraischer Flächen noch die Nichtexistenz zusätzlicher rationaler Hodgeklassen.
