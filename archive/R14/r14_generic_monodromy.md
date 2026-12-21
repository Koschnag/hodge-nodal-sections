# R14 — Sehr allgemeine Dwork-Sextiken: Jetbeweis, tatsächliche Monodromie und rationale Hodge-Vermutung

4. Dezember 2026. Unabhängige Prüfung und Ausarbeitung des in der Hauptrechnung gefundenen Fermat-Jetarguments. Die Monodromie sämtlicher gemischter Charakterblöcke wird zusätzlich auf der wirklichen \(\psi\)-Basis überprüft. Kein Neuheitsanspruch; die allgemeine Hodge-Vermutung bleibt unentschieden.

**Spätere Literatureinordnung desselben Laufs:** Chatzistamatiou, Theorem 2.3 und Proposition 1.2, liefert zusammen mit Lefschetz (1,1) die Algebraizität jeder nichtinvarianten rationalen Hodgeklasse jeder glatten Dwork-Sextik. Mit Katz, Theorem 8.6, folgt der sehr-allgemein-Satz bereits aus bestehender Literatur. Der nachfolgende direkte Jetbeweis und die exakten Zeugen bleiben gültig; eine Erstentdeckung wird nicht beansprucht. Siehe r14_motivische_reduktion.md und r14_literaturprioritaet.md.

## 1. Präziser Satz

Sei

\[
X_\psi:\quad F_\psi=\sum_{i=0}^5x_i^6-6\psi M=0,
\quad M=\prod_{i=0}^5x_i,
\quad B=\mathbf A^1_\mathbf C\setminus\mu_6.
\]

Schreibe \(V=(R^4\pi_*\mathbf Q)_{\mathrm{prim}}\), und zerlege mittels der fasererhaltenden Diagonalgruppe \(G\) rational

\[
V=W_{\mathrm{pur}}\oplus V_{\mathrm{mix}},
\qquad \operatorname{rk}W_{\mathrm{pur}}=1170,
\quad \operatorname{rk}V_{\mathrm{mix}}=1435.
\]

Dabei ist \(W_{\mathrm{pur}}\) die Summe genau der durchgehend reinen \((2,2)\)-Charakterblöcke. Der in R13 geprüfte geometrische Satz besagt, dass \(W_{\mathrm{pur},\psi}\) für jeden \(\psi\in B\) durch rationale algebraische Flächenzyklen erzeugt wird.

**Satz.** Es gibt eine höchstens abzählbare Menge \(E\subset B(\mathbf C)\), sodass für jedes \(\psi\notin E\)

\[
H^4(X_\psi,\mathbf Q)\cap H^{2,2}(X_\psi)
=\mathbf Qh^2\oplus W_{\mathrm{pur},\psi}.
\tag{1}
\]

Der rationale Hodgeklassenraum in Grad vier hat dort Dimension 1171 und ist algebraisch erzeugt. Die rationale Hodge-Vermutung gilt somit in allen Kodimensionen für eine **sehr allgemeine Faser dieser Dworkfamilie**.

Der Beweis benötigt weder eine Annahme über mögliche Hodgepunkte im Rang-fünf-System noch eine ungeprüfte Irreduzibilität nach endlichem Basiswechsel. Es gibt unten zwei Absicherungen: einen direkten Jetbeweis und einen eigenständigen Monodromieausschluss auf der ursprünglichen Basis.

## 2. Vollständige Fermatcharakterbasis

Die primitiven Fermatlinien werden durch

\[
\mathcal A=\{a\in\{1,2,3,4,5\}^6:\ \sum a_i\equiv0\pmod6\}
\]

indiziert. Für \(q(a)=\sum a_i/6\) gehört die Linie zu Hodgegrad \((5-q(a),q(a)-1)\). Bei Einschränkung von der vollen Fermatdiagonalgruppe auf \(G\) werden genau die gemeinsamen Verschiebungen \(a\mapsto a+k\mathbf1\pmod6\) identifiziert. Ein gültiger Lift hat keine Nullkoordinate.

Die Menge hat 2605 Elemente. Genau 750 \(G\)-Charaktere mit Rangsumme 1170 besitzen ausschließlich \(q=3\). Die übrigen 546 Charaktere haben Rangsumme 1435. Die Muster bezeichnen gemeinsame Verschiebung und Permutation; die Hodgezahlen stehen in der Reihenfolge \((4,0),(3,1),(2,2),(1,3),(0,4)\):

| Muster | Charakterzahl | Rang je Charakter | Hodgezahlen | Rang im direkten Jetraum je Charakter | Dimension der echten \(\psi\)-Monodromiealgebra |
|---|---:|---:|---|---:|---:|
| 000000 | 1 | 5 | (1,1,1,1,1) | 5 | 25 |
| 000015 | 30 | 3 | (0,1,1,1,0) | 3 | 9 |
| 000024 | 30 | 3 | (0,1,1,1,0) | 3 | 9 |
| 000033 | 15 | 4 | (0,1,2,1,0) | 4 | 16 |
| 000114 | 60 | 3 | (0,1,1,1,0) | 3 | 9 |
| 000123 | 120 | 2 | (0,1,1,0,0) | 2 | 4 |
| 000222 | 20 | 4 | (0,1,2,1,0) | 4 | 16 |
| 000255 | 60 | 3 | (0,1,1,1,0) | 3 | 9 |
| 000345 | 120 | 2 | (0,0,1,1,0) | 0 | 4 |
| 001122 | 90 | 3 | (0,1,1,1,0) | 3 | 9 |

Diese Einteilung und die betreffenden Ränge wurden in einer unabhängigen vollständigen Enumeration erneut bestimmt. Die Darstellung der Charakter- und Hodgegrade entspricht Katz, Lemma 3.1; hier wird sie konkret für \(n=d=6\), \(W=(1,1,1,1,1,1)\) ausgewertet.

## 3. Exakte höhere Ableitungen und Reduktionskoeffizienten

Für \(a\in\mathcal A\) mit \(q=q(a)\le2\) betrachten wir die holomorphe Residuenklasse

\[
\omega_a(\psi)=\operatorname{Res}\frac{x^{a-\mathbf1}\Omega}{F_\psi^q}.
\]

Die Homogenitätsbedingung ist \(\deg x^{a-\mathbf1}=6q-6\). Nach der Pole-/Hodgefiltration liegt \(\omega_a\) in \(F^{5-q}\subset F^3\). Es gibt genau 427 solche Saatvektoren: einen mit \(q=1\) und 426 mit \(q=2\).

Da \(\partial_\psi F_\psi=-6M\), ergibt die Gauss–Manin-Ableitung exakt

\[
\nabla_{\partial_\psi}^{k}\omega_a(\psi)
=6^k(q)_k\operatorname{Res}
\frac{x^{a-\mathbf1+k\mathbf1}\Omega}{F_\psi^{q+k}}.
\tag{2}
\]

Das Vorzeichen ist positiv: Die Ableitung von \(F^{-q}\) enthält zwei Minuszeichen. Bei \(\psi=0\) kann jede Koordinate mit Exponent \(e_i\ge5\) einzeln reduziert werden. Die exakte Griffiths-Reduktion lautet

\[
\operatorname{Res}\frac{x^e\Omega}{F_0^p}
=\frac{e_i-5}{6(p-1)}
\operatorname{Res}\frac{x^{e-6\mathbf e_i}\Omega}{F_0^{p-1}}
\qquad(e_i\ge6),
\tag{3}
\]

während bei \(e_i=5\) die Klasse null ist. Dies folgt, indem man \(x^e=(x^{e-5\mathbf e_i}/6)\partial_iF_0\) in die Polordnungsreduktion einsetzt. Der Ableitungszähler verschwindet genau bei \(e_i=5\). Alle benutzten Nenner \(p-1\) sind positiv.

Für \(0\le k\le5\) ist pro Koordinate höchstens eine Reduktion nötig. Ist \(a_i+k=6\) für irgendein \(i\), ist der Jet exakt null. Andernfalls setze

\[
r=\#\{i:a_i+k>6\},\qquad q'=q+k-r,
\quad b_i=1+((a_i+k-1)\bmod6).
\]

Die vollständig reduzierte Klasse ist

\[
\left.\nabla^k\omega_a\right|_0
=C_{a,k}\operatorname{Res}\frac{x^{b-\mathbf1}\Omega}{F_0^{q'}},
\]

mit dem geschlossenen Koeffizienten

\[
\boxed{C_{a,k}
=6^{k-r}\frac{(q'-1)!}{(q-1)!}
\prod_{a_i+k>6}(a_i+k-6)>0.}
\tag{4}
\]

In (4) kürzen sich die Faktoren \((q)_k\) gegen die sukzessiven Polordnungsnenner. Die Formel wurde unabhängig für alle 2562 Fälle mit der schrittweisen Reduktion verglichen. Jeder gültige Lift hat einen nichtnull Koeffizienten; ungültige Lifts sind genau die Nullfälle.

Die Rechnung erfolgt in der tatsächlichen de-Rham-Kohomologie, nicht nur in einer assoziierten graduierten Hodgekomponente. Am Fermatpunkt ist der volle Diagonalcharakterraum jedes gültigen \(b\) eindimensional, sodass die reduzierte Monomklasse genau diese Fermatlinie trifft. Eine willkürliche rationale Markierung dieser komplexen Linien wird nicht benutzt.

## 4. Der Jetraum und seine Konjugierte erfassen den ganzen gemischten Raum

Sei \(D\subset V_{0,\mathbf C}\) der Spann der Jets aus (2) für die 427 Saatvektoren und \(0\le k\le5\). Für jeden festen \(G\)-Charakter mit nichtnull \(F^3\) genügt eine einzige Saatlinie: Die sechs Verschiebungen treffen alle gültigen Fermatlifts dieses Charakters. Nach (4) verschwindet keine gültige Zielkomponente.

Damit enthält \(D\) den gesamten \(G\)-Eigenblock, sobald dieser einen Hodgegrad mit \(p\ge3\) besitzt. Kein durchgehend reiner Block kann auftreten, weil die Saaten nicht vom Typ \((2,2)\) sind und die Ableitungen den \(G\)-Charakter erhalten.

Jeder gemischte Block besitzt entweder selbst einen Hodgegrad mit \(p\ge3\), oder sein komplex konjugierter Block besitzt einen solchen Grad. Die komplexe Konjugation schickt die Fermatlinie \(a\) auf die Linie \(6\mathbf1-a\), gegebenenfalls mit einem nichtnull Vergleichsskalar. Für die Spannaussage ist dessen Wert irrelevant. Folglich

\[
\boxed{D+\overline D=V_{\mathrm{mix},0,\mathbf C}.} \tag{5}
\]

Die exakte Enumeration bestätigt

\[
\dim D=1195,\qquad
\dim(D\cap\overline D)=955,\qquad
\dim(D+\overline D)=1435.
\]

Der einzige direkt fehlende Mustertyp ist \(000345\); seine 240 Dimensionen werden durch den konjugierten Typ \(000123\) erfasst. Der Hauptprüflauf zeigt darüber hinaus, dass Ableitungen bis Ordnung vier schon genügen. Für den hier geführten Beweis ist die gleichmäßige Schranke fünf ausreichend.

## 5. Kein reeller flacher gemischter Vektor bleibt auf einer offenen Menge Hodge

**Lemma.** Sei \(v\) eine reelle flache lokale Sektion von \(V_{\mathrm{mix}}\) auf einer nichtleeren offenen Teilmenge von \(B\). Wenn \(v_\psi\) dort überall vom Typ \((2,2)\) ist, dann ist \(v=0\).

**Beweis.** Setze \(v\) flach auf die universelle Überlagerung von \(B\) fort. Für eine reelle Klasse ist die Hodgebedingung äquivalent zu

\[
Q(v,F^3)=0,
\]

denn Realität liefert gleichzeitig die konjugierten Orthogonalitätsbedingungen. Diese Gleichungen sind holomorph. Ihr Verschwinden auf einer offenen Menge setzt sich durch den Identitätssatz auf der gesamten zusammenhängenden universellen Überlagerung fort. Wähle einen Lift des Fermatpunktes.

Die Flachheit von \(v\) und \(Q\) gibt aus \(Q(v,\omega_a)=0\)

\[
Q(v_0,\nabla^k\omega_a|_0)=0,
\]

also \(Q(v_0,D)=0\). Weil \(v_0\) und \(Q\) reell sind, folgt auch \(Q(v_0,\overline D)=0\). Nach (5) annihiliert \(v_0\) damit ganz \(V_{\mathrm{mix},0}\).

Die Einschränkung von \(Q\) auf diesen Raum ist nichtentartet. Tatsächlich paart \(Q\) nur inverse \(G\)-Charaktere; sowohl die reine als auch die gemischte Mustermenge ist inversionsstabil. Die beiden Summanden sind deshalb orthogonal, und beide tragen eine nichtentartete Einschränkung der primitiven Polarisation. Also \(v_0=0\), und Flachheit liefert \(v=0\). \(\square\)

Dies gilt insbesondere nach jedem endlichen Basiswechsel: Auf einer kleinen offenen Menge, auf der der Basiswechsel unverzweigt ist, wäre eine solche Sektion auch eine lokale Sektion der ursprünglichen Variation. Eine mögliche Zerlegung des lokalen Systems nach einem endlichen Cover kann folglich keinen durchgehend reinen mittleren Teil des gemischten Rests hervorbringen. Absolute Irreduzibilität unter allen endlichen Covers ist für diesen Schluss nicht erforderlich.

## 6. Abzählbare Ausnahme und Hodge-Vermutung für sehr allgemeine Fasern

Wähle eine abzählbare Überdeckung von \(B\) durch einfach zusammenhängende analytische Koordinatengebiete, auf denen die rationale Bettistruktur trivialisiert ist. Auf jedem Gebiet gibt es nur abzählbar viele rationale konstante Bettivektoren.

Für einen solchen Vektor mit nichtnull gemischter Komponente ist sein Hodgeort durch die holomorphen Gleichungen \(Q(v,F^3)=0\) gegeben. Er kann nach dem Lemma nicht das ganze Gebiet enthalten. Auf einer Riemannschen Fläche ist eine echte analytische Teilmenge diskret und damit abzählbar. Die Vereinigung über alle rationalen Vektoren und alle Gebiete bleibt abzählbar. Dies ergibt \(E\).

Außerhalb von \(E\) kann keine rationale Hodgeklasse eine nichtnull gemischte Projektion haben. Umgekehrt sind \(h^2\) und ganz \(W_{\mathrm{pur}}\) überall Hodge. Damit ist (1) bewiesen. Dieser Abzählbarkeitsschluss braucht keinen zusätzlichen CDK- oder Transzendenzsatz.

R13 stellt für jedes Element von \(W_{\mathrm{pur},\psi}\) einen rationalen algebraischen Zyklusspann bereit. Die nichtprimitive Klasse \(h^2\) ist algebraisch. Somit gilt die Hodge-Vermutung in Kodimension zwei für \(\psi\notin E\). In den übrigen Kodimensionen sind die geraden Kohomologiegruppen durch schwachen Lefschetz und Poincaré-Dualität eindimensional und von den entsprechenden Hyperflächenpotenzen erzeugt. Die Gleichung \(\int_Xh^4=6\ne0\) sichert dabei ausdrücklich das Nichtverschwinden von \(h^3,h^4\). Das beweist die behauptete rationale Hodge-Vermutung in allen Kodimensionen.

Die Quantoren sind wesentlich: \(E\) ist höchstens abzählbar, nicht als endlich oder algebraisch über \(\overline{\mathbf Q}\) bewiesen. Der Satz behauptet weder einen Zariski-offenen Bereich aller guten Parameter noch die Behandlung jedes transzendenten Parameters. Über zusätzliche Hodgeklassen in Ausnahmefasern sagt dieser Ausschluss nichts; die allgemeine Hodge-Vermutung bleibt offen.

## 7. Unabhängige tatsächliche Monodromieprüfung

Der ursprüngliche Monodromieauftrag lässt sich zusätzlich vollständig auf der \(\psi\)-Basis erfüllen. Die allgemeine Behauptung „irreduzibel nach dem Deszent, also nach dem Kummer-Pullback“ wird dabei ausdrücklich vermieden.

Katz, Theorem 5.3, identifiziert jeden nichtnull Eigenblock nach sechster Potenzabbildung mit der Hypergeometrie aus den gekürzten Listen

\[
\{0,1,2,3,4,5\}\setminus\{-a_i\},\qquad
\{-a_i\}\text{ mit einer gestrichenen Kopie je verschiedenem Wert}.
\]

Die Einträge werden durch sechs geteilt; die zweite Liste bleibt eine Multimenge. Der in Katz vorkommende arithmetische Konstantentwist ist auf einer geometrischen komplexen Basis trivial. Die Hypothesen sind hier \(n=d=6\), alle \(w_i=1\), \(\gcd(w_i)=1\), Charakterexponentensumme null und nichtnull Eigenblock. Die gekürzten Listen sind disjunkt.

Nach dem Koordinatenwechsel \(z=\psi^{-6}\) liefert Levelts Satz, in der Fassung Beukers–Heckman, Theorem 3.5, Companionmatrizen \(A,B\). Die Wurzeln von \(A\) sind die sechsfachen Einheitswurzeln aus der ersten Liste, die von \(B\) stammen aus der zweiten. Insbesondere \(A^6=I\). Mit \(C=A^{-1}B\) wird die tatsächliche \(\psi\)-Monodromie durch

\[
C_j=A^jCA^{-j},\qquad 0\le j\le5, \tag{6}
\]

erzeugt. Dies sind die geschlossenen Lifts der Konifoldschleifen; der zusätzliche Schreiergenerator \(A^6\) ist die Identität. Das Auffüllen des regulären Punktes \(\psi=0\) ändert deshalb das Bild nicht.

Das unabhängige Programm berechnet über \(K=\mathbf Q(\zeta_6)\), mit \(\zeta_6^2-\zeta_6+1=0\), die unitalen assoziativen Algebren der sechs Matrizen (6). In jeder der zehn gemischten Zeilen der Tabelle ist ihre Dimension genau \(r^2\). Also ist die erzeugte Algebra \(M_r(K)\), und nach Erweiterung auf \(\mathbf C\) bleibt sie die volle Matrixalgebra. Damit sind **alle gemischten komplexen \(G\)-Blöcke auf der tatsächlichen \(\psi\)-Basis absolut irreduzibel**.

Als gezielte Gegenkontrolle wurde der reine Musterblock \(002244\) mitgerechnet: Seine tatsächliche Algebra hat nur Dimension drei statt neun. Der bekannte Zerfall in drei Vorzeichenlinien nach dem Kummer-Pullback wird damit korrekt erkannt.

Katz, Lemmas 10.1–10.3, behandeln unmittelbar nur die Fälle mit höchstens einem mehrfach vorkommenden Restklassenwert. Dies deckt unter den gemischten Mustern nicht alle zehn Zeilen ab. Für die übrigen fünf wird keine zu starke Anwendung dieser Lemmas gemacht; gerade sie werden durch die vollständige Rechnung mit (6) erfasst.

Aus der tatsächlichen Irreduzibilität folgt ein zweiter Beweis des Lemmas aus §5: Der Monodromieorbit jeder nichtnull Charakterkomponente einer überall-Hodge-Sektion läge in der mittleren Hodgegruppe. Sein Spann wäre aufgrund der Irreduzibilität der ganze gemischte Eigenblock, der aber auch andere Hodgegrade besitzt. Der Jetbeweis liefert denselben Ausschluss ohne diese Monodromiegrundlagen und schließt außerdem die relevanten mittleren Teilstrukturen nach endlichen Basiswechseln unmittelbar aus.

Es wird nicht aus der tatsächlichen Irreduzibilität allein auf Irreduzibilität unter jeder endlich indizierten Untergruppe geschlossen. Eine solche zusätzliche Aussage wird hier nicht gebraucht und nicht behauptet.

## 8. Reproduktion und Primärquellen

- `r14_generic_jets_audit.py` und `r14_generic_jets_audit_output.json`: 427 Saaten, 2562 Jets, davon 1362 exakt null; sämtliche nichtnull Koeffizienten stimmen mit (4) überein. Alle 427 Saaten erreichen sämtliche gültigen Lifts ihres Charakters. Ränge 1195 und 1435 sind unabhängig bestätigt.
- `r14_psi_monodromy_audit.py` und `r14_psi_monodromy_audit_output.json`: exakte rationale Arithmetik im quadratischen Körper, Companionpaare, sechs tatsächliche Schleifen, volle Matrixalgebra für alle zehn gemischten Muster, reducibler Kontrollblock. Beide Programme sind mit Exitcode null abgeschlossen.
- Der separate Hauptprüflauf `hodge_r14_jetpruefung.py` arbeitet zusätzlich mit zwei Reduktionsreihenfolgen und zertifiziert eine nichtnull Jetquelle für jede der 1435 Ziellinien. Seine Daten werden nicht als Ersatz für den hier eigenständig ausgeführten Prüflauf verwendet.

Geprüfte Primärstellen:

1. Nicholas M. Katz, *Another Look at the Dwork Family*, Lemma 3.1, Theorem 5.3, §8 und Lemmas 10.1–10.3. Die Voraussetzungen und die Begrenzung der letztgenannten Lemmas wurden am Originaltext geprüft. https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf
2. Frits Beukers und Gert Heckman, *Monodromy for the hypergeometric function nFn−1*, Invent. Math. 95 (1989), Proposition 3.2 und Theorem 3.5. https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
3. Phillip A. Griffiths, *On the Periods of Certain Rational Integrals: I*, Ann. Math. 90 (1969), 460–495, §4 und Theorem 8.3 samt Formel (8.6): Polordnungsreduktion und Identifikation mit der primitiven Hodgefiltration. Die relevanten Originalseiten wurden über den indexierten PDF-Text geprüft. https://www.cimat.mx/~luis/seminarios/Teoria-de-Hodge/period_integral_I.pdf

Der analytische Identitätssatz, die Abzählbarkeitsargumentation und sämtliche konkreten Koeffizienten-/Rangrechnungen sind oben ausgeführt. Eine formale Beweisprüfung oder Literatur-Neuheit wird nicht behauptet.
