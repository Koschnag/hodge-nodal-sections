# R37: Abschluss sämtlicher fünf niedrigen p-Faktoren

## Voraussetzungen und geprüfte Eingangsdaten

Es handelt sich um den generischen Restzweig des R37-Systems, mit
S=d+h und p=dh. Die übergeordneten Reduktionen geben die notwendigen
Gleichungen G(S,p)=R₂₁(S,p)=0. Deren exakter Resultant nach Elimination von
S hat unter anderem die fünf Faktoren

\[
 p,\quad p-1,\quad35p^2+66p+35,\quad p^2-6p+1,\quad p^2+1.
\]

Diese Notiz schließt alle fünf Fälle ab. Die beiden Faktoren vom Grad acht
gehören zu einem getrennten Teilbeweis. Für die verwendete generische Karte
sind unter anderem

\[
 S\ne0,\qquad A:=S^2-2p\ne0,\qquad
 K:=3S^2+p^2-6p+1\ne0,\qquad (p+1)^2-S^2\ne0
\]

bereits bewiesen beziehungsweise Bestandteil der offenen Bedingungen.
Insbesondere wird **p ≠ 0 nicht vorausgesetzt**: Der Fall p=0 wird unten
tatsächlich durch die Gleichungen ausgeschlossen.

Die Eingangsdateien sind `agent_elimination/generic_plane_elimination.json`,
`root_analysis/generic_symmetric_system.json` und
`agent_audit/generic_even_system.json`. Die Zertifikate speichern deren

## 1. Direkte Identitäten für die ebenen Zweige

Für jeden der fünf Faktoren q(p) werden G und R₂₁ modulo q reduziert und
von ihren nicht null seienden rationalen Inhalten befreit. Bezeichne die
so erhaltenen Polynome G_q und R_q. Die Datei
`lowdegree_plane_certificates.json` enthält rationale Polynome U_q,V_q,
für welche direkt gilt

\[
 U_qG_q+V_qR_q=F_q\pmod {q(p)}.
\]

Die Zielpolynome sind:

| q(p) | F_q(S,p) |
|---|---|
| p | S |
| p−1 | S(S−2)H₄(S)/61 |
| 35p²+66p+35 | S−5p−5 |
| p²−6p+1 | S |
| p²+1 | S⁵+(p+1)S⁴−4pS³+(4−4p)S²−4S−4p−4 |

wobei

\[
 H_4(S)=61S^4+52S^3-128S^2-80S+48.
\]

Der unabhängige Verifier prüft diese fünf Identitäten durch Multiplikation,
Addition und Restbildung über Q. Er berechnet weder Gröbnerbasen noch
Resultanten oder erweiterte euklidische Algorithmen.

## 2. Die unmittelbar ausgeschlossenen Fälle

### p = 0

Die Identität liefert S=0. Das widerspricht S ≠ 0, das aus h ≠ −d folgt.
Die Möglichkeit, dass nur eine der Formen einen verschwindenden
Endkoeffizienten d oder h hat, wurde somit nicht stillschweigend entfernt.

### p²−6p+1 = 0

Auch hier liefert die Identität S=0. Zusätzlich wäre dann K=0. Bereits
S=0 widerspricht der generischen Karte.

### p²+1 = 0

Bezeichne das obige quintische Zielpolynom mit F₅. Es gilt exakt

\[
 (S^2-2p)^3-(S-p-1)F_5
 =(p^2+1)(S^4-4S^3+8S^2-8p-4).
\]

An einem gemeinsamen Nullpunkt folgt A³=0 und daher A=0. Das widerspricht
A ≠ 0. Gleichwertig faktorisiert F₅ modulo p²+1 als
(S−p−1)²(S+p+1)³; keine der beiden komplexen Möglichkeiten wird verworfen.

## 3. Die beiden verbleibenden Fälle: direkte Einheitsidentitäten

Sei Q_a die notwendige Produktquotientengleichung nach der Substitution
t=−a in `quotient_quad`. Das Vorzeichen folgt aus dem Faktor U+aV des
Produkts: Sein Nullpunkt in der Koordinate t=U/V ist t=−a.

Sei E₂ die erste der vier notwendigen geraden reinen Gleichungen, also
`four_reduced_even_equations[0]`, zum Koeffizienten U³V². Die Quelle hat
dabei nur rationale Inhalte und nachweislich nicht null seiende Potenzen
von K entfernt. Die anderen drei geraden Gleichungen werden für die hier
angegebenen Widersprüche nicht benötigt.

### 35p²+66p+35 = 0

Aus Abschnitt 1 folgt S=5(p+1). Nach dieser Substitution werden Q_a und E₂
modulo q=35p²+66p+35 reduziert und von rationalen Inhalten befreit. Die
beiden so erhaltenen Polynome heißen Q₃₅ und E₃₅. Im Zertifikat stehen
explizite rationale Polynome A₃₅(a,p),B₃₅(a,p) mit

\[
 \boxed{A_{35}Q_{35}+B_{35}E_{35}=1\pmod{35p^2+66p+35}.}
\]

Ein gemeinsamer Nullpunkt ist deshalb unmöglich. Die offenen Faktoren
allein hätten diesen Zweig nicht ausgeschlossen: Hier wäre beispielsweise
B=b²=−8 und k=5. Der Nachweis verwendet tatsächlich die gerade reine
Gleichung zusätzlich zum ungeraden Produktquotienten.

### p = 1

Aus Abschnitt 1 folgt S(S−2)H₄(S)=0. Die Faktoren S und S−2 können nicht
null sein: S ≠ 0 und (p+1)²−S²=4−S² ≠ 0 gehören zur Karte. Also H₄(S)=0.

Setzt man p=1, reduziert Q_a und E₂ modulo H₄ und entfernt rationale
Inhalte, entstehen Q₁ und E₁. Die zweite abgelegte Einheitsidentität lautet

\[
 \boxed{A_1(a,S)Q_1+B_1(a,S)E_1=1\pmod{H_4(S)}.}
\]

Auch dieser Fall ist ausgeschlossen. Die Rechnung behandelt alle vier
algebraischen Wurzeln von H₄ gemeinsam. Nach Normierung im Quotientenring
ist Q₁ die Gleichung a²−1; die Einheitsidentität schließt beide Vorzeichen
aus, ohne hierfür den früheren a=1-Ausschluss voraussetzen zu müssen.

## 4. Reproduktion und Status

`generate_lowdegree_certificates.py` erzeugt die Zertifikate mittels
exakter euklidischer Rechnungen in Q[theta]/(q). Die Dateiinhalte sind
anschließend als rationale Polynomidentitäten nachprüfbar.

`verify_lowdegree_certificates.py` rekonstruiert die jeweiligen reduzierten
Generatoren aus den angegebenen Quellen und prüft direkt:

1. alle fünf ebenen Bézout-Identitäten;
2. die explizite Identität, die für p²+1 den Faktor A³ erzwingt;
3. beide Einheitsidentitäten, jeweils mit Q_a und ausschließlich der ersten
   notwendigen geraden reinen Gleichung.

Alle Prüfungen sind erfolgreich. Dateien:

- `lowdegree_plane_certificates.json`
- `lowdegree_even_certificates.json`
- `generate_lowdegree_certificates.py` und zugehöriges Protokoll
- `verify_lowdegree_certificates.py` und zugehöriges Protokoll
- `lowdegree_verification_summary.json`

Es wird kein Resultat aus einem endlichen Körper auf Charakteristik null
übertragen. Mit diesem Teilbeweis sind alle fünf genannten niedrigen
Faktoren geschlossen; zur vollständigen Beendigung des generischen Zweigs
werden noch die getrennten Nachweise für die beiden Faktoren vom Grad acht
und die übergeordnete Vollständigkeit der Resultantenreduktion benötigt.
