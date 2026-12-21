# R36: Exakter Ausschluss des zyklotomischen Ausnahmezweigs

## Aussage und Voraussetzungen

Sei K ein algebraisch abgeschlossener Körper der Charakteristik null. Für

\[
 f_0=xy,\quad f_1=x^2+bxy+y^2,\quad f_2=x^2-bxy+y^2,\quad
 f_3=x^2+cxy+dy^2,\quad f_4=x^2+exy+hy^2
\]

sei b≠0. Es werde angenommen, dass eine Relation
\(\sum_{i=0}^4 r_i f_i^5=0\) mit \(r_4\ne0\) besteht und
\(P=\prod_{i=0}^4f_i\) im Spann der fünf fünften Potenzen liegt.

**Zyklotomisches Lemma.** Wenn \(d\ne1\) und \(d^5=h^5=1\), folgt zwingend
\(c+e=0\). Die Aussage setzt **nicht** voraus, dass der vorbereitete
Pivotdeterminant Δ von null verschieden ist.

Der Nachweis besteht aus fünf expliziten Polynomidentitäten über den rationalen
Zahlen. Er umfasst sämtliche komplexen fünften Einheitswurzeln, nicht nur
rationale Parameter.

## Notwendige Produktgleichungen ohne Division durch Δ

Die Spalten von M sind die Koeffizienten von \(f_i^5\), in der Reihenfolge
\(x^{10-j}y^j\), j=0,...,10. Setze

\[
 J=M_{\{0,1,2\},\{1,2,3\}},\qquad
 \Delta=\det J=50b(2b^2-2c^2-d+1),\qquad
 v=\operatorname{adj}(J)P_{\{0,1,2\}}.
\]

Weil \(r_4\ne0\), kann zu einer Darstellung von P im Potenzspann ein geeignetes
Vielfaches der reinen Relation addiert werden. Dadurch wird der Koeffizient
von \(f_4^5\) gleich null. Es gibt also λ₀,...,λ₃ mit

\[
 P=\lambda_0 f_0^5+\lambda_1f_1^5+\lambda_2f_2^5+\lambda_3f_3^5.
\]

Auf den Zeilen 0,1,2 verschwindet \(f_0^5\). Daher gilt
\(P_R=J(\lambda_1,\lambda_2,\lambda_3)^T\) und damit
\(v=\Delta(\lambda_1,\lambda_2,\lambda_3)^T\). Dies benutzt allein
\(\operatorname{adj}(J)J=\Delta I\); eine Inversion von J findet nicht statt.

Folglich verschwinden die Produktresiduen

\[
 R_j=\Delta P_j-(M_{:,\{1,2,3\}}v)_j,
 \qquad j\in\{3,4,6,7,8,9,10\}.
\]

Die letzte Gleichung lautet genau

\[
 R_{10}=10b(c+e)(d^5-1).
\]

Diese Gleichungen sind notwendige Bedingungen auch auf Δ=0. Ihre Verwendung
in diesem Lemma ist deshalb keine Fortsetzung einer nur auf Δ≠0 gültigen
Äquivalenz.

## Reduktion auf fünf Fälle und direkte Zertifikate

Setze B=b² und
\(\Phi_5(d)=d^4+d^3+d^2+d+1\). Nach Division jedes \(R_j\) durch b und seinen
von null verschiedenen rationalen Inhalt erhält man sieben Polynome
\(G_j\in\mathbb Q[B,c,d,e,h]\). Division durch b ist wegen b≠0 zulässig.

Da d≠1 und d⁵=1 gilt, ist d eine primitive fünfte Einheitswurzel. Jede fünfte
Einheitswurzel h ist somit genau eines von \(1,d,d^2,d^3,d^4\). Für k=0,...,4
bezeichne \(G_{j,k}\) den Rest von \(G_j(B,c,d,e,d^k)\) modulo Φ₅(d).

Die fünf Dateien `cyclo_k0_compact.json` bis `cyclo_k4_compact.json` enthalten
jeweils acht Polynome \(A_{j,k}\in\mathbb Q[B,c,e,d]\), für welche die exakte
Identität

\[
 \boxed{\ c+e=\sum_{j=1}^7 A_{j,k}G_{j,k}+A_{8,k}\Phi_5(d)\ }
\]

gilt. Die Identität gilt im Polynomring über Q; sie ist keine numerische
Approximation und kein allein aus einem endlichen Körper übertragener Befund.
An jeder Lösung der notwendigen Produktgleichungen mit Φ₅(d)=0 ist die rechte
Seite null. Somit folgt c+e=0 in allen fünf Fällen.

| k | h | Terme in den acht Multiplikatoren zusammen | Höchster Gesamtgrad |
|---:|:---|---:|---:|
| 0 | 1 | 108 | 7 |
| 1 | d | 88 | 6 |
| 2 | d² | 117 | 7 |
| 3 | d³ | 117 | 7 |
| 4 | d⁴ | 121 | 7 |

Die Koeffizienten des Lemmas hängen nicht von einer ausgewählten Einbettung des
zyklotomischen Zahlkörpers ab. Die Generierung erfolgte zwar zwecks kleinerer
Zwischenausdrücke in Q[d]/(Φ₅), aber die abgelegten Identitäten sind vollständig
nach Q[B,c,e,d] zurückgeführt.

## Bedeutung für die vorbereitete offene Karte

Auf der R35-Karte Δ(d−1)≠0 gilt b≠0. Falls c+e≠0 wäre, erzwingt R₁₀=0 zunächst
d⁵=1. Aus den Koeffizienten von x¹⁰ und y¹⁰ der vollen Potenzrelation folgt

\[
 r_3(d^5-1)+r_4(h^5-1)=0.
\]

Mit r₄≠0 erhält man h⁵=1. Das Lemma liefert c+e=0, im Widerspruch zur Annahme.
Damit ist auf der vorbereiteten Karte **der gesamte Zweig c+e≠0 ausgeschlossen**.
Die verbleibende Untersuchung von c+e=0 gehört zum gesonderten Paritätsbeweis.

Auch außerhalb dieser Karte bleibt das Lemma nutzbar: Seine Voraussetzungen
verlangen Δ≠0 nicht. Falls d=1 und h≠1, können f₃ und f₄ vertauscht werden,
sofern die volle Relation auch den vertauschten vierten Koeffizienten ungleich
null hat. Den Fall d=h=1 und die Paritätsfolgerungen behandelt der Gesamtbeweis.

## Reproduktion und Prüfumfang

`verify_cyclotomic_certificates.py` rekonstruiert M, P, J und sämtliche Residuen
direkt aus den fünf Ausgangsformen. Es kontrolliert die Pivotdeterminante,
die notwendige Adjugiertenidentität, den faktorisierten letzten Rest und die
Normalisierung der sieben Generatoren. Anschließend multipliziert es die
jeweils acht expliziten Multiplikatoren mit den rekonstruierten Generatoren
und vergleicht alle Koeffizienten mit c+e.

Ausführung:

```bash
python3 verify_cyclotomic_certificates.py
```

Die Prüfung verwendet SymPy mit exakter rationaler Arithmetik. Sie ruft keine
Gröbnerbasismethode auf und benötigt weder Netzverbindung noch weitere Dateien
außer den fünf JSON-Zertifikaten.

`generate_cyclotomic_certificates.py` kann die Zertifikate aus den fünf Formen
neu erzeugen. Es protokolliert die linearen Kombinationen sämtlicher verwendeter
Buchberger-Schritte. Die in den JSON-Dateien enthaltenen Laufzeiten sind reine

Prüfung sind davon unabhängig.

Das Ergebnis ist ein exakt nachprüfbarer notwendiger Ausschluss. Es ist weder
ein Existenznachweis einer Konik noch eine globale Aussage über alle
Fünfformenfamilien oder die Hodge-Vermutung.
