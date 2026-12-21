# R37: Exakte Ebenenelimination und Ausschluss beider Oktikzweige

## Geprüfte Eingaben und Geltungsbereich

Dieser Nachweis setzt die im Gesamtbeweis hergeleitete notwendige Gleichung
G(S,p)=0 vom Gesamtgrad 6 und die notwendige Produktresultante R(S,p)=0 vom
Gesamtgrad 21 voraus. Dabei sind S=d+h und p=dh. Die vollständigen Polynome
stammen aus `root_analysis/generic_symmetric_system.json`.

G ist der Faktor vom Grad 6 im dortigen reinen Zähler nach Entfernung von
2(−S+p+1). R ist der Faktor vom Grad 21 der dortigen Wurzelresultante. Die
anderen Faktoren ±S+p+1 sind auf der vom Hauptbeweis ausgewiesenen generischen
Karte von null verschieden. Diese Voraussetzung wird hier nicht stillschweigend
auf andere Faktoren ausgedehnt.

Die gerade notwendige Gleichung F_even(a,S,p)=0 und das notwendige
Wurzelpolynom

\[
 Q_a=Z a^2-Ma+Z+K Z_D
\]

werden aus `agent_audit/generic_even_system.json` übernommen. Verwendet wird
allein die **erste** der vier dort vorbereiteten reduzierten geraden Gleichungen.
Die Herleitung dieser Eingaben und die Legitimität ihrer früheren Kürzungen
gehören zum gesondert geprüften Gesamtbeweis.

## 1. Vollständige Resultante ohne verlorene Faktoren

Exakte Rechnung über Q ergibt gcd(G,R)=1 und

\[
\begin{aligned}
 \operatorname{Res}_S(G,R)
 ={}&-2^{113}3^6 61^2\,p^4(p-1)^{22}
 (35p^2+66p+35)^2\\
 &\cdot(p^2-6p+1)^4(p^2+1)^{34}\,F_8(p)H_8(p),
\end{aligned}
\]

wobei

\[
\begin{aligned}
F_8(p)={}&639p^8-15672p^7+72388p^6-92168p^5+68602p^4\\
&-92168p^3+72388p^2-15672p+639,
\end{aligned}
\]

und

\[
\begin{aligned}
H_8(p)={}&285251p^8-8427160p^7+31421684p^6-45402280p^5\\
&+45134866p^4-45402280p^3+31421684p^2-8427160p+285251.
\end{aligned}
\]

Der Resultantengrad ist 122. Die sieben Faktoren und ihre Vielfachheiten werden
vollständig gespeichert und kontrolliert. **Insbesondere werden p=0, p=1 und
die drei quadratischen Faktoren hier nicht ausgeschlossen oder weggekürzt.**
Ihre Untersuchung liegt in einem anderen Teil von R37.

Der Leitkoeffizient von G als Polynom in S ist die Konstante −61; G hat also
keinen Faktor allein in p. Zusammen mit der nicht verschwindenden Resultante
folgt daraus, dass die beiden ebenen Kurven keine gemeinsame Komponente besitzen. Unabhängig von der nachfolgenden Verschärfung ergibt
Bézout daher höchstens 6·21=126 geometrische affine Paare (S,p). Dies ist eine
Endlichkeitsaussage, kein Existenznachweis. Die weiteren Rechnungen schließen
nun sämtliche Punkte über den beiden Faktoren vom Grad 8 aus.

## 2. Die S-Koordinate über den Oktiken ist eindeutig bestimmt

Für \(\phi_0=F_8\) und \(\phi_1=H_8\) ergeben sich folgende Polynome:

\[
\begin{aligned}
s_0(p)=\frac1{39084151344}\bigl(&2582961327p^7-63106700271p^6
 +286484184419p^5\\
&-340658424139p^4+218181547061p^3-298505699941p^2\\
&+227168619497p-22703024433\bigr),
\end{aligned}
\]

\[
\begin{aligned}
s_1(p)=-\frac1{844318691683773200}\bigl(&128079138088727741p^7
 -3722776935321663661p^6\\
&+12327469614560293033p^5-14358618123325883233p^4\\
&+13682358212524252063p^3-15210778337267334303p^2\\
&+8096821809073288171p-612910770342207331\bigr).
\end{aligned}
\]

Die Dateien `generic_octic_membership_0.json` und `_1.json` enthalten jeweils
eine **direkte Polynomidentität über Q[S,p]**:

\[
 S-s_j(p)=A_j(S,p)G(S,p)+B_j(S,p)R(S,p)+C_j(S,p)\phi_j(p).
\]

Jede hat 483 Multiplikatorterme und maximalen Multiplikatorgrad 26. An jeder
Nullstelle von G,R,φⱼ folgt deshalb S=sⱼ(p). Die Schlussfolgerung hängt nicht
vom Vertrauen in eine ausgegebene Gröbnerbasis ab: Die vollständigen linearen
Kombinationen sind gespeichert und durch Ausmultiplizieren geprüft.

Es wird hier nur durch rationale Konstanten dividiert. Insbesondere treten in
den Formeln sⱼ keine zusätzlichen offenen Parameterbedingungen auf.

## 3. Beide Oktikzweige widersprechen bereits einer geraden Gleichung

Setze in Q_a und F_even jeweils S=sⱼ(p) ein und reduziere sämtliche Koeffizienten
modulo φⱼ(p). Die resultierenden Polynome seien qⱼ(a,p) und fⱼ(a,p). Ihre Grade
in a sind 2 beziehungsweise 3.

Für jeden der beiden Zweige enthält `generic_octic_even_j.json` eine weitere
direkte Identität im Polynomring Q[a,p]:

\[
 \boxed{\quad U_j(a,p)q_j(a,p)+V_j(a,p)f_j(a,p)
       +W_j(a,p)\phi_j(p)=1.\quad}
\]

An einer Lösung der ursprünglichen notwendigen Gleichungen mit φⱼ(p)=0 wäre
S=sⱼ(p), daher qⱼ=fⱼ=0. Die rechte Seite dieser Identität würde dann null sein.
Der Widerspruch schließt den gesamten jeweiligen Oktikzweig aus.

Bei dieser Schlussfolgerung wird kein weiterer Parameterfaktor gekürzt. Die
Zertifikate gelten über Q und damit an allen geometrischen Nullstellen in
Charakteristik null. Die Zahlkörperarithmetik bei der Erzeugung der
Multiplikatoren wird für die Gültigkeit der fertigen Identitäten nicht mehr
benötigt.

## 4. Direkte unabhängige Verifikation

Ausführung:

```bash
python3 verify_generic_elimination.py
```

Das Skript führt folgende exakte Prüfungen aus:

- Rekonstruktion von G und R aus der Eingabedatei des Hauptbeweises.
- Berechnung der Resultante über Q und Vergleich mit sämtlichen gespeicherten
  Faktoren und Vielfachheiten.
- Ausmultiplizieren beider Identitäten für S−sⱼ mit den ursprünglichen G,R.
- Rekonstruktion von Q_a und der ersten geraden Gleichung aus der zweiten
  Eingabedatei.
- Exakte Einsetzung und Polynomrestbildung über Q zur Kontrolle von qⱼ und fⱼ.
- Ausmultiplizieren beider Einheitsidentitäten.

**Der Verifikationslauf verwendet weder Gröbnerbasen noch Zahlkörper.** Alle
Prüfungen waren erfolgreich. Eingabe- und Zertifikatshashes stehen in
`generic_elimination_verification_summary.json`.

Die Generatoren und ihre Protokolle sind ebenfalls abgelegt. Das Ergebnis
dieses Teilnachweises ist der vollständige Ausschluss beider Oktikzweige; die
fünf übrigen Resultantenfaktoren werden im Gesamtbericht separat behandelt.
