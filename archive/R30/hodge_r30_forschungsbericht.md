# R30-M — Konstante Projektionen, fehlender Konikchart und Abschluss des offenen Walcher-Ansatzes

**Datum: 5. Dezember 2026.** Abgeschlossene Forschungsiteration nach R29-M. Die neuen Aussagen sind exakte interne Herleitungen im angegebenen Spezialansatz. Keine externe Begutachtung, keine formale Lean-/Coq-Verifikation und kein Anspruch auf wissenschaftliche Priorität.

## 1. Neue Ergebnisse

Dieser Durchlauf entscheidet beide in R29-M verbliebenen Fälle und prüft zusätzlich die einfachen Faktoren der bisherigen Resultante direkt:

1. **Konstante Projektionen bei \(\Delta\ne0\): vollständig ausgeschlossen.** Der Ort, an dem die beiden notwendigen Restpolynome identisch im Parameter \(p\) verschwinden, besteht exakt aus den zwei Punkten
   \[
   x=y,\qquad x^2+x-1=0.
   \]
   Beide liegen auf \(\Delta=0\), das bereits R29-M behandelt hat.
2. **Der gesamte glatte Chart \(b_2=0\): über nichtkonstanter Quintikbasis ausgeschlossen.** Eine vollständige Resultantenidentität vom Grad 63 und ein überall nichtverschwindender Leitkoeffizient lassen nur endlich viele Parameterkombinationen zu. Auch sämtliche singulären zweiten Rekonstruktionen bleiben erfasst.
3. **Die Faktoren \(4x-3\) und \(4y-3\): generisch Scheinlösungen.** Eine direkte Prüfung zeigt, dass das ursprüngliche lineare System dort generisch inkonsistent ist. Die alleinige Übernahme einer knappen Literaturzuordnung zu bekannten Konikfamilien wäre für unsere Gleichungen nicht gerechtfertigt.
4. **Der Diagonalfaktor \(x=y\): direkt dem R24-Satz zugeordnet.** Jeder über die Diagonale dominante tatsächliche Ast liegt in einer Ebene durch eine der bereits behandelten isolierten Randgeraden.

**Korollar mit ausdrücklich angegebenen Vorbefunden:** Zusammen mit den bereits dokumentierten Sätzen aus R24, R28 und R29 hat der rationale Spann der Quotientenklassen sämtlicher glatter Koniken des unten ausgeschriebenen offenen Walcher-Ansatzes \(a_1a_2a_3\ne0\) keine Galoisinvarianten über dem tatsächlich verwendeten Körper \(\mathbf C(s)\). Damit ist dieser offene Suchansatz abgeschlossen. Die Fälle mit genau einem verschwindenden \(a_1\) oder \(a_2\), weitere Ebenencharts und andere Kurvenklassen sind nicht umfasst.

Die allgemeine rationale Hodge-Vermutung und die algebraische Darstellung der zuvor betrachteten Klasse \(v_{11}\) bleiben offen. Frühere Hodgepunktbehauptungen werden hier nicht erneut zertifiziert; die neuen algebraischen Ausschlüsse sind von ihnen unabhängig.

## 2. Ausgangsstand, Originalgleichungen und Normierung

Sie enthält die bisherigen Durchläufe und R29-M. Es wurde kein neuerer Hodge-Zweig vorgefunden.

Auf der Dwork-Quintik

\[
Y_\eta:\quad \sum_{i=1}^{5}z_i^5-5\eta\prod_{i=1}^{5}z_i=0
\]

betrachten wir den expliziten Ebenen- und Konikansatz

\[
\begin{aligned}
z_5&=-a_1(z_1+z_2)-a_2(z_3+z_4),\\
z_1-z_2&=-a_3(z_3-z_4),\\
0&=b_1(z_1+z_2)^2+b_2(z_1+z_2)(z_3+z_4)
+b_3(z_3+z_4)^2+b_4(z_3-z_4)^2.
\end{aligned}
\]

Für \(a_1a_2\ne0\) setzen wir

\[
S=a_1(z_1+z_2),\quad T=a_2(z_3+z_4),\quad Z=a_2(z_3-z_4),
\]

\[
A=a_1^{-5},\quad B=a_2^{-5},\quad
r=(a_1a_3/a_2)^2,\quad p=\eta/(a_1^2a_2^2).
\]

Das mit 16 multiplizierte restringierte Quintikpolynom ist

\[
\begin{aligned}
\mathcal F={}&A(S^5+10rS^3Z^2+5r^2SZ^4)
+B(T^5+10T^3Z^2+5TZ^4)\\
&-16(S+T)^5+5p(S+T)(S^2-rZ^2)(T^2-Z^2).
\end{aligned}
\]

Die zentrale Parameterrelation lautet

\[
\boxed{p^5=\eta^5A^2B^2.}
\]

Das zusätzliche Programm `normalization_verify.py` leitet diese Formeln nochmals direkt aus den fünf ursprünglichen Koordinaten her. Im \(b_2\ne0\)-Chart wird der Konikfaktor zu

\[
Q=xS^2+ST+yT^2+bZ^2,
\quad
x=\frac{b_1a_2}{b_2a_1},\quad
y=\frac{b_3a_1}{b_2a_2},\quad
b=\frac{b_4a_1}{b_2a_2}.
\]

Der kubische Quotient hat notwendig die Form

\[
C=c_1S^3+c_2S^2T+c_3ST^2+c_4T^3+Z^2(e_1S+e_2T).
\]

Denn \(\mathcal F\) und \(Q\) sind gerade in \(Z\); aus \(\mathcal F=QC\) folgt in diesem Polynomring auch die Geradheit von \(C\). Die Konik ist glatt genau dann, wenn \(b(4xy-1)\ne0\).

Der Ansatz stammt aus Johannes Walcher, *On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic*, arXiv:1201.6427v1, [Originalarbeit](https://arxiv.org/pdf/1201.6427), §3.5–3.6. Aussagen aus dieser Arbeit werden von den eigenen Rechnungen und den früheren Projektbeweisen unterschieden.

## 3. Konstante Projektion: vollständiges Polynomzertifikat

### 3.1 Notwendige Gleichungen einschließlich singulärer zweiter Rekonstruktion

Definiere

\[
M=\begin{pmatrix}1&x&0&0\\y&1&x&0\\0&y&1&x\\0&0&y&1\end{pmatrix},
\qquad \Delta=\det M=x^2y^2-3xy+1,
\]

\[
N=\operatorname{adj}(M)(-80,-160+5p,-160+5p,-80)^t,
\quad a=16\Delta+xN_1,\quad d=16\Delta+yN_4.
\]

Bei \(\Delta\ne0\) ist das binäre System eindeutig gelöst durch

\[
c_i=N_i/\Delta,\qquad A=a/\Delta,\qquad B=d/\Delta.
\]

Für \(E_i=\Delta e_i\) lautet das restliche lineare System

\[
L\begin{pmatrix}b\\E_1\\E_2\\r\end{pmatrix}=R,
\quad
L=\begin{pmatrix}
N_1&x&0&-10a\\N_2&1&x&0\\N_3&y&1&5p\Delta\\N_4&0&y&5p\Delta
\end{pmatrix},
\quad R=\begin{pmatrix}-5p\Delta\\-5p\Delta\\0\\10d\end{pmatrix}.
\]

Schreibe \(\theta=\det L\) und \(V_0,V_1,V_2,V_3\) für die vier Cramer-Zähler. Jede tatsächliche Lösung erfüllt

\[
\begin{aligned}
f&=V_0V_1-5aV_3^2-5p\Delta V_3\theta=0,\\
g&=V_0V_2-5d\theta^2-5p\Delta V_3\theta=0.
\end{aligned}
\]

Dies folgt aus der adjungierten Matrix und den beiden \(Z^4\)-Gleichungen, **ohne Division durch \(\theta\)**. Die notwendigen Bedingungen bleiben daher auch bei singulärer zweiter Rekonstruktion gültig. Beide Polynome haben Grad fünf in \(p\).

### 3.2 Der exakte gemeinsame Koeffizientennullstellenort

Schreibe \(f=\sum_{j=0}^{5}f_j(x,y)p^j\) und entsprechend \(g\). Die direkt überprüfte Symmetrie ist

\[
g(x,y,p)=f(y,x,p).
\]

Die sechs Summen \(f_j+g_j\) und die sechs polynomialen Quotienten

\[
\frac{f_j-g_j}{x-y}
\]

sind symmetrisch in \(x,y\). Sie können deshalb als Polynome in \(u=x+y\), \(v=xy\) geschrieben werden. Nach Entfernung ausschließlich nichtverschwindender rationaler Zahlenfaktoren heißen diese zwölf Polynome \(s_0,\ldots,s_{11}\).

Ein explizites Idealmitgliedschaftszertifikat beweist

\[
\boxed{(u^2-4v)^2\in(s_0,\ldots,s_{11}).}
\]

Das Zertifikat ist keine bloße Ausgabe eines Gröbner-Algorithmus: Es enthält 52 Polynomknoten. Jeder abgeleitete Knoten ist ausdrücklich als rationale Polynomkombination früherer Knoten angegeben; zuletzt wird das Zielpolynom als solche Kombination ausgewiesen. Der unabhängige Verifier baut die ursprünglichen zwölf Generatoren neu auf und multipliziert jede einzelne Identität exakt aus.

Angenommen, alle \(f_j,g_j\) verschwinden an einem Punkt mit \(x\ne y\). Dann verschwinden auch sämtliche zwölf symmetrischen Generatoren. Das Zertifikat erzwingt

\[
0=(u^2-4v)^2=(x-y)^4,
\]

einen Widerspruch. Jeder gemeinsame Koeffizientennullpunkt muss folglich auf \(x=y\) liegen.

Auf der Diagonalen liefert ein separates vollständiges Bézout-Zertifikat

\[
\boxed{(x^2+x-1)^5=\sum_{j=0}^{5}h_j(x)f_j(x,x).}
\]

Alle sechs Diagonalkoeffizienten sind umgekehrt durch \((x^2+x-1)^5\) teilbar. Somit ist der gemeinsame Nullstellenort **exakt**

\[
\boxed{x=y,\qquad x^2+x-1=0.}
\]

Wegen

\[
\Delta(x,x)=(x^2+x-1)(x^2-x-1)
\]

liegen beide Punkte auf \(\Delta=0\). Bei \(\Delta\ne0\) existiert kein solcher Punkt.

### 3.3 Ausschluss horizontaler Konstantbildfamilien

Bei festem \((x,y)\) und \(\Delta\ne0\) sind \(A,B,c_i\) eindeutig bestimmte affine Funktionen von \(p\). Wäre auch \(p\) konstant, wäre unter \(AB\ne0\) wegen \(\eta^5=p^5/(A^2B^2)\) der Quintikparameter konstant. Eine Familie über nichtkonstantem \(\eta\) muss deshalb nichtkonstantes \(p\) besitzen.

Über den komplexen Konstanten bedeutet dies, dass \(p\) transzendent ist. Die notwendigen Gleichungen \(f=g=0\) können dann nur gelten, wenn sämtliche \(p\)-Koeffizienten verschwinden. Genau dies ist bei \(\Delta\ne0\) ausgeschlossen. Der Beweis setzt weder Glattheit von \(Q\) noch Nichtnullheit von \(\theta\) voraus. Mögliche freie Variablen in einer singulären Rekonstruktion ändern die Parameterrelation nicht. □

## 4. Der gesamte glatte Chart \(b_2=0\)

Hier ist \(Q=xS^2+yT^2+bZ^2\). Glattheit erzwingt \(xyb\ne0\), sodass die Skalierung \(x=1\) zulässig ist. Der binäre Koeffizientenvergleich ergibt vollständig

\[
\begin{aligned}
A&=16+(5p-160)/y+80/y^2,\\
B&=16+(5p-160)y+80y^2,\\
c_1&=A-16,\quad c_2=-80,\quad c_3=-80/y,
\quad c_4=-160+5p+80y.
\end{aligned}
\]

Die ursprüngliche unskalierte Matrix für \((b,e_1,e_2,r)\) lautet

\[
L_0=\begin{pmatrix}
c_1&1&0&-10A\\c_2&0&1&0\\c_3&y&0&5p\\c_4&0&y&5p
\end{pmatrix},
\quad R_0=(-5p,-5p,0,10B)^t.
\]

Aus ihren Cramer-Zählern \(n_b,n_1,n_2,n_r\) und \(\theta_0=\det L_0\) entstehen wiederum nur notwendige, ungeteilte Bedingungen

\[
f_0=n_bn_1-5An_r^2-5pn_r\theta_0,
\quad g_0=n_bn_2-5B\theta_0^2-5pn_r\theta_0.
\]

Mit \(F=-y^4f_0/800000\), \(G=y^2g_0/800000\) liegen beide Polynome in \(\mathbf Z[p,y]\). Die Skalierungen sind auf \(y\ne0\) Einheiten. Exakt gilt

\[
\begin{aligned}
\operatorname{Res}_p(F,G)
={}&2^{84}3^8 y^{17}(y-1)^7(y+1)^{15}\\
&\cdot(y^2-10y+5)^2(y^2-3y+1)^5(5y^2-10y+1)^2\\
&\cdot(23y^6-50y^5-32y^4+149y^3-32y^2-50y+23).
\end{aligned}
\]

Dies ist eine vollständig überprüfte Nichtnull-Identität vom Grad 63 in \(y\). Es bleiben höchstens 14 verschiedene nichtnull Werte von \(y\). Außerdem gilt überall auf \(y\ne0\)

\[
\boxed{[p^5]F=9y^5\ne0.}
\]

An jedem der besonderen Resultantenfaktoren gibt es deshalb höchstens fünf Werte von \(p\). Damit bleiben höchstens 70 notwendige Paare \((y,p)\), folglich endlich viele \((A,B,p)\) und bei \(AB\ne0\) endlich viele \(\eta\)-Werte. Es wird nicht behauptet, dass alle Kandidaten tatsächliche Koniken liefern.

Der Chart besitzt keine Lösung über dem geometrisch generischen \(\eta\), **wenn das System durch seine geometrische Parameterrelation ergänzt wird**. Er besitzt ebenso keine Familie über einem nichtkonstanten Basiswechsel \(\eta(s)\). Dieser Schluss erfasst sämtliche \(\theta_0=0\)-Fälle und positive Faserdimensionen in den übrigen Variablen, weil diese \(\eta^5\) nicht verändern. □

## 5. Direkte Prüfung der einfachen Resultantenfaktoren

### 5.1 \(x=3/4\) und \(y=3/4\): generische Inkonsistenz

Über \(\mathbf Q(y)\) ergibt die genaue Rechnung für die notwendigen R28-Polynome

\[
\gcd_p(f(3/4,y,p),g(3/4,y,p))=p+4y-4.
\]

Ein tatsächlicher über diese Gerade dominanter Ast müsste \(p_0=4-4y\) erfüllen. Dort verschwindet aber die zweite Rekonstruktionsdeterminante identisch. Wir prüfen deshalb das ursprüngliche unskalierte System.

Die binären Koeffizienten lauten

\[
(c_1,c_2,c_3,c_4)=(-20,-80,-80,80(y-1)),
\quad A=1,\quad B=16(5y^2-5y+1).
\]

Für dessen lineare Matrix \(L_0\) und rechte Seite \(R_0\) ist

\[
w=(28y^2-44y+16,-4y^2+24y-12,-17y+9,3y-1)
\]

ein polynomialer linker Nullvektor. Die beiden direkten Identitäten sind

\[
wL_0=0,\qquad
\boxed{wR_0=80(3y-1)^2(4y-3).}
\]

Die rechte Seite ist generisch nichtnull. Daher ist das lineare System über \(\mathbf C(y)\) inkonsistent. Es gibt keinen über \(x=3/4\) dominanten tatsächlichen Konikast. Der gleiche Schluss gilt für \(y=3/4\) durch den invertiblen Paarwechsel bei \(r\ne0\).

Ausnahmen an festen \(y\)-Werten, einschließlich möglicher GCD-Sprünge, sind konstante Projektionsbilder. Sie werden bei \(\Delta\ne0\) durch §3 und bei \(\Delta=0\) durch R29 erfasst. Sie werden hier nicht pauschal wegdividiert.

**Literaturabgleich:** Walcher ordnet in §3.6.5 seinen Faktor \(b_1=3/4\) knapp einer bekannten Familie zu. Eine solche Identifikation wird für unser ausgeschriebenes System nicht als Beweisgrundlage verwendet. Die Ursache der Diskrepanz — Normierungs-/Eliminationskonvention oder eine unzutreffende knappe Darstellung — wurde nicht entschieden. Unsere ursprüngliche Koordinatennormierung wurde zusätzlich direkt geprüft; der Ausschluss folgt aus den obigen exakten Identitäten.

### 5.2 Diagonale \(x=y\): alle dominanten tatsächlichen Äste fallen unter R24

Setze \(x=y=q\) und arbeite über \(\mathbf C(q)\). Aus dem binären System folgen

\[
A=B,\quad c_1=c_4,\quad c_2=c_3,
\quad c_2=\frac{5(p+16q-32)}{1+q-q^2},\quad c_1=-80-qc_2.
\]

Eine direkte Kombination der vier ursprünglichen \(Z^2\)-Gleichungen ergibt

\[
H(r-1)=0,\qquad H=2A(1-q)+p(1-2q).
\]

Der möglicherweise singuläre Zweig \(H=0\) wird ausdrücklich gesondert behandelt. Er erzwingt

\[
p=\frac{32(q-1)(2q-1)^2}{12q^3-13q^2-q+1}.
\]

Nach direkter Lösung der ersten drei linearen Gleichungen und Prüfung der vierten bleiben zwei quadratische Restgleichungen in \(r\). Die Resultante ihrer ungekürzten Zähler ist

\[
\begin{aligned}
40960000\,&(2q-1)^{11}(2q+1)^2(4q-3)^4\\
&\cdot(4q^2-6q+1)^4(32q^3+8q^2-66q+19),
\end{aligned}
\]

also nichtnull in \(\mathbf C(q)\). Ein über die Diagonale dominanter \(H=0\)-Ast ist unmöglich. Jeder dominante tatsächliche Diagonalast erfüllt deshalb \(r=1\) und \(A=B\).

Bei \(\zeta=a_1/a_2\in\mu_5\) ist die konkrete Phasenänderung \(\operatorname{diag}(\zeta,\zeta,1,1,\zeta^{-2})\) in der Quotientengruppe zulässig. Sie ergibt \(a_1=a_2\) und \(a_3=\pm1\), ohne die Quotientenklasse zu verändern. Die Ebene enthält damit die isolierte Randgerade

\[
z_1+z_3=z_2+z_4=z_5=0
\]

oder die entsprechende Gerade mit den Paaren \((1,4),(2,3)\). Der R24-Satz behandelt sämtliche glatten Koniken in solchen Ebenen, einschließlich ihrer Galoisspuren nach dem tatsächlichen Basiswechsel. Die Ausnahmepunkte der generischen Rechnung werden wieder durch R29 und §3 erfasst.

## 6. Korollar: der ausdrücklich offene Ansatz ist abgeschlossen

Sei \(k\in\mathbf C^\times\), \(K=\mathbf C(s)\),

\[
\eta(s)=\frac{ks^5-1}{5s^6},\qquad \overline K\text{ ein algebraischer Abschluss.}
\]

Schreibe \(U\) für das offene Torusstück von \(Y_{\eta(s)}\). Der in R22–R24 verwendete endliche Phasenquotient ist

\[
q:U\longrightarrow N,
\quad y_i=s\,z_i^5/\prod_jz_j,
\quad N=\{\textstyle\sum y_i=k-s^{-5},\ \prod y_i=s^5\}.
\]

Sei \(W\subset\mathrm{CH}_1(N_{\overline K})_{\mathbf Q}\) der rationale Spann aller Klassen \(q_*[C\cap U]\), wobei \(C\) die glatten Koniken des expliziten ursprünglichen Ansatzes aus §2 mit \(a_1a_2a_3\ne0\) durchläuft. **Mit den ausdrücklich übernommenen R24- und R28-Sätzen gilt**

\[
\boxed{W^{\operatorname{Gal}(\overline K/K)}=0.}
\]

Die Fallaufteilung ist erschöpfend innerhalb dieses offenen Ansatzes:

| Lage | Ergebnis und Grundlage |
|---|---|
| \(b_2=0\) | Kein horizontaler Ast; neuer §4 |
| \(b_2\ne0,\ \Delta=0\) | Kein horizontaler Ast; R29 |
| Konstantes \((x,y)\), \(\Delta\ne0\) | Kein horizontaler Ast; neuer §3 |
| Nichtkonstantes Bild auf dem Hauptpolynom \(P\) | Galoisinvarianten des Konikspanns verschwinden; R28 |
| Nichtkonstantes Bild auf \(H_x,H_y,J\) | Generisch keine tatsächlichen Lösungen; R28 |
| Nichtkonstantes Bild auf \(x=3/4\) oder \(y=3/4\) | Generisch inkonsistentes Originalsystem; neuer §5.1 |
| Nichtkonstantes Bild auf \(x=y\) | Direkte Zuordnung zu R24; neuer §5.2 |
| \(4xy=1\) | Konik geometrisch singulär, außerhalb des glatten Falls |

Begründung der Erschöpfung: Glattheit erzwingt \(b_4\ne0\). Für \(b_2\ne0\) ist die Normierung \(b_2=1\) zulässig. Die vollständige exakte R28-Resultante ist ein nichtnull Polynom in \(x,y\); jedes tatsächliche Projektionsbild liegt auf seiner Nullstellenmenge. Es hat deshalb Dimension höchstens eins. Konstante Bilder sind gesondert erledigt. Ein bloßer Sonderpunkt eines früher ausgeschlossenen generischen Astes bleibt somit nicht unbemerkt übrig.

Die Klassen stammen folglich nur aus den in R24 beziehungsweise R28 behandelten Galois-stabilen Spannen. Auch eine möglicherweise unendliche Gesamtheit von Koniken verursacht keine Lücke: Jede Konik wird durch endlich viele Elemente des algebraischen Abschlusses beschrieben, ist also über einer endlichen Erweiterung definiert und hat einen endlichen Galoisorbit. Sei nun \(w\in W\) invariant. Schreibe \(w\) als endliche rationale Linearkombination von Konikklassen und vereinige die endlichen Galoisorbits dieser Generatoren. Auf deren Spann wirkt die Galoisgruppe durch eine endliche Permutationsgruppe. Mittelung über diese Gruppe lässt \(w\) unverändert; jede gemittelte Generatorklasse ist aber null nach dem Hauptast-Spurtest beziehungsweise R24. Folglich ist \(w=0\). Es wird keine globale endliche Erzeugtheit von \(W\) vorausgesetzt; für diese Invariantenaussage ist auch kein zusätzliches Normargument nötig.

Für den Transfer auf die ursprüngliche Dwork-Sextik sind zusätzlich die früheren Quotienten-/Lokalisierungssätze und die Glattheit \((k/6)^6\ne1\) nötig. Sie werden hier als Vorbefunde kenntlich gemacht. Der neue Durchlauf ist keine erneute Komplettprüfung dieser älteren Sätze und beweist weder \(\mathrm{CH}_1(N)_{\mathbf Q}=0\) noch die Nichtalgebraizität von \(v_{11}\).

## 7. Reichweitengrenzen und nächster konkreter Test

Der abgeschlossene Ansatz verlangt \(a_1a_2a_3\ne0\). Die Fälle mit genau einem verschwindenden \(a_1\) oder \(a_2\) sind nicht von der Normierung \(A=a_1^{-5},B=a_2^{-5}\) erfasst. Andere Ebenenansätze und beliebige Koniken wurden ebenfalls nicht klassifiziert.

Einige weitere Randfälle sind bereits aus den vorhandenen Argumenten harmlos: \(a_3=0\) wird durch eine ungerade Transposition fixiert; \(a_1=a_2=0\) liegt vollständig in \(z_5=0\); geometrisch reduzible oder doppelte Koniken liegen im zuvor behandelten Geradenspann. Eine projektive Erweiterung über die ausdrücklich normierte Ebenendarstellung hinaus benötigt zusätzliche Charts, insbesondere den Fall mit verschwindendem \(z_5\)-Koeffizienten in der invarianten Ebenengleichung. Eine Klassifikation aller invarianten Ebenen wird nicht behauptet.

**Genau nächster Test:** Behandle \(a_1=0,a_2a_3\ne0\) unmittelbar in den ursprünglichen Koordinaten. Durch Paarvertauschung genügt dieser Fall für genau einen verschwindenden \(a_i\). Setze

\[
S=z_1+z_2,\quad T=z_3+z_4,\quad Z=z_3-z_4,
\quad r=a_3^2,\quad\alpha=a_2^5,\quad\tau=\eta a_2.
\]

Dann lautet das restringierte Polynom

\[
\begin{aligned}
\mathcal F_\partial={}&S^5+10rS^3Z^2+5r^2SZ^4
+(1-16\alpha)T^5+10T^3Z^2+5TZ^4\\
&+5\tau T(S^2-rZ^2)(T^2-Z^2).
\end{aligned}
\]

Für die glatte Konik kann der \(Z^2\)-Koeffizient normiert werden:
\(Q=Z^2+uS^2+vST+wT^2\). Schon der \(S^5\)-Koeffizient des Restes erzwingt

\[
5(ru)^2-10ru+1=0,
\qquad ru=1\pm2/\sqrt5.
\]

Es bleiben zwei algebraische Fälle. Außerdem rekonstruiert der \(T^5\)-Koeffizient

\[
\alpha=\frac{1-10w+5w^2+5\tau rw(1+w)}{16},
\qquad \eta^5=\frac{\tau^5}{\alpha}.
\]

Diese Anfangsidentitäten wurden direkt geprüft; die verbleibende Randklassifikation wurde in R30 **nicht** ausgeführt. Der nächste Lauf soll die vier mittleren Koeffizienten unter \(\alpha r(4uw-v^2)\ne0\) eliminieren und gegebenenfalls den Galois-Spurtest am tatsächlichen \(\eta(s)\)-Basiswechsel durchführen. Nach einem vollständigen Randabschluss sollte dieser Walcher-Zweig verlassen und eine ausdrücklich nicht erfasste Kurvenklasse oder der unabhängige Deformationsansatz untersucht werden.

## 8. Tatsächlicher Prüfstand, Dateien und Fehlerkontrolle

Alle sechs abschließenden Prüfprogramme wurden erfolgreich ausgeführt:

- `constant_projection_verify.py`: Neuaufbau des Originalsystems, Symmetrie, alle zwölf Generatoren, sämtliche 52 Zertifikatsknoten, Zielkombination und Diagonal-Bézout. Verwendet keinen Gröbner-Algorithmus und keine Pickles.
- `b2zero_verify.py`: direkter Koeffizientenvergleich, vollständige Grad-63-Resultante, nichtverschwindender Leitkoeffizient und unabhängige exakte Spezialisierung bei \(y=2\).
- `simple_factors_verify.py`: generischer GCD in \(p\), direkte singuläre Rekonstruktion, linker Nullvektor und Ränge.
- `simple_factors_independent_verify.py`: separat neu aufgebaute Prüfung des linearen Widerspruchs bei \(x=3/4\).
- `diagonal_generic_verify.py`: direkte Kombination der Originalgleichungen und vollständige Restresultante auf dem zusätzlichen \(H=0\)-Ast.
- `normalization_verify.py`: direkte Herleitung aus den fünf ursprünglichen Quintikkoordinaten, Koniknormierung und Anfangsidentitäten des nächsten Randtests.

Die Rechnungen sind exakt über rationalen Zahlen und Polynomringen. Die parallelen mathematischen Agentenprüfungen benutzen dieselbe Modellfamilie und sind keine externe Begutachtung. Alle neuen Herleitungen, Quellenentscheidungen und Grenzen stehen vollständig im Paket.

**Explorative Umwege:** Ein direkter modularer Gröbnerlauf mit den großen unsymmetrisierten Koeffizienten wurde abgebrochen, nachdem die Symmetriereduktion das Problem exakt gelöst hatte. Bei der Erzeugung des expliziten Idealbeweises traten zwei reine Ausgabefehler auf: zu lange dezimale Ganzzahlstrings und eine SymPy-Pickle-Serialisierung. Das endgültige Zertifikat benutzt einen kompakten Abhängigkeitsgraphen mit exakten hexadezimal kodierten rationalen Zahlen. Der eigenständige Decoder und danach der vollständige Verifier liefen erfolgreich. Eine syntaktische Ausdrucksgleichheitsprüfung bei den einfachen Faktoren wurde durch die mathematisch richtige Prüfung einer verschwindenden Differenz ersetzt. Keine dieser Zwischenstörungen wird als erfolgreicher Prüflauf gezählt.

**Quellen und Abhängigkeiten:** Walcher, [arXiv:1201.6427](https://arxiv.org/pdf/1201.6427), insbesondere §3.5, (3.25)–(3.31), §3.6.3 und §3.6.5; frühere eigene Projektberichte R24, R28 und R29 für die ausdrücklich bezeichneten Chow- und Basiswechselsätze. Die Aussagen über \(S_3\)-Zuordnung und Abel–Jacobi-Werte aus der Literatur ersetzen keinen eigenen Chow-Abstiegsschritt. Kein offenes Hodge- oder Tate-Lemma wird verwendet.

**Ergebnis für das Gesamtziel:** Der angegebene offene Konikansatz ist als Quelle eines nichtverschwindenden abgestiegenen Beitrags ausgeschöpft. Ein allgemeiner Hodge-Beweis oder Gegenbeweis wurde nicht gefunden.
