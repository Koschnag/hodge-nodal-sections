# R34 — Unabhängige Prüfung der Formstabilisator-Ausschlüsse

Geprüft wurden die getrennten Beweise für eine einzelne Transposition,
zwei Paare mit gerader fester Form, zwei Paare mit ungerader fester Form
sowie die Koeffizientenausschlüsse für Primordnungen drei und fünf.
Voraussetzungen sind Charakteristik null, zehn verschiedene Wurzeln,
Formspannrang drei, Potenzspannrang vier, eindeutige volle Fünfträgerrelation
und Zugehörigkeit des Produkts zum Potenzspann.

## Gerade feste Form bei zwei Paaren

Die Darstellung U, V±D, T±D mit T=dU+eV ist vollständig: Die ungeraden
Teile beider Paare sind proportional und nichtnull; mindestens ein gerader
Paarmittelwert ist vom festen U unabhängig, andernfalls wäre der Formspann
höchstens zweidimensional. Der allgemeine Ausdruck D²=aU²+bUV+cV² wird
beibehalten. Es wird kein unzulässiger PGL2-Lift einer Basisänderung in
span(x²,y²) verwendet.

Der Ausschluss b=0 ist korrekt: Das Produkt hat einen nichtverschwindenden
UV⁴-Koeffizienten (1-c)(e²-c), während der Vergleichsausdruck bei b=0 dort
verschwindet. Die Voraussetzung folgt exakt aus der Wurzeldisjunktheit.
Die nachfolgende Normierung U_neu=bU erhält alle geometrischen Bedingungen;
auch der frei definierte Produktkoeffizient delta wird dabei neu skaliert.

Die einzigartige volle Relation muss gerade sein, weil der Koeffizient von
U⁵ nichtnull ist. Die Vorzeichenreduktion e -> -e tauscht und skaliert nur
die zweite Paargruppe und ist zulässig. Zusammen mit beiden Konjugierten
von c=-1±2/sqrt(5) werden alle Fälle erfasst.

Eine separate Rechnung entwickelte P-delta A direkt, löste seine ersten
beiden Koeffizienten nach delta,a und berechnete die Resultanten der letzten
beiden. Alle zehn Fälle (zwei c-Werte, jeweils e=0,±1,±sqrt(5)c) wurden
ausgeführt. Die Resultanten sind die im Hauptbeweis angegebenen Werte oder
deren Konjugierte, jeweils nichtnull. Keine fehlende Ausnahme gefunden.

## Einzelne Transposition

Der Fall einer ungeraden festen Form scheitert bereits am ungeraden Anteil:
Die Potenzdifferenz des Paars könnte nur bei verschwindendem Paarmittelwert
proportional zu (xy)^5 sein. Dann wären die Paarformen proportional.

Drei verschiedene gerade feste Formgeraden lassen sich durch Basiswahl und
Formskalierung als U,V,U+V schreiben. Die Produktbedingung bestimmt das
Paarprodukt bis auf einen nichtnull Faktor als U²+UV+V². Die Normierung des
Paarmittelwerts deckt beide Charts ab: sein U-Koeffizient ist entweder nichtnull,
oder er ist ein nichtnull Vielfaches von V.

Eine separate Expansion der fünften Potenzsumme und Gröbnerrechnung bestätigt
im ersten Chart exakt das Ideal (c²-c, k²-4k). Die übrigbleibenden Paarsummen
verlieren jeweils einen der drei festen Koeffizienten. Damit ist der volle
Träger ausgeschlossen. Die direkten Bézout-Zertifikate im Hauptprogramm sind
zusätzlich verfügbar; der Ausschluss hängt nicht nur an dieser Gegenrechnung.

## Ungerade feste Form und ungerade Primordnungen

Die Normierung xy, x²±a xy+y², x²±b xy+c y² ist vollständig, wenn die feste
Form die beiden Fixpunkte der Parameterinvolution als Wurzeln besitzt.
Die Nichtnullbedingungen a,b,c folgen aus verschiedenen und disjunkten Formen.
Der Produktvergleich schließt c=±i aus; c=1 verletzt a!=0, c=-1 erzeugt eine
Vierträgerrelation. Keine zusätzliche Normierungslücke gefunden.

Bei Ordnung drei haben binäre Quadriken drei verschiedene Eigenlinien, von
denen nur xy quadratfrei ist; eine Permutation von fünf Formen der Ordnung
drei müsste mindestens zwei Formgeraden fixieren. Bei einer Fünferbahn sind
die fünf Fourierklassen der fünften Potenzen alle nichtnull, sofern die beiden
äußeren Koeffizienten der Ausgangsquadrik nichtnull sind. Diese Nichtnullbedingung
folgt aus der Wurzeldisjunktheit. Der Potenzrang ist damit fünf.

## Notwendiger Punkt beim Zusammenfügen

Die Wirkung auf fünf Formgeraden ist nicht ohne Beweis treu. Beispielsweise
kann eine Involution vier verschiedene gerade Formgeraden und xy einzeln
fixieren, obwohl ihr Gesamtspann dreidimensional ist. Unter den jetzigen
Fünfträgervoraussetzungen ist dies ausgeschlossen: Die einzigartige volle
Relation zwingt bei einer punktweisen Formfixierung alle fünften Potenzen
in dasselbe Eigenzeichen. Dann liegen alle Formen in einem einzigen
quadratischen Eigenraum, dessen Dimension höchstens zwei ist.

Für eine Primordnung größer als fünf ist die Permutation der fünf Formen
trivial; wiederum gibt es nur eine quadratfreie quadratische Eigenlinie,
was fünf verschiedenen Formen widerspricht. Diese Fälle müssen beim
Cauchy-Argument ausdrücklich berücksichtigt oder in einem Treuelemma
ausgeschlossen werden. Der Stabilisator selbst ist endlich, weil er die
zehn verschiedenen Wurzelpunkte permutiert und eine Möbiustransformation
durch ihre Wirkung auf drei Punkten bestimmt ist.

Mit dieser Ergänzung schließen die aufgeführten Fälle jeden nichttrivialen
Formstabilisator aus. Die Existenz des verbleibenden unsymmetrischen
Fünfträgerorts bleibt damit offen; aus dem Symmetrieausschluss allein folgt
weder seine Leere noch ein neuer Chow- oder Hodge-Nachweis.
