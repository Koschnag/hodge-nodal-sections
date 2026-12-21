# R37: Audit der Erweiterung auf \(a-1-2b^2=0\)

## Geprüfte Aussage

Die abgeschlossene Fallzerlegung kann unter den ursprünglichen Zehnnullstellen-, Potenzrang-vier-, vollen Relations- und Produktspannbedingungen mit der schwächeren offenen Voraussetzung

\[
bc\bigl(b^2-c^2-2d+2\bigr)\ne0
\]

formuliert werden. Der zusätzliche Faktor \(a-1-2b^2\) wird für den Ausschluss nicht benötigt. Der Potenzrang vier wird bei dieser stärkeren Formulierung ausdrücklich als Annahme behalten, da er am verschwindenden Vierzeilenpivot nicht mehr aus dessen Determinante folgt und für die verwendete R34-Abhängigkeit gebraucht wird.

Die Erweiterung betrifft nur diesen Faktor. Die Grenzfälle \(c=0\), \(b^2-c^2-2d+2=0\) und nichtmonische Koeffizientencharts werden dadurch nicht behandelt.

## Audit nach Beweisteilen

| Beweisteil | Verwendung des geraden Pivots | Ergebnis |
|---|---|---|
| Allgemeine Paritätsrekonstruktion von 14 rationalen Gleichungen | Teilt durch \(a-1-2b^2\) | Die behauptete Äquivalenz dieser Rekonstruktion bleibt auf den ursprünglichen offenen Pivot beschränkt. |
| Produktrest-Determinante und generische ungerade Reduktion | Verwenden \(b,c\) und den ungeraden Abstand \(b^2-c^2-2d+2\), keine Division durch den geraden Pivot | Die notwendigen Gleichungen bleiben gültig. |
| Zweig \(e=-c,h\ne d\) | Sechs Quartikidentitäten, \(C(d-1)(h-1)\)-Zertifikat, Endkoeffizienten | Keine Verwendung des geraden Pivots. |
| Gepaarter Endfall \(e=-c,h=d\) | R34-Symmetrieausschluss | Rang vier explizit voraussetzen; Formenrang-zwei-Unterfall separat durch Vandermonde ausgeschlossen. |
| Zweig \(h=d,e+c\ne0\) | Ungerade Minoren und direkte gerade Symmetriekoeffizienten | Keine Verwendung der rationalen Rekonstruktionsformeln für \(\rho_0\) oder \(\lambda_0\). |
| Zweige mit \(d=\pm1\), \(h=\pm1,\pm i\) | Direkte Minoren; in `finite_i_system.py` der Rest \(\det(J)T-M\operatorname{adj}(J)T\) | Dieser Rest ist auch bei singulärem \(J\) notwendig. Die anschließende Normierung teilt nur durch eine nichtnullige Konstante; die gesondert begründeten rationalen Substitutionsnenner sind keine geraden Pivotfaktoren. |
| Zweig \(h=-d,T_d=T_h=0\) | Endkoeffizienten oder explizites Einheitsideal in \(\mathbb Q[a,t]\) | Die vier geraden Gleichungen wurden ohne Division durch \(a-5\) erzeugt; auch dieser bei \(B=2\) gleich dem geraden Pivot liegende Faktor wird nicht benötigt. |
| Generische symmetrische gerade Gleichungen | Gekreuzte Multiplikation; \(R_j\) aus `generic_even_system.json` | Nur \(50K,50K,25K^2,5K^3\) wurden gekürzt. Keine Kürzung von \(J=K(a-1-2B)\). |
| Oktik- und Niedriggrad-Einheitszertifikate | \(Q_a\) und die gespeicherten notwendigen geraden Polynome | Direkte Polynomidentitäten; keine zusätzliche Pivot-Nichtnullbedingung. |

## Wesentliche algebraische Begründung

Mit \(\overline F=uG_a+vE_1(B)\), \(L=K(1+2B)\) und \(J=aK-L\) ergeben die ersten beiden geraden Zeilen

\[
\mathcal U=K\overline F_1-5L\overline F_0=5Ju,
\qquad K\mathcal V=K(5a\overline F_0-\overline F_1)=5Jv.
\]

Für jede weitere Zeile ist deshalb

\[
5JK\overline F_j-K\mathcal U G_{a,j}
 -\mathcal V\,K^2E_{1,j}=0.
\]

Dies ist eine polynomiale Notwendigkeit einschließlich \(J=0\). Dass die vier Bedingungen bei \(J=0\) möglicherweise zusätzliche Punkte zulassen, beeinträchtigt einen Ausschluss nicht: Die fertigen Einheitszertifikate schließen bereits die Nullstellen der notwendigen Bedingungen aus.

**Nicht zulässig wäre**, am singulären Pivot die zuvor rational rekonstruierten Relationskoeffizienten auszuwerten oder \(\mathcal U\ne0\) aus vollem Träger zu folgern. Die abgeschlossene Einheitsbeweiskette verwendet beides nicht. Ebenso wird \(\rho_1+\rho_2\ne0\) nicht vorausgesetzt.

## Quellen innerhalb des Reproduktionspakets

Geprüft wurden `agent_audit/generic_even_prepare.py` mit den tatsächlichen Kürzungslisten, `agent_audit/verify_generic_even.py`, die beiden abgeschlossenen eigenen Ausnahmebeweise, `agent_elimination/finite_i_system.py`, `agent_elimination/verify_finite_and_remainder.py`, `agent_elimination/generic_octic_even.py`, `agent_parity/verify_compact_reconstruction.py`, `agent_parity/verify_generic_cross_audit.py` und `agent_parity/generate_lowdegree_certificates.py`. Die vorbereitete rationale 14-Gleichungs-Rekonstruktion wird dabei von der späteren polynomialen Ausschlussbeweiskette ausdrücklich unterschieden.
