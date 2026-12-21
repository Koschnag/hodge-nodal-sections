# R17 — Unabhängiger Audit der vier Koordinatenrichtungen

Geprüft wurden r17_spezielle_flaechen.md, insbesondere Abschnitte 2–8, und das zugehörige exakte Programm.

## Bestätigtes Ergebnis und Quantor

Für ψ≠0 ist der Schnitt Xψ∩L reduziert und irreduzibel, sofern L≅P³ die ausdrücklich angegebene Eigenschaft besitzt: Nach Wahl von vier unabhängigen Formen ist jede eingeschränkte Koordinate null oder proportional zu genau einer dieser vier Formen. Jede Richtung kommt vor.

Die Aussage umfasst sämtliche komplexen Proportionalitätsskalare und Nullkoordinaten innerhalb dieser Klasse. Sie ist keine Klassifikation beliebiger P³-Schnitte und schließt insbesondere nicht alle quadratischen Flächen auf Xψ aus. Die Einschränkung wird in der Notiz korrekt aufrechterhalten.

## 1. Vollständigkeit der Reduktion

Bei sechs nichtnull Koordinaten erzwingen vier Richtungen genau die Partitionen 2+2+1+1 und 3+1+1+1. Nach Skalierung der Singleton-Richtungen entstehen genau die beiden angegebenen Formen F22 und F31. In beiden Fällen ist der Mischkoeffizient C nichtnull, weil ψ und sämtliche sechs Skalare nichtnull sind. Die gruppierten Diagonalkoeffizienten dürfen dagegen durch Auslöschung null sein; diese Fälle werden später gesondert behandelt.

Bei Nullkoordinaten bleiben wegen Rang vier entweder vier oder fünf nichtnull Koordinaten. Im zweiten Fall kann nur die einzige Zweiergruppe auslöschen. Damit verbleiben mindestens drei nichtnull diagonale sechste Potenzen unabhängiger Variablen. Ein identisch verschwindender Schnitt ist ausgeschlossen.

## 2. Irreduzibilität aus endlicher Singularmenge

Das verwendete Kriterium ist korrekt: Haben zwei verschiedene positive-dimensionale Flächenfaktoren eines homogenen Polynoms in vier Variablen eine gemeinsame Nullmenge, so enthält diese mindestens eine projektive Kurve; dort verschwindet der Gradient des Produkts. Ein mehrfacher Faktor liefert sogar eine ganze singuläre Flächenkomponente. Daher impliziert eine endliche Singularmenge reduzierte Irreduzibilität.

Sind alle vier Diagonalkoeffizienten nichtnull, kann kein singulärer Punkt eine Nullkoordinate haben. Für jede andere Koordinate verschwindet dann der Mischterm ihrer partiellen Ableitung, sodass die diagonale Ableitung auch diese Koordinate zu null zwingt. Die Aussage verwendet nicht fälschlich das mögliche Nichtverschwinden der Ableitung nach der ursprünglichen Nullkoordinate.

Im Torus sind die mit den Koordinaten multiplizierten Gradientenbedingungen richtig. Nach t=1 geben sie q=6 und die angegebenen sechsten Potenzen. Höchstens 216 mögliche Punkte genügen für das Kriterium. Die anschließende Phasenzählung verschärft dies korrekt auf genau 36 Punkte, falls die jeweiligen Diskriminantengleichungen erfüllt sind.

## 3. Degenerierte Diagonalkoeffizienten

Bei A=0 in F22 ist das Polynom als Polynom in u über C[v,w,t] primitiv. Der Mischkoeffizient ist ein nichtnull Vielfaches von v²wt. Kein Faktor v,w,t teilt den konstanten Term Bv⁶+w⁶+t⁶, auch nicht bei B=0. Die rechte Seite der quadratischen Wurzelgleichung hat w-adische Bewertung −1; ihr Zählerrest Bv⁶+t⁶ ist für jeden festen komplexen Wert B ein nichtnull Polynom. Deshalb ist sie kein Quadrat im Funktionenkörper. Das Gauß-Lemma liefert die behauptete Irreduzibilität über dem Polynomring.

Der Fall B=0, A≠0 folgt durch Vertauschung. Der doppelt degenerierte Fall A=B=0 ist ausdrücklich erfasst. Seine singuläre Gerade widerspricht dem Irreduzibilitätsbeweis nicht, weil hier das Bewertungsargument und gerade nicht das Singularmengen-Kriterium eingesetzt wird.

Für F31 bei A=0 gilt dieselbe Argumentation mit einer kubischen Wurzel und v-adischer Bewertung −1. Ein reduzibles Polynom vom Grad drei über einem Körper besitzt einen linearen Faktor; deshalb genügt die Nichtkubus-Aussage. Die Primitivität ist durch die fehlenden Faktoren v,w,t ebenfalls gesichert.

Bei Nullkoordinaten hat die verbleibende diagonale Sextik entweder keine Singularität oder nur den Scheitelpunkt der fehlenden vierten Variablen. Auch dieser Randfall ist vom Singularmengen-Kriterium abgedeckt.

## 4. Singularitäten und geometrische Konsequenz

Die Phasenabbildungen (2,2,1) beziehungsweise (3,1,1) von μ₆³ nach μ₆ sind surjektiv; jede Faser hat 36 Elemente. Die logarithmischen Hessianmatrizen haben die angegebenen Determinanten 144q³ beziehungsweise 108q³. Da die kritischen Punkte im Torus liegen und q=6≠0 ist, sind dies gewöhnliche Doppelpunkte.

Das Beispiel x₁=x₀, x₃=2x₂ mit ψ³=65/16 erfüllt exakt die Diskriminantenbedingung, während ψ⁶=4225/256≠1 die Glattheit der ambientalen Dworkfaser sicherstellt. Der Schnitt bleibt irreduzibel.

Weil Xψ∩L eine irreduzible Fläche ist, kann eine darin enthaltene geschlossene irreduzible Fläche nur der ganze Schnitt sein. Damit sind echte Flächenkomponenten in dieser Klasse ausgeschlossen. Auf glattem Xψ besitzt der Schnitt zweier linearer Hyperflächen die Klasse h²; die primitive Projektion ist null. Singularitäten dieser Schnittfläche erzeugen ohne weitere Konstruktion keine zusätzlichen Flächenkomponenten oder neuen primitiven Klassen.

## Prüfstatus

Das vorhandene Programm wurde unverändert ausgeführt und endete mit Exitcode 0. Die symbolischen Gradienten-, Phasen-, Hesse-, Bewertungs- und Beispielkontrollen bestanden. Der allgemeine Irreduzibilitätsbeweis folgt aus den ausgeschriebenen Argumenten; eine endliche Faktorisierungsprobe wird nicht als Beweis für alle Koeffizienten ausgegeben.

**Ergebnis des Audits:** Keine logische Lücke gefunden. Der abgegrenzte Ansatz ist vollständig ausgeschlossen. Keine Aussage über beliebige P³-Lagen, keine vollständige Quadrikenklassifikation und kein neuer nichtnull invarianter Zyklus sind daraus abzuleiten.
