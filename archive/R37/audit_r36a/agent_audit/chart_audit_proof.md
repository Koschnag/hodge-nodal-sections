# R36: unabhängiger exakter Abschluss des vorbereiteten R35-Charts

**Datum:** 5. Dezember 2026. **Prüfrolle:** unabhängiger Audit-Agent.

## 1. Aussage und genauer Geltungsbereich

Sei K ein algebraisch abgeschlossener Körper der Charakteristik null. Betrachte

\[
 f_0=xy,\quad f_1=x^2+bxy+y^2,\quad f_2=x^2-bxy+y^2,
 \quad f_3=x^2+cxy+dy^2,\quad f_4=x^2+exy+hy^2.
\]

Es gibt keine solche Konfiguration, welche gleichzeitig die folgenden Bedingungen erfüllt:

1. Die fünf Quadriken besitzen insgesamt zehn verschiedene projektive Nullstellen.
2. Ihre fünften Potenzen spannen einen vierdimensionalen Raum; die eindeutige Relation besitzt fünf von null verschiedene Koeffizienten.
3. Das Produkt P=∏f_i liegt in diesem Raum.
4. Δ=50b(2b²−2c²−d+1)≠0 und d−1≠0.

Der Formenrang drei folgt auf diesem Chart bereits aus d−1≠0. Dies ist ein **überprüftes lokales Ausschlussergebnis**. Der Fall e=−c verwendet ausdrücklich den bereits in R34 bewiesenen und in R35 unabhängig geprüften Satz über den trivialen Formenstabilisator unter den Voraussetzungen 1–3 zusammen mit dem hier ebenfalls erfüllten Formenrang drei. Dieser frühere Satz ist eine elementare Aussage über binäre Formen, keine Hodge- oder Chow-Vermutung. Die übrigen Fälle werden hier durch neue kleine Determinanten- und Resultantenzertifikate ausgeschlossen. Kein Anspruch auf Abdeckung anderer Charts oder auf eine Lösung der allgemeinen Hodge-Vermutung.

## 2. Äquivalenz der vierzehn Gleichungen und der offenen Faktoren

Die Zeilen von M seien die Koeffizienten von x^(10−j)y^j, j=0,…,10; seine Spalten sind f_i^5. Setze J=M[{0,1,2},{1,2,3}], u=adj(J)·M[{0,1,2},4] und v=adj(J)·P[{0,1,2}]. Direkt gilt det J=Δ. Setze

\[
 A=\Delta M_4-M_{1,2,3}u,\qquad
 R=\Delta P-M_{1,2,3}v.
\]

Die vierzehn vorbereiteten Gleichungen sind A_j=R_j=0 für j∈{3,4,6,7,8,9,10}. Die Zeilen 0,1,2 verschwinden identisch. Da f_0^5 ausschließlich in Zeile 5 einen Koeffizienten besitzt, sind die verbleibenden Gleichungen auf Δ≠0 genau äquivalent zu

\[
 M(-A_5,-u_1,-u_2,-u_3,\Delta)^t=0,
 \quad
 M(R_5,v_1,v_2,v_3,0)^t=\Delta P.
\]

Die vier Spalten M_0,M_1,M_2,M_3 sind unabhängig: eine Relation ihrer Kopfzeilen erzwingt wegen J zunächst die letzten drei Koeffizienten null und dann den ersten. Daher ist der Potenzrang genau vier, sobald die sieben A-Gleichungen gelten. Der volle Träger der eindeutigen Relation entspricht genau A_5u_1u_2u_3Δ≠0.

Die übrigen offenen Faktoren im R35-JSON sind d−1, die fünf Diskriminanten und die zehn homogenen paarweisen Resultanten. Für zwei Quadriken (a,b,c) und (A,B,C) wurde unabhängig die Formel

\[
 \operatorname{Res}=(aC-cA)^2-(aB-bA)(bC-cB)
\]

verwendet. Nichtverschwindende Diskriminanten und Resultanten sind exakt äquivalent zu den zehn verschiedenen projektiven Nullstellen; die homogene Formel schließt auch Nullstellen im Unendlichen korrekt ein. Der Formenrang drei folgt aus dem Minor det(f_0,f_1,f_3)=1−d in der Basis (x²,xy,y²).

Falls zusätzlich eine Produktdarstellung mit fünf von null verschiedenen Koeffizienten verlangt wird, folgt deren Existenz aus der vollen Potenzrelation: Die Darstellungen bilden eine affine Gerade mit Richtungsvektor der vollen Relation, und über dem unendlichen Körper K sind nur endlich viele Parameterwerte durch einen verschwindenden Koeffizienten ausgeschlossen.

Die Saturation des vierzehn-Gleichungs-Ideals durch das Produkt dieser offenen Faktoren ist deshalb die richtige algebraische Formulierung genau dieses Charts. Ein geometrischer Leerheitsbeweis über der algebraischen Abschließung impliziert per Nullstellensatz, dass diese Saturation das Einsideal ist. Eine riesige explizite multivariate Bézout-Identität wird hier nicht behauptet; der folgende endliche Fallbeweis liefert den Leerheitsnachweis mit kleinen nachprüfbaren Zertifikaten.

## 3. Erste vollständige Fallzerlegung

Eine direkte Koeffizientenidentität ergibt

\[
 R_{10}=10b(c+e)(d-1)\Phi_5(d),\qquad
 \Phi_5(d)=d^4+d^3+d^2+d+1.
\]

Wegen b(d−1)≠0 gilt daher e=−c oder Φ₅(d)=0.

### Fall e=−c

Die vorbereitete Produktdarstellung erfüllt v_3=−10b(c+e) und v_1+v_2=10b(c+e). Damit liegt P im Spann von (xy)^5 und f_1^5−f_2^5 und ist unter T(x,y)=(−x,y) ungerade. Andererseits gilt exakt

\[
 P(x,y)+P(-x,y)=2c(h-d)x^2y^4f_1f_2.
\]

Folglich c(h−d)=0. Bei c≠0 ist h=d; T vertauscht dann die Formlinien von f_1,f_2 und von f_3,f_4. Bei c=0 ist auch e=0; T vertauscht f_1,f_2 und fixiert die drei übrigen Formlinien. Beide Möglichkeiten geben eine nichttriviale projektive Involution im Formenstabilisator und widersprechen dem ausdrücklich herangezogenen R34/R35-Stabilisatorsatz. Damit ist dieser gesamte Zweig ausgeschlossen.

## 4. Primitiver fünfter Zweig

Nun seien Φ₅(d)=0 und c+e≠0. Das Polynom Φ₅ ist über Q irreduzibel; d ist also eine primitive fünfte Einheitswurzel. Aus

\[
 A_{10}=\Delta(h^5-1)-u_3(d^5-1)
\]

folgt h^5=1. Da K algebraisch abgeschlossen ist und d primitiv ist, gilt h∈{1,d,d²,d³,d⁴}.

### Ausschluss h=1

Bei h=1 sind f_0^5,f_1^5,f_2^5,f_4^5 unter x↔y invariant. Da der Relationskoeffizient von f_3^5 von null verschieden ist, müsste auch f_3^5 invariant sein. Seine ersten zwei Differenzen entgegengesetzter Koeffizienten sind aber

\[
 5c(1-d^4),\qquad 5(d+2c^2)(1-d^3).
\]

Die erste erzwingt c=0; die zweite wäre dann 5d(1−d³)=0. Beides zusammen ist für eine primitive fünfte Einheitswurzel unmöglich.

## 5. Drei lineare Determinantenzertifikate: h=d^k, k=1,2,3

Setze B=b², C=c² und D=2B−2C−d+1. Aus Δ≠0 folgen b≠0 und D≠0. Es gilt die genaue Produktidentität

\[
 R_9=50b\{D(dh-1)+c(c+e)(d^4-1)\}.
\]

Für k=1,2,3 ist d^(k+1)−1≠0. Wegen D≠0 erzwingt R_9=0 daher c≠0. Wir dürfen folglich

\[
 w=1+e/c,\qquad
 \alpha_k=\frac{d^{k+1}-1}{1-d^4}
\]

setzen. Der Nenner 1−d⁴ ist von null verschieden, und R_9=0 ist äquivalent zu Cw=α_kD. In Q[d]/(Φ₅) gilt

\[
 \alpha_1=d^2+d,\quad \alpha_2=d^3+d^2+d,\quad \alpha_3=-1.
\]

Ersetze nun in R_3,R_7,R_8 jeweils h durch d^k, e durch (w−1)c, B durch C+(d−1+D)/2 sowie w durch α_kD/C; reduziere Koeffizienten modulo Φ₅. Nach den Skalierungen

\[
 \frac{R_3}{25bD},\qquad
 \frac{R_7}{25bD},\qquad
 \frac{C R_8}{50bcD}
\]

erhält man drei lineare Gleichungen N_k(C,D,1)^t=0. Jede Teilung ist zulässig: Es werden ausschließlich die nachgewiesenen Nichtnullgrößen b,c,C,D,1−d⁴ und rationale Konstanten verwendet. Das Einführen B=b² und C=c² vergrößert allenfalls die Menge erlaubter B,C; ein Widerspruch in diesem größeren Raum genügt.

Die drei vollständig ausgeschriebenen Matrizen sind

\[
N_1=\begin{pmatrix}
-8&-3&6d^3-5d-1\\
-10d^2-8d-10&-d^2-2&-11d^3-11d^2-12d-6\\
-2d^3-4d^2-4d&d^3-d&-d^3-d^2+d+1
\end{pmatrix},
\]

\[
N_2=\begin{pmatrix}
-8&-3&-6d^3-4d^2-13d-7\\
-6d^3-8d^2-8d-6&-d^3-2&-8d^3-11d^2-3d-3\\
-4d^3-3d^2-3d&-d^3-d^2-2d-1&d^2+2d+2
\end{pmatrix},
\]

\[
N_3=\begin{pmatrix}
-8&-3&2d^3-7d+5\\
2d^3-2d^2+2d&d^3+d^2+d-1&-11d^3-5d^2-3d-6\\
-d^3-d+2&1-d&d^3+d^2+2d+1
\end{pmatrix}.
\]

Die modulo Φ₅ reduzierten Determinanten lauten

\[
 \delta_1=-2(43d^3-14d-14),\quad
 \delta_2=6d(17d^2+26d+17),\quad
 \delta_3=-2(21d^2+13d+21).
\]

Keine verschwindet an einer Nullstelle des irreduziblen Φ₅: Jede ist ein von null verschiedenes rationales Polynom von Grad kleiner vier. Zusätzlich wurden die folgenden expliziten Inversen modulo Φ₅ nachgerechnet:

\[
\begin{aligned}
\delta_1^{-1}&=7d^3/2255-43d^2/4510+7d/2255,\\
\delta_2^{-1}&=-13d^3/165-17d/330-17/330,\\
\delta_3^{-1}&=-13d^3/1090+4d^2/545+4d/545-13/1090.
\end{aligned}
\]

Damit würde N_k(C,D,1)^t=0 jeweils (C,D,1)^t=0 erzwingen. Die letzte Koordinate ergibt den Widerspruch 1=0. Alle drei Fälle sind ausgeschlossen.

## 6. Letzter Fall h=d⁴

Nun ist dh=1. Die Gleichung R_9=0 erzwingt c(c+e)=0; wegen c+e≠0 folgt c=0 und e≠0. Nach Reduktion modulo Φ₅ liefern R_3/(50b)=0 und R_8/(50be)=0 die beiden Gleichungen

\[
 Q=-6B^2-2Bd^3-2Bd^2+3Bd-9B-d^3-2d^2+2d-4=0,
\]

\[
 L=2Bd-2B-d^3-2d^2-2=0.
\]

Ihre Resultante in B ist modulo Φ₅ gleich

\[
 \operatorname{Res}_B(Q,L)=2d^3+14d+14\ne0.
\]

Ein explizites Inverses modulo Φ₅ ist −(7d³+d²+7d)/110. Ein gemeinsamer Wert B würde die Resultante null machen, also gibt es keinen solchen Wert. Auch hier wurde lediglich durch b und e geteilt, deren Nichtverschwinden zuvor bewiesen wurde.

Unabhängige Kreuzprüfung: Die alternative Wahl R_4/(50be) und −R_8/(50be) ergibt

\[
 Q'=-3B^2+3B(d-1)+d^2-d,\quad
 L'=2(1-d)B+d^3+2d^2+2,
\]

mit Resultante −34d³+20d²−23d+2 modulo Φ₅, ebenfalls von null verschieden. Diese vom koordinierenden Agenten erhaltene Rechnung wurde unabhängig aus den vorbereiteten Produktgleichungen verifiziert.

## 7. Tatsächlich ausgeführte Prüfungen und Primärquelle

`audit_chart.py` rekonstruiert alle fünf Quadriken und die elfzeilige Koeffizientenmatrix von Grund auf. Es vergleicht alle vierzehn Gleichungen, die fünf Relationskoeffizienten, die fünf besonderen Produktkoeffizienten, alle Diskriminanten, alle homogenen Resultanten und sämtliche offenen Faktoren mit einer bytegetreuen Kopie des R35-Eingabesystems. Es prüft die Zwischenidentitäten und erzeugt die drei linearen Matrizen direkt aus den Koeffizienten, ohne die angezeigten Matrizen als Eingabe zu verwenden. Anschließend prüft es Determinanten, explizite Inversen und beide k=4-Resultanten exakt.

Zusätzlich wurde die vom anderen Eliminationsagenten abgeleitete k=2-Resultante 20(7d³+7d²+1) unabhängig nachgerechnet; dieser alternative Beweisweg ist für den vorstehenden Hauptbeweis nicht erforderlich. Alle Rechnungen verwenden rationale Polynom- und Quotientenringarithmetik in SymPy. Es wurden weder numerische Muster noch erfolglose endliche Punktsuchen als Beweis verwendet. Ein anfänglicher technischer Assertionsfehler durch nicht expandierte Koeffizientenextraktion wurde durch explizites Expandieren korrigiert; keine mathematische Formel musste geändert werden. Die abschließende Anzahl bestandener Assertions steht im erzeugten JSON und im Ausführungsprotokoll.

**Geprüfte Primärquelle:** Maciej Ulas, [arXiv:2401.17369](https://arxiv.org/pdf/2401.17369), §3, PDF-Seiten 3–4. Dort wird ein eingeschränkter Ansatz untersucht; zwei quadratische Eliminantenfaktoren werden wegen der Rationalitätsannahme verworfen. Der Autor erwähnt Lösungen über nichttrivialen algebraischen Erweiterungen. Diese Rationalitätsargumente wurden hier ausdrücklich nicht auf komplexe Parameter übertragen. Der obige Ausschluss arbeitet stattdessen über einem beliebigen algebraisch abgeschlossenen Körper der Charakteristik null.

**Genau nächster Test:** Außerhalb dieses abgeschlossenen offenen Charts die komplementären Randfälle Δ=0 beziehungsweise d=1 separat vollständig nach ihren tatsächlichen Rangbedingungen zerlegen. Die im vorliegenden Beweis verwendeten Divisionen dürfen dort nicht übernommen werden. Keine pauschale Behauptung über die Randfälle wird aus diesem Ergebnis abgeleitet.
