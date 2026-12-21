# R19: Literaturgeleitete Entscheidung — vorhandenen WZ-Beweis bis zur verschobenen Sextikreihe ausnutzen

## Ergebnis

Die gezielte Literaturkontrolle hat einen unmittelbar verwendbaren Beweis gefunden: **Die skalare Sextikformel der Zeile 11 ist bereits bewiesen.** Kam Cheong Au behandelt sie in Beispiel VII seiner WZ-Seeds-Arbeit; Guillera gibt eine besonders geeignete parametrisierte WZ-Familie an. Der Wechsel von der zunächst priorisierten positiven Zeile 12 zur negativen Zeile 11 war deshalb sachlich begründet.

Im R19-Lauf konnte aus dieser vorhandenen Familie die stärkere verschobene Entwicklung exakt hergeleitet werden. Die Rekurrenzen, Grenzübergänge und harmonischen Integralidentitäten sind in `r19_wz_analytik_audit.md` unabhängig geprüft; `r19_wz_zertifikat.py` enthält nachrechenbare rationale Zertifikate. Die vollständige fünfte Koeffizientenaussage benutzt zusätzlich Roots Polarisationsnorm. Die Anwendung auf eine markierte rationale Hodgeklasse verwendet die eigene exakte Barnes-Brücke. **Eine historische Neuheit dieses Zusammensetzens ist nicht festgestellt; eine algebraische Zykluskonstruktion folgt daraus noch nicht.**

Für die ursprünglich gesuchte positive Zeile 12 wurde in den überprüften Primärquellen kein exakter Beweis gefunden. Das ist ein Rechercheergebnis, kein Beweis, dass weltweit keiner existiert.

## 1. Was genau schon bewiesen war

Setze

\[
b_n=\frac{(1/6)_n(1/3)_n(1/2)_n(2/3)_n(5/6)_n}{(n!)^5}.
\]

Au beweist

\[
\sum_{n\ge0}b_n\left(-\frac{3^6}{4^6}\right)^n
(1930n^2+549n+45)=\frac{384}{\pi^2}.
\]

**Die Zahl lautet 1930.** Außerdem ist der Parameter negativ. Diese Identität ist weder die positive \(532\)-Formel noch bereits die ganze verschobene AG-Entwicklung.

Primärquelle: Kam Cheong Au, [*Wilf–Zeilberger seeds and non-trivial hypergeometric identities*, arXiv:2312.14051v4](https://arxiv.org/pdf/2312.14051v4), Beispiel VII, S. 17–18; Version 4 vom 10. Oktober 2024. Publiziert in *Journal of Symbolic Computation* 130 (2025), Artikel 102421, [DOI](https://doi.org/10.1016/j.jsc.2025.102421). Der Beweis verwendet den in §3 beschriebenen Seed2, eine Variante der ausgeglichenen \({}_3F_2\)-Summation, und teleskopiert zu einer klassischen \(1/\pi\)-Reihe bei \(-1/8\). Es wird keine vermutete Asai-Zerlegung vorausgesetzt.

Die für uns günstigere Darstellung steht bei Jesús Guillera, [*The WZ method and flawless WZ pairs*, arXiv:2503.00570](https://arxiv.org/pdf/2503.00570), §4.2, S. 5. [Veröffentlichung](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/abs/wz-method-and-flawless-wz-pairs/D40E5854281E2790561E409AD9F97ABF): *Bulletin of the Australian Mathematical Society* 113 (2026), 152–160. Seine Theoreme 1.1–1.2 erklären die WZ-Teleskopie; §4.2 gibt den konkreten Summanden und \(S(n,k)=768n^3/(k+3n)\) an. Der rationale Begleiter \(R(n,k)\) wird auf den [Autoren-Code](https://anamat.unizar.es/jguillera/Maple.html) ausgelagert. Wir haben ihn unabhängig rekonstruiert und exakt zertifiziert.

**Konsequenz:** Eine erneute numerische Suche nach dem Parameter \(-(3/4)^6\) oder ein eigener Beweis nur dieser Skalarsumme wäre vermeidbare Doppelarbeit gewesen. Der vorhandene WZ-Beweis ist die Ausgangsbasis, nicht das neue Resultat unserer Rechnung.

## 2. Die zusätzliche Aussage, die R19 tatsächlich benötigt

Mit \(A_t=\Gamma(6t+1)/\Gamma(t+1)^6\) lautet das Ziel für Zeile 11

\[
M_{11}(x)=\sum_{n\ge0}(-1)^n A_{n+x}8^{-6(n+x)}
\frac{1930(n+x)^2+549(n+x)+45}{384}
\]

und

\[
M_{11}(x)=\pi^{-2}-\frac56x^2+\frac{85}{24}\pi^2x^4+O(x^5).
\tag{1}
\]

Die Werte \((k,j)=(5/3,85)\) stehen schon bei Almkvist–Guillera, [*Ramanujan-like series for \(1/\pi^2\) and String Theory*](https://arxiv.org/pdf/1009.5202v3), §2, Gleichung (2), und Anhang 1. Das damalige numerische Auffinden dieser Werte ist daher keine neue Entdeckung.

Die Schwierigkeit ist, dass Guilleras Hilfsparameter \(k\) verschiedene Pochhammerparameter mit verschiedenen Geschwindigkeiten verschiebt. Ein bloßes Differenzieren nach \(k\) ist kein Beweis für die uniforme Verschiebung \(n\mapsto n+x\). Die erfolgreiche Rechnung verschiebt stattdessen den **Summationsindex innerhalb des exakt zertifizierten WZ-Paares**. Dann gilt

\[
\sum_nG(n+x,0)=\lim_{k\to\infty}\sum_nG(n+x,k)+\sum_{k\ge0}F(x,k),
\]

mit explizitem Randterm. Eine auf \(|x|\le1/16\) gültige geometrische Majorante erlaubt die nötigen Grenzübergänge und Taylorableitungen. Der Grenzterm ist eine bekannte verschobene klassische \(1/\pi\)-Reihe. Ihre kubische Korrektur hebt sich mit dem WZ-Randterm auf. Die Polarisationsnorm bestimmt danach den vierten Koeffizienten.

Der Audit enthält diese Beweiskette vollständig; numerisch geschätzte Basisrelationen oder eine angenommene Nullstelle kommen nicht vor. Die neue Anwendung ist dabei vom bekannten Skalarsatz und von der ungeklärten historischen Priorität der stärkeren Aussage zu unterscheiden.

## 3. Ältere Shift-Literatur: genau passende Formel, aber Quellenkritik erforderlich

Die passende klassische Shift-Identität steht in Guillera, [*More hypergeometric identities related to Ramanujan-type series*](https://arxiv.org/pdf/1104.1994v4), §2.1, Gleichung (18), S. 5. Sie beschreibt die Reihe mit \((1/2)_{n+x}^3\), Parameter \(-1/8\) und linearem Faktor \(6(n+x)+1\). Ihr Korrekturterm ist eine konvergente hypergeometrische Reihe bei \(1/2\), die sich ableiten und durch elementare Logarithmusintegrale auswerten lässt.

Es wäre falsch, den gesamten Artikel pauschal als Sammlung vollständig bewiesener weiterführender Shiftformeln zu behandeln: Spätere Abschnitte benennen numerische Wachstumsannahmen und unvollständige Beweise ausdrücklich. Wir benötigen genau §2.1 und haben dessen konkrete Formel zusätzlich durch eine rationale Kontiguitätsidentität und ein explizites Fourierwachstumsargument selbständig gesichert.

Auch im älteren [*Hypergeometric identities for 10 extended Ramanujan-type series*](https://arxiv.org/pdf/1104.0396), Identität 3, Gleichung (6), ist Vorsicht nötig. Die Einleitung kennzeichnet mehrere Grenzwerte als geraten. Das zugehörige gedruckte WZ-Paar auf S. 5 verliert außerdem den Faktor \((-1)^n\); der rationale Rekurrenzcheck zeigt den Fehler und die korrekte Ergänzung. Der R19-Beweis hängt nicht von diesem Druckfehler oder einer unbewiesenen Grenzwertbehauptung ab.

**Konsequenz:** Ein WZ-Paar, Periodizität und numerisch plausibles Wachstum sind verschiedene Beweisbestandteile. Jeden davon einzeln prüfen. Eine Autorenzuschreibung ersetzt keine Konvergenzkontrolle.

## 4. Einordnung neuerer Methoden und ihrer tatsächlichen Anwendbarkeit

| Primärquelle | Konkreter Umfang | Entscheidung für dieses Projekt |
|---|---|---|
| Au, [2312.14051v4](https://arxiv.org/pdf/2312.14051v4), Proposition 2.1 und Beispiel VII | Summation eines gegebenen WZ-Paares; exakter Skalarbeweis für unsere Zeile 11 | Unmittelbar verwenden; bereits erfolgreich bis zur verschobenen Reihe ausgebaut. |
| Guillera, [2503.00570](https://arxiv.org/pdf/2503.00570), §4.2 | Geeignete Hilfsparameterfamilie für dieselbe Sextikformel | Den konkreten Summanden verschieben; Hilfsparameterableitungen nicht mit Frobeniusableitungen verwechseln. |
| Au, [*q-analogues of Wilf-Zeilberger seeds and Ramanujan \(1/\pi^k\)-formulas*](https://arxiv.org/pdf/2403.04555) | Neue q-WZ-Seeds und konkrete bewiesene Formeln | Kein allgemeiner Automat, der jede positive Sextikformel beweist. Für Zeile 12 wurde daraus kein passendes Zertifikat identifiziert. |
| Au, [*Discovering hypergeometric series with harmonic numbers via Wilf-Zeilberger seeds*](https://arxiv.org/pdf/2602.08721) | Systematische Extraktion von Parameterkoeffizienten | Methodisch genau passend, sobald ein konkreter Seed passt. Eine Harmonikformel ohne vollständigen Parametervergleich genügt nicht. |
| Zudilin, [*Quadratic transformations and Guillera's formulae for \(1/\pi^2\)*](https://arxiv.org/pdf/math/0509465) | Bestimmte quadratische Transformationen bekannter Reihen | Keine in dieser Kontrolle nachgewiesene Transformation von Zeile 11 nach Zeile 12. Einen Spezialwert nicht allein wegen ähnlicher Ordnung übertragen. |
| Guillera, [*Bilateral Ramanujan-like series for \(1/\pi^k\) and their congruences*](https://arxiv.org/pdf/1908.05123) | Bilaterale Erweiterungen und zugehörige Spezialaussagen | Die dazugehörigen Konvergenz- und Fourierbedingungen werden im Perioden-Teil separat geprüft; sie ersetzen nicht automatisch die gesuchten rationalen Koeffizienten. |

Die einschlägigen aktuellen Arbeiten wurden über die [Autorenpublikationsliste von Au](https://sites.google.com/view/kc-au) sowie Guilleras [Publikationsliste](https://anamat.unizar.es/jguillera/publications.html) kontrolliert. Aus einem erfolglosen Volltexttreffer für die Zahl 532 wird kein Unmöglichkeitssatz abgeleitet.

## 5. Was beim ursprünglichen positiven Kandidaten offen bleibt

Für \(\psi=5/3\), also \(\lambda=10^{-6}\) und \(z=(3/5)^6\), lautet die Zielreihe

\[
M_{12}(x)=\sum_{n\ge0}A_{n+x}10^{-6(n+x)}
\frac4{375}\left(532(n+x)^2+126(n+x)+9\right).
\]

Die in R18 exakt bewiesene Barnes-Brücke reduziert die Hodgebedingung auf

\[
R(10^{-6})=\theta R(10^{-6})=0,
\qquad R=3G_4-19\pi^2G_2+56\pi^4G_0.
\]

Die stärkere ausreichende Reihe ist

\[
M_{12}(x)\stackrel?=\pi^{-2}-\frac43x^2+
\frac{20}3\pi^2x^4+O(x^5).
\]

Die [aktuelle Autoren-Seite](https://anamat.unizar.es/jguillera/samples.html), Abschnitt 2010, bezeichnet die gemeinsame Almkvist–Guillera-Formel weiterhin als vermutet. Die ältere Originalquelle ist AG, Gleichung (1). In den hier gezielt überprüften neueren WZ-Arbeiten wurde kein Beweis dieser konkreten Reihe gefunden. Auch der neue Beweis für Zeile 11 lässt sich nicht durch bloßen Austausch des Parameters übertragen: Seine rationalen Rekurrenzen hängen von \(z=-(3/4)^6\) ab.

Ein konkret nützlicher Restabbau ist jedoch möglich. Roots allgemeine Polarisationsrechnung liefert für \(U_{12}=P_{12}G\)

\[
U_{12}^tJU_{12}
=\frac{(2128/375)^2}{1-729/15625}=\frac{304}{9}.
\]

Sobald die **ersten vier** Koeffizienten
\(u_0=\pi^{-2},u_1=0,u_2=-4/3,u_3=0\)
bewiesen sind, erzwingt diese Norm

\[
\frac{184}{9}+\frac{2u_4}{\pi^2}=\frac{304}{9},
\qquad u_4=\frac{20}{3}\pi^2.
\]

Eine eigenständige vierte Parameterableitung muss daher nicht gesucht werden. Das spart eine besonders teure harmonische Auswertung.

Eine weitere überprüfte Grenze steht in `r19_analytischer_versuch.md`, §10: Für den Sextiksummanden \(T_n=b_nz^n\), \(z\ne0,1\), und ein nichtverschwindendes Polynom \(P\) vom Grad kleiner als fünf gibt es keinen rationalen eindimensionalen Teleskopierer
\(T_nP(n)=T_{n+1}r(n+1)-T_nr(n)\).
Der Beweis schließt zunächst alle endlichen Polketten von \(r\) aus; danach erzwingt die Rekurrenz \(n^5\mid r(n)\), was mit dem Grad von \(P\) unvereinbar ist. Dieser Ausschluss wurde unabhängig geprüft. Deshalb soll die nächste Suche direkt einen Hilfsparameter, eine nichttriviale Transformation oder eine geometrische Auswertung verwenden. Die erfolgreiche zweidimensionale WZ-Methode von Zeile 11 wird dadurch nicht ausgeschlossen.

## 6. Konkrete nächste Entscheidung

1. **Zeile 11 geometrisch bearbeiten.** Die analytische Hodgebedingung ist nach der zusammengeführten Beweiskontrolle kein nur numerischer Suchhinweis mehr. Gesucht wird nun eine algebraische Fläche oder eine algebraische Korrespondenz mit der angegebenen markierten Klasse. Ihre Algebraizität bleibt ein eigenständiges Ziel.
2. **Zeile 12 nur mit einem passenden exakten Zertifikat fortsetzen.** Ein neuer WZ-Kandidat muss den Parameter \((3/5)^6\), den Polynomfaktor \(532t^2+126t+9\) und die uniforme Verschiebung exakt reproduzieren. Vor einer langen Auswertung genügt der rationale Rekurrenzcheck; anschließend sind die ersten vier Shiftkoeffizienten zu schließen. Eine weitere hochpräzise Wiederholung der bekannten numerischen Nulltests ist dafür kein Ersatz.
3. **Nicht erneut untersuchen:** Wiederentdeckung der drei AG-/DPVZ-Parameter, Beweis nur der bereits bekannten Zeile-11-Skalarsumme, unkontrollierter Einsatz von Frobeniuslinearfaktoren, bloße Gleichheit von Hodgezahlen oder Hilbert-Grundkörpern als Ersatz für einen Betti-Vergleich.

R19 hat damit einen klaren, überprüfbaren Spezialfall weitergebracht. Der allgemeinen rationalen Hodge-Vermutung ist hierdurch weder ein Beweis noch ein Gegenbeispiel gegeben.
