# R15 — Zertifizierter Ausschluss invarianter Hodge-Linien bis Norm 1000 und Galoiszählung

**Datum:** 5. Dezember 2026. Die Abschnitte 1 und 2 reproduzieren Teile von R14 unabhängig; die höherdimensionalen exakten Rangzählungen in §1 und die schärferen Schranken und rationalen Intervalltests in §3.2–3.4 sind die neuen Befunde von R15. §3.1 reproduziert R14.4. Die R14-Acht-Defekt-Rechnung bleibt als vorbestehender Befund erhalten, nicht als in R15 unabhängig auditiert. Die folgenden Resultate sind Herleitungen innerhalb dieser Arbeit, nicht extern begutachtete oder als neu in der Literatur bestätigte Resultate. Die allgemeine rationale Hodge-Vermutung bleibt offen.

## 1. Vollständiger Jet-Beweis für sehr allgemeine Dworkfasern

### Aussage und Voraussetzungen

Sei d≥4 gerade, n=d−2=2m, B=C\{ψ: ψ^d=1}, Xψ={Fψ=Σ x_i^d−dψ M=0} in P^(d−1), M=Π x_i, i=0,...,d−1. G=ker(Π: μ_d^d→μ_d)/μ_d, wobei die letzte Gruppe die skalare Diagonale ist. V=R^n f_*Q_prim ist die polarisierte rationale VHS auf B. Über K=Q(ζ_d) zerlege V in die G-Charaktere. Ein Charakterblock heißt rein, wenn sein gesamtes Hodgeprofil (m,m) ist. Sei W_Q die Summe der rationalen Charakterorbitblöcke, deren sämtliche K-Charaktere rein sind.

**Satz (eigene Herleitung):** Außerhalb einer höchstens abzählbaren Teilmenge von B gilt Hdg_Q(Vψ)=W_Q,ψ. In jeder Faser ist W_Q,ψ von reinem Typ (m,m). Der Satz klassifiziert die sehr allgemeinen rationalen Hodgeklassen, behauptet aber für d>6 keine Algebraizität dieser reinen Blöcke.

### Beweis

Am Fermatpunkt sind die Griffiths-Residuen

  ω_e=Res(x^e Ω/F_0^(q+1)), 0≤e_i≤d−2, Σe_i=dq,

Basis der primitiven Kohomologie, mit Hodgegrad (n−q,q). Das folgt aus R_F=C[x_i]/(x_i^(d−1)) und Griffiths' Residuensatz; die volle Diagonalgruppe am Fermatpunkt trennt jede dieser Basisrichtungen durch ihren eindeutigen Charakter a=e+(1,...,1). Daher ist der tatsächliche Residuenvektor dort rein vom angegebenen Typ, nicht nur sein Bild im assoziierten graduierten Raum. Die Einschränkung auf G identifiziert a,a+k(1,...,1) modulo d. Die gültigen Lifts haben sämtliche Einträge in {1,...,d−1}. In jedem G-Block sind die Dimensionen der Hodgegrade auf der glatten zusammenhängenden Basis konstant, weil die endliche Gruppe durch globale Automorphismen wirkt und ihre idempotenten Projektoren die Hodgeunterbündel aufspalten.

Wähle e mit q<m in einem nichtreinen Block. Die holomorphe Residuenfamilie ω_e(ψ) ist eine Sektion von F^(m+1)V_C. Für k=0,...,d−1 gilt

  ∇_∂ψ^k ω_e |_(ψ=0) = d^k (q+k)!/q! · Res(x^(e+k·1) Ω/F_0^(q+k+1)).

Bei F_0=Σx_i^d reduziert Griffiths' Polreduktion einen Exponenten E_i≥d−1 durch die Ableitung von x_i^(E_i−d+1), mit Faktor (E_i−d+1)/(d(p−1)), und Polordnung p→p−1. Dies ist die algebraische de-Rham-Identität [Σ G_i ∂_iF / F^p]=[Σ ∂_iG_i / ((p−1)F^(p−1))] nach Multiplikation mit Ω. Für E_i=d−1 ist der Faktor null. Da E_i≤2d−3, wird je Variable höchstens einmal reduziert. Bei einem gültigen Lift ist jeder Faktor ungleich null; der reduzierte Exponent ist e'_i=(e_i+k) mod d, und bei r=Σ floor((e_i+k)/d) ist q'=q+k−r≥0. Die exakte reduzierte Vorzahl ist

  d^(k−r) q'!/q! · Π_(e_i+k≥d)(e_i+k−d+1) ≠ 0.

Damit treffen die d Jets genau sämtliche gültigen Lifts des G-Blocks, inklusive möglicher Lücken durch Exponenten d−1. Keine Irreduzibilität oder ihr Erhalt unter endlichem Basiswechsel wird benötigt. Hat der nichtreine Block nur Hodgegrade q≥m und mindestens einen q>m, dann hat sein inverser Charakterblock einen Hodgegrad <m. Komplexe Konjugation in der Betti-VHS vertauscht diese Blöcke und gibt dieselbe Aussage mittels konjugierter Jets. Insgesamt spannen die Jets und ihre Konjugierten aller gewählten Formen am Fermatpunkt genau den gesamten nichtreinen Teil. Die reine und die nichtreine Summe sind orthogonal: die Cup-Produkt-Paarung verbindet nur inverse Charaktere, und Reinheit ist unter Inversion stabil. Auf dem nichtreinen Teil ist die Paarung deshalb nichtentartet.

Sei v eine rationale flache Klasse auf der universellen Überlagerung von B. Ist sie auf einer nichtleeren offenen Menge Hodge, so verschwindet ihre Paarung mit F^(m+1) identisch (holomorpher Identitätssatz), insbesondere am Lift des Fermatpunktes und in sämtlichen Jets. Da v reell ist, verschwinden auch die Paarungen mit den konjugierten Jets. Die nichtentartete Paarung zwingt alle nichtreinen Charakterkomponenten von v zu null. Ein rationaler Vektor hat Galois-kovariante Komponenten unter Gal(K/Q), also kann er nur in ganzen Charakterorbits liegen, deren jeder Charakter rein ist. Dies ergibt v∈W_Q. Die Umkehrung gilt faserweise, da W_Q rein ist. Der Hodgeort jedes anderen rationalen flachen Vektors ist eine diskrete analytische Teilmenge der universellen Überlagerung; sie ist abzählbar. Rationale Vektoren sind abzählbar, die Überlagerung einer endlich punktierten Ebene ist zweitabzählbar. Projektion der Vereinigung ergibt höchstens abzählbar viele Ausnahmeparameter. Damit ist der Satz bewiesen.

### Exakte Rechnungen

hodge_r15_pruefung.py enumeriert alle 2605 Fermatlifts der Sextik und ihre 1296 G-Charakterblöcke. Die Profile (Liste der q, gefolgt von der Blockanzahl) sind:

| q-Profil | Anzahl |
|---|---:|
| 0,1,2,3,4 | 1 |
| 1,2 | 120 |
| 1,2,2,3 | 35 |
| 1,2,3 | 270 |
| 2 | 360 |
| 2,2 | 360 |
| 2,2,2 | 30 |
| 2,3 | 120 |

Die 1435 nichtreinen Fermatlifts wurden alle durch nichtverschwindende Jets oder ihre Konjugierten erreicht; 1170 bleiben rein. Für d=6 ist Gal(Q(ζ_6)/Q)={±1}, also reine komplexe = reine rationale Rangdimension. Die bereits in R13 explizit algebraisch erzeugten 1170 Klassen und h² liefern folglich auf jeder sehr allgemeinen Dwork-Sextik alle rationalen Hodgeklassen (Dimension 1171). Dies ist keine Aussage über jeden Ausnahmeparameter.

Die Galois-Bedingung ist wesentlich. Exakte Multimengen-Enumeration mit Multinomialgewichten ergibt:

| d | primitive Dimension | reiner komplexer Rang | reiner rationaler Rang |
|---|---:|---:|---:|
| 4 | 21 | 18 | 18 |
| 6 | 2605 | 1170 | 1170 |
| 8 | 720601 | 158760 | 73080 |
| 10 | 348678441 | 36401400 | 11907000 |

Beispiel d=8: a=(1,1,2,4,4,6,7,7) hat q-Profil (3,3,3). Sein Galoiskonjugat 3a mod 8 hat q-Profil (3,4,2) (in Verschiebungsreihenfolge). Der reine komplexe Block enthält daher für sich keine nichtnull rationale Klasse. Das verhindert eine falsche Verallgemeinerung des Sextikarguments auf alle geraden Dimensionen. Das Programm zählt nach Multimengen der gültigen Lifts, gewichtet mit d!/Π multiplicity!, und prüft unabhängig die Gesamtdimension ((d−1)^d+d−1)/d aus dem Einheitswurzelfilter. Die rationale Hodgeklassendimension ist nicht die komplexe Hodgezahl.

## 2. Stärkerer Satz aus einer bereits veröffentlichten Primärquelle

Chatzistamatiou, *First coniveau notch of the Dwork family and its mirror*, Math. Res. Lett. 16 (2009), 563–575, Theorem 2.3 und Proposition 1.2, https://arxiv.org/abs/0804.2472 (arXiv:0804.2472v3). Im Original-PDF wurden die Definition effektiver Motive, Proposition 1.2 samt Beweis und Theorem 2.3 überprüft. Für jede glatte Dworkfaser über C gilt mit dem algebraischen Gruppenmittelprojektor P_G:

  h(X) ≅ (X,P_G) ⊕ N' ⊗ Q(−1),

wobei N' ein effektives rationales Chow-Motiv ist. Dies ist ein Satz über algebraische Korrespondenzen, nicht lediglich eine Hodgezerlegung. Der Autor beweist es mittels CH_0 über Körpererweiterungen und einer motivischen Faktorisierung durch eine glatte Alteration eines Divisors. Keine allgemeine Hodge-Vermutung wird vorausgesetzt.

Für die Vierfalt Xψ ist das nichtinvariante H^4 damit ein algebraischer direkter Summand der Gestalt H²(N')(−1). Schreibe N'=(Y,Q) für einen effektiven Chow-Projektor auf einer glatten projektiven (ggf. disjunkten) Varietät Y. Eine rationale (2,2)-Klasse im Komplement von P_G besitzt unter der inversen algebraischen Korrespondenz eine rationale (1,1)-Klasse in Q H²(Y). Der Lefschetzsche (1,1)-Satz repräsentiert diese durch rationale Divisorklassen. Anwendung der vorwärts gerichteten Korrespondenz ergibt eine rationale algebraische Flächenklasse auf X. Damit sind **auf jeder glatten endlichen Dwork-Sextik sämtliche nichtinvarianten rationalen Hodgeklassen algebraisch**, auch diejenigen in variierenden Blöcken an Ausnahmeparametern.

Das ist eine Folgerung eines bekannten Motivsatzes, kein Neuheitsanspruch. Die expliziten R13-Zyklen sind dadurch nicht wertlos, aber ihre Existenz ist als Spezialfall bereits abstrakt gesichert. Für eine glatte projektive Auflösung des Spiegelquotienten gilt derselbe Schluss für das entsprechende Lefschetz-getwistete Komplement aus Theorem 2.3. Insbesondere ist die rationale HC für Xψ äquivalent zur HC für eine solche Spiegelauflösung, weil der identische invariante Chow-Summand der einzige mögliche verbleibende Träger einer nichtalgebraischen Hodgeklasse ist.

Der invariante primitive Block hat Rang fünf und Hodgeprofil (1,1,1,1,1) (in q=0,...,4). Er enthält in jeder Faser höchstens eine rationale Hodge-Linie. Die Klasse h² ist bereits algebraisch. Somit reduziert sich die offene HC für jede einzelne Dwork-Sextik auf genau die Frage, ob ihre gegebenenfalls vorhandene invariante primitive rationale Hodge-Linie algebraisch ist. Der separate Hodgepunkt-Jetbeweis in §1 ist unabhängig von der Motivzerlegung und zeigt für sehr allgemeine Parameter das Fehlen dieser Linie. Keine Aussage über die Algebraizität einer konkret existierenden Linie außerhalb ψ=0 wurde bewiesen.

## 3. Neue rigorose arithmetische Schranke im invarianten Block

### Voraussetzungen aus dem Forschungsstand

R05.4 liefert die geometrische rationale Basis (α,β₀,β₁,β₂,β₃) und ihre tatsächliche geometrische Gram-Matrix G. R09/R11 identifizieren P=f₂, B=P−2D, N=B(−ψ), D=Σ_{j=0}^4(−1)^j d_j f_j mit den dort hergeleiteten Gamma-Koeffizienten. R11/R13 zeigen für 0<ψ<1: die Hodge-Linie ist normiert h=Aα+Cβ₀+β₃, mit r=B/P, s=N/P, C=−s_r, A=r s_r−s. Es gilt r'>0, C'<0, r läuft von −∞ bis 1, C von −1 bis −∞, A'=−r C'. Insbesondere s_r=−C>1. Die vorliegende Rechnung verwendet diese früher dokumentierten analytischen und geometrischen Sätze, ersetzt ihre Beweise nicht und verwendet keine Hodge-Vermutung. Die rationale Basis, Gram-Matrix und Monodromiematrizen werden exakt erneut algebraisch geprüft.

### 3.1 Koordinatengitter und erste Normsperre

Sei L=Zα⊕Zβ₀⊕Zβ₁⊕Zβ₂⊕Zβ₃. Das ist ein rationales Koordinatengitter, nicht als integrales Betti-Gitter identifiziert. Die in R05.4 gegebene Companionbasiswechselmatrix K hat det K=243. Die sechs Konifoldreflexionen T_j und die Deckrotation A_0 haben in L ganzzahlige unimodulare Matrizen, die G erhalten (alle sieben Matrizen exakt im JSON). Insbesondere liegt die gesamte geometrische Monodromiebahn von α in L und hat Q=1/6. Die Deckrotation überträgt die Aussage auf die sechs offenen radialen Segmente ζ_6^j(0,1), einschließlich aller dort möglichen Monodromiemarkierungen von L.

Ein primitiver Gitterrepräsentant einer dortigen rationalen Hodge-Linie ist ±(a,b,0,0,d), wobei a,b,d ganzzahlig, d≥1 und a/d=A, b/d=C sind. Setze u=−b−d≥1. Aus R13 A+C>61/3 folgt a=u+(64/3)d+t, t>0. Direkt aus der Gram-Matrix:

  18 Q = (640/3)d²+128dt+(640/3)du+3t²+64tu+64u².

Für d=1 ist t≥2/3 (a ganzzahlig); bei d≥2 genügt das Weglassen der positiven t-Terme. Somit Q≥310/9. Die gesamte Monodromiebahn von α ist damit auf den offenen sechs radialen Segmenten ausgeschlossen, nicht bloß ein endlicher Satz von Wörtern. Diese Schranke wird im nächsten Schritt deutlich verschärft.

### 3.2 Globaler Höhenausschluss A>97/2

Aus A'=−r C' und dem strikten Anstieg von r folgt: A hat sein globales Minimum exakt an der eindeutigen Nullstelle ψ₀ von r. Dort ist A(ψ₀)=−s(ψ₀). Wegen s_r>1 ist s streng wachsend. Es reicht, eine einzige rationale Zahl x rechts von ψ₀ mit s(x)<−97/2 zu beweisen. Exakte Intervallrechnung bei x=777/1000 liefert:

  8/1000 < r(x) < 9/1000,
  −48572/1000 < s(x) < −48570/1000 < −97/2.

Auch r(776/1000)<0 ist exakt geprüft. Daraus folgt A(ψ)≥A(ψ₀)>−s(x)>97/2 für alle 0<ψ<1. **Jeder primitive ganzzahlige Koordinatenvektor einer Hodge-Linie hat daher |a|≥49.** Dies verschärft den R13-Höhenausschluss bis einschließlich 22 auf einen Ausschluss bis einschließlich 48, unabhängig von numerischer Kandidatensuche.

### 3.3 Vollständiger Ausschluss bis Koordinatennorm 1000

Aus der Gram-Matrix folgt alternativ direkt

  18 Q=3a²−1152d²+3u²+(58a−1152d)u.

Mit a>(97/2)d, d,u≥1 sind alle u-Terme strikt positiv; d≥2 impliziert 18Q>4(3(97/2)²−1152)>18000. Für Q≤1000 verbleibt d=1. Dann a≥49, u≥1, Q≥7744/18=3872/9; außerdem a≤79 (denn 3·80²−1152>18000) und u≤7 (Einsetzen a=49,u=8 überschreitet 18000). Das sind bewiesene globale Schranken, keine willkürlichen Suchgrenzen. Die direkte exakte Enumeration in diesem Rechteck mit 18Q≤18000 gibt 77 Kandidaten, und zwar nur b=−2,...,−7. Alle haben d=1 und sind somit primitiv.

Für jedes dieser sechs ganzzahligen b liefert die strenge Bijektivität von C genau einen Parameter. Das Programm beweist mittels rationaler Intervallhalbierung C(l)>b>C(h), sowie an beiden Enden dasselbe Vorzeichen von r. Da r monoton ist, ist A auf [l,h] monoton. Beide Endwerte werden exakt innerhalb desselben offenen Einheitsintervalls eingeschlossen:

| b=C | strikt bewiesenes Intervall für A(C⁻¹(b)) | Anzahl Normkandidaten |
|---:|---|---:|
| −2 | (73,74) | 25 |
| −3 | (56,57) | 19 |
| −4 | (51,52) | 14 |
| −5 | (49,50) | 10 |
| −6 | (48,49) | 6 |
| −7 | (48,49) | 3 |

Damit ist jeder der 77 Kandidaten ausgeschlossen. **Satz:** Eine rationale Hodge-Linie des invarianten primitiven Blocks auf den sechs offenen radialen Segmenten besitzt, sofern sie existiert, einen primitiven Repräsentanten in L mit geometrischer Selbstschnittzahl Q>1000. Das gilt auch nach beliebigem geometrischem Monodromietransport des Koordinatengitters. Keine solche rationale Linie wurde gefunden. Die Zahl 1000 ist keine Schranke für die Norm eines beliebig rational skalierten Vektors, die tatsächliche integrale Betti-Kohomologie, Zyklusgrade oder für Parameter außerhalb dieser Segmente. Insbesondere ist sie kein Ausschluss aller rationalen Linien.

### 3.4 Warum die Intervalle beweiskräftig sind

hodge_r15_intervall.py verwendet ausschließlich Ganzzahlen und Fraction, mit nach außen gerundeten dyadischen Intervallen (Nenner 2^100). Gammawerte j/6, j=1,...,5, werden eingeschlossen über Γ(j/6)=6∫_0^∞ s^(j−1)e^(−s^6)ds. Auf [0,2] werden der gerade Taylorpolynomgrad 260 und der ungerade Grad 261 exakt integriert; der Lagrange-Rest hat für x≥0 das jeweilige Vorzeichen. Der Tail im Gamma-Integral ab t=64 ist ≤e^−64<2^−64, weil j/6≤1. Negative Argumente werden mit Γ(x+1)=xΓ(x) auf positive verschoben. π wird durch Machins Identität und alternierende Arctan-Reihen eingeschlossen. Die R11-Gammaformel ergibt die d_j, deren Positivität überprüft wird; d₂=16/3 wird zusätzlich durch das Intervall bestätigt und dann exakt eingesetzt. Für f_j und f'_j werden 141 Reihenterme summiert. Die Koeffizientenquotienten c_(n+1)/c_n<1 folgen aus den fünf größeren positiven Nennerfaktoren. Bei z=x^6<1 sind die Restterme also durch geometrische Reihen bzw. deren abgeleitete Reihe begrenzt, mit expliziten rationalen Fehlergrenzen. Der Wronskian ist in sämtlichen geprüften Intervallen strikt positiv; keine Division durch ein möglicherweise null enthaltendes Intervall. Die Bisection beendet einen Fall nur mit strikten Vorzeichen und einem A-Intervall ohne ganze Zahl. Alle exakten Endpunkte und die Fehlerintervalle stehen im JSON. Kein mpmath- oder Float-Wert ist Grundlage einer Beweisassertion.

## 4. Prüfstatus, Grenzen, nächste Forschungsfrage

Tatsächlich ausgeführt: hodge_r15_pruefung.py, hodge_r15_intervall.py und hodge_r15_intervall_audit.py, jeweils finaler Exitcode 0. Die unabhängige alternative Gamma-Einschließung benutzt Logkonvexität: für 0<x<1 gilt Γ(N)N^x/(1+x/N) ≤ Γ(N+x) ≤ Γ(N)N^x. Mit N=7^6 ist N^(j/6)=7^j rational; nach der Gamma-Rekursion wird damit Γ(j/6) durch rationale Produkte eingeschlossen. Die alternative Reihenschranke verwendet c_n≤1 statt des letzten Terms. Der erste Audit mit N=6^6 war für das nicht benötigte linke r-Vorzeichen und später für die A-Einschließung bei C=−7 zu breit (kein Gegenbeispiel, sondern unzureichende Intervallbreite). Nach Verfeinerung auf N=7^6 bestätigte der separate Rechenweg den globalen A-Ausschluss und alle sechs C-Brackets. Die Ausgaben und JSON-Zertifikate liegen bei. Keine parallelen KI-Agenten oder formalen Beweisassistenten waren in diesem Lauf aufrufbar; kein externes Peer Review behauptet. Der mittlerweile dauerhaft gespeicherte R14-Acht-Defekt-Pushforward bei ψ⁶=1/4 ist in Version 9 als R14.5 dokumentiert; die konkrete Schnittrechnung wird hier nicht als eigenständig verifiziert ausgegeben. Die Nichtinvarianten-Algebraizität folgt unabhängig davon aus §2.

**Priorisierter nächster Test (R16):** Der neue Normsatz schließt bereits sämtliche Linien mit einem primitiven Repräsentanten in L von Norm ≤1000 aus. Eine bloße Ausweitung desselben endlichen Suchlaufs ohne strukturellen Gewinn ist nicht die bevorzugte nächste Iteration. Suche stattdessen eine strukturelle arithmetische Beschränkung für A(C⁻¹(b))∈Q, b∈Q, b<−1, über die splitte rationale Spin-Form und die Perioden-Galoisstruktur; prüfe konkret, ob rationale Hodge-Endomorphismen J mit J²=dI,d>0 einen algebraischen Parameter erzwingen (nicht einfach eine allgemeine Periodenvermutung als Lemma einsetzen). Alternativ wähle einen in der Primärliteratur exakt identifizierten invarianten besonderen Hodgeparameter und konstruiere für seine Hodge-Linie einen echten Zyklus, statt die inzwischen abstrakt erledigten nichtinvarianten Blöcke weiter als Hauptproblem zu bearbeiten. Die Galois-Orbitbedingung in §1 ist bei jedem Transfer auf höhere Dimensionen zu beachten.

Quellen: Chatzistamatiou, arXiv:0804.2472, Theorem 2.3, Proposition 1.2 (Originaltext und relevante PDF-Seiten geprüft); P. A. Griffiths, *On the periods of certain rational integrals I, II*, Ann. Math. 90 (1969), 460–541, https://doi.org/10.2307/1970746 und https://doi.org/10.2307/1970747; die Residuenfiltration wurde zusätzlich in R. Villaflor Loyola, *Periods of complete intersection algebraic cycles*, §3, S. 6, https://arxiv.org/abs/1812.03964 am Original-PDF geprüft. Die Polreduktionsidentität in §1 wurde algebraisch hergeleitet.
