# R37 — Ausschluss der Symmetrieäste h = d und c = e = 0

**Datum:** 5. Dezember 2026.
**Status:** vollständige Anwendung eines bereits bewiesenen Protokollresultats; kein neuer allgemeiner Symmetriesatz und kein Hodge-Lösungskandidat.

## 1. Genaue Aussage

Sei K algebraisch abgeschlossen von Charakteristik null. Betrachte

\[
\begin{aligned}
g_0&=x^2+ay^2,\\
g_1&=x^2+bxy+y^2,&g_2&=x^2-bxy+y^2,\\
g_3&=x^2+cxy+dy^2,&g_4&=x^2-cxy+hy^2.
\end{aligned}
\]

Es gibt keine solche Konfiguration mit **h=d oder c=0**, die gleichzeitig
folgende Bedingungen erfüllt:

1. Insgesamt zehn verschiedene projektive Nullstellen der fünf Quadriken.
2. Der Formenraum span(g₀,…,g₄) hat Dimension drei.
3. V = span(g₀⁵,…,g₄⁵) hat Dimension vier.
4. Die deshalb eindeutige Potenzrelation hat fünf nichtnull Koeffizienten.
5. P = g₀g₁g₂g₃g₄ liegt in V.

Insbesondere ist dieser Ast auf dem aktuellen R37-Patch

\[
\Delta=500bc(a-2b^2-1)(b^2-c^2-2d+2)\ne0
\]

leer. Beide Aussagen benötigen selbst keine Pivotbedingung; insbesondere
wird der im Pivot ausgesparte Rand c=0 mit erfasst.

## 2. Tatsächlich gelesener früherer Satz und seine Voraussetzungen

Der ausgeschriebene R34-M-Bericht wurde aus
`hodge_runtime/hodge_r34_read_from_v20.md` gelesen. Sein Hauptsatz lautet:

> Unter genau den fünf Voraussetzungen aus §1 ist die Gruppe aller
> PGL₂-Transformationen, welche die fünf Formgeraden permutieren, trivial.

Gemeint ist ausdrücklich die Erhaltung der Partition der zehn Wurzeln in
fünf Paare. Die Aussage über eine beliebige Symmetrie der unpartitionierten
Zehnermenge wäre stärker und wird hier nicht verwendet. R34 §3.4 behandelt
genau die Doppeltransposition mit gerader fixer Form. R34 §3.2 behandelt
die einzelne Transposition und dabei ausdrücklich den Fall dreier gerader
fixierter Formen. Der abschließende allgemeine Gruppensatz ist für die
beiden vorliegenden Anwendungen gar nicht nötig.
Siehe auch R35 und für die Ergänzung c=0 den Abschnitt 3.2 in R34.

Dies ist eine Anwendung des bekannten Protokollresultats, keine erneute
Verifikation sämtlicher historischer R34-Zertifikate. Der Abhängigkeitsstatus
bleibt damit ausdrücklich sichtbar.

## 3. Vollständige Anwendungen

Setze

\[
T:[x:y]\longmapsto[-x:y].
\]

Die Matrix diag(−1,1) ist in Charakteristik null nicht skalar. Also ist T
ein nichttriviales Element der Ordnung zwei in PGL₂(K).

### 3.1 Der Ast h=d

Für h=d liefert direkte Substitution die fünf exakten Identitäten

\[
T^*g_0=g_0,\qquad
T^*g_1=g_2,\quad T^*g_2=g_1,\qquad
T^*g_3=g_4,\quad T^*g_4=g_3.
\]

Somit permutiert T die fünf Formgeraden mit Zyklentyp (1 2)(3 4), bei
fixierter Gerade [g₀]. Insbesondere erhält es jedes der beiden vertauschten
Wurzelpaare als Paar und damit die gesamte Wurzelpaarpartition. Alle fünf
Voraussetzungen des R34-Ausschlusses sind die Voraussetzungen aus §1.
Der nichttriviale Stabilisator T widerspricht diesem Ausschluss. □

### 3.2 Der Rand c=e=0, einschließlich h≠d

Ist c=0, so gilt wegen des durchgehend vorausgesetzten e=−c auch e=0.
Jetzt lauten die letzten beiden Formen

\[
g_3=x^2+dy^2,\qquad g_4=x^2+hy^2.
\]

Die genaue Wirkung von T ist

\[
T^*g_0=g_0,\qquad T^*g_3=g_3,\qquad T^*g_4=g_4,
\qquad T^*g_1=g_2,\quad T^*g_2=g_1.
\]

Die Zehn-Wurzel-Bedingung erzwingt b≠0, also sind g₁ und g₂ verschieden.
Sie erzwingt außerdem die Verschiedenheit der drei festen Formgeraden.
Für h=d wäre bereits g₃=g₄ und somit die Wurzelbedingung verletzt; für
h≠d liegt exakt der Zyklentyp einer einzelnen Transposition mit drei
geraden festen Formen vor. R34 §3.2 schließt diesen Fall unter denselben
fünf Voraussetzungen aus. Somit ist auch der gesamte Rand c=e=0
ausgeschlossen, ohne eine Division durch c und ohne eine Pivotannahme. □

## 4. Fallabdeckung und Grenzen

- Die beiden Anwendungen erfassen alle Parameter im Teilast e=−c mit h=d oder c=0, soweit die fünf ursprünglichen Voraussetzungen erfüllt sind. Insbesondere gibt es keine Ausnahmen bei a=1, d=1 oder beim Verschwinden eines Pivotfaktors.
- Die Zehn-Wurzel-Bedingung erzwingt stets b≠0. Im Ast h=d erzwingt sie auch c≠0; im gesonderten Rand c=0 erzwingt sie dagegen h≠d. Die Involution T ist unabhängig davon nichttrivial.
- Es werden weder tatsächliche Dwork-Koordinatengewichte noch ein monomialer Stabilisator einer gewichteten Einbettung rekonstruiert. Die Formgeradenwirkung genügt genau für den zitierten Satz.
- Für den komplementären Teilast c≠0,h≠d liefert diese Notiz allein keinen Ausschluss. Seine Behandlung erfolgt durch den getrennten neuen Sekantenbeweis des R37-Gesamtberichts.
- Die notwendige algebraische Voraussetzungenkette benutzt keine Hodge-, Chow- oder Galois-Algebraizitätsaussage.

## 5. Tatsächlich ausgeführte Prüfung

Der R34-Satz, seine Voraussetzungen sowie sein einschlägiger gerader
Doppeltranspositionsfall und sein Eintranspositionsfall wurden im
ausgeschriebenen Bericht gelesen; letzterer zusätzlich im aktuellen lokalen
Abzug von Version 22. Die Transformationsidentitäten beider Fälle wurden
direkt symbolisch durch die Substitution x↦−x geprüft; sie sind oben
vollständig ausgeschrieben. Keine
große Elimination, kein endlicher Suchlauf und keine neue historische
Zertifikatsausführung wurden für diese beiden Teiläste vorgenommen.

Die vollständige Behandlung von e=−c setzt zusätzlich den getrennten
Sekantenbeweis für c≠0,h≠d ein. Die vorliegende Notiz liefert genau die
beiden Symmetrieäste und hält die historische Abhängigkeit von R34 sichtbar.
