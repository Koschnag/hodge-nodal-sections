# Dwork-Sextik bei k = 10 · Lokaler Frobeniusfaktor

6. Dezember 2026. Diese Rechnung knüpft an die Einheitswurzel, die Gross-Koblitz-Summen und die komprimierte Matrix in den drei ersten Berichten an. Während der Gegenrechnung erschien Checkpoint 04 mit einer unabhängigen Herleitung über den projektiven Quotienten. Das Resultat unten betrifft eine einzelne gute Primstelle nach der anderen. Checkpoint 01 · Checkpoint 02 · Checkpoint 03 · Checkpoint 04

## Welche Spur wird gemessen?

Sei \(X:\sum_{i=0}^5 x_i^6=10\prod_{i=0}^5x_i\) in \(\mathbf P^5\). \(N_q\) zählt über \(\mathbf F_q\) geordnete Sextupel von Einheiten mit Produkt 1 und Summe 10. Wir schreiben
\[
T_q=N_q-\frac{(q-1)^5+1}{q}.
\]
Für die Rang-5-Garbe der torischen Familie liefern Rojas-León und Wan bei glatter Reduktion Reinheit vom Gewicht 4, eine orthogonale Paarung mit Ähnlichkeitsfaktor \(p^4\) und die Determinante
\[
\det F_p=p^{10}\left(\frac{10^6-6^6}{p}\right)=p^{10}\left(\frac{19}{p}\right).
\]
Hier ist \(F_p\) der geometrische Frobenius, \(10^6-6^6=19\cdot224^2\). Die Toruskonstante ist \(q^4-5q^3+10q^2-10q+5\). Die Charakterformeln von Beukers, Cohen und Mellit geben dieselbe Spur mit \(r=1,s=6,p_1=6,q_j=1,\lambda=10^{-6},M=6^6\). In deren Konvention ist \(M\lambda=(3/5)^6\). Der gemeinsame Faktor der beiden unreduzierten zyklotomischen Produkte ist \(X-1\). Der triviale Gaußsummand \(g(0)^7=-1\) erklärt die Korrektur. Die glatten Primstellen des Sextikmodells schließen 2, 3, 7 und 19 aus. Bei 5 ist das Modell glatt, doch diese Parameterkarte steht dort nicht zur Verfügung. [Rojas-León und Wan, Theorem 2.1, Propositionen 2.3 und 2.9](https://arxiv.org/pdf/math/0702679) · [Beukers, Cohen und Mellit, Theorem 1.3 und Proposition 4.3](https://arxiv.org/pdf/1505.02900)

## Aus zwei Spuren folgt der ganze lokale Faktor

Sei \(p\) gut und inert in \(\mathbf Q(\sqrt{19})\), \(s=p^2,\ A=T_p,\ B=T_{p^2}\). Die Eigenwerte von \(F_p/s\) treten unter Inversion paarweise auf. In ungerader Dimension mit Determinante \(-1\) ist \(-1\) ein Eigenwert. Nach Entfernen eines Faktors \(1+st\) verbleibt ein reziprokes Quartik. Das gilt für charakteristische Polynome mit algebraischen Vielfachheiten. Schreibe
\[
P_p(t)=\det(1-tF_p)=(1+st)(1-at+ct^2-as^2t^3+s^4t^4),\qquad a=A+s.
\]
Nach Newton ist \(B=s^2+a^2-2c\). Folglich sind genau die beiden folgenden Aussagen äquivalent:
\[
 B=s^2+(A-s)^2,\qquad
 P_p(t)=(1-st)^2(1+st)\bigl(1-(A-s)t+s^2t^2\bigr).
\]
Denn die erste Bedingung gibt \(c=2as-2s^2\), und Einsetzen faktorisiert das Quartik. Umgekehrt liest man die zwei Spuren aus der rechten Seite ab. Wenn die Identität erfüllt ist, folgt auch \(T_{p^r}=(2+(-1)^r)s^r+u_r\) mit \(u_0=2,\ u_1=A-s,\ u_r=(A-s)u_{r-1}-s^2u_{r-2}\).

Die Aussage bestimmt die Form des lokalen Polynoms aus den Spuren. Der Abgleich des letzten Faktors mit den Hecke-Eigenwerten einer eigenständig identifizierten Hilbert-Modulform ist eine weitere Aufgabe. Die Parameter stehen in Zeile 12 von Tabelle 5.2 bei Dembélé, Panchishkin, Voight und Zudilin. Dort ist die globale Asai-Identifikation Vermutung 5.1. [Originalarbeit, Gleichung 4.3 und Tabelle 5.2](https://arxiv.org/pdf/1906.07384)

## Unabhängige Kontrolle bei 1913

Checkpoint 03 hatte \(T_{1913}\) und \(T_{1913^2}\) bereits mit einer komprimierten Matrix berechnet. PARI/GP 2.17.2 berechnete jetzt unabhängig von diesem Projektcode das ganze Eulerpolynom. Die Eingabe war \(\alpha=(1/6,1/3,1/2,2/3,5/6)\) mit impliziten Nullparametern im Nenner und \(t=(5/3)^6\). PARI verwendet den Kehrwert des BCM-Parameters. Ein direkter Torustest bei 11 unterscheidet die beiden Eingaben: richtig ist \(T_{11}=-5\), mit der anderen Eingabe meldet PARI 164. [PARI-Dokumentation zu hypergeometrischen Motiven](https://pari.math.u-bordeaux.fr/dochtml/html/Hypergeometric_Motives.html)

| Größe bei \(p=1913\) | Ergebnis |
| --- | ---: |
| \(T_p\) | 43 999 |
| \(T_{p^2}\) | 26 464 791 690 661 |
| Hasse-Witt-Zahl modulo \(p\) | 0 |
| \(b=T_p-p^2\) | −3 615 570 = −1890 · 1913 |
| \(T_{p^2}-p^4-b^2\) | 0 |

Damit sind die Bewertungen der fünf Frobenius-Eigenwerte, mit \(v_p(p)=1\), **1, 2, 2, 2, 3**. Beim letzten quadratischen Faktor ist \(v_p(b)=1\) und die Bewertung des Produkts seiner beiden Eigenwerte ist 4. Dies bestimmt dort die Steigungen 1 und 3. Die drei übrigen stammen von \(p^2,p^2,-p^2\).

PARI reproduzierte sämtliche 13 gewählten \(k=10\)-Stellen, darunter acht inerte und fünf gespaltene. Eine unabhängige Tripelzählung ohne Gaußsummen ergab \(N_{11}=9086,\ N_{121}=205676798,\ N_{17}=61835,\ N_{289}=6856121715\). Außerdem reproduzierte PARI beim Kontrollparameter \(k\equiv13\bmod137\) den früheren von null verschiedenen Defekt \(C=104400576\). Die JSON-Datei enthält die vollständigen Polynome, Eingaben und Kontrollen.

Lean 4.31.0 prüfte die beiden beigefügten elementaren Aussagen über den Defekt und die Teilbarkeit. Insbesondere folgt aus \(p>16,\ 0\le C\le16p^4,\ p^5\mid C\) für ganzzahliges \(C\) die Gleichheit \(C=0\). Im Lean-Quelltext ist die nichtnegative Größe als natürliche Zahl modelliert.

Offen bleiben eine identische Beziehung für eine nachweislich ausreichend große Primzahlmenge, die rationale Hodgeklasse im diagonalinvarianten primitiven Teil und ihre Realisierung durch einen algebraischen Zyklus. Die nachgerechnete Faktorisierung gilt lokal an den geprüften inerten Primstellen.
