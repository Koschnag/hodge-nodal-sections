# Abschließender Audit der vorbereiteten allgemeinen Siebenparameterkarte

## Ergebnis

**Der Generator und die gespeicherte Standardkarte sind konsistent.** Die sieben Parameter, die 120 Rangpatches, die vierzehn Schur-Gleichungen, beide Rekonstruktionen und sämtliche fünfzig Einträge der offenen Faktorenliste stimmen mit den angegebenen Definitionen überein. Unter den ursprünglichen geometrischen Voraussetzungen und der eindeutig bestimmten reinen Relation mit vollem Träger überdecken die 120 Patches die gesamte noch relevante allgemeine Fünfformenkonfiguration bis auf Koordinatenwechsel und individuelle Formskalierungen.

**Das System ist ausschließlich vorbereitet.** Dieser Audit berechnet keine Sättigung, behauptet weder Leerheit noch Existenz seiner geometrischen Lösungsmenge und liefert keinen zulässigen Punkt. Die gespeicherte Datei schreibt nur den Patch mit Zeilen \(0,1,2\) vollständig aus; die weiteren 119 Patches werden durch die angegebene Zeilenwahl und denselben Generator definiert.

Geprüfte unveränderte Eingaben:

|---|---|

## 1. Sieben Parameter und globale Normalisierung

Die Formen sind

\[
f_0=xy,\qquad f_1=(x-y)(x-\ell y),
\]
\[
f_2=x^2+b_2xy+d_2y^2,\quad
f_3=x^2+b_3xy+d_3y^2,\quad
f_4=x^2+b_4xy+d_4y^2.
\]

Damit gibt es genau sieben freie Parameter

\[
\ell,b_2,d_2,b_3,d_3,b_4,d_4.
\]

Die Normalisierung verliert unter zehn verschiedenen Nullstellen keine geometrische Konfiguration:

1. Ein projektiver Koordinatenwechsel bringt die beiden Nullstellen der ersten Form nach \(0,\infty\); nach Formskalierung ist sie \(xy\).
2. Die beiden Nullstellen der zweiten Form liegen wegen der Disjunktheit weder in \(0\) noch in \(\infty\). Eine diagonale Koordinatenskalierung bringt eine davon nach \(1\), die andere nach \(\ell\). Somit ist \(f_1=(x-y)(x-\ell y)\), mit \(\ell\ne0,1\).
3. Jede übrige Form hat wegen der Disjunktheit zu \(f_0\) sowohl einen nichtnulligen \(x^2\)- als auch einen nichtnulligen \(y^2\)-Koeffizienten. Ihr \(x^2\)-Koeffizient darf einzeln auf eins normiert werden; \(d_i\ne0\) wird ausdrücklich durch den jeweiligen Resultanten erfasst.

Invertierbare Koordinatenwechsel und nichtnullige individuelle Formskalierungen erhalten Potenzrang, vollen Relationsträger, Produktzugehörigkeit und die Zehnnullstellenbedingung. Die Normalisierung ist eine Aussage über algebraisch abgeschlossene Körper der Charakteristik null. Sie behauptet nicht, dass die Parameter einer über \(\mathbb Q\) gegebenen Konfiguration nach der Normalisierung sämtlich rational sein müssen.

## 2. Warum genau 120 Rangpatches genügen

Sei \(M\) die \(11\times5\)-Matrix der fünften Potenzen. Zeile \(j\) gehört zum Monom \(x^{10-j}y^j\). Die erste Spalte ist der Einheitsvektor \(e_5\).

Bei Potenzrang vier und einer eindeutigen reinen Relation \(r\) mit jedem \(r_i\ne0\) sind **je vier Spalten von \(M\) unabhängig**: Eine Abhängigkeit von nur vier Spalten wäre eine zweite Kernrelation mit einem verschwindenden Koeffizienten und könnte kein Vielfaches von \(r\) sein.

Insbesondere sind \(M_0,M_1,M_2,M_3\) unabhängig. Werden die drei Spalten \(M_1,M_2,M_3\) in den Quotienten nach \(\langle e_5\rangle\) projiziert, bleiben sie unabhängig. Konkret besitzt also die \(10\times3\)-Matrix nach Löschen von Zeile fünf Rang drei.

Daher ist mindestens einer ihrer

\[
\binom{10}{3}=120
\]

Dreizeilenminoren ungleich null. Die JSON-Datei führt genau alle Dreiermengen aus \(\{0,1,2,3,4,6,7,8,9,10\}\) auf, ohne Wiederholung oder ausgelassene Kombination.

Zusätzlich wurde exakt geprüft, dass alle 120 Minorpolynome als Polynome nicht identisch null sind: Bereits am Umgebungswert

\[
(\ell,b_2,d_2,b_3,d_3,b_4,d_4)=(2,3,5,7,11,13,17)
\]

sind sämtliche 120 Minoren von null verschieden. Ob eine bestimmte Rangkarte die eigentliche Zielmenge trifft, bleibt unentschieden.

## 3. Vierzehn notwendige und hinreichende Schur-Gleichungen

Fixiere eine Dreiermenge \(R\) ohne Zeile fünf. Setze

\[
C=(M_1,M_2,M_3),\quad J=C_R,\quad\delta=\det J,
\]
\[
u=\operatorname{adj}(J)(M_4)_R,
\qquad v=\operatorname{adj}(J)P_R,
\]

wobei \(P\) der Koeffizientenvektor von \(\prod_i f_i\) ist. Definiere die beiden Restvektoren

\[
A=\delta M_4-Cu,\qquad B=\delta P-Cv.
\]

In den drei Pivotzeilen verschwinden beide Vektoren identisch. Aus den übrigen zehn nichtzentralen Zeilen bleiben jeweils sieben übrig. Genau dort stehen die gespeicherten sieben Potenz- und sieben Produktgleichungen.

Auf \(\delta\ne0\) gelten folgende Äquivalenzen:

- Alle sieben Potenzgleichungen verschwinden genau dann, wenn \(A=A_5e_5\), also die rekonstruierte reine Relation
  \[
  r=(-A_5,-u_0,-u_1,-u_2,\delta)
  \]
  tatsächlich \(Mr=0\) erfüllt.
- Alle sieben Produktgleichungen verschwinden genau dann, wenn \(B=B_5e_5\), also
  \[
  \delta P=M(B_5,v_0,v_1,v_2,0)^\mathsf T.
  \]
  Die gespeicherten Produktgewichte sind deshalb die genannten Zähler dividiert durch \(\delta\).

Die zentrale Zeile fünf ist in beiden Rekonstruktionen identisch erfüllt. Die drei Pivotzeilen sind durch die Adjunktenidentität erfüllt. Damit sind sämtliche elf Koeffizientenzeilen berücksichtigt; eine weitere Gleichung wurde nicht stillschweigend fallengelassen.

Die umgekehrte Richtung ist ebenfalls vollständig: Bei \(\delta\ne0\) sind die ersten vier Potenzspalten unabhängig. Jede zulässige volle Potenzrelation bestimmt die rekonstruierte fünfte Spalte eindeutig. Jede Produktdarstellung lässt sich durch Addition eines Vielfachen der reinen Relation so verschieben, dass ihr letzter Koeffizient null ist; dies ist wegen \(r_4\ne0\) zulässig. Die verbleibende Darstellung wird durch die gleichen Pivotzeilen und die zentrale Zeile eindeutig rekonstruiert.

Die Hinlänglichkeit gilt zusammen mit den gespeicherten offenen Faktoren. Insbesondere macht \(\delta\ne0\) den Rang mindestens vier; die rekonstruierte Relation macht ihn höchstens vier. Der Rang ist damit genau vier und die Relation eindeutig.

## 4. Vollständigkeit der offenen Faktorenliste

Die Liste enthält fünfzig Einträge:

| Gruppe | Anzahl | Zweck |
|---|---:|---|
| Rekonstruierte Relationskoeffizienten | 5 | Voller Träger; der letzte Koeffizient ist zugleich \(\delta\). |
| Diskriminanten | 5 | Quadratfreiheit aller fünf Formen. |
| Homogene paarweise Resultanten | 10 | Keine gemeinsame Nullstelle zweier verschiedener Formen. |
| Neue R37-Dreiformeninvarianten | 30 | Ausschluss aller durch R37 verbotenen partiellen Involutionen. |

Es handelt sich um fünfzig Listeneinträge, nicht um fünfzig unabhängige oder irreduzible Bedingungen. Beispielsweise ist die Diskriminante von \(xy\) gleich eins. Produkte und Quadrate in einzelnen Einträgen sind für die zugehörigen Nichtnullbedingungen korrekt.

Die Bedingungen \(\ell\ne0,1\) und \(d_2d_3d_4\ne0\) sind bereits enthalten:

\[
\operatorname{Res}(f_0,f_1)=\ell,\qquad
\Delta(f_1)=(\ell-1)^2,\qquad
\operatorname{Res}(f_0,f_i)=d_i.
\]

Es fehlt auch keine zusätzliche Formenrang-drei-Bedingung. Unter paarweise verschiedenen Formlinien könnte ein Formenraum der Dimension höchstens zwei keine reine Abhängigkeit dieser fünf fünften Potenzen besitzen: Nach Wahl einer Basis dieses Formenraums würden die fünf verschiedenen projektiven Linearkombinationen unter der Veronese-Abbildung vom Grad fünf fünf unabhängige Potenzen liefern, wie unmittelbar durch eine Vandermonde-Matrix folgt. Die Substitution der beiden unabhängigen binären quadratischen Basisformen ist injektiv auf ihrem Polynomring. Der bereits erzwungene Potenzrang vier schließt Formenrang zwei somit aus; Formenrang eins wäre schon mit paarweiser Nichtproportionalität unvereinbar.

Für die Produktgewichte wird zu Recht keine separate Nichtnullbedingung verlangt: Das unmittelbare Ziel der Karte ist Produktzugehörigkeit zum Potenzspann. Die besondere Darstellung mit letztem Gewicht null ist eine bewusst gewählte eindeutige Darstellung und kein Verlust der Produktbedingung.

## 5. Die dreißig R37-Invarianten und ihre notwendige Nichtnullheit

Für \(f_i=A_ix^2+B_ixy+C_iy^2\) seien

\[
\Delta_i=B_i^2-4A_iC_i,\qquad
D_{ij}=B_iB_j-2(A_iC_j+A_jC_i).
\]

Der Generator verwendet genau

\[
I_{i;jk}=D_{ij}^2\Delta_k-D_{ik}^2\Delta_j
\]

für jedes \(i\in\{0,\ldots,4\}\) und jedes ungeordnete Paar \(\{j,k\}\) aus den vier übrigen Indizes. Das ergibt \(5\binom42=30\) Einträge. Alle gespeicherten Ausdrücke wurden unabhängig mit dieser Formel verglichen.

Die Normierung der Polarform stimmt mit den gespeicherten Resultanten überein:

\[
4\operatorname{Res}(f_i,f_j)=D_{ij}^2-\Delta_i\Delta_j.
\]

Die Nullbedingung von \(I\) ist invariant unter individuellen Formskalierungen und gemeinsamen invertierbaren Koordinatenwechseln: Die Multiplikatoren sind \(\lambda_i^2\lambda_j^2\lambda_k^2\) beziehungsweise \(\det(T)^6\), jeweils von null verschieden.

Das algebraische Lemma in `agent_parity/invariant_obstruction.md` konstruiert aus \(I_{i;jk}=0\), Quadratfreiheit und disjunkten Wurzelpaaren eine nichttriviale Involution, die \(f_i\) gerade fixiert und \(f_j,f_k\) vertauscht. Ihr Ausschluss folgt aus dem abgeschlossenen monischen R37-Beweis **einschließlich** seiner Pivotgrenzen sowie der vollständig behandelten nichtmonischen Randkarte in `root_boundary/nonmonic_even_fixed_audit.md`. Die alleinige Aussage über den ursprünglichen monischen offenen Pivot wäre hierfür nicht ausreichend gewesen.

Diese vollständigen Randabschlüsse liegen jetzt vor. Daher entfernt die zusätzliche Forderung \(I_{i;jk}\ne0\) keinen unter den Originalhypothesen zulässigen Punkt. Sie ist eine neue notwendige offene Einschränkung; ihre Nichtnullheit stellt für sich allein keinen Existenzbeweis dar.

## 6. Tatsächlicher Verifikationslauf

Der unabhängige Prüfer

```bash
python3 agent_audit/verify_general_next_source.py
```

liest die Eingaben ausschließlich. Anschließend prüft er:

- sämtliche vierzehn gespeicherten Restpolynome;
- beide vollständigen Rekonstruktionen in allen elf Zeilen;
- die fünf Relationskoeffizienten, fünf Diskriminanten, zehn Sylvester-Resultanten und dreißig Invarianten;
- die vollständige Liste aller 120 Dreizeilenmengen;
- den oben beschriebenen ausschließlich ambienten Nichtnullzeugen für alle 120 Minorpolynome;
- die unveränderten Eingabebytes und ihre Hashes.

Der Lauf war erfolgreich. Protokoll und strukturierter Prüfstatus stehen in `agent_audit/verify_general_next_source.log` und `agent_audit/general_next_source_verification.json`.

## 7. Präzise nächste Aufgabe

Als nächster Rechenschritt kann das Ideal der vierzehn Gleichungen des ausgewählten Patches durch das Produkt der angegebenen offenen Faktoren saturiert werden. Ein Leerheitsnachweis für diesen Patch entscheidet die übrigen Patches noch nicht; erforderlich sind anschließend deren Abdeckung oder eine exakt bewiesene Reduktion zwischen den Rangkarten. Ein gefundenes Beispiel muss sämtliche offenen Faktoren und die ursprünglichen Potenz- und Produktidentitäten erfüllen.

**Unveränderter Status nach diesem Audit: vorbereitet und korrekt rekonstruiert, nicht gelöst.** Auch eine künftige zulässige Formkonfiguration würde die nachgelagerten Chow-, Galois- oder allgemeinen Hodge-Fragen nicht automatisch erledigen.
