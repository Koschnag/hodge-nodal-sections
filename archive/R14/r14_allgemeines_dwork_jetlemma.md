# R14 — Allgemeines Jetlemma für gerade Dworkfamilien und rationaler Galoisabstieg

Unabhängige strukturelle Erweiterung des R14-Sextikarguments. Kein Algebraizitätssatz und kein Neuheitsanspruch. Die Aussage über rationale Klassen berücksichtigt ausdrücklich sämtliche Galoiskonjugierten der Charakterblöcke.

## 1. Familie, Charaktere und präzise Aussagen

Sei \(d=2p+2\), zunächst mit \(p\ge1\), und

\[
X_\psi:\quad F_\psi=\sum_{i=1}^{d}x_i^d-d\psi M=0,
\qquad M=x_1\cdots x_d,
\qquad B=\mathbf A^1_\mathbf C\setminus\mu_d.
\]

Die Fasern sind glatte projektive Varietäten der Dimension \(2p=d-2\). Setze

\[
V_\mathbf Q=(R^{2p}\pi_*\mathbf Q)_{\mathrm{prim}},\qquad
G=\ker(\mu_d^d\xrightarrow{\prod}\mu_d)/\mu_d,
\qquad K=\mathbf Q(\zeta_d).
\]

Die Gruppe \(G\) operiert faserweise, erhält die Hodgefiltration und kommutiert mit der Gauß–Manin-Verbindung. Über \(K\), und dann über \(\mathbf C\), zerfällt \(V\) in flache Eigenblöcke \(V_\chi\). Die Charaktere sind Restklassen von Vektoren mit Koordinatensumme null modulo \(d\), identifiziert unter gemeinsamer Verschiebung aller Koordinaten.

Am Fermatpunkt sind die primitiven Linien durch

\[
\mathcal A_d=\{a\in\{1,\ldots,d-1\}^{d}:\ \sum_i a_i\equiv0\pmod d\}
\]

indiziert. Für \(q(a)=\sum_i a_i/d\) besitzt die Linie Hodgegrad

\[
(d-1-q(a),q(a)-1).
\]

Die gültigen Lifts eines \(G\)-Charakters sind genau seine gemeinsamen Verschiebungen ohne Nullkoordinate. Ein nichtverschwindender Block heißt **rein**, wenn alle seine gültigen Lifts \(q=p+1\) besitzen. Die übrigen nichtverschwindenden Blöcke heißen gemischt. Diese Charakterbeschreibung und die faserweise konstanten Hodgezahlen sind Katz, *Another Look at the Dwork Family*, §3 und Lemma 3.1; hier wird \(n=d\) und \(W=(1,\ldots,1)\) eingesetzt.

Schreibe

\[
P_\mathbf C=\bigoplus_{\chi\ \mathrm{rein}}V_{\chi,\mathbf C},
\qquad
N_\mathbf C=\bigoplus_{\chi\ \mathrm{gemischt}}V_{\chi,\mathbf C}.
\]

**Satz A — komplexer Anteil.** \(P_\mathbf C\) ist das größte komplexe lokale Teilsystem von \(V_\mathbf C\), dessen Fasern überall vom Typ \((p,p)\) sind. Bereits jede lokale flache Sektion, die auf einer nichtleeren analytisch offenen Menge überall vom Typ \((p,p)\) ist, liegt in \(P_\mathbf C\).

**Satz B — rationaler Anteil.** Sei \(\mathscr O_{\mathrm{gut}}\) die Menge der Galoisbahnen \(O\) von \(G\)-Charakteren unter \(\operatorname{Gal}(K/\mathbf Q)\), für die **jeder** nichtverschwindende Block \(V_\chi\), \(\chi\in O\), rein ist. Dann ist

\[
P_\mathbf Q^{\mathrm{rat}}
=\bigoplus_{O\in\mathscr O_{\mathrm{gut}}}e_O V_\mathbf Q,
\qquad e_O=\sum_{\chi\in O}e_\chi\in\mathbf Q[G],
\tag{1}
\]

das größte rationale lokale Teilsystem mit durchgehendem Hodgegrad \((p,p)\). Faserweise gilt exakt

\[
P_\mathbf Q^{\mathrm{rat}}=V_\mathbf Q\cap P_\mathbf C.
\tag{2}
\]

**Korollar — sehr allgemeine rationale Hodgeklassen.** Es gibt eine höchstens abzählbare Menge \(E\subset B(\mathbf C)\), sodass für \(\psi\notin E\)

\[
H^{2p}(X_\psi,\mathbf Q)\cap H^{p,p}(X_\psi)
=\mathbf Qh^p\oplus P_{\mathbf Q,\psi}^{\mathrm{rat}}.
\tag{3}
\]

Die Aussagen bestimmen die rationalen Hodgeklassen sehr allgemeiner Fasern. Sie behaupten **nicht**, dass die Klassen in \(P_\mathbf Q^{\mathrm{rat}}\) durch algebraische Zyklen erzeugt werden.

## 2. Exaktes Jetlemma in beliebigem geradem Grad

Für \(a\in\mathcal A_d\) mit \(q=q(a)\le p\) definiere

\[
\omega_a(\psi)=\operatorname{Res}
\frac{x^{a-\mathbf1}\Omega}{F_\psi^q}.
\]

Die Homogenität stimmt, weil \(\deg x^{a-\mathbf1}=d(q-1)\). Nach der Polordnungsbeschreibung der primitiven Hodgefiltration liegt \(\omega_a\) in \(F^{d-1-q}\subset F^{p+1}\). Diese Beschreibung wird in Griffiths, *On the Periods of Certain Rational Integrals: I*, §4 und Theorem 8.3 samt Formel (8.6), hergeleitet.

Wegen \(\partial_\psi F_\psi=-dM\) ist für jedes \(k\ge0\)

\[
\nabla_{\partial_\psi}^{k}\omega_a
=d^k(q)_k\operatorname{Res}
\frac{x^{a-\mathbf1+k\mathbf1}\Omega}{F_\psi^{q+k}}.
\tag{4}
\]

Hier ist \((q)_k=q(q+1)\cdots(q+k-1)\), mit \((q)_0=1\). Das Vorzeichen ist positiv.

Am Fermatpunkt lautet die exakte Polordnungsreduktion bei \(e_i\ge d\)

\[
\operatorname{Res}\frac{x^e\Omega}{F_0^s}
=\frac{e_i-d+1}{d(s-1)}
\operatorname{Res}\frac{x^{e-d\mathbf e_i}\Omega}{F_0^{s-1}}.
\tag{5}
\]

Für \(e_i=d-1\) ist die Klasse exakt null. Tatsächlich schreibt man den Zähler als
\(x^e=(x^{e-(d-1)\mathbf e_i}/d)\partial_iF_0\); dessen Beitrag nach der Reduktion ist die entsprechende partielle Ableitung des ersten Faktors. Bei \(e_i=d-1\) verschwindet sie. Homogenität sichert \(s\ge2\), sobald eine solche Reduktion nötig ist.

Beschränke nun \(0\le k\le d-1\). Dann ist pro Koordinate höchstens eine Reduktion erforderlich, denn \(0\le a_i-1+k\le2d-3\).

* Gibt es ein \(i\) mit \(a_i+k=d\), ist der Jet null.
* Andernfalls setze

\[
r=\#\{i:a_i+k>d\},\qquad q'=q+k-r,
\qquad b_i=1+((a_i+k-1)\bmod d).
\]

Dann ist \(b\in\mathcal A_d\), \(q'=\sum b_i/d\ge1\), und

\[
\left.\nabla^k\omega_a\right|_0
=C_{a,k}\operatorname{Res}\frac{x^{b-\mathbf1}\Omega}{F_0^{q'}},
\qquad
\boxed{C_{a,k}=d^{k-r}\frac{(q'-1)!}{(q-1)!}
\prod_{a_i+k>d}(a_i+k-d)>0.}
\tag{6}
\]

Die Formel ergibt sich unmittelbar aus (4) und den \(r\) Reduktionen: Die fallenden Polordnungsnenner kürzen den Faktor \((q)_k\). Sie ist auch bei \(r>k\) sinnvoll; dann ist die entsprechende Potenz von \(d\) rational statt ganzzahlig.

Die gültigen \(b\) sind die sämtlichen gültigen gemeinsamen Verschiebungen von \(a\), jeweils genau einmal. Die voll reduzierte Monomklasse ist nichtnull, weil sie eine Fermat-Charakterlinie der Residuenbasis repräsentiert. Somit erreicht **eine einzige Saatlinie eines Blocks mit \(F^{p+1}\ne0\) durch die Jets der Ordnungen \(0,\ldots,d-1\) den gesamten Block**.

Dies verwendet Gleichheiten in der Kohomologie, nicht nur in einer assoziierten graduierten Hodgekomponente. Es wird keine rationale Markierung der einzelnen komplexen Fermatlinien vorausgesetzt.

## 3. Jetraum, komplexe Konjugation und Nichtentartung

Sei \(D\) der komplexe Spann sämtlicher in (4) auftretender Jets am Fermatpunkt mit \(q(a)\le p\) und \(0\le k\le d-1\). Nach (6) enthält \(D\) genau die vollständigen \(G\)-Blöcke, die mindestens einen Hodgegrad oberhalb der Mitte besitzen.

Die komplexe Konjugation schickt die Fermatlinie \(a\) auf die Linie \(d\mathbf1-a\), gegebenenfalls mit einem nichtnull Vergleichsskalar. Dabei wird \(q\) durch \(d-q\) ersetzt und \(\chi\) durch \(\chi^{-1}\). Sie erhält die Einteilung in reine und gemischte Blöcke. Insbesondere sind \(P_\mathbf C\) und \(N_\mathbf C\) Komplexifizierungen reeller lokaler Systeme.

Jeder gemischte Block besitzt entweder einen Lift mit \(q\le p\), oder einen Lift mit \(q\ge p+2\). Im zweiten Fall besitzt der konjugierte Block einen Lift mit \(d-q\le p\). Also

\[
\boxed{D+\overline D=N_{0,\mathbf C}.}
\tag{7}
\]

Die primitive Polarisation \(Q\) paart nur inverse Charaktere: Für Eigenvektoren \(u\in V_\chi\), \(v\in V_\eta\) gilt \(Q(u,v)=0\), sofern \(\chi\eta\ne1\). Da beide Charaktermengen inversionsstabil sind, sind \(P_\mathbf C\) und \(N_\mathbf C\) orthogonal. Die Einschränkung von \(Q\) auf jeden Summanden ist nichtentartet.

## 4. Beweis des maximalen komplexen Anteils

Sei zunächst \(v\) eine reelle flache lokale Sektion von \(N\), die auf einer nichtleeren offenen Menge vom Typ \((p,p)\) ist. Setze sie flach auf die universelle Überlagerung von \(B\) fort.

Für reelles \(v\) ist der Hodgegrad \((p,p)\) äquivalent zu

\[
Q(v,F^{p+1})=0.
\]

Denn die Orthogonalitätsrelation der Polarisation ergibt daraus \(v\in F^p\); Realität liefert zugleich \(v\in\overline{F^p}\), also \(v\in H^{p,p}\). Die Gleichungen sind holomorph und gelten nach dem Identitätssatz auf der gesamten zusammenhängenden Überlagerung.

Wähle einen Lift von \(\psi=0\). Wegen der Flachheit von \(v\) und \(Q\) darf man \(Q(v,\omega_a)=0\) wiederholt ableiten und erhält \(Q(v_0,D)=0\). Realität liefert \(Q(v_0,\overline D)=0\). Mit (7) und der Nichtentartung auf \(N\) folgt \(v_0=0\), also \(v=0\).

Für komplexe flache Sektionen wendet man dies auf Real- und Imaginärteil an. Eine beliebige flache Sektion, die durchgehend vom Typ \((p,p)\) ist, besitzt daher keine gemischte Komponente.

Umgekehrt ist jeder reine Block auf jeder Faser vollständig vom Typ \((p,p)\): Die Ränge der \(G\)-Eigenanteile der Hodgebündel sind konstant, und der Fermatpunkt hat genau dieses Profil. Jeder flache lokale Vektor in \(P_\mathbf C\) bleibt somit mittleren Hodgegrades. Das beweist Satz A.

Der Ausschluss gilt auch nach jedem endlichen Basiswechsel. Auf einer kleinen offenen Menge, über der der Basiswechsel unverzweigt ist, würde eine angebliche zusätzliche mittlere flache Sektion eine entsprechende lokale Sektion der ursprünglichen Variation ergeben. Keine Irreduzibilität nach endlichen Überlagerungen wird hierfür benötigt.

## 5. Exakter rationaler Abstieg über ganze Galoisbahnen

Die Eigenprojektoren sind

\[
e_\chi=\frac1{|G|}\sum_{g\in G}\chi(g)^{-1}g\in K[G].
\]

Für \(\sigma\in\operatorname{Gal}(K/\mathbf Q)\) gilt \(\sigma(e_\chi)=e_{\sigma\chi}\). Die Summe \(e_O\) über eine ganze Bahn liegt daher in \(\mathbf Q[G]\).

Sei nun \(v\in V_\mathbf Q\cap P_\mathbf C\). Die Gleichungen \(e_\chi v=0\) für gemischte \(\chi\) können bereits in \(V_\mathbf Q\otimes K\) geprüft werden. Weil \(v\) rational ist, gilt

\[
\sigma(e_\chi v)=e_{\sigma\chi}v.
\tag{8}
\]

Enthält eine Galoisbahn einen gemischten Block, verschwindet deshalb jede Komponente von \(v\) in dieser ganzen Bahn. Somit liegt \(v\) in der rechten Seite von (1). Umgekehrt ist eine vollständig reine Bahn rational definiert und besitzt überall Hodgegrad \((p,p)\). Dies beweist (2) und Satz B.

Die nichtverschwindenden Eigenblöcke einer Bahn besitzen dieselbe Dimension, weil sie Galoiskonjugierte einer rationalen Darstellung sind. Eine Bahn kann daher nicht einen verschwindenden und zugleich einen nichtverschwindenden Block enthalten. Das Nullraumkriterium in der Definition dient nur dazu, formal auch in \(V\) nicht auftretende Charaktere zuzulassen.

Für \(d=4\) und \(d=6\) besteht die Galoisgruppe nur aus Identität und komplexer Konjugation. In diesen Fällen ist jede reine Charaktermengenvereinigung bereits rational. Für allgemeines gerades \(d\) ist diese Vereinfachung falsch, wie das folgende Beispiel zeigt.

## 6. Explizites Gegenbeispiel zur naiven rationalen Formulierung: d = 8

Nehme \(d=8\), \(p=3\) und

\[
a=(1,1,3,3,5,6,6,7).
\]

Die einzigen gültigen gemeinsamen Verschiebungen sind \(k=0,4,6\). Ihre Lifts und Grade sind:

| \(k\) | Gültiger Lift | \(q\) |
|---:|---|---:|
| 0 | \((1,1,3,3,5,6,6,7)\) | 4 |
| 4 | \((5,5,7,7,1,2,2,3)\) | 4 |
| 6 | \((7,7,1,1,3,4,4,5)\) | 4 |

Dieser Block hat Rang drei und ist vollständig vom Typ \((3,3)\). Die Galoiskonjugation \(\zeta_8\mapsto\zeta_8^3\) ersetzt den Charakter durch den von \(3a\). Nun sind die gültigen Verschiebungen \(k=0,2,4\):

| \(k\) | Gültiger Lift von \(3a\) | \(q\) |
|---:|---|---:|
| 0 | \((3,3,1,1,7,2,2,5)\) | 3 |
| 2 | \((5,5,3,3,1,4,4,7)\) | 4 |
| 4 | \((7,7,5,5,3,6,6,1)\) | 5 |

Der konjugierte Block hat somit die Hodgegrade \((4,2),(3,3),(2,4)\) und ist gemischt.

Die vier Galoiskonjugierten sind verschiedene \(G\)-Charaktere: Die Koordinatendifferenzen von \(a\) enthalten \(5\), eine Einheit modulo acht, weshalb ein gemeinsamer Verschiebungsvergleich \(ua\equiv va+k\mathbf1\) bereits \(u=v\pmod8\) erzwingt. Die Konjugierten mit Multiplikator \(1,7\) sind rein; diejenigen mit \(3,5\) sind gemischt. Daher besitzt die sechsdimensionale reine komplexe Hälfte dieser zwölfdimensionalen rationalen Isotypie **keinen nichtnull rationalen Vektor**.

Dies ist ein konkreter Grund, in (1) nur vollständig reine Galoisbahnen zuzulassen. Es ist kein Gegenbeispiel zur Hodge-Vermutung: Die ausgeschlossenen komplexen Vektoren sind gerade keine rationalen Hodgeklassen.

Das beiliegende Standardbibliotheksprogramm `r14_d8_galoisbeispiel.py` prüft exakt die vier Galoismultiplikatoren und ihre je acht Verschiebungen, insgesamt 32 Fälle. Es bestätigt die vier verschiedenen Charaktere, die Ränge drei, die beiden reinen und beiden gemischten Profile sowie die Rangzahlen zwölf und sechs. Der Lauf endete mit Exitcode null; sämtliche 32 Fälle stehen in `r14_d8_galoisbeispiel.json`.

## 7. Sehr allgemeine Fasern und Grenze der Aussage

Wähle eine abzählbare Überdeckung von \(B\) durch einfach zusammenhängende analytische Gebiete mit rationalen Bettitrivialisierungen. Für jeden rationalen Vektor \(v\) außerhalb \(P_\mathbf Q^{\mathrm{rat}}\) ist seine gemischte Projektion nichtnull; andernfalls läge er nach (2) schon in \(P_\mathbf Q^{\mathrm{rat}}\).

Sein Hodgeort ist durch holomorphe Gleichungen \(Q(v,F^{p+1})=0\) gegeben. Nach Satz A kann er keine offene Teilmenge enthalten. Auf einer Kurve ist er somit diskret und abzählbar. Die Vereinigung über alle rationalen Vektoren und alle Gebiete bleibt abzählbar. Außerhalb dieser Vereinigung sind die primitiven rationalen Hodgeklassen genau \(P_\mathbf Q^{\mathrm{rat}}\). Die nichtprimitive Klasse \(h^p\) liefert (3).

Die Galoiskorrektur ist für diesen Schluss wesentlich, aber kein Hindernis: Die gemischte Projektion eines rationalen Vektors darf dabei lediglich reell sein; sie muss nicht rational sein. Der Jetbeweis schließt bereits nichtnull **reelle** flache gemischte Vektoren aus.

Für \(p=0\), also \(d=2\), besteht die Familie aus zwei glatten Punkten, solange \(\psi^2\ne1\). Die primitive Variation hat Rang eins und Hodgegrad \((0,0)\). Beide Sätze gelten unmittelbar; es gibt keine gemischten Blöcke und keine benötigten Saaten.

Der Satz bestimmt einen sehr allgemeinen Hodgeklassenraum. Er beweist weder Algebraizität seiner primitiven Klassen noch einen vollständigen Hodgeausschluss an besonderen Parametern. Insbesondere lässt sich die in R13 für die Sextik konstruierte Zyklusbasis nicht allein durch dieses Jetlemma auf höhere Grade übertragen.

## Geprüfte Primärgrundlagen

1. Nicholas M. Katz, *Another Look at the Dwork Family*, §3 und Lemma 3.1: Charakterquotient, gültige Lifts, Ränge und Hodgegrade der Eigenblöcke; Spezialfall \(n=d\), \(W=(1,\ldots,1)\). https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf
2. Phillip A. Griffiths, *On the Periods of Certain Rational Integrals: I*, Ann. Math. 90 (1969), 460–495, §4 sowie Theorem 8.3 und Formel (8.6): Polordnungsreduktion und primitive Hodgefiltration. https://www.cimat.mx/~luis/seminarios/Teoria-de-Hodge/period_integral_I.pdf

Die allgemeinen Koeffizienten (6), das Spannargument (7), der Galoisabstieg (8), das konkrete Beispiel für Grad acht und der Abzählbarkeitsschluss sind in dieser Notiz vollständig ausgeführt. Eine breite Enumeration oder eine Monodromieklassifikation wird nicht verwendet.
