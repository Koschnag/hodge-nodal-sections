# R37-M — Ein abgeschlossener Teilast des neuen Sechsparameteransatzes

**Forschungsdatum** 5. Dezember 2026

**Ergebnis:** Im unten ausgeschriebenen monischen Sechsparameteransatz ist der gesamte Teilast \(e=-c\) unter den ursprünglichen Wurzel-, Rang-, Träger- und Produktbedingungen ausgeschlossen. Der neue Beweisteil benötigt keine Pivotbedingung. Die übrigen Teilfälle werden durch die ausdrücklich benannten, bereits bewiesenen R34-Symmetriesätze abgeschlossen.

Der allgemeine Sechsparameterort ist damit nicht entschieden. Dies ist ein konkreter algebraischer Teilbefund im laufenden Programm und weder ein Beweis noch ein Gegenbeispiel zur allgemeinen rationalen Hodge-Vermutung.

## 2. Genaue Aussage

Sei \(K\) ein algebraisch abgeschlossener Körper der Charakteristik null. Betrachte

\[
\begin{aligned}
 g_0&=x^2+ay^2,\\
 g_1&=x^2+bxy+y^2,&g_2&=x^2-bxy+y^2,\\
 g_3&=x^2+cxy+dy^2,&g_4&=x^2+exy+hy^2.
\end{aligned}
\]

Setze \(V=\operatorname{span}_K(g_0^5,\ldots,g_4^5)\) und \(P=\prod_{i=0}^4g_i\). Es gelten die ursprünglichen fünf Voraussetzungen:

1. Insgesamt zehn verschiedene projektive Nullstellen der fünf Quadriken.
2. Der Formenraum \(\operatorname{span}(g_0,\ldots,g_4)\) hat Dimension drei.
3. \(\dim V=4\).
4. Die eindeutige Potenzrelation \(\sum r_i g_i^5=0\) hat \(r_i\ne0\) für jedes \(i\).
5. \(P\in V\).

**Satz R37.** Unter diesen Voraussetzungen gilt zwingend

\[
 \boxed{c+e\ne0.}
\]

Der Satz gilt innerhalb der ausgeschriebenen monischen Formgestalt unabhängig davon, ob

\[
 \Delta_6=500bc(a-2b^2-1)(b^2-c^2-2d+2)
\]

verschwindet. Für die Vollständigkeit des gesamten Sechsparameteransatzes wird keine Behauptung erhoben. Insbesondere macht die Zehn-Wurzel-Bedingung bei dieser Wahl von \(g_0\) die Monizität der beiden letzten Formen nicht automatisch zulässig; deren Koeffizientenränder bleiben außerhalb der Aussage.

## 3. Bereits bewiesene Symmetriefälle: sichtbare Abhängigkeiten

Zum Widerspruch sei \(e=-c\). Aus der ersten Voraussetzung folgen \(a\ne0\) und \(b\ne0\): Andernfalls hätte \(g_0\) eine doppelte Nullstelle beziehungsweise wären \(g_1=g_2\).

R34 hat unter genau den fünf Voraussetzungen aus Abschnitt 2 bewiesen, dass eine nichttriviale projektive Forminvolution unmöglich ist. Die hier benötigten Fälle sind in der tatsächlich gelesenen kanonischen Version 22 vollständig enthalten:

- **R34 §3.2:** eine Transposition mit drei geraden festen Formen.
- **R34 §3.4:** zwei Transpositionen mit einer geraden festen Form.

Diese sind elementare Resultate über binäre Formen und Produktzugehörigkeit. Für ihre Anwendung werden weder Hodge- noch Chow- oder Galois-Algebraizitätsaussagen vorausgesetzt. Die früheren Zertifikate werden hier als bereits bewiesener Protokollbestand verwendet; ihre vollständige erneute Ausführung wird nicht behauptet.

Setze \(T:[x:y]\mapsto[-x:y]\). Die Matrix \(\operatorname{diag}(-1,1)\) ist in Charakteristik null nicht skalar, also ist \(T\) eine nichttriviale projektive Involution.

**Falls \(c=e=0\):** \(T\) fixiert \(g_0,g_3,g_4\) und vertauscht \(g_1,g_2\). R34 §3.2 schließt diesen Fall aus, auch bei \(h\ne d\).

**Falls \(c\ne0\) und \(h=d\):** \(T\) fixiert \(g_0\), vertauscht \(g_1,g_2\) und vertauscht \(g_3,g_4\). R34 §3.4 schließt diesen Fall aus. Es werden die Formgeraden samt ihrer Wurzelpaarpartition erhalten; eine bloße Symmetrie der ungeordneten Zehnermenge wird nicht fälschlich als ausreichend behandelt.

Es bleibt genau der bisher offene Fall

\[
 abc(h-d)\ne0,\qquad e=-c.
\]

Er wird im folgenden neuen Lemma vollständig, ohne frühere Symmetriesätze und ohne Verwendung von \(\Delta_6\), entschieden.

## 4. Neues Sekantenlemma mit schwächeren Voraussetzungen

**Lemma.** Für die Formen aus Abschnitt 2 mit \(e=-c\) und \(abc(h-d)\ne0\) genügen folgende Bedingungen:

\[
 \sum_{i=0}^4r_i g_i^5=0,\qquad r_3r_4\ne0,\qquad P\in V.
\]

Dann stimmt mindestens eine der Formen \(g_3,g_4\) exakt mit einer der Formen \(g_1,g_2\) überein. Für dieses Lemma werden weder Potenzrang vier noch Eindeutigkeit oder voller Träger der Relation benötigt. Es gilt bereits über jedem Körper der Charakteristik null.

### 4.1 Die ungeraden Koeffizienten liegen auf einer Sekante

Für eine homogene Form vom Grad zehn betrachten wir die fünf Koeffizienten von

\[
 x^9y,\ x^7y^3,\ x^5y^5,\ x^3y^7,\ xy^9.
\]

Der ungerade Anteil von \((x^2+uxy+vy^2)^5\), nach Division seiner Koeffizienten durch \(5u\), hat den Vektor

\[
 D(v,Z)=\left(1,\ 4v+2Z,\ 6v^2+4vZ+Z^2/5,\ 4v^3+2v^2Z,\ v^4\right),
 \qquad Z=u^2.
\]

Setze \(B=b^2\), \(C=c^2\), \(s=d+h\) und \(p=dh\). Die ungerade Komponente der Potenzrelation lautet

\[
 b(r_1-r_2)D(1,B)+cr_3D(d,C)-cr_4D(h,C)=0.
\]

Die Vektoren \(D(d,C)\) und \(D(h,C)\) sind unabhängig: Beide beginnen mit 1, während sich ihre zweiten Einträge um \(4(h-d)\ne0\) unterscheiden. Deshalb ist \(r_1-r_2\ne0\), und \(D(1,B)\) liegt im Spann dieser beiden Vektoren. Weil alle drei ersten Koordinaten 1 sind, liegt er sogar auf ihrer affinen Sekante.

Der dividierte Differenzenvektor ist

\[
 L=\frac{D(h,C)-D(d,C)}{h-d}
  =\left(0,4,4C+6s,2Cs+4(s^2-p),s(s^2-2p)\right).
\]

Mit \(t=(B-C+2)/2\) bestimmen die ersten beiden Koordinaten die Sekantenformel

\[
 D(1,B)=D(d,C)+(t-d)L. \tag{4.1}
\]

Alle Divisionen sind zulässig: Verwendet wurden nur nichtnull rationale Konstanten und die vorher angenommenen Nichtnullgrößen \(b,c,h-d,r_1-r_2\). Ein Rangminor wird nicht invertiert.

### 4.2 Drei notwendige Produktgleichungen

Direktes Ausmultiplizieren liefert

\[
 P_{\mathrm{odd}}=c(h-d)xy^3(x^2+ay^2)
 \bigl((x^2+y^2)^2-Bx^2y^2\bigr).
\]

Nach Division durch \(c(h-d)\) ist sein ungerader Koeffizientenvektor

\[
 W=(0,1,a+2-B,1+a(2-B),a).
\]

Aus \(P\in V\) und (4.1) folgt \(W\in\operatorname{span}(D(d,C),D(h,C))\). Seine erste Koordinate null erzwingt ein Vielfaches von \(L\); seine zweite Koordinate bestimmt es als \(L/4\). Daher

\[
\begin{aligned}
 a+2-B&=C+\frac32s,\\
 1+a(2-B)&=s^2-p+\frac12Cs,\\
 4a&=s(s^2-2p).
\end{aligned} \tag{4.2}
\]

Insbesondere ist \(s\ne0\), weil \(a\ne0\).

### 4.3 Ein kleines Ideal mit expliziten rationalen Zertifikaten

Verwende die ersten beiden Produktgleichungen und die Definition von \(t\), um

\[
 B=C+2t-2,\qquad
 a=2C+\frac32s+2t-4,\qquad
 p=s^2+\frac12Cs-1-a(2-B) \tag{4.3}
\]

einzusetzen. Die letzte Produktgleichung und die drei verbleibenden Koordinaten von (4.1) liefern vier notwendige Polynome \(F_i\in\mathbb Q[C,t,s]\). Sie sind vollständig durch die folgenden Formeln nach Einsetzen von (4.3) definiert:

\[
\begin{aligned}
F_0&=4a-s(s^2-2p),\\
F_1&=(B^2+20B+30-C^2+30p-5(6s+4C)t)/2,\\
F_2&=(2B+4+(4s+2C)p-[4(s^2-p)+2Cs]t)/2,\\
F_3&=1+p(s^2-p)-s(s^2-2p)t.
\end{aligned}
\]

Die folgenden fünf Polynome gehören zum Ideal \((F_0,F_1,F_2,F_3)\):

\[
\begin{aligned}
K_0&=s(s-2)(t-1),\\
K_1&=-24C+3s^3-6s^2-4st-8s-24t+48,\\
K_2&=30C^2+30Cs-90C+15s^2-23st-37s+6t+54,\\
K_3&=(t-1)(10C+11s-22),\\
K_4&=(t-1)(3s-5t-1).
\end{aligned} \tag{4.4}
\]

Für jede der fünf Mitgliedschaften enthält `agent_elimination/odd_membership.json` die vollständigen vier rationalen Multiplikatoren \(U_{ji}\) der Identität

\[
 K_j=\sum_{i=0}^3U_{ji}F_i
 \quad\text{in }\mathbb Q[C,t,s].
\]

Jeder Summand hat Gesamtgrad höchstens sieben. Die Identitäten wurden durch vollständiges Ausmultiplizieren über \(\mathbb Q\) überprüft. Somit sind die folgenden Schlüsse nicht von einem bloßen Gröbnerbasis-Ausgabetext abhängig. Der vollständige, maschinenlesbare Koeffizientensatz ist Bestandteil des Beweispakets; er wird weder durch ein numerisches Muster noch durch die Übereinstimmung von Agentenantworten ersetzt.

### 4.4 Die einzige Ausnahme erzwingt identische Formen

Es gilt \(s\ne0\). Wäre \(t\ne1\), so gäbe \(K_0=0\) zunächst \(s=2\). Dort ist aber \(K_4=-5(t-1)^2\), Widerspruch. Also ist \(t=1\).

Aus \(K_1=0\) folgt jetzt

\[
 C=\frac{(s-2)^2(s+2)}8.
\]

Weil \(C=c^2\ne0\), ist \(s\ne2\). Nach dieser Ersetzung gilt die exakt überprüfte Faktorisierung

\[
 K_2=\frac{15}{32}s(s-2)^3(s^2+2s+4).
\]

Folglich

\[
 s^2+2s+4=0.
\]

Die Rekonstruktionsformeln reduzieren sich dadurch zu

\[
 \boxed{B=C=3,\qquad a=4+\frac32s,\qquad p=s-1.}
\]

Nun gilt

\[
 (z-d)(z-h)=z^2-sz+p=(z-1)(z-s+1).
\]

Mindestens eines von \(d,h\) ist also 1. Zugleich folgt aus \(c^2=b^2=3\), dass \(c=b\) oder \(c=-b\). Bei \(d=1\) ist \(g_3=g_1\) oder \(g_3=g_2\); bei \(h=1\) ist \(g_4=g_1\) oder \(g_4=g_2\). Das beweist das Lemma.

Unter zehn verschiedenen Wurzeln ist diese Formgleichheit ausgeschlossen. Zusammen mit den beiden bereits bewiesenen Symmetriefällen aus Abschnitt 3 ist somit der gesamte Ast \(e=-c\) geschlossen. Satz R37 ist bewiesen. □

## 5. Unabhängige Gegenrechnung in anderen Variablen

Der Audit-Agent eliminierte unabhängig in \(\mathbb Q[C,p,s]\). Er setzt

\[
 \alpha=\frac{s(s^2-2p)}4,\quad
 \beta=\alpha+2-C-\frac32s,\quad
 \tau=(\beta+2-C)/2
\]

und verwendet die vier notwendigen Gleichungen

\[
\begin{aligned}
 E_1&=2+2\alpha(2-\beta)-Cs-2s^2+2p,\\
 E_2&=\beta^2+20\beta+30-C^2-20C\tau-30(s\tau-p),\\
 E_3&=\beta+2-C(s\tau-p)-2((s^2-p)\tau-sp),\\
 E_4&=1-(s^3-2sp)\tau+(s^2-p)p.
\end{aligned}
\]

Ihre ganzzahligen Nennerbereinigungen sind \(8E_1,16E_2,8E_3,8E_4\). Aus ihrem Ideal folgen durch vier weitere explizit gespeicherte und ausmultiplizierte rationale Identitäten

\[
\begin{aligned}
 (p-s+1)(p+s-3)&=0,\\
 (s-2)(p-s+1)&=0,\\
 s(s-2)^3(s^2+2s+4)&=0,\\
 8Cs+32p-s^4+2s^3+4s^2-40s+32&=0.
\end{aligned}
\]

Wäre \(s=2\), so würde die erste Gleichung \((p-1)^2=0\) und damit \(d=h=1\) ergeben, entgegen \(h\ne d\). Wegen \(s\ne0,2\) erhält man wiederum \(p=s-1\), \(s^2+2s+4=0\), \(C=B=3\) und dieselbe Formkollision. Dieser zweite Weg bestätigt die Fallabdeckung mit einer anderen Eliminationsreihenfolge und eigenen Identitätszertifikaten.

Die umfangreichere Zwischenrechnung mit mitgeführten Buchberger-Kombinationen wurde gestoppt, sobald alle benötigten Idealfolgen erreicht waren. Für die endgültige Gegenprüfung werden lediglich die kompakten rationalen Identitäten benötigt. Der große explorative Zwischennachweis ist kein notwendiger Bestandteil der Beweiskette.

## 6. Konsequenz für das vorbereitete Ideal

Sei \(I_6\subset\mathbb Q[a,b,c,d,e,h]\) das in Version 22 vorbereitete Vierzehngleichungsideal. Die Koeffizientenmatrix \(M_6\) enthält die fünf fünften Potenzen; mit \(J_6=M_6[\{0,1,2,3\},\{0,1,2,3\}]\), \(\Delta_6=\det J_6\), \(u=\operatorname{adj}(J_6)(M_6)_{0:4,4}\) und \(v=\operatorname{adj}(J_6)P_{0:4}\) sind seine Generatoren

\[
 \Delta_6(M_6)_{j,4}-(M_6)_{j,0:4}u,
 \quad
 \Delta_6P_j-(M_6)_{j,0:4}v,
 \qquad j=4,\ldots,10.
\]

Sei \(S\) das Produkt der zwanzig ursprünglichen Nichtnullfaktoren: \(\Delta_6\), die vier Einträge von \(u\), fünf Diskriminanten und zehn homogene Resultanten. Auf \(S\ne0\) sind die ersten vier Potenzspalten unabhängig; die reinen Gleichungen rekonstruieren die fünfte. Die Relation \((-u_0,-u_1,-u_2,-u_3,\Delta_6)\) ist daher eindeutig und voll. Die Produktgleichungen sind genau die Produktzugehörigkeit. Alle Faktoren und Rekonstruktionen wurden direkt aus den Formen kontrolliert.

Der Formenrang drei muss dabei nicht stillschweigend ergänzt werden: Wären fünf verschiedene Formlinien in einem zweidimensionalen Quadrikenraum enthalten, wären ihre fünften Potenzen durch die Vandermonde-Rechnung unabhängig. Die Multiplikationsabbildung vom fünften symmetrischen Potenzraum dieses Pencils nach \(K[x,y]_{10}\) ist injektiv, da der Quotient zweier unabhängiger Quadriken eine nichtkonstante rationale Funktion ist und daher keine algebraische Gleichung mit konstanten Koeffizienten erfüllt. Fünf verschiedene Punkte der rationalen Normalkurve vom Grad fünf sind linear unabhängig. Potenzrang vier ist folglich mit Formenrang höchstens zwei unvereinbar.

Damit beschreibt die Sättigung den angegebenen Ort korrekt. Satz R37 liefert über der algebraischen Abschließung dessen Leerheit im Teilast \(c+e=0\). Nach dem Nullstellensatz folgt

\[
 \boxed{(I_6+\langle c+e\rangle):S^\infty=(1).}
\]

Eine einzelne globale Gröbnerbasis oder Bézoutdarstellung für dieses gesamte sechsvariable Ideal wurde nicht berechnet. Der Sättigungsschluss beruht auf dem vollständigen Fallbeweis, den kleinen expliziten Idealidentitäten und dem benannten Nullstellensatz. Für \(I_6:S^\infty\) selbst wird weiterhin weder Leere noch Nichtleere behauptet.

## 7. Tatsächlicher Prüfstand und Quellen

Die neuen Beweise wurden von drei parallel eingesetzten Agenten bearbeitet: Sekantenelimination, unabhängige Gegenelimination und Kontrolle der historischen Symmetrieabhängigkeiten sowie der Eingabe. Der Hauptlauf las die ausgeschriebenen Herleitungen, prüfte die Fallabdeckung und führte die endgültigen Rechenprüfungen aus.

**Tatsächlich überprüft:** direkte Expansion der ungeraden Potenz- und Produktkoeffizienten; Unabhängigkeit und dividierte Differenzen; beide Rekonstruktionen; fünf rationale Idealidentitäten in \((C,t,s)\); vier unabhängig erzeugte Idealidentitäten in \((C,p,s)\); abschließende Faktorisierungen und Formkollision; die vierzehn ursprünglichen Schurgleichungen und ihre offenen Faktoren; Konstruktion des verbleibenden Tests. `execution_receipt.json` und die zugehörigen Logs nennen die tatsächlichen Ausgänge jedes endgültigen Programms. Der Sekantenverifier umfasst 50 exakte Assertions, der unabhängige Eliminationsaudit 110 und der Eingabeaudit 145. Der vorbereitende Generator wiederholt die 145 Eingabeprüfungen und besteht zusätzlich fünf Übernahmeprüfungen. Alle vier endgültigen Programme wurden im Hauptlauf mit Exitcode 0 ausgeführt; die wiederholten Eingabeprüfungen werden nicht als unabhängige Beweise gezählt.

Die drei Prüfagenten ersetzen keinen Beweis. Beweistragend sind die ausgeschriebenen mathematischen Argumente und die exakt überprüften Polynomidentitäten. Es gab keine Gleitkommarechnung, keine endliche Punktsuche als Existenz- oder Leerheitsbeweis und keine formale Lean-/Coq-Verifikation. Keine externe Begutachtung wird behauptet.

**Bekanntes Primärresultat:** [The Stacks Project, Theorem 10.34.1, Tag 00FV](https://stacks.math.columbia.edu/tag/00FV), in diesem Lauf geöffnet und gelesen. Verwendet für den Schluss von geometrischer Leerheit des lokalisierten endlich erzeugten Algebraproblems auf das Einheitsideal.

**Geprüfte Vergleichsquelle:** Maciej Ulas, [Construction of diagonal quintic threefolds with infinitely many rational points, arXiv:2401.17369v1](https://arxiv.org/pdf/2401.17369), §3, PDF-Seiten 3–4, in diesem Lauf gelesen. Dessen rationalitätsabhängiger Ausschluss bestimmter Eliminantenfaktoren ist kein Ausschluss über \(\mathbb C\) und wurde hier nicht verwendet. Auch eine Klassifikation aller Formen aus dieser Quelle wird nicht vorausgesetzt.

**Bekannte eigene Protokollresultate:** R34 §§3.2 und 3.4, gelesen aus der kanonischen Version 22; sie schließen die ausdrücklich zugeordneten Involutionstypen unter denselben fünf Voraussetzungen aus. Diese Abhängigkeit ist Teil des Beweises für die Gesamtbehauptung. Das neue Lemma aus Abschnitt 4 selbst kommt ohne diese früheren Resultate aus.

**Eigener neuer überprüfter Inhalt:** Das Sekantenlemma, der Ausschluss des unsymmetrischen Teilasts \(e=-c,c\ne0,h\ne d\), seine Verbindung mit den bekannten Symmetriefällen und die daraus folgende Sättigungsentscheidung für \(I_6+\langle c+e\rangle\). Keine Prioritätsbehauptung gegenüber der Literatur.

**Unverändert offen:** der verbleibende Sechsparameterort, andere Rangpatches, nichtmonische Koeffizientenränder, die allgemeine Siebenparameterkonfiguration, der Quotienten-Chow- und Galoisabstieg sowie die allgemeine rationale Hodge-Vermutung und die frühere Algebraizitätsfrage zu `v11`. Die ältere Perioden-/Chow-Kette wurde hier nicht neu zertifiziert.

## 8. Genau nächster Test

Der nächste Test bleibt der in Version 22 ausgewählte Sechsparameteransatz. Neu ist die jetzt gerechtfertigte zusätzliche Offenheitsbedingung:

\[
 \Delta_6\ne0,\qquad c+e\ne0.
\]

Liefere entweder ein vollständiges exaktes Leerezertifikat oder eine exakt überprüfte zulässige Charakteristik-null-Lösung beziehungsweise Komponente.

Der Generator `prepare_next_test.py` erhält alle ursprünglichen Gleichungen und Faktoren und fügt ausschließlich die nun bewiesene Nichtnullbedingung hinzu. Dieses verbleibende System wurde **nur vorbereitet**. Seine Sättigung wurde nicht entschieden.

Der Teilast \(c+e=0\) ist auch außerhalb dieses Pivots erledigt, soweit die ursprünglichen fünf Voraussetzungen und die monische Formgestalt gelten. Die anderen Fälle von \(\Delta_6=0\) sind dadurch nicht geschlossen. Ebenso bleiben nichtmonische Grenzen und allgemeine Konfigurationen offen. Die Sekantenformel aus Abschnitt 4 setzt \(e=-c\) voraus und darf auf den verbleibenden Ort nicht unverändert übertragen werden.

Nach dem Versionsabgleich wurde der bereits gespeicherte R36-Befund nicht erneut als neuer Satz gezählt. Der anschließende R37-Teilbefund ist zusätzlicher mathematischer Inhalt gegenüber Version 22. Die Regel für drei Läufe ohne neuen Inhalt ist damit nicht ausgelöst.

## 9.

Das Reproduktionspaket enthält diesen Bericht, beide neuen Eliminationsbeweise samt vollständigen rationalen Zertifikaten, den Symmetrieabgleich, die originale R36-Eingabe, die Prüfergebnisse, den fortgesetzten nächsten Test und die unabhängigen R36-A-Auditunterlagen. Die kanonische Version 22 wird zur nachvollziehbaren Provenienz unverändert erhalten.

Ein zwischenzeitlich geänderter Stand wird nicht überschrieben; die vollständige Vorgeschichte wird erhalten. Der aktuelle kanonische Kopf dokumentiert die tatsächlich verwendete Basis und die erfolgreichen Artefaktidentitäten.
