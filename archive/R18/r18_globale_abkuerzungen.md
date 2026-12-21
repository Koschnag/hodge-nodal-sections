# R18 — Geprüfte globale Abkürzungen und ihre Grenzen

Stand: 5. Dezember 2026. Diese Notiz ergänzt den Literaturabgleich. Sie hält verwendbare Aussagen und ausgeschlossene Übertragungen auseinander; sie behauptet keine neue Lösung der Hodge-Vermutung.

## 1. Neue Zilber–Pink-Sätze lösen unsere Nullperiodenpunkte nicht automatisch

Bruno Klingler und Salim Tayou, *The Zilber-Pink conjecture for varieties not defined over Qbar*, [Autorenfassung vom 31. März 2025](https://www2.mathematik.hu-berlin.de/~klingleb/papiers/ZP.pdf), formulieren drei präzise unterschiedliche Aussagen:

- Theorem 1.6 behandelt Hodge-generische Untervarietäten gemischter Shimuravarietäten, deren nichttriviale Quotientenbilder nicht über Qbar definiert sind.
- Theorem 1.11 behandelt geometrische Variationen unter einer zusätzlichen allgemeinen Absolutheitsannahme und der Bedingung, dass kein nichttrivialer Quotient der Periodenabbildung über Qbar faktorisiert.
- Theorem 1.12 reduziert die allgemeine geometrische Zilber–Pink-Vermutung auf über Qbar definierte Variationen. Das ist eine Äquivalenz, kein unbedingter Endlichkeitssatz für diesen verbleibenden Fall.

Unsere Dwork-Familie und ihre Gauß–Manin-Verbindung sind bereits über Q definiert. Der schwierige Ausgangsfall gehört daher gerade zu der arithmetischen Seite dieser Reduktion. Zudem fehlt eine holomorphe Shimura-Realisierung unserer tatsächlichen Variation; die abstrakte Isogenie Spin(3,2) ≅ Sp4 ersetzt sie nicht. Die Sätze können nicht allein wegen ihres Titels als Endlichkeit aller Hodgepunkte verwendet werden.

Die Dimensionen des früheren Audits bleiben maßgeblich. Der Periodenbereich des Rang-fünf-Blocks hat komplexe Dimension vier. Das Festhalten einer nichtnull rationalen mittleren Hodgeklasse mit positiver Norm lässt einen Unterbereich der Dimension zwei. Die Basis hat Dimension eins; ein besonderer Punkt hat Periodendimension null. Solche Punkte sind atypisch. Die geometrischen Zilber–Pink-Sätze für positive Periodendimension lassen diese Möglichkeit ausdrücklich bestehen. Siehe auch [Baldi–Klingler–Ullmo, Theorem 1.5 und §3](https://arxiv.org/pdf/2107.08838).

**Entscheidung:** Keine weitere Rechnung unter der Annahme starten, die bisherigen Zilber–Pink-Ergebnisse hätten unsere gesamte Punktmenge bereits als endlich bewiesen. Ein neuer verwendbarer Satz muss die Nullperiodendimension und seine arithmetischen Voraussetzungen ausdrücklich erfassen.

## 2. Abelsche Vierfalten: bewiesene Resultate mit fehlender Übertragung

Eyal Markman, [*Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds*](https://arxiv.org/abs/2502.03415), beweist Algebraizität von Weilklassen auf bestimmten abelschen Sechsfalten und erhält über Schoens Degenerationsargument die Hodge-Vermutung für abelsche Vierfalten. Die genaue Reichweite steht bereits im Abstract. Es handelt sich nicht um einen Satz für alle Vierfalten.

Die Dwork-Sextik ist keine abelsche Vierfalt: Eine glatte Hypersurface X ⊂ P5 dieser Dimension hat nach dem Lefschetz-Hyperflächensatz H1(X,Q)=0, während eine abelsche Vierfalt H1 vom Rang acht besitzt. Ein indirekter Transfer wäre nur mit einer passenden zusätzlichen geometrischen Konstruktion oder Korrespondenz möglich.

Patrikis konstruiert für den invarianten Dwork-Block tatsächlich wesentlich mehr als eine abstrakte Spin-Isogenie: [Theorem 1.4 und Example 3.5](https://arxiv.org/html/1407.1942v1) liefern nach Zahlkörper- und Koeffizientenerweiterung motivische Spin-Lifts in der dort verwendeten André-Kategorie; die formulierten Realisierungsvergleiche sind zunächst ℓ-adisch. Der konkrete Satz ist zu übernehmen, statt seine Existenz nochmals zu suchen. Er liefert jedoch keine algebraische Flächenklasse für jeden rationalen Hodgevektor unserer Vierfalt. André-motivierte Korrespondenzen dürfen nicht ohne weiteren Satz mit algebraischen Korrespondenzen gleichgesetzt werden.

## 3. Ein genauer Test gegen eine irreführende Profil-Abkürzung

Das Hodgeprofil (1,1,1,1,1) allein beweist weder einen abelschen Ursprung noch dessen Unmöglichkeit. Ein elementares Gegenbeispiel zur zweiten Schlussrichtung ist

\[
\operatorname{Sym}^4 H^1(E,\mathbf Q)
\]

für eine elliptische Kurve E. Ist H1_C = L^(1,0) ⊕ L^(0,1), besitzt die vierte symmetrische Potenz genau die fünf eindimensionalen Summanden der Typen

\[
(4,0),(3,1),(2,2),(1,3),(0,4).
\]

Sie hat dasselbe Hodgeprofil und liegt dennoch in der von abelschen Varietäten erzeugten Tannaka-Kategorie. Eine pauschale Nichtabelsch-Aussage ausschließlich aus diesen fünf Zahlen wird daher nicht verwendet, auch wenn eine ältere Quellenformulierung dies nahelegt. Für konkrete Dwork-Fasern muss der tatsächliche Strukturvergleich erfolgen.

Umgekehrt kann die gesamte Dwork-Variation auch nach endlicher Überdeckung nicht einfach die vierte symmetrische Potenz einer elliptischen Variation sein. Die zusammenhängende Monodromie einer polarisierten elliptischen Variation liegt in SL2, also hat ihr Bild unter Sym4 Dimension höchstens drei. Der Dwork-Block hat nach [Katz, Theorem 8.6](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf) zusammenhängenden Monodromieabschluss SO5 mit Dimension zehn. Eine endliche Überdeckung ändert die Zusammenhangskomponente dieses Abschlusses nicht. Die Dimensionen widersprechen einem solchen Familienisomorphismus.

**Reichweite:** Dies schließt diesen speziellen modularen Familienansatz aus, nicht sämtliche motivischen Konstruktionen und nicht mögliche besondere isomorphe Einzelfasern. Die vorhandene CY3-Spin-Struktur hat Gewicht drei; ein bloßer Tate-Twist macht ihr Profil nicht zum H1-Profil einer abelschen Fläche.

## 4. Bekannte Gegenbeweisidee und Variationslücke

Claire Voisin erläutert in ihrem [Gastbeitrag vom 12. September 2026](https://terrytao.wordpress.com/2026/09/12/the-status-of-the-hodge-conjecture/) ausdrücklich die mögliche Gegenbeweisrichtung über einen Hodge-Lokus, der nicht über einem Zahlkörper definiert ist. Unsere frühere Hilbert-/Chow-Überlegung zu einem bewiesen transzendenten isolierten Hodgeparameter ist also Teil eines bekannten Ansatzes.

Der Beitrag erläutert außerdem, warum Algebraizität einer Klasse auf einer Faser plus Fortbestehen ihres Hodgetyps die algebraischen Zyklen auf den anderen Fasern nicht automatisch liefert. Die variationale Hodge-Vermutung ist genau eine zusätzliche Frage. Semiregularität ist eine nützliche hinreichende Deformationsbedingung in geeigneten Fällen, keine frei verfügbare Eigenschaft beliebiger Zyklusvertreter.

**Entscheidung:** Kein Transportbeweis wird akzeptiert, der an dieser Stelle ohne Begründung einen algebraischen Vertreter mitdeformiert. Ebenso wird aus der Existenz einer algebraischen Korrespondenz als Hodgeklasse auf einem Produkt nicht bereits ihre Algebraizität gefolgert.

## 5. Arbeitsregeln für die nun konkreten Kandidaten

Die Literatur liefert drei spezielle hypergeometrische Parameter; die neue numerische Betti-Rechnung prüft dort beide Hodge-Nullbedingungen. Für jeden Kandidaten sind strikt getrennt zu dokumentieren:

1. Exakte Gleichung der glatten Faser und geometrische Betti-Markierung.
2. Numerischer Befund mit Präzision, Pfad und tatsächlich berechnetem Residuum.
3. Exakte Norm und eine daraus folgende quadratische Feldkonsistenz.
4. Ein noch fehlender exakter Beweis des Verschwindens beider Perioden.
5. Ein gesonderter algebraischer Zyklus oder Nichtalgebraizitätsnachweis.

Ein stabiler ganzzahliger Kandidat mit sehr kleinem Residuum ist ein sinnvoller Ausgangspunkt. Er wird durch zusätzliche Stellen, übereinstimmende Frobeniusfaktoren oder ein passendes Zahlkörperetikett nicht automatisch zu einem bewiesenen Hodgepunkt. Die publizierte Asai-Zerlegung ist in der verwendeten Quelle ausdrücklich eine Vermutung; die zugehörigen Errata müssen mitgelesen werden.
