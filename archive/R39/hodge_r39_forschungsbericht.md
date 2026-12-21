# R39 — Dreifache Gleichheit des gemischten Koeffizienten ist im vollen Fünfträger unmöglich

**Datum:** 6. Dezember 2026. **Forschungsmodus:** exakter, abgeschlossener Teilfall der in R38 offenen Siebenparameter-Sättigung, kein Abschluss des Gesamtsystems. **Literatur:** Bruce Reznick, *Linearly dependent powers of binary quadratic forms* (2019), arXiv:1903.11569, allgemeiner Rahmen und Äquivalenzbegriff; Anca Mustaţă, *Singular plane sections and the conics in the Fermat quintic threefold* (2022), arXiv:2111.01588, geometrischer Kontext. Keiner dieser Sätze wird hier ohne Voraussetzung als Blackbox verwendet. Neuheit gegenüber der gesamten Literatur nicht behauptet.

## A. Exakter Satz (charakteristisch null)

Sei K ein Körper der Charakteristik null und seien fünf binäre Quadriken

\[
 f_0=xy,\qquad f_i=x^2+b_i xy+d_i y^2,\ i=1,2,3,4,
\]

gegeben. Alle vier letzteren seien paarweise verschieden (aufgrund des monischen x²-Koeffizienten äquivalent zu nicht proportional). Falls wenigstens **drei** der vier Zahlen b_i gleich sind, so sind die **fünf Polynome** f_0^5,...,f_4^5 **linear unabhängig** über K.

Damit ist das Teilideal des offenen R38-Systems unter den vier dreifachen Gleichheitsbedingungen der b_i leer, bereits **ohne** Verwendung der Produktbedingung, der Discriminanten, der zehn Wurzelresultanten, der 30 R37-Invarianten oder der übrigen Rangannahmen. Ein reiner Fünfträger ist in diesem Teilfall unmöglich.

## B. Vollständiger Beweis

Nach Permutation der vier monischen Formen sei b_2=b_3=b_4=b und b_1=\beta. Die zugehörigen d_2,d_3,d_4 sind wegen paarweiser Verschiedenheit auch paarweise verschieden. Für \(q_{v,d}=x^2+vxy+dy^2\) lauten die Koeffizienten der fünften Potenz in den Zeilen \(x^{10-j}y^j\), \(j=0,1,2,4\):

\[
 1,\quad5v,\quad 10v^2+5d,\quad5v^4+30v^2d+10d^2.
\]

Die exakt durch elementare Spaltenoperationen auswertbare Determinante der vier Spalten \(q_{\beta,d_1}^5,q_{b,d_2}^5,q_{b,d_3}^5,q_{b,d_4}^5\) auf diesen Zeilen beträgt

\[
 -250(b-\beta)(d_2-d_3)(d_2-d_4)(d_3-d_4).\tag{1}
\]

**Fall 1: \(b\ne\beta\).** Die Determinante (1) ist nichtnull. Daher sind die vier Spalten auf vier Zeilen unabhängig. In genau diesen vier Zeilen verschwindet \((xy)^5=x^5y^5\). Jede lineare Relation der fünf Potenzen hat folglich vier verschwindende Koeffizienten; der fünfte verschwindet dann ebenfalls. Dies beweist lineare Unabhängigkeit.

**Fall 2: \(b=\beta\).** Dann sind alle vier monischen Formen \(q_{b,d_i}=U+d_iV\), wobei \(U=x^2+bxy\) und \(V=y^2\), mit vier paarweise verschiedenen \(d_i\). Ihre fünften Potenzen sind linear unabhängig: Die vier Koeffizienten von \(U^5,U^4V,U^3V^2,U^2V^3\) liefern die Vandermonde-Determinante

\[
500\prod_{1\le i<j\le4}(d_i-d_j)\ne0.
\]

Eine Relation mit \((xy)^5\) würde für ein Polynom \(H(T)\in K[T]\) vom Grad höchstens fünf die Identität

\[
 (xy)^5=\sum_{i=1}^{4}a_i(U+d_iV)^5\quad\Longrightarrow\quad t^5=H(t^2+bt)
\]

nach Einsetzen \(y=1,x=t\) ergeben. Das rechte Polynom hat, wenn H nicht konstant ist, einen **geraden** Grad \(2\deg H\); für konstantes H hat es Grad null. Es kann somit nicht \(t^5\) sein. Auch in Fall 2 sind alle fünf Potenzen unabhängig. QED.

Die Argumentation lässt weder Quotienten durch einen möglichen Pivot noch numerische Approximationen zu; sie gilt über jedem Körper der Charakteristik null.

## C. Übertragung auf die tatsächlich gespeicherte R38-Karte

Dort sind die vier monischen Formen \(f_1=(x-y)(x-\ell y)\), \(f_i=x^2+b_i xy+d_i y^2\) für i=2,3,4. Also ist \(b_1=-(1+\ell)\). Die vier Triple-Diagonalen unter \(\{b_1,b_2,b_3,b_4\}\) sind jetzt **beweisbar leer** auf der Potenzrelationsvarietät, sofern die ursprünglichen Formlinien paarweise verschieden sind.

Dies sind **vier Kodimension-zwei-Orte**, kein einzelner Hyperflächenfaktor: Man darf NICHT die paarweisen Unterschiede sämtlich als Nichtnullfaktoren zum bisherigen S50 multiplizieren. Solch eine Sättigung würde zulässige Fälle mit genau zwei gleichen b_i unberechtigt löschen. Zulässig sind separate Fallaufspaltung, idealtheoretische Fallrelation oder die entsprechende offene Überdeckung.

Die vorliegende Aussage beweist **nicht** \(I_7:S_{50}^{\infty}=(1)\). Es bleiben Konfigurationen ohne dreifache Gleichheit der gemischten Koeffizienten und insbesondere der allgemeine siebenparametrige Existenztest offen.

## D. Eigenständige Differenz zur R37-Involutionsprüfung

Im R38-Standardchart sei

\[
 (\ell,b_2,d_2,b_3,d_3,b_4,d_4)=(2,1,1,1,2,1,3).
\]

Die vier monischen Quadriken haben die gemischten Koeffizienten \((-3,1,1,1)\). Die Originalformen besitzen zehn verschiedene projektive Wurzeln und alle bisher aufgestellten geometrischen offenen Faktoren sind nichtnull: **Pivot 100, fünf Diskriminanten, zehn homogene Resultanten und alle 30 R37-Involutionsinvarianten.** Die fünften Potenzen sind aber von Rang 5; die exakte 4×4-Determinante (1) hat Wert 2000. Daher ist das neue Hindernis nicht durch bloßes Vorliegen dieser 46 Nichtnulltests erklärt. Selbstverständlich erfüllt der Beispielpunkt gerade **nicht** die gesuchte fünfte-Potenz-Relation; er ist ein Zeuge für die eigenständige Stärke des zusätzlichen Ausschlusslemmas, kein Konikfund.

## E. Ausgeführte Prüfungen und Grenzen

`r39_triple_coefficient_check.py` wurde unter Python mit SymPy ausschließlich exakt ausgeführt. Es prüft symbolisch die Identität (1), die Vandermonde-Determinante und numerisch **exakt rational** den obigen Gegenvergleich anhand der **unverändert aus R38 übernommenen** JSON-Polynome. Ausgabe `r39_exact_results.json`; sämtliche Assertions bestanden. Der zweite Fall wurde unabhängig mittels Gradargument geführt; kein CAS-Befehl ersetzt seinen Beweis. Keine formale Lean-/Coq-Verifikation, keine externe Begutachtung, keine Behauptung wissenschaftlicher Priorität. Der R38-Jet-/Wronskiansatz und frühere Chow-Herkunftssätze wurden nicht erneut bewiesen.

## F. Nächste konkrete Beweispflicht

Für eine Leere ist eine vollständige rationale Zertifikatskette nötig; alternativ wäre eine exakt rekonstruierte zulässige Charakteristik-null-Lösung nachzuweisen. Wegen der Kodimension-zwei-Ausschlüsse weder ein einfaches Produkt weiterer Nichtnullfaktoren als Ersatz verwenden noch einen kleinen endlichen Test als globalen Beweis melden. Die allgemeine Hodge-Vermutung bleibt offen.
