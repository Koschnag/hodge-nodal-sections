# R37 — Exakte Rekonstruktion des aktuellen Eingabesystems

**Datum:** 5. Dezember 2026.
**Status:** Eingabeaudit und Vorbereitung des weiterhin offenen Komplements;
keine Elimination und keine Entscheidung seiner Nichtleere.

## 1. Recheneingabe und Rekonstruktion

Die Eingabe `inputs/r36_next_even_fixed_system.json` wurde bytegleich aus
`../../R36/next_even_fixed_system.json` übernommen:

- 27439 Bytes.

Das eigenständig ausführbare Programm `verify_even_fixed_input.py`
rekonstruiert aus

\[
g_0=x^2+ay^2,\quad g_{1,2}=x^2\pm bxy+y^2,\quad
g_3=x^2+cxy+dy^2,\quad g_4=x^2+exy+hy^2
\]

die elf Koeffizientenzeilen der fünf fünften Potenzen und des Produkts P.
Es importiert keinen früheren Generator. Es verwendet Polynomfaltungen,
Cramersche Determinanten und zusätzlich sämtliche vierzehn geränderten
Determinanten. Die zehn homogenen Resultanten werden aus ihrer geschlossenen
Koeffizientenformel neu erzeugt.

Mit dem Pivot J in den Zeilen und Spalten 0,1,2,3 ergibt sich

\[
\Delta=500bc(a-2b^2-1)(b^2-c^2-2d+2).
\]

Für die Cramerschen Zähler u der fünften Potenzspalte und v der Produktspalte
werden sämtliche elf Zeilen der Identitäten

\[
M(-u_0,-u_1,-u_2,-u_3,\Delta)^t=A,
\qquad
\Delta P-M(v_0,v_1,v_2,v_3,0)^t=R
\]

kontrolliert. A und R verschwinden in den vier Pivotzeilen identisch; ihre
übrigen sieben Zeilen sind jeweils genau die gespeicherten Gleichungen.
Auf deren Nullstellenmenge bei Δ≠0 sind somit die volle Potenzrelation und
die Produktdarstellung v/Δ nachgewiesen.

Die zwanzig ursprünglichen Nichtnullfaktoren sind genau Δ, die vier Zähler
uᵢ, die fünf Diskriminanten und die zehn homogenen Resultanten. Der Audit
vergleicht alle zwanzig in ihrer Reihenfolge als exakte Polynome.

## 2. Warum der Formenrang drei ohne eigenen Faktor folgt

Δ≠0 allein beweist hier nur die Unabhängigkeit der ersten vier
Potenzspalten. Zusammen mit den sieben Potenzgleichungen ergibt dies
Potenzrang vier. Der Formenrang drei bedarf des folgenden zusätzlichen
Arguments.

**Pencil-Lemma.** Über einem algebraisch abgeschlossenen Körper K der
Charakteristik null haben fünf verschiedene Formgeraden in einem
zweidimensionalen Raum binärer Quadriken linear unabhängige fünfte Potenzen.

**Beweis.** Sei U,V eine Basis dieses Raums. Der rationale Quotient U/V ist
nichtkonstant, also transzendent über K. Aus

\[
\sum_{k=0}^{5}\lambda_k U^{5-k}V^k=0
\]

folgt nach Division durch V⁵, dass ein Polynom über K in U/V verschwindet;
somit sind alle λₖ null. Die natürliche Abbildung vom fünften symmetrischen
Produkt des Pencilraums in K[x,y]₁₀ ist daher injektiv.

Wähle die Basis so, dass keine der fünf verschiedenen Formgeraden [V] ist.
Nach Formskalierungen lauten sie U+tᵢV mit fünf verschiedenen tᵢ. Die
Koeffizienten bei U⁵,U⁴V,…,UV⁴ ihrer fünften Potenzen bilden eine
Vandermondematrix, multipliziert mit den nichtnull Binomialkoeffizienten
\(\binom5k\), 0≤k≤4. Ihre Determinante ist nichtnull. Also sind die fünf
Potenzen unabhängig. □

Die zehn disjunkten Wurzeln garantieren fünf verschiedene Formgeraden.
Ein Formenrang eins ist deshalb unmöglich, ein Formenrang zwei widerspricht
nach dem Lemma dem Potenzrang vier. Da binäre Quadriken einen Raum der
Dimension drei bilden, ist der Formenrang genau drei. Der Eingabeaudit
behauptet diesen Schritt ausdrücklich nicht aus Δ allein.

## 3. Genau der vorbereitete nächste Test

`../prepare_next_test.py` führt zuerst denselben exakten Eingabeaudit aus.
Danach übernimmt es **unverändert alle vierzehn Gleichungen und alle zwanzig
ursprünglichen Faktoren** und fügt ausschließlich den Faktor c+e hinzu.
Ausgaben sind `../next_even_fixed_system.json` und
`../next_test_preparation_certificate.json`.

Die zusätzliche Einschränkung benutzt das gesonderte R37-Teillemma, das
e=−c ausschließt: die Symmetrieäste stehen in `h_equals_d_exclusion.md`,
der komplementäre Ast im getrennten Sekantenbeweis. Diese mathematische
Abhängigkeit wird durch das Vorbereitungsprogramm nicht als nochmals
maschinell bewiesen ausgegeben.

**Weiter offen:** die Saturation beziehungsweise Nichtleere des Komplements
c+e≠0 auf Δ≠0. Genau dieser Ort mit seinen nun 21 Nichtnullfaktoren ist der
nächste Test. Δ=0, andere Rangpatches, die nichtmonischen Randcharts der
letzten beiden Formen und die allgemeine Siebenparameteraufgabe bleiben
ebenfalls offen. Die alternative Pencilaufgabe des unabhängigen R36-A-Audits
wird nicht als aktueller nächster Test verwendet.

## 4. Reproduktion

Aus dem R37-Paketverzeichnis:

```bash
python agent_theory/verify_even_fixed_input.py
python prepare_next_test.py
```

Beide Programme benötigen nur Python und SymPy. Die tatsächlichen
Prüfergebnisse und die Zahl der erfolgreichen Einzelprüfungen stehen in
den von ihnen erzeugten JSON-Zertifikaten; eine Datei mit PASS wird erst
nach Abschluss aller Prüfungen geschrieben.
