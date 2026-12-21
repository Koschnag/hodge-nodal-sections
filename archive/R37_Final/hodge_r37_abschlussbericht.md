# Mathe Forschung — R37-M, konsolidierter Abschluss

## Ausschluss einer partiellen Involution und dreißig intrinsische Nichtnullbedingungen

Stand: 6. Dezember 2026. Fortsetzung der in R36-M vorbereiteten Aufgabe. Sämtliche neuen algebraischen Zertifikate dieser Runde arbeiten in Charakteristik null.

## 1. Abgeschlossenes Ergebnis

Die in R36 vorbereitete Sechsparameteraufgabe ist abgeschlossen. Darüber hinaus sind ihre verschwindenden Pivotfaktoren und die zuvor nicht erfassten nichtmonischen Koeffizientenkarten behandelt. Dadurch ergibt sich ein koordinatenfreier Ausschlusssatz.

**Satz R37.** Sei \(K\) ein algebraisch abgeschlossener Körper der Charakteristik null, und seien \(f_0,\ldots,f_4\in K[x,y]_2\) fünf binäre quadratische Formen. Es gelten die ursprünglichen Voraussetzungen des Forschungsansatzes:

1. Das Produkt \(P=\prod_{i=0}^4 f_i\) hat zehn verschiedene Nullstellen in \(\mathbb P^1(K)\).
2. Der von den fünf quadratischen Formen erzeugte Vektorraum hat Dimension drei.
3. Der von \(f_0^5,\ldots,f_4^5\) erzeugte Vektorraum hat Dimension vier.
4. Die deshalb bis auf Skalierung eindeutige Relation
   \[
   \sum_{i=0}^4 r_i f_i^5=0
   \]
   hat volle Unterstützung, also \(r_i\ne0\) für jeden Index.
5. Es gilt
   \[
   P\in\operatorname{span}_K\{f_0^5,\ldots,f_4^5\}.
   \]

Dann existiert **keine nichttriviale projektive Involution**, die eine der fünf Formlinien \([f_i]\) fixiert und zwei andere Formlinien \([f_j],[f_k]\) miteinander vertauscht. Über die Wirkung auf die zwei übrigen Formlinien wird keine Voraussetzung gemacht.

Der Satz gilt damit insbesondere nach Erweiterung eines beliebigen Grundkörpers der Charakteristik null auf einen algebraischen Abschluss. Die Aussage betrifft eine partielle Symmetrie dreier ausgewählter Formlinien. Sie erweitert den in R34 bewiesenen Ausschluss einer Symmetrie der gesamten Fünfermenge.

Eine unmittelbar ausrechenbare Folge ist die folgende. Schreibe

\[
f_i=A_i x^2+B_i xy+C_i y^2,\qquad
\Delta_i=B_i^2-4A_iC_i,
\]

\[
D_{ij}=B_iB_j-2(A_iC_j+A_jC_i).
\]

Dann müssen alle dreißig Polynome

\[
\boxed{I_{i;jk}=D_{ij}^2\Delta_k-D_{ik}^2\Delta_j\ne0}
\tag{1}
\]

gelten, wobei \(i\) einen der fünf Indizes und \(\{j,k\}\) eines der sechs ungeordneten Paare aus den übrigen vier Indizes durchläuft. Diese Bedingungen sind unabhängig von Koordinaten und von den gewählten skalaren Repräsentanten der Formen.

**Wissenschaftlicher Status.** Abgeschlossen ist dieser Ausschluss unter den genannten Hypothesen. Die allgemeine Existenz einer zulässigen Fünferkonfiguration ist weiterhin offen. Es wurde weder ein allgemeiner Hodge-Beweis noch ein Gegenbeispiel, ein algebraischer Repräsentant der Klasse \(v_{11}\) oder deren Nichtalgebraizität gewonnen. Die neue Runde zertifiziert auch nicht rückwirkend die gesamte frühere Perioden-, Chow- oder Galoisabstiegskette.

## 2. Ausgangspunkt, Quellen und Abhängigkeiten

R36 hatte die Familie mit ungerader fixierter Form \(xy\) vollständig ausgeschlossen. Der dabei bewiesene Satz verlangt sogar nur paarweise verschiedene Formlinien, eine reine Relation voller Unterstützung und Produktzugehörigkeit. Für R37 war anschließend die Familie

\[
\begin{aligned}
g_0&=x^2+ay^2,\\
g_1&=x^2+bxy+y^2,&g_2&=x^2-bxy+y^2,\\
g_3&=x^2+cxy+dy^2,&g_4&=x^2+exy+hy^2
\end{aligned}
\tag{2}
\]

mit gerader fixierter Form vorbereitet worden. Die ursprüngliche Vierzeilendeterminante war

\[
\Delta_6=500bc(a-2b^2-1)(b^2-c^2-2d+2).
\tag{3}
\]

Auf \(\Delta_6\ne0\) bestand die offene Aufgabe aus sieben reinen und sieben Produktgleichungen, ergänzt um die Bedingungen für volle Unterstützung, fünf Diskriminanten und zehn homogene Resultanten. R36 hatte die Leere dieses Systems ausdrücklich nicht behauptet.

R37 löst diese Aufgabe durch eine vollständige Fallzerlegung mit kleineren notwendigen Gleichungssystemen und direkten rationalen Zertifikaten. Ein einziges globales Sättigungszertifikat für das ursprüngliche Vierzehngleichungsideal wird nicht behauptet. Die Fallzerlegung entscheidet dieselbe Existenzfrage und erfasst zusätzlich sämtliche Ränder der gewählten Normalform.

Die exakten Eingaben sind im Paket unter `inputs/` enthalten.

Die ursprünglichen R34-Hypothesen wurden anhand der erhaltenen Vorgeschichte abgeglichen. R34 wird in R37 nur dann verwendet, wenn die betreffende Involution tatsächlich die ganze Fünfermenge erhält. R36 wird für eine ungerade fixierte Form sowie für ausdrücklich angegebene Koordinatenwechsel eingesetzt. Diese beiden früheren Sätze sind Abhängigkeiten des Gesamtbeweises; ihre vollständigen Prüfprogramme wurden in dieser Runde nicht nochmals ausgeführt.

Deren vollständiger Bericht wurde gelesen. Die tatsächliche Fortschreibung baut daher auf Version 23 auf, nicht auf dem älteren Ausgangsstand.

Der Ausschluss von \(e=-c\) wird gegenüber diesem Parallelstand nicht nochmals als zusätzlicher neuer Teilbefund gezählt. Der hier dokumentierte Fortschritt ist der Abschluss des dort noch offenen Restansatzes, aller übrigen Pivot- und Normalisierungsränder und die koordinatenfreie Folgerung mit dreißig Nichtnullbedingungen. Zur eindeutigen Unterscheidung heißt die vorliegende Ausarbeitung **R37-M, konsolidierter Abschluss**. Historische Datums- und Statusangaben der parallelen Eingaben bleiben unverändert erhalten; der aktuelle Stand dieses Abschlusses ist der oben genannte 6. Dezember 2026.

## 3. Paritätszerlegung und das zentrale Restkriterium

Setze

\[
U=x^2,\qquad V=y^2,\qquad w=xy,\qquad
B=b^2,\quad C=c^2,\quad E=e^2.
\]

Für eine Form \(U+tV+zw\) zerfällt die fünfte Potenz in

\[
(U+tV+zw)^5=\mathcal E(t,z^2)+zw\,\mathcal H(t,z^2),
\]

mit

\[
\mathcal E(t,A)=(U+tV)^5+10A(U+tV)^3UV+5A^2(U+tV)U^2V^2
\]

und

\[
\mathcal H(t,A)=5(U+tV)^4+10A(U+tV)^2UV+A^2U^2V^2.
\tag{4}
\]

Die Koeffizienten von \(\mathcal H\) in absteigender \(U\)-Reihenfolge sind

\[
\bigl(5,\ 10(A+2t),\ A^2+20At+30t^2,\ 10t^2(A+2t),\ 5t^4\bigr).
\]

Die reine ungerade Relation lautet deshalb

\[
b(r_1-r_2)\mathcal H(1,B)+cr_3\mathcal H(d,C)
 +er_4\mathcal H(h,E)=0.
\tag{5}
\]

Mit

\[
Q=(U+V)^2-BUV
\]

besitzt das Produkt die beiden Teile

\[
P_{\rm odd}/w=(U+aV)Q\bigl((c+e)U+(ch+ed)V\bigr),
\tag{6}
\]

\[
P_{\rm even}=(U+aV)Q\bigl((U+dV)(U+hV)+ceUV\bigr).
\]

Wegen \(r_4\ne0\) kann eine Produktdarstellung entlang der reinen Relation so verschoben werden, dass ihr Koeffizient bei \(g_4^5\) null ist. Damit liegt der ungerade Produktteil im Spann von \(\mathcal H(1,B),\mathcal H(d,C)\).

Wenn \(bc\ne0\) und \(C+2d-(B+2)\ne0\), sind diese beiden Quartiken bereits in den ersten zwei Koeffizienten unabhängig. Gleichung (5) erzwingt dann \(e\ne0\) und auch \(E+2h-(B+2)\ne0\). Die Rollen der letzten beiden Formen dürfen somit vertauscht werden.

Die entscheidende Verkleinerung der Rechnung erfolgt durch Division der Quartiken durch \(Q\). Die Determinante ihrer beiden linearen Reste ist, bis auf die Wahl der Reihenfolge,

\[
\boxed{80B^2(d^2-1)T_d},\qquad
T_d=B(d^2+1)+2C-2(d-1)^2.
\tag{7}
\]

Ist der ungerade Produktteil nicht null, muss eine nichtnullige Linearkombination der beiden Quartiken durch \(Q\) teilbar sein. Daher

\[
(d^2-1)T_d=0,
\qquad
(h^2-1)T_h=0.
\tag{8}
\]

Die Determinantenidentität selbst verlangt keine Division durch einen Pivot. Außerdem gilt

\[
\mathcal H(1,B)=5Q^2+20BQUV+16B^2U^2V^2.
\tag{9}
\]

Wegen \(B\ne0\) und \(\gcd(Q,UV)=1\) ist diese Quartik nicht durch \(Q\) teilbar. Genau diese Beobachtung wird später für die verschwindenden ungeraden Pivotfaktoren benötigt.

Die ursprünglichen vierzehn Gleichungen wurden zusätzlich direkt aus den Formen rekonstruiert: drei ungerade und vier gerade Gleichungen für die reine Relation sowie drei ungerade und vier gerade Gleichungen für das Produkt. Die rationale Rekonstruktion ist auf \(\Delta_6\ne0\) äquivalent zur ursprünglichen Matrixdarstellung. Ihre Nenner werden außerhalb dieser Karte nicht stillschweigend invertiert.

## 4. Abgeschlossene Sonderzweige bei nichtverschwindendem ungeraden Abstand

### 4.1 Der Fall \(e=-c\)

Für \(h\ne d\) ist der ungerade Produktteil proportional zu \(V(U+aV)Q\). Aus seiner Spannzugehörigkeit und aus der reinen ungeraden Relation entstehen sechs kleine Quartikgleichungen \(F_1,\ldots,F_6\). Für diese liegt eine direkte Identität

\[
C(d-1)(h-1)=\sum_{j=1}^6 A_jF_j
\tag{10}
\]

über \(\mathbb Q[a,B,C,h,d]\) vor. Die gespeicherten Multiplikatoren enthalten insgesamt 1706 Monome.

Da \(C\ne0\), folgt \(d=1\) oder \(h=1\). Ein Endkoeffizient des Produktvergleichs und bei Bedarf der reinen Relation erzwingt dann \(a=0\), entgegen der Quadratfreiheit von \(g_0\). Für \(h=d\) liegt dagegen eine tatsächliche Involution der gesamten Fünfermenge vor: Sie fixiert \(g_0\) und vertauscht beide Paare. Dies widerspricht R34 unter den beibehaltenen Originalhypothesen.

### 4.2 Gleiche Endparameter \(h=d\) bei \(c+e\ne0\)

Hier ist \(E-C\ne0\), da sonst Formen zusammenfallen oder \(c+e=0\) wäre. Zwei ungerade Rangminoren erzwingen \(d^4=1\). Für \(d=1\) liefert ein weiterer Minor eine doppelte Form. Für \(d^2=-1\) folgen \(B=-2\) und ein Widerspruch zu (8) und dem ungeraden Abstand. Für \(d=-1\) gibt das Produkt \(a=-1\). Die gerade Relation enthält anschließend

\[
Cr_3+Er_4=0,\qquad C^2r_3+E^2r_4=0.
\]

Ihre Determinante \(CE(E-C)\) ist nicht null, also wären \(r_3=r_4=0\), ein Widerspruch.

### 4.3 Die endlichen Fälle \(d^2=1\) oder \(h^2=1\)

Nach möglichem Tausch der letzten beiden Formen genügt \(d^2=1\). Die ungeraden Koeffizienten erzwingen

\[
h^4=1,\qquad (h^2-1)(E+2h)=0.
\]

Die bereits behandelten Fälle \(h=d\) abgezogen, bleiben genau folgende Fälle:

| Fall | Abgeschlossener Widerspruch |
|---|---|
| \(d=1,h=-1\), einschließlich vertauschtem Fall | Gerade Koeffizienten erzwingen \(E=8,C=-4\), ein ungerader Minor dann \(B=-20\). Eine notwendige Produktgleichung hat dort den Wert \(4096\). |
| \(d=1,h^2=-1\) | Zwei explizite Polynome in \(a\) haben eine gespeicherte rationale Linearkombination gleich eins. |
| \(d=-1,h=j,\ j^2=-1\) | Vier unmittelbar rekonstruierte notwendige Polynome \(F_i\) erfüllen \(1=\sum_{i=1}^4A_iF_i+A_5(j^2+1)\) in \(\mathbb Q[a,B,j]\). |

Das letzte Zertifikat enthält 579 Multiplikatormonomiale bei maximalem Multiplikatorgrad 19. Es erfasst beide komplexen Werte von \(j\) gemeinsam. Der darin verwendete gerade Rest wird mit einer Adjugierten und Kreuzmultiplikation gebildet; seine Notwendigkeit gilt auch bei verschwindendem geraden Pivot.

### 4.4 Entgegengesetzte Endparameter \(h=-d\)

Nach den bisherigen Fällen gilt \(T_d=T_h=0\). Setze \(k=1-B/2\), sodass

\[
C=k(d^2+1)-2d,\qquad E=k(h^2+1)-2h.
\tag{11}
\]

Für \(h=-d\) verlangt die reine ungerade Relation

\[
kd(d^2+1)=0.
\]

Der Wert \(d=0\) gäbe eine gemeinsame Nullstelle von \(g_3,g_4\). Es bleiben \(B=2\) oder \(d^2=-1\). In beiden Fällen sind \(C=-2d,E=2d\). Mit \(r=e/c\) gilt \(r^2=-1\); setze \(t=rd\).

Für \(d^2=-1\) erzwingt das Produkt \(a=t=\pm1\). Die ersten und letzten geraden Relationskoeffizienten lauten nach zulässiger Skalierung

\[
u+v+1=0,\qquad ua^5+v-t^5=0,
\]

wobei \(u\ne0\). Bei \(a=t=1\) widersprechen sie sich, bei \(a=t=-1\) erzwingen sie \(u=0\).

Für \(B=2\) geben vier kreuzmultiplizierte gerade Gleichungen zunächst \(a-3t=0\); dieser Schluss hat ein direktes Zertifikat mit 49 Monomen. Der verbleibende Widerspruch lässt sich besonders kurz zeigen. Mit

\[
G_t=t^2(3t-5),\qquad f_t=3t^3+9t^2-37t+5
\]

folgt aus den notwendigen Gleichungen \(G_t=f_t=0\), während

\[
\frac{(3921t^2+12378t-46289)G_t+(-3921t^2+5920t+800)f_t}{4000}=1.
\tag{12}
\]

Auch eine direkte Darstellung von eins durch die sechs Ausgangspolynome ist gespeichert. Durch \(a-5\) wird in diesem Beweis nicht dividiert.

### 4.5 Zusätzlich geprüfter Übergang \(a=1\)

Für \(a=1\) führt der invertierbare Wechsel

\[
s=x+iy,\qquad t=ix+y
\]

zu \(g_0=-ist\) und, nach Einzelskalierung, zu einem Paar \(s^2\pm(4/b)st+t^2\). Wegen der disjunkten Wurzelpaare sind die übrigen transformierten Formen monisch normierbar. Damit greift genau der R36-Satz. Diese Verbindung wurde algebraisch überprüft; sie beruht nicht auf einer behaupteten Symmetrie der gesamten ursprünglichen Fünfermenge.

## 5. Der generische Rest: zwei ebene Gleichungen und sieben vollständige Faktoren

Es bleibt

\[
c+e\ne0,\quad d^2,h^2\ne1,\quad h\ne\pm d,\quad T_d=T_h=0.
\]

Setze die symmetrischen Variablen und Hilfspolynome

\[
s=d+h,\qquad p=dh,\qquad A=s^2-2p,
\]

\[
Z_0=p^2+s^2-2p+1,\quad
K=p^2+3s^2-6p+1,\quad m=p+s+1.
\]

Der reine ungerade Endkoeffizient liefert

\[
k=\frac{4A}{K},\qquad B=2(1-k).
\tag{13}
\]

Dabei ist \(K\ne0\) bewiesen: Aus \(K=0\) folgte \(d^2+h^2=0\) und dann einer der schon ausgeschlossenen Werte \(d^2=1\) oder \(h^2=1\). Nach dieser Substitution lauten die beiden ungeraden Abstände

\[
C+2d-(B+2)=\frac{4(d^4-1)}K,
\qquad
E+2h-(B+2)=\frac{4(h^4-1)}K.
\]

Somit sind auch \(d^4-1,h^4-1\ne0\). Der verbleibende mittlere ungerade Relationskoeffizient reduziert sich auf

\[
\boxed{G(s,p)=3sK^2m+8sAZ_0m-32AZ_0K=0.}
\tag{14}
\]

Dieses Polynom hat Gesamtgrad sechs, 26 Monome und konstanten Leitkoeffizienten \(-61\) als Polynom in \(s\). Ferner sind \(s\ne0\), \(A\ne0\) und

\[
(p+1)^2-s^2=(d^2-1)(h^2-1)\ne0
\]

gesichert. **Der Wert \(p=0\) wird nicht ausgeschlossen und nicht wegdividiert.**

### 5.1 Der quadratische Produktquotient

Der durch \(Q\) teilbare Teil des zweidimensionalen ungeraden Potenzspanns ist eine Gerade. Sein monischer Quotient ist

\[
U^2+\sigma UV+\pi V^2.
\]

Eine symmetrische, direkt verifizierte Darstellung lautet mit

\[
N=64(1-k)^2,
\quad
W=s\bigl((k^2-5)A-18k^2-6\bigr)+16k(s^2-p+1)
\]

\[
\boxed{\pi=1-\frac{NsA}{W},\qquad
\sigma=\frac{8(\pi+p^2)}K.}
\tag{15}
\]

Die Nichtnullheit von \(W\) wurde aus der nichtnulligen führenden Produktkomponente und einer expliziten Identität bewiesen. Sie wird nicht aus einem vermuteten generischen Verhalten abgeleitet. Genauer, für

\[
\kappa(t)=(k^2-5)(t^4+1)-(18k^2+6)t^2+16k(t^3+t)
\]

gilt

\[
(d^4-1)W+sA(N-\kappa(d))=\frac{2(d-1)(h-1)}{K^2}G.
\]

An einer Lösung ist \(N-\kappa(d)\ne0\), weil sonst der führende Koeffizient jedes durch \(Q\) teilbaren Quartiks im betreffenden Spann null wäre, während (6) den führenden Koeffizienten \(c+e\ne0\) hat. Damit ist die Division in (15) zulässig.

Mit \(r=e/c\) und

\[
\zeta=\frac{h+rd}{1+r}
\]

faktorisiert der Produktquotient als \((U+aV)(U+\zeta V)\). Daher

\[
\zeta^2-\sigma\zeta+\pi=0,
\tag{16}
\]

und aus \(r^2C=E\) folgt

\[
(ks-2)\zeta^2+2k(1-p)\zeta+2p-ks=0.
\tag{17}
\]

Der mögliche Gradabfall in (17) wird beibehalten: Durch \(ks-2\) wird nicht dividiert.

Nach Beseitigung nur der bereits begründet nichtnulligen Nenner liefert der Resultant von (16), (17) ein notwendiges Polynom \(R(s,p)\) vom Gesamtgrad 21 mit 234 Monomen. Die dabei entfernten weiteren Faktoren sind \(s+p+1\) und \((-s+p+1)^2\); ihre Nichtnullheit folgt aus \((p+1)^2-s^2\ne0\). Das vollständige Polynom \(R\) ist in `root_analysis/generic_symmetric_system.json` gespeichert und wird unabhängig aus (15)–(17) rekonstruiert.

### 5.2 Exakte Elimination ohne verlorenen Faktor

Es gilt \(\gcd(G,R)=1\) über \(\mathbb Q\). Die vollständige Resultante ist

\[
\begin{aligned}
\operatorname{Res}_s(G,R)={}&-2^{113}3^6\,61^2\,p^4(p-1)^{22}
(35p^2+66p+35)^2\\
&\cdot(p^2-6p+1)^4(p^2+1)^{34}F_8(p)H_8(p),
\end{aligned}
\tag{18}
\]

mit

\[
\begin{aligned}
F_8={}&639p^8-15672p^7+72388p^6-92168p^5+68602p^4\\
&-92168p^3+72388p^2-15672p+639,
\end{aligned}
\]

\[
\begin{aligned}
H_8={}&285251p^8-8427160p^7+31421684p^6-45402280p^5\\
&+45134866p^4-45402280p^3+31421684p^2-8427160p+285251.
\end{aligned}
\]

Der Resultantengrad ist 122. Alle sieben Faktoren samt Vielfachheiten werden geprüft. Eine gemeinsame Nullstelle von \(G,R\) muss über mindestens einem dieser Faktoren liegen; keiner wird aus numerischen oder reellen Erwägungen verworfen.

### 5.3 Die zusätzliche gerade Gleichung

Die ungerade Reduktion allein reicht zum Ausschluss aller Faktoren nicht aus. Aus der reinen geraden Relation wird deshalb ein symmetrischer Vektor gewonnen:

\[
F_{\rm sym}=(\zeta-d)(d^4-1)\mathcal E(h,E)
 +(\zeta-h)(h^4-1)\mathcal E(d,C).
\tag{19}
\]

Er gehört zum Spann von \((U+aV)^5\) und \(\mathcal E(1,B)\). Die bei dieser Herleitung benutzten Faktoren sind nicht null, denn

\[
\zeta-d=\frac{h-d}{1+r},\qquad
\zeta-h=\frac{r(d-h)}{1+r}.
\]

Nach \(\zeta=\sigma-a\) ist (19) symmetrisch in \(d,h\). Vier notwendige gerade Polynome werden durch Adjugierte und Kreuzmultiplikation erzeugt. Dabei werden nur die Faktoren \(50K,50K,25K^2,5K^3\) entfernt. Insbesondere wird kein Faktor \(a-1-2B\) entfernt.

Für die nachfolgenden Einheitszertifikate genügt bereits die **erste** dieser vier Gleichungen, zum Koeffizienten \(U^3V^2\), zusammen mit der nennerbereinigten Gleichung

\[
Q_a:\quad a^2-\sigma a+\pi=0.
\tag{20}
\]

### 5.4 Abschluss sämtlicher sieben Faktoren

| Faktor in (18) | Exakter Abschluss |
|---|---|
| \(p\) | Eine direkte Idealidentität erzwingt \(s=0\), entgegen \(h\ne-d\). |
| \(p^2-6p+1\) | Eine direkte Idealidentität erzwingt ebenfalls \(s=0\). |
| \(p^2+1\) | Eine gespeicherte Identität erzwingt \((s^2-2p)^3=0\), entgegen \(A\ne0\). |
| \(35p^2+66p+35\) | Zunächst folgt \(s=5(p+1)\). Danach haben \(Q_a\), die erste gerade Gleichung und der quadratische Faktor eine direkte rationale Linearkombination gleich eins. |
| \(p-1\) | Zunächst folgt \(s(s-2)H_4(s)=0\), mit \(H_4=61s^4+52s^3-128s^2-80s+48\). Die ersten beiden Faktoren sind offen; \(Q_a\), die erste gerade Gleichung und \(H_4\) erzeugen eins. |
| \(F_8\) | Eine direkte Identität bestimmt \(s=s_0(p)\); die spezialisierten Gleichungen \(Q_a\), die erste gerade Gleichung und \(F_8\) erzeugen eins. |
| \(H_8\) | Derselbe vollständige Nachweis mit \(s=s_1(p)\) und \(H_8\). |

Die beiden Oktiknachweise haben ausdrücklich die Form

\[
s-s_j(p)=A_j(s,p)G+B_j(s,p)R+C_j(s,p)\phi_j(p),
\]

\[
1=U_j(a,p)q_j(a,p)+V_j(a,p)e_j(a,p)+W_j(a,p)\phi_j(p),
\]

mit \(\phi_0=F_8,\phi_1=H_8\). Hier sind \(q_j,e_j\) die nach \(s=s_j(p)\) modulo \(\phi_j\) reduzierten notwendigen Gleichungen. Die ersten Identitäten besitzen jeweils 483 Multiplikatorterme bei maximalem Grad 26. Es werden nur rationale Konstanten dividiert; weitere Parameterfaktoren werden nicht invertiert.

Damit ist der generische Rest über jedem algebraisch abgeschlossenen Körper der Charakteristik null ausgeschlossen. Die fertigen Multiplikatoridentitäten werden durch Ausmultiplizieren geprüft; die zu ihrer Gewinnung eingesetzten Eliminationsverfahren sind nicht als unbelegte Blackbox das Endzertifikat.

## 6. Vollständige Behandlung der Pivot- und Normalisierungsränder

### 6.1 Der gerade Pivot \(a-1-2B=0\)

Die rationale Rekonstruktion des ursprünglichen Vierzehngleichungssystems bleibt auf \(\Delta_6\ne0\) beschränkt. Der eigentliche Ausschluss verwendet jedoch nur notwendige polynomiale Gleichungen. Sämtliche verwendeten geraden Reste sind durch Kreuzmultiplikation gebildet und auch bei singulärem geraden Pivot notwendig.

Die vollständige Prüfung aller Sonderzweige sowie der geraden generischen Herleitung bestätigt: Keines der abschließenden Einheitszertifikate dividiert durch \(a-1-2B\). Ebenso wird aus voller Unterstützung nicht unzulässig die Nichtnullheit eines an diesem Pivot verschwindenden Cramer-Zählers gefolgert. Unter ausdrücklicher Beibehaltung von Potenzrang vier gilt der Ausschluss daher auch hier.

### 6.2 Die Fälle \(c=0\) und \(e=0\)

Sind beide null, liegt eine globale Involution der fünf Formen vor, entgegen R34. Ist genau einer null, erzwingt die volle reine Relation einen eindimensionalen ungeraden Potenzspann. Der ungerade Produktteil ist zugleich nicht null und durch \(Q\) teilbar. Dies widerspricht (9). Damit sind diese Ränder vollständig geschlossen.

### 6.3 Der ungerade Abstand \(C+2d=B+2\)

Nun seien \(c,e\ne0\) und \(C+2d=B+2=:t\). Die ersten zwei ungeraden Relationskoeffizienten geben \(E+2h=t\). Falls der ungerade Produktteil null ist, folgt \(e=-c,h=d\), also wieder die durch R34 ausgeschlossene globale Involution.

Andernfalls hat der ungerade Potenzspann genau Dimension zwei: Dimension eins widerspräche (9). Auch die Paare \(\mathcal H(1,B),\mathcal H(d,C)\) und \(\mathcal H(1,B),\mathcal H(h,E)\) sind jeweils unabhängig. Die volle Relation erzwingt dies selbst dann, wenn ihr spezieller Zweizeilenpivot verschwindet.

Die Restdeterminanten (7) sind weiterhin gültig. Hier ist

\[
T_d=(t-4)d^2+3t-4,
\qquad T_h=(t-4)h^2+3t-4.
\]

Die Fälle \(d=1\), \(h=1\) oder \(h=d\) sind durch doppelte Formen beziehungsweise den bereits behandelten verschwindenden Produktteil ausgeschlossen. Wenn eines der Quadrate eins ist, folgt aus der Proportionalität der Differenzvektoren auch \(h=d=-1\), wiederum unmöglich. Andernfalls müssen beide \(T\)-Faktoren null sein. Daraus folgt \(h=-d\), und der mittlere Koeffizientenvergleich erzwingt \(t=0\).

Es bleibt genau

\[
B=-2,\quad d^2=-1,\quad h=-d,\quad C=-2d,\quad E=2d.
\]

Die beiden unabhängigen ungeraden Vektoren sind jetzt

\[
(5,0,-6,0,5),\qquad (5,0,6,0,5).
\]

Ihr erster/mittlerer Minor ist 60. Das Produkt erzwingt wie im Endkoeffizientenargument aus Abschnitt 4.4 \(a=\pm1\); die gerade Relation liefert einen unmittelbaren Widerspruch oder \(r_0=0\). Auch der letzte komplexe Rand ist damit geschlossen. Die gesamte monische Familie (2) ist unter den Originalhypothesen ausgeschlossen.

### 6.4 Die nichtmonischen Koeffizientenkarten

Eine nichttriviale Involution lässt sich über dem algebraisch abgeschlossenen Körper zu \((x:y)\mapsto(-x:y)\) diagonalisieren. Eine fixierte quadratische Eigenform ist entweder gerade oder proportional zu \(xy\). Der ungerade Fall ist R36. Im geraden Fall erzwingt Quadratfreiheit die Normalisierung \(g_0=x^2+ay^2\), \(a\ne0\).

Bei einem vertauschten Paar müssen beide äußeren Koeffizienten von null verschieden sein; andernfalls hätten die beiden Formen eine gemeinsame Nullstelle. Durch diagonalen Koordinatenwechsel und Formskalierungen kann das Paar deshalb zu \(x^2\pm bxy+y^2\) normiert werden.

Von den letzten beiden Formen kann höchstens eine einen verschwindenden \(x^2\)-Koeffizienten haben. Haben beide einen nichtnulligen Koeffizienten, ist bereits die monische Familie erreicht. Andernfalls lautet nach Skalierung

\[
g_3=x^2+cxy+dy^2,\qquad g_4=xy+ey^2.
\]

Für \(e=0\) greift R36 nach Umbenennung. Für \(e\ne0,d\ne0\) macht der Achsentausch \(x\leftrightarrow y\) alle Formen monisch. Es verbleibt genau

\[
g_3=x^2+cxy,\qquad g_4=xy+ey^2,
\tag{21}
\]

mit \(bce\ne0\).

Dieser Rand besitzt einen besonders kurzen eigenen Ausschluss. Die ungeraden Potenzteile liefern

\[
C=B+2,\qquad E(B+2)=1,\qquad B^2-12B-22=0.
\]

Das ungerade Produkt ist

\[
(U+aV)Q(U+ceV).
\]

Seine Teilbarkeit durch \(Q\) erzwingt über die Restdeterminante

\[
B+2C-2=0,\qquad\text{also }3B+2=0.
\]

Dies widerspricht der exakten Identität

\[
\boxed{\frac{(3B-38)(3B+2)-9(B^2-12B-22)}{122}=1.}
\tag{22}
\]

Die Normalisierungsfälle sind damit erschöpft. Koordinatenwechsel und individuelle Formskalierungen erhalten alle Voraussetzungen des Satzes. Zusammen mit R36 für ungerade Fixierung ist Satz R37 vollständig bewiesen.

## 7. Vom geometrischen Satz zu den dreißig Polynomen

Für die Diskriminante und ihre Polarform gelten direkt

\[
D(f,f)=\Delta(f),\quad
\Delta(f+g)=\Delta(f)+2D(f,g)+\Delta(g),
\]

\[
4\operatorname{Res}(f,g)=D(f,g)^2-\Delta(f)\Delta(g).
\tag{23}
\]

Angenommen, einer der Faktoren \(I_{i;jk}\) aus (1) sei null. Wegen \(\Delta_j,\Delta_k\ne0\) kann ein \(\alpha\ne0\) mit

\[
\alpha^2\Delta_k=\Delta_j,\qquad D_{ij}=\alpha D_{ik}
\]

gewählt werden. Wenn \(D_{ik}\ne0\), nimmt man \(\alpha=D_{ij}/D_{ik}\). Falls \(D_{ik}=0\), erzwingt (1) auch \(D_{ij}=0\), und jede der beiden Quadratwurzeln ist zulässig. Dieser Nullzweig wird ausdrücklich eingeschlossen.

Setze \(q=f_j-\alpha f_k=A_qx^2+B_qxy+C_qy^2\). Die Resultantenbedingung sichert \(\Delta_q\ne0\): Aus \(\Delta_q=0\) folgte \(D_{jk}^2=\Delta_j\Delta_k\), entgegen den disjunkten Wurzelpaaren. Definiere

\[
J_q=\begin{pmatrix}-B_q&-2C_q\\2A_q&B_q\end{pmatrix}.
\]

Direkt gelten

\[
J_q^2=\Delta_q\operatorname{Id},\qquad
\det J_q=-\Delta_q,\qquad
J_q^*f=\Delta_q f-2D(q,f)q.
\tag{24}
\]

Also ist die Projektivklasse von \(J_q\) eine nichttriviale Involution. Sie erfüllt

\[
J_q^*f_i=\Delta_q f_i,\quad
J_q^*f_j=\alpha\Delta_q f_k,\quad
J_q^*f_k=\frac{\Delta_q}{\alpha}f_j.
\]

Damit ist \(f_i\) eine gerade fixierte Form und das Paar \(f_j,f_k\) wird vertauscht. Genau dies verbietet Satz R37. Folglich gilt (1).

Die Kovarianz lautet

\[
\Delta(T^*f)=\det(T)^2\Delta(f),\qquad
D(T^*f,T^*g)=\det(T)^2D(f,g).
\]

Daher skaliert \(I_{i;jk}\) bei individuellem \(f_\nu\mapsto\lambda_\nu f_\nu\) mit \(\lambda_i^2\lambda_j^2\lambda_k^2\), bei gemeinsamem Koordinatenwechsel mit \(\det(T)^6\). Die Nichtnullbedingungen sind intrinsisch. Sie haben Grad sechs in den allgemeinen Formkoeffizienten und jeweils Grad zwei in den drei beteiligten Formen. Ihre algebraische Unabhängigkeit wird nicht behauptet.

Auch die Umkehrung ist geprüft: Jede Involution mit einer fixierten Formlinie und einem vertauschten Paar erzwingt \(I_{i;jk}=0\), unabhängig davon, ob die fixierte Form gerade oder ungerade ist. Im allgemeinen Ansatz mit \(f_0=xy\), \(f_j=x^2+b_jxy+d_jy^2\) vereinfacht sich ein Teil zu

\[
\boxed{I_{0;jk}=4(d_jb_k^2-d_kb_j^2)\ne0.}
\tag{25}
\]

Das Paket enthält alle dreißig Polynome in allgemeinen Koeffizienten sowie alle dreißig Spezialisierungen der nächsten Karte.

## 8. Genau nächste Aufgabe: allgemeine Siebenparameterkonfiguration

Die verbleibende allgemeine Aufgabe wird jetzt ohne Annahme eines vertauschten Paars normalisiert:

\[
f_0=xy,\qquad f_1=(x-y)(x-\ell y),
\]

\[
f_j=x^2+b_jxy+d_jy^2,\qquad j=2,3,4.
\tag{26}
\]

Dies sind sieben Parameter \(\ell,b_2,d_2,b_3,d_3,b_4,d_4\). Zehn verschiedene Wurzeln erlauben diese Normalisierung: Die Wurzeln von \(f_0\) werden auf null und unendlich gelegt, eine Wurzel von \(f_1\) auf eins; alle übrigen Formen sind anschließend monisch normierbar.

Sei \(M\) die \(11\times5\)-Koeffizientenmatrix der fünften Potenzen, Zeile \(j\) zum Monom \(x^{10-j}y^j\). Die mittlere Zeile 5 ist für \(f_0^5=x^5y^5\) reserviert. Aus den übrigen zehn Zeilen werden drei gewählt; das ergibt

\[
\binom{10}{3}=120
\]

mögliche Rangpatches. In jedem wird ein Minor \(\delta\) der Spalten 1, 2, 3 invertiert. Die Standardkarte verwendet Zeilen 0, 1, 2. Ihre drei reinen Rekonstruktionskoeffizienten seien \(u\), die drei Produktkoeffizienten \(v\), jeweils mit der Adjugierten und ohne Vorabdivision bestimmt. Die übrigen sieben nichtmittleren Zeilen liefern sieben reine und sieben Produktgleichungen.

Die vollständige reine Relation und eine besondere Produktdarstellung werden explizit rekonstruiert. Die offenen Faktoren enthalten sämtliche Relationskoeffizienten einschließlich \(\delta\), fünf Diskriminanten, zehn homogene Resultanten und die dreißig Faktoren (1). Unter Potenzrang vier und voller Unterstützung sind die ersten vier Potenzspalten unabhängig; deshalb haben die drei nach Entfernung von \(f_0^5\) verbleibenden Spalten Rang drei. Mindestens einer der 120 Minoren ist also nicht null. Eine einzelne Karte wird nicht mit der gesamten Aufgabe gleichgesetzt.

`next_general_system.json` enthält die vierzehn vollständigen Polynome der Standardkarte, die Rekonstruktionsformeln, alle offenen Faktoren und die Liste aller 120 Zeilenwahlen. `prepare_general_next_test.py` kann jede dieser Karten erzeugen.

**Genau nächste auszuführende Aufgabe:** Das Vierzehngleichungsideal der ausgewählten allgemeinen Karte über \(\mathbb Q\) an allen angegebenen offenen Faktoren saturieren. Entweder ist ein exaktes Leerezertifikat zu bestimmen oder ein zulässiger Charakteristik-null-Punkt beziehungsweise eine Komponente einschließlich aller ursprünglichen Bedingungen. Wird eine Karte ausgeschlossen, sind die übrigen Karten zu behandeln oder durch eine bewiesene Umbenennungs- beziehungsweise Koordinatenreduktion abzudecken.

Diese allgemeine Aufgabe wurde in R37 **nur vorbereitet**. Weder die neue Standardkarte noch die Vereinigung der 120 Karten wurde bereits als leer oder nichtleer entschieden. Ein Formpunkt allein würde überdies die nachgelagerten Chow-, Galoisabstiegs- und Hodgefragen noch nicht lösen.

## 9. Reproduzierbarkeit und Prüfstand

Der zentrale Aufruf lautet nach Entpacken:

```bash
python3 run_checks.py
```

Er führt zwölf mathematische Prüfprogramme und ein getrennt gekennzeichnetes Programm zur Konstruktion der nächsten Aufgabe aus. Die dokumentierte Umgebung verwendet Python 3.12.16 und SymPy 1.14.0. Benötigt werden Python und SymPy; weder Sage noch Singular noch ein externer Dienst ist für die abschließenden Identitätsprüfungen erforderlich.

| Prüfung | Gegenstand |
|---|---|
| 1 | Direkte Paritätsrekonstruktion der ursprünglichen vierzehn Gleichungen, gleiche Endparameter und Koordinatenwechsel bei \(a=1\). |
| 2 | Direkte 1706-Term-Identität für \(e=-c,h\ne d\). |
| 3 | Gegenüberliegende Endparameter, Endkoeffizienten und beide kleinen Einheitszertifikate. |
| 4 | Restdeterminante, endliche Sonderzweige und 579-Term-Zertifikat über \(\mathbb Q[a,B,j]\). |
| 5 | Unabhängiger Abgleich der symmetrischen Reduktion, aller erforderlichen Nenner und des Quotienten. |
| 6 | Unabhängige Rekonstruktion der ebenen Gleichungen \(G,R\). |
| 7 | Herleitung der vier notwendigen geraden Polynome durch Kreuzmultiplikation. |
| 8 | Vollständiger Resultant, beide Oktik-Mitgliedschaftsidentitäten und beide Oktik-Einheitszertifikate. |
| 9 | Sämtliche fünf übrigen Resultantenfaktoren und deren direkten Zertifikate. |
| 10 | Verschwindender ungerader Pivot, \(c=0,e=0\) und die komplexen Endkoeffizienten am Rand. |
| 11 | Nichtmonische Randkarte, ihre Normalisierung und die Identität (22). |
| 12 | Resultantenkonstante, Involutionsmatrix, Polarformidentitäten, Gewichte und alle dreißig Invarianten. |
| 13, nur Vorbereitung | Rekonstruktion des allgemeinen Siebenparametersystems und Vergleich mit der gespeicherten Standardkarte. |

Der zusammengeführte Lauf und sein maschinenlesbarer Status stehen in `verification_summary.json`, die Einzelprotokolle unter `final_checks/`. Die Zertifikate enthalten die vollständigen rationalen Multiplikatoren; die großen Polynome werden nicht lediglich durch Beschreibungen ersetzt. Eingabe- und Zertifikatshashes werden in den einzelnen Prüfungen und im Paketmanifest dokumentiert.

Ein zusätzlicher unabhängiger Prüfer der nächsten Karte (`agent_audit/verify_general_next_source.py`) rekonstruiert alle vierzehn Gleichungen durch exakte Faltung, prüft beide Darstellungen, die fünfzig offenen Listeneinträge und sämtliche 120 Zeilenwahlen. Sein erfolgreicher Lauf ist separat protokolliert. Ein dort benutzter Umgebungswert zeigt nur, dass die 120 Minorpolynome nicht identisch null sind; er ist ausdrücklich kein zulässiger Punkt des Forschungsproblems.

Die schlüssigen algebraischen Identitäten sind exakt. Die logischen Fallunterscheidungen, Nichtnullbegründungen und Normalisierungsargumente stehen zusätzlich in den Beweisnotizen und diesem Bericht. Eine formale Beweisassistentenprüfung oder externe Begutachtung wird nicht behauptet. Aus endlichen Körpern, numerischen Näherungen oder erfolglosen Suchläufen wird kein Charakteristik-null-Ausschluss abgeleitet.

## 10. Bedeutung für den fortlaufenden Forschungsstand

Die R36-Sechsparameteraufgabe kann als abgeschlossen geführt werden. Die Aussage geht über ihre ursprünglich offene Karte hinaus und liefert eine intrinsische Einschränkung jeder noch möglichen allgemeinen Fünferkonfiguration. Der Fortschritt besteht sowohl im vollständigen Ausschluss der partiellen Involution als auch in den dreißig nun zulässig zusätzlich invertierbaren Polynomen.

R33s Vierträgerklassifikation, R34s trivialer Formenstabilisator, R35s Aussage zur geometrisch irreduziblen Residualkubik und R36s Ausschluss der ungeraden fixierten Form bleiben als früherer Bestand erhalten. Sie werden durch R37 weder ersetzt noch in ihren Hypothesen stillschweigend verstärkt. Die Frage nach einer allgemeinen zulässigen Konfiguration, die anschließenden Quotienten-Chow- und Abstiegsfragen und insbesondere die Algebraizität von \(v_{11}\) bleiben offen.

Dieser Bericht enthält keine Prioritätsbehauptung. Er dokumentiert den neuen internen Beweisstand, die vollständigen nachprüfbaren Zertifikate und eine konkret vorbereitete nächste Aufgabe.
