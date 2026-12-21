# R14 — Dwork-Sextiken: motivische Reduktion auf Rang fünf, vollständiger Jetbeweis und unendlicher Kandidatenausschluss

Manueller Forschungsabschluss, begonnen am 4. Dezember und abgeschlossen am 5. Dezember 2026. Fortsetzung der Suche nach einem Beweis oder Gegenbeispiel zur allgemeinen rationalen Hodge-Vermutung.

## 0. Ergebnis und wissenschaftliche Einordnung

**Die allgemeine rationale Hodge-Vermutung ist weiterhin weder bewiesen noch widerlegt.** Diese Runde schließt einen präzisen Teil unserer Untersuchung und ordnet ihn zugleich stärker in die bestehende Literatur ein:

1. Ein nachgelesener Satz von André Chatzistamatiou reduziert die rationale Hodge-Vermutung für **jede glatte Dwork-Sextik-Vierfalt** auf den primitiven invarianten Teil vom Rang fünf. Sämtliche rationalen Hodgeklassen im nichtinvarianten Anteil sind bereits durch diesen veröffentlichten Satz und Lefschetz (1,1) algebraisch. Das gilt auch an besonderen Parametern, an denen dort zusätzliche Hodgeklassen auftreten.
2. Ein direkter, vollständig ausgeschriebener Fermat-Jetbeweis zeigt: Für sehr allgemeine Fasern sind die rationalen Hodgeklassen in Grad vier genau der ambiente Rang eins und der in R13 konstruierte reine Rang 1170. Ihre rationale Dimension ist 1171. Die rationale Hodge-Vermutung gilt dort in allen Kodimensionen.
3. Im noch relevanten invarianten Rang-fünf-System wird auf dem gesamten Intervall \(0<\psi<1\) die **vollständige unendliche Monodromiebahn der bekannten Fermat-Hodge-Linie** ausgeschlossen. Grundlage ist eine tatsächliche geometrische rationale Gitterstruktur und die exakte Normschranke \(310/9\).
4. Das Jetargument verallgemeinert sich auf alle geraddimensionalen Dworkfamilien. Es bestimmt dort die sehr allgemeinen rationalen Hodgeklassen, beweist deren Algebraizität in höheren Dimensionen aber nicht.

Die Einordnung gegenüber R13 wird ausdrücklich korrigiert: Der algebraische Erzeugungssatz für den reinen Rang-1170-Teil besitzt durch Chatzistamatiou einen älteren, sogar stärkeren Existenznachweis. Die expliziten R13-Flächen und Rangzertifikate bleiben konkrete Konstruktionen. Ebenso darf der hier ausgeschriebene sehr-allgemein-Satz nicht als neue Lösung eines bislang offenen Literaturproblems ausgegeben werden. Für die allgemeine Vermutung nennt auch die aktuell geprüfte Clay-Seite weiterhin den Status „Unsolved“ [Q1].

Unsere Leistungen dieser Runde sind die genaue Anwendung und Einordnung des veröffentlichten Motivsatzes, ein eigenständig ausgearbeiteter direkter Jetbeweis mit reproduzierbaren Zeugen, die geprüfte Normsperre und die weitere konkrete Geometrie am Ausnahmeparameter. Es gibt keinen Neuheitsanspruch, keine formale Verifikation durch einen Beweisassistenten und kein externes Peer Review.

## 1. Familie und die jetzt verbleibende Frage

Wir betrachten
\[
X_\psi:\quad F_\psi=\sum_{i=0}^{5}x_i^6-6\psi M=0,
\qquad M=x_0x_1x_2x_3x_4x_5,
\qquad B=\mathbf A^1_{\mathbf C}\setminus\mu_6.
\]
Alle Parameter sind endlich; die Fasern sind genau für \(\psi^6\ne1\) glatt. Mit der Hyperflächenklasse \(h\) ist
\[
H^4(X_\psi,\mathbf Q)=\mathbf Qh^2\oplus V_\psi,
\qquad \operatorname{rk}V=2605.
\]
Die primitiven Hodgezahlen sind \((1,426,1751,426,1)\). Die Gruppe
\[
G=\ker(\mu_6^6\xrightarrow{\prod}\mu_6)/\mu_6,
\qquad |G|=1296,
\]
operiert auf jeder Faser. Ihr Mittelungsprojektor ist algebraisch und rational:
\[
e_G=\frac1{1296}\sum_{g\in G}\Gamma_g.
\]
Der primitive invariante Teil
\[
V^{\mathrm{inv}}=e_GV
\]
hat Rang fünf und Hodgezahlen \((1,1,1,1,1)\). Der übrige primitive Anteil hat Rang 2600.

| Anteil | Kohomologischer Rang | Ergebnis für rationale Hodgeklassen |
|---|---:|---|
| Ambienter Anteil \(\mathbf Qh^2\) | 1 | Immer algebraisch |
| Durchgehend reiner nichtinvarianter Anteil | 1170 | Immer algebraisch; zusätzlich explizite R13-Zyklen |
| Variierender nichtinvarianter Anteil | 1430 | Jede dort auftretende rationale Hodgeklasse ist algebraisch |
| Primitiver invarianter Anteil | 5 | Verbleibende Frage an besonderen Parametern |

Die Rangzahl 2600 bedeutet nicht, dass alle Vektoren dieses Raums Hodge oder algebraisch wären. Die Aussage betrifft genau die rationalen Vektoren, die an der jeweiligen Faser Hodgegrad \((2,2)\) besitzen.

Da im invarianten Teil die komplexe \((2,2)\)-Dimension eins ist, gibt es dort auf einer festen Faser entweder keine nichtnull rationale Hodgeklasse oder genau eine rationale Linie. Die Hodge-Vermutung für die ganze Faser ist somit auf die Algebraizität dieser eventuell vorhandenen einen Linie reduziert. Das ist eine Aussage über diese konkrete Familie, keine Reduktion aller glatten projektiven Varietäten auf einen Rang-fünf-Raum.

## 2. Der veröffentlichte Motivsatz und sein präziser Hodge-Schluss

Chatzistamatiou beweist in Theorem 2.3 [Q2] für jede glatte Dworkfaser eine Zerlegung durch algebraische Korrespondenzen
\[
h(X_\psi)\simeq h(X_\psi)^G\oplus N_\psi\otimes\mathbf Q(-1),
\tag{2.1}
\]
mit einem effektiven Chowmotiv \(N_\psi\). In seiner Notation ist unsere Familie der Fall \(n=5\), \(\lambda=-6\psi\). Die dort mitwirkende diagonale Untergruppe wirkt projektiv trivial; ihre Mittelung induziert denselben Projektor wie unser Quotient \(G\). Die Voraussetzungen gelten über \(\mathbf C\), auch für transzendente glatte Parameter.

Die entscheidende Folgerung für Vierfalten wird hier ausdrücklich hergeleitet. Proposition 1.2 und ihr Beweis realisieren den komplementären Projektor über ein glattes projektives Modell \(Y\) eines Divisors von \(X_\psi\). Es gibt rationale algebraische Korrespondenzen mit
\[
Z_*:H^4(X_\psi,\mathbf Q)\longrightarrow H^2(Y,\mathbf Q),
\qquad
f_*:H^2(Y,\mathbf Q)\longrightarrow H^4(X_\psi,\mathbf Q),
\]
sodass auf dem komplementären Summanden die passende Komposition die Identität ist. In einer Wahl der Faktorisierung gilt direkt
\[
f_*Z_*=1-e_G.
\tag{2.2}
\]
Hier hat \(Y\) Dimension drei; \(Z_*\) vermindert beide Hodgeindizes um eins, \(f_*\) erhöht sie um eins.

Sei nun
\[
\alpha\in(1-e_G)H^4(X_\psi,\mathbf Q)\cap H^{2,2}(X_\psi).
\]
Dann ist \(\beta=Z_*\alpha\) eine rationale \((1,1)\)-Klasse auf dem glatten projektiven \(Y\). Nach Lefschetz (1,1) ist \(\beta\) eine rationale Linearkombination von Divisorenklassen. Ihr algebraischer Pushforward hat wegen (2.2) Klasse \(\alpha\). Also
\[
\boxed{(1-e_G)\operatorname{Hdg}^2(X_\psi)
\subseteq\operatorname{cl}\bigl(\operatorname{CH}^2(X_\psi)_{\mathbf Q}\bigr)
\quad\text{für jedes }\psi\in B.}
\tag{2.3}
\]

Es wird keine allgemeine Hodge-Vermutung für \(Y\) vorausgesetzt: Benötigt wird nur der bewiesene Satz für Divisoren [Q3]. Auch ein bloß abstrakter Isomorphismus von Hodge-Strukturen würde für die Algebraizität nicht reichen; ausschlaggebend sind die algebraischen Korrespondenzen im Motivsatz. Die Richtungen, Grade und rationalen Koeffizienten dieser Abbildung werden in der unabhängigen Notiz r14_motivische_reduktion.md nochmals geprüft.

Damit sind die vormals allgemein offen bezeichneten nichtinvarianten variierenden Blöcke als Hodge-Vermutungsproblem dieser Familie erledigt. Ihre expliziten Zyklen können weiterhin interessante Geometrie liefern. Für die Suche nach einem Gegenbeispiel in dieser Familie müssen wir jedoch den invarianten Teil treffen.

## 3. Direkter Satz für sehr allgemeine Fasern

Schreibe
\[
V=W_{\mathrm{pur}}\oplus V_{\mathrm{mix}},
\qquad
\operatorname{rk}W_{\mathrm{pur}}=1170,\quad
\operatorname{rk}V_{\mathrm{mix}}=1435.
\]
Die Bezeichnungen beziehen sich auf die \(G\)-Charakterblöcke: Ein reiner Block besitzt auf jeder Faser ausschließlich Hodgegrad \((2,2)\). Die gemischten Blöcke enthalten zusätzlich andere Hodgegrade. Beide Summanden sind hier rational und flach. Insbesondere gehört der invariante Rang-fünf-Teil zum gemischten Anteil.

**Satz.** Es gibt eine höchstens abzählbare Menge \(E\subset B(\mathbf C)\), sodass
\[
\boxed{\operatorname{Hdg}^2(X_\psi)
=\mathbf Qh^2\oplus W_{\mathrm{pur},\psi},
\qquad \dim_{\mathbf Q}\operatorname{Hdg}^2(X_\psi)=1171}
\tag{3.1}
\]
für jedes \(\psi\notin E\). Alle Klassen auf der rechten Seite sind algebraisch. Somit gilt die rationale Hodge-Vermutung in allen Kodimensionen einer solchen Faser.

„Sehr allgemein“ bedeutet hier genau: außerhalb dieser höchstens abzählbaren Menge. Die Menge ist nicht als endlich bewiesen, kann als gesamte Vereinigung dicht sein und ist nicht als Teilmenge von \(\overline{\mathbf Q}\) bestimmt. Insbesondere folgt keine Aussage für jeden transzendenten Parameter und kein effektiver Test, der für einen beliebig vorgegebenen Parameter entscheidet, ob er zu \(E\) gehört.

Die rationale Dimension 1171 ist von der komplexen Hodgezahl \(h^{2,2}(X_\psi)=1752\) zu unterscheiden. Die übrigen komplexen mittleren Richtungen enthalten an einer sehr allgemeinen Faser keine zusätzlichen rationalen Vektoren.

### 3.1 Fermatlinien und Hodgegrade

Am Fermatpunkt \(\psi=0\) werden die primitiven Linien durch
\[
\mathcal A=\{a\in\{1,2,3,4,5\}^{6}:\ \sum_i a_i\equiv0\pmod6\}
\]
indiziert. Für \(q(a)=\sum_i a_i/6\) lautet der Hodgegrad
\[
(5-q(a),q(a)-1).
\]
Ein \(G\)-Charakter identifiziert genau gemeinsame Verschiebungen aller sechs Einträge modulo sechs. Gültige Lifts besitzen keine Nullkoordinate. Das ist die in Katz, §3 und Lemma 3.1, beschriebene Charakterrechnung [Q4].

Die 2605 gültigen Linien verteilen sich auf 1296 \(G\)-Charaktere. 750 Charaktere mit Gesamtrang 1170 haben nur \(q=3\). Die übrigen 546 Charaktere besitzen Gesamtrang 1435. Die vier reinen Mustertypen sind
\[
001245,\quad001344,\quad002244,\quad001335
\]
mit Rängen \(360,360,90,360\). Für Grad sechs ist die Galoisgruppe von \(\mathbf Q(\zeta_6)\) nur die Identität und komplexe Konjugation; die reinen Mustermengen sind daher rational definiert.

### 3.2 Die höheren Ableitungen erreichen ganze Charakterblöcke

Für \(a\in\mathcal A\) mit \(q=q(a)\le2\) nehmen wir
\[
\omega_a(\psi)=\operatorname{Res}
 \frac{x^{a-\mathbf1}\Omega}{F_\psi^q}\in F^3.
\]
Es gibt 427 solche Startvektoren. Aus \(\partial_\psi F_\psi=-6M\) folgt exakt
\[
\nabla_\psi^k\omega_a
=6^k(q)_k\operatorname{Res}
\frac{x^{a-\mathbf1+k\mathbf1}\Omega}{F_\psi^{q+k}}.
\tag{3.2}
\]
Die eingesetzte Ableitungs- und Polordnungsreduktion ist die klassische Griffiths-Methode; eine explizite Darstellung steht in [Q5, §2.2.1].

Am Fermatpunkt reduziert eine Koordinate mit Exponent \(e_i\ge6\) nach
\[
\operatorname{Res}\frac{x^e\Omega}{F_0^s}
=\frac{e_i-5}{6(s-1)}
\operatorname{Res}\frac{x^{e-6\mathbf e_i}\Omega}{F_0^{s-1}}.
\tag{3.3}
\]
Bei \(e_i=5\) ist die Klasse exakt null. Für \(0\le k\le5\) ist pro Koordinate höchstens eine Reduktion nötig. Wenn irgendein \(a_i+k=6\) ist, verschwindet der Jet. Andernfalls setze
\[
r=\#\{i:a_i+k>6\},\quad q'=q+k-r,\quad
b_i=1+((a_i+k-1)\bmod6).
\]
Die reduzierte Klasse ist genau die Fermatlinie \(b\), multipliziert mit
\[
\boxed{C_{a,k}
=6^{k-r}\frac{(q'-1)!}{(q-1)!}
\prod_{a_i+k>6}(a_i+k-6)>0.}
\tag{3.4}
\]
Die Formel ergibt sich durch Kürzen der Polordnungsnenner gegen den Faktor \((q)_k\). Alle gültigen Zielkomponenten sind nichtnull. Hier werden tatsächliche Kohomologieklassen reduziert; ein bloßer Vergleich der assoziierten graduierten Hodgekomponenten genügte nicht.

Eine einzige Startlinie erreicht deshalb durch gemeinsame Verschiebung sämtliche gültigen Lifts ihres \(G\)-Blocks. Sei \(D\) der Spann aller so erhaltenen Jets. Ein gemischter Block besitzt entweder selbst einen Hodgegrad oberhalb der Mitte, oder sein komplex konjugierter Block besitzt einen solchen Grad. Folglich
\[
\boxed{D+\overline D=V_{\mathrm{mix},0,\mathbf C}.}
\tag{3.5}
\]
Die exakten Ränge sind
\[
\dim D=1195,\qquad
\dim(D\cap\overline D)=955,\qquad
\dim(D+\overline D)=1435.
\]
Der einzige direkt fehlende Mustertyp ist \(000345\), mit 240 Dimensionen; er wird durch den konjugierten Typ \(000123\) ergänzt.

### 3.3 Weshalb kein gemischter rationaler Vektor dauerhaft Hodge bleibt

Angenommen, eine nichtnull reelle flache Sektion \(v\) von \(V_{\mathrm{mix}}\) wäre auf einem offenen Gebiet überall Hodge. Dann
\[
Q(v,F^3)=0.
\]
Die Gleichungen sind holomorph und setzen sich auf der universellen Überlagerung bis zu einem Lift des Fermatpunktes fort. Flachheit erlaubt das Differenzieren:
\[
Q(v_0,D)=0.
\]
Da \(v_0\) reell ist, folgt auch \(Q(v_0,\overline D)=0\). Nach (3.5) ist \(v_0\) zu ganz \(V_{\mathrm{mix}}\) orthogonal.

Die reine und gemischte Charaktermenge sind unter Inversion stabil. Weil die Polarisation nur inverse Charaktere paart, ist ihre Zerlegung orthogonal und die Einschränkung von \(Q\) auf \(V_{\mathrm{mix}}\) nichtentartet. Daher \(v_0=0\), ein Widerspruch.

Dieser Schluss gilt bereits für reelle Sektionen. Es ist weder eine unbegründete Rationalität einzelner komplexer Fermatlinien noch Irreduzibilität nach beliebigen endlichen Basiswechseln erforderlich.

### 3.4 Von einzelnen Hodgeorten zur abzählbaren Ausnahme

Auf einer abzählbaren Überdeckung der Basiskurve durch einfach zusammenhängende Gebiete kann man rationale Bettivektoren konstant markieren. Auf jedem Gebiet gibt es nur abzählbar viele solche Vektoren.

Für jeden festen rationalen Vektor mit nichtnull gemischter Komponente ist der Hodgeort eine echte analytische Teilmenge der Kurve. Nach dem vorigen Abschnitt kann er kein offenes Gebiet enthalten. Er ist somit diskret und abzählbar. Die Vereinigung über alle Vektoren und Gebiete bleibt abzählbar. Außerhalb dieser Vereinigung verschwinden die gemischten Komponenten sämtlicher rationaler Hodgeklassen. Das beweist (3.1).

Die rechte Seite ist nach R13 durch konkrete algebraische Zyklen erzeugt; unabhängig davon sichert (2.3) ihre Algebraizität. In den übrigen Kodimensionen liefert schwacher Lefschetz die entsprechenden eindimensionalen Gruppen in kleinen Graden, Poincaré-Dualität diejenigen in hohen Graden. Mit
\[
\int_{X_\psi}h^4=6\ne0
\]
sind auch \(h^3,h^4\) nachweislich nichtnull und erzeugen \(H^6,H^8\). Alle erforderlichen Klassen sind algebraische lineare Schnitte.

## 4. Exakte Rechnungen und zusätzliche Monodromiekontrolle

Die Hauptrechnung prüft alle \(427\cdot6=2562\) Jets mit rationaler Arithmetik. Eine Reduktion in normaler und umgekehrter Koordinatenreihenfolge wird jeweils mit (3.4) verglichen. 1362 Jets verschwinden exakt; 1200 sind nichtnull und treffen 1195 verschiedene Linien. Für jede der 1435 gemischten Ziellinien liegt ein konkreter Jet- oder konjugierter Jetzeuge im Zertifikat.

| Maximale Ableitungsordnung | Direkter Rang | Rang einschließlich Konjugierter | Erfasste gemischte mittlere Richtungen |
|---:|---:|---:|---:|
| 0 | 427 | 854 | 0 |
| 1 | 763 | 1385 | 531 |
| 2 | 994 | 1415 | 561 |
| 3 | 1130 | 1415 | 561 |
| 4 | 1195 | 1435 | 581 |
| 5 | 1195 | 1435 | 581 |

Ordnung vier reicht also bereits aus; der Beweis verwendet die bequemere einheitliche Schranke fünf. Die komplexe Konjugation wird nur auf Linienebene benutzt. Ihr Vergleichsfaktor muss nicht gleich eins sein, sondern lediglich nichtnull; das Zertifikat erfindet keine rationalen Bettikoordinaten für Residuenmonome.

Zusätzlich wurden die tatsächlichen Monodromiealgebren aller zehn gemischten Mustertypen auf der ursprünglichen \(\psi\)-Basis geprüft. Katz, Theorem 5.3, und Levelts Companionbeschreibung bei Beukers–Heckman, Theorem 3.5, liefern die zugrunde liegenden Modelle [Q4,Q6]. Nach dem Kummer-Pullback sind die wirklichen Schleifengeneratoren
\[
A^j(A^{-1}B)A^{-j},\qquad j=0,\ldots,5,\qquad A^6=I.
\]
Über \(\mathbf Q(\zeta_6)\) erzeugen sie in jedem gemischten Block vom Rang \(r\) die volle Algebra \(M_r\). Ein reiner Rang-drei-Kontrollblock erzeugt dagegen nur eine dreidimensionale Algebra und erkennt den dortigen Zerfall. Die Prüfung kontrolliert also gerade die sonst gefährliche Verwechslung von Monodromie vor und nach dem Basiswechsel.

Für den invarianten Rang-fünf-Block beschreibt Katz, Theorem 8.6, schon die volle orthogonale Monodromiegruppe \(O(5)\) auf der ursprünglichen Basis. Zusammen mit dem Motivsatz erhält man daraus ebenfalls den sehr-allgemeinen Hodge-Schluss. Der direkte Jetbeweis gibt darüber hinaus explizite endliche Zeugen und die genaue Rang-1171-Beschreibung. Ein neuer Monodromiesatz wird nicht beansprucht.

## 5. Normsperre: die ganze Fermat-Monodromiebahn scheidet aus

### 5.1 Die feste geometrische Markierung

Im invarianten Teil verwenden wir die bereits in R11 geometrisch markierte rationale Basis
\[
(\alpha,\beta_0,\beta_1,\beta_2,\beta_3).
\]
Dabei ist \(\alpha\) die bekannte primitive Fermat-Hodgeklasse mit
\[
Q(\alpha,\alpha)=\frac16,
\]
und \(\beta_j=T_j\alpha\) ist durch eine radial markierte Konifoldschleife bestimmt. Definiere
\[
L=\mathbf Z\alpha+\mathbf Z\beta_0+\mathbf Z\beta_1+
\mathbf Z\beta_2+\mathbf Z\beta_3.
\tag{5.1}
\]
Das ist eine ganzzahlige Koordinatenspanne in einem rationalen Raum. Sie wird ausdrücklich nicht mit dem integralen Kohomologiegitter gleichgesetzt.

Die schon in R13 bewiesenen globalen Periodenbedingungen besagen auf \(I=(0,1)\): Jede reelle invariante Hodgeklasse liegt in
\[
S=\operatorname{span}_{\mathbf R}(\alpha,\beta_0,\beta_3).
\]
Nach Normierung des letzten Koeffizienten auf eins lautet ihre mögliche Richtung
\[
A(\psi)\alpha+C(\psi)\beta_0+\beta_3,
\]
mit
\[
C(\psi)<-1,\qquad A(\psi)+C(\psi)>\frac{61}{3}.
\tag{5.2}
\]
Die Funktion \(C\) ist streng fallend und bijektiv auf \((-\infty,-1)\). Die genaue verbleibende Rationalitätsfrage ist
\[
A(C^{-1}(b))\in\mathbf Q,\qquad b\in\mathbf Q,\ b<-1.
\tag{5.3}
\]

### 5.2 Die tatsächliche Schnittform und Gitterstabilität

Die neuen Gram-Einträge werden direkt aus den markierten Fermatperioden hergeleitet. Für die normierten Lösungen \(f_m=\psi^m+O(\psi^{m+6})\) gibt es komplexe Klassen \(u_m\), wobei \(u_2=\alpha\). Fermatautomorphie und Filtrationsorthogonalität bestimmen
\[
Q(u_m,u_n)=0\quad(m+n\ne4),\qquad
Q(u_m,u_{4-m})=\frac{(-1)^m m!(4-m)!}{24}.
\]
Damit sind die drei antidiagonalen Werte \(1,-1/4,1/6\) festgelegt. Die beiden benötigten Gamma-Produkte
\[
d_0d_4=\frac2{27},\qquad d_1d_3=8
\]
folgen exakt aus Eulers Reflexionsformel [Q7]. Es werden keine numerischen Gammawerte zur Identifikation der rationalen Form verwendet.

In der geometrischen Basis lautet sie
\[
G_L=\frac1{18}
\begin{pmatrix}
3&-29&-29&-29&-29\\
-29&3&131&419&579\\
-29&131&3&131&419\\
-29&419&131&3&131\\
-29&579&419&131&3
\end{pmatrix}.
\tag{5.4}
\]
Die Fourierphasen der markierten Perioden ergeben
\[
\beta_4=-29\alpha-\beta_0-\beta_2,\qquad
\beta_5=-29\alpha-\beta_1-\beta_3.
\tag{5.5}
\]
Mit \(\delta_j=\alpha-\beta_j\), \(Q(\delta_j,\delta_j)=32/9\), gilt
\[
T_j(v)=v-\frac9{16}Q(v,\delta_j)\delta_j.
\]
Insbesondere
\[
T_j\beta_k=\beta_k+
m_{k-j}(\alpha-\beta_j),\qquad
(m_0,\ldots,m_5)=(1,5,14,19,14,5).
\tag{5.6}
\]
Alle Koeffizienten sind ganzzahlig. (5.5)–(5.6) beweisen, dass jede der sechs geometrischen Konifoldmonodromien \(L\) erhält. Diese Schleifen erzeugen die Fundamentalgruppe der endlichen glatten Basis; folglich ist \(L\) unter der ganzen Monodromiegruppe \(\Gamma\) stabil.

### 5.3 Der globale Normbeweis

Ist \(0\ne v\in L\) an einem Punkt von \(I\) Hodge, so
\[
v=a\alpha+b\beta_0+d\beta_3,\qquad a,b,d\in\mathbf Z.
\]
Nach Vorzeichenwechsel ist \(d\ge1\). (5.2) erzwingt
\[
t=-b\ge d+1,\qquad
k=a+b\ge\left\lfloor\frac{61d}{3}\right\rfloor+1.
\]
Setze
\[
u=k-\frac{61d}{3}>0,\qquad w=t-d\ge1.
\]
Einsetzen in (5.4) liefert die exakte Identität
\[
\boxed{18Q(v,v)=
\frac{640}{3}d^2+128du+\frac{640}{3}dw+
3u^2+64uw+64w^2.}
\tag{5.7}
\]
Alle Summanden sind positiv. Für \(d=1\) gilt wegen Ganzzahligkeit \(u\ge2/3\), also ist die rechte Seite mindestens 620. Für \(d\ge2\) gibt bereits das Weglassen der \(u\)-Terme einen Wert größer als 1344. Damit
\[
\boxed{Q(v,v)\ge\frac{310}{9}
\quad\text{für jeden nichtnull Hodgevektor }v\in L
\text{ an jedem }\psi\in(0,1).}
\tag{5.8}
\]
Die Schranke ist die minimale Ecke eines größeren notwendigen Kegels; es wird nicht behauptet, dass sie von einer tatsächlichen Hodgeklasse angenommen wird.

### 5.4 Ausschluss beliebig langer Monodromiewörter

Für jedes \(g\in\Gamma\) ist
\[
g\alpha\in L,\qquad Q(g\alpha,g\alpha)=\frac16.
\]
Da \(1/6<310/9\), kann \(g\alpha\) auf \(I\) niemals Hodge sein. Wenn ein nichtnull rationales Vielfaches davon Hodge wäre, wäre auch \(g\alpha\) selbst Hodge. Also
\[
\boxed{\mathbf Qg\alpha\cap H^{2,2}(X_\psi)=0
\quad(g\in\Gamma,\ 0<\psi<1).}
\tag{5.9}
\]

Die Bahn ist tatsächlich unendlich. Schon \(R=T_0T_3\) erhält den verbleibenden Dreierraum und hat dort Matrix
\[
R=\begin{pmatrix}19&-360&0\\-19&380&1\\1&-19&0\end{pmatrix},
\]
mit charakteristischem Polynom
\[
(\lambda-1)(\lambda^2-398\lambda+1).
\]
Seine Eigenwerte sind \(1,199\pm60\sqrt{11}\). Die ersten Vektoren \(R^n\alpha\) sind
\[
(1,0,0),\quad (19,-19,1),\quad
(7201,-7580,380),\quad
(2865619,-3016839,151221).
\]
Sie erzeugen paarweise verschiedene rationale Linien und haben sämtlich Norm \(1/6\). Der Ausschluss erfasst somit auch beliebig große Koordinatenhöhen. Er ist nicht bloß eine größere endliche Suche als der R13-Test bis Höhe 22.

Die Normsperre wird auf den fest vorhandenen Gittervertreter angewandt. Eine Normuntergrenze für beliebig skalierte rationale Vektoren wäre falsch. Andere rationale Linien außerhalb dieser Monodromiebahn bleiben durch (5.9) unentschieden.

## 6. Allgemeines Dwork-Jetlemma und die Galoisgrenze

Setze jetzt \(d=2p+2\) und
\[
X_\psi:\quad\sum_{i=1}^{d}x_i^d-d\psi\prod_i x_i=0,
\qquad \psi^d\ne1.
\]
Die Faserdimension ist \(2p\). Für eine Fermatsaat \(a\in\{1,\ldots,d-1\}^d\) mit \(q=\sum a_i/d\le p\) liegt die Residuenklasse in \(F^{p+1}\). Dieselbe Reduktion liefert für \(0\le k\le d-1\), sofern kein \(a_i+k=d\) ist,
\[
C_{a,k}=d^{k-r}\frac{(q'-1)!}{(q-1)!}
\prod_{a_i+k>d}(a_i+k-d)>0,
\]
mit \(r=\#\{i:a_i+k>d\}\) und \(q'=q+k-r\). Daher gilt in jeder geraden Dimension
\[
D+\overline D=V_{\mathrm{mix},0,\mathbf C}.
\]
Der maximale komplexe flache Teil mit durchgehendem Hodgegrad \((p,p)\) ist folglich genau die Summe aller reinen komplexen \(G\)-Blöcke.

Für rationale Klassen ist eine zusätzliche Bedingung unerlässlich. Sei \(K=\mathbf Q(\zeta_d)\). Der maximale rationale reine Teil ist
\[
\boxed{P_{\mathbf Q}^{\mathrm{rat}}
=\bigoplus_{\substack{O\text{ Galoisbahn}\\
\text{jeder Block in }O\text{ rein}}}e_OV_{\mathbf Q}.}
\tag{6.1}
\]
Denn für rationales \(v\) gilt \(\sigma(e_\chi v)=e_{\sigma\chi}v\). Verschwindet die Komponente in einem gemischten Block, muss sie in dessen ganzer Galoisbahn verschwinden.

Das ist keine nur vorsorgliche Einschränkung. Bei \(d=8\) besitzt
\[
a=(1,1,3,3,5,6,6,7)
\]
drei gültige gemeinsame Verschiebungen, alle mit \(q=4\), also einen reinen Rang-drei-\((3,3)\)-Block. Die Galoiskonjugation mit Multiplikator drei erzeugt dagegen \(q=3,4,5\), also die Hodgegrade \((4,2),(3,3),(2,4)\). Die volle Bahn enthält zwei reine und zwei gemischte Rang-drei-Blöcke. Ihre reine komplexe Hälfte hat Dimension sechs und enthält keinen nichtnull rationalen Vektor.

Damit ergibt sich für sehr allgemeine Fasern exakt
\[
\operatorname{Hdg}^{p}(X_\psi)
=\mathbf Qh^p\oplus P_{\mathbf Q,\psi}^{\mathrm{rat}}.
\tag{6.2}
\]
Die Algebraizität des rechten primitiven Summanden in höheren Dimensionen folgt weder aus dem Jetlemma noch aus endlicher Monodromie. Chatzistamatiou verschiebt dort die entsprechende nichtinvariante Frage von Kodimension \(p\) nach \(p-1\); für \(p\ge3\) ist dies keine automatische Reduktion auf den bewiesenen Divisorenfall.

Das kleine Grad-acht-Programm prüft genau 32 Verschiebungen. Der allgemeine Beweis ist strukturell und hängt nicht von einer großen Enumeration ab.

## 7. Der besondere Parameter und die konkrete Defektgeometrie

Für den bisher offenen Quadrikenschnitt
\[
Y=X_\psi\cap V(x_0x_1-\lambda x_2x_3),
\qquad \psi^6=\frac14,\quad\lambda^6=-1,
\]
wurden tatsächliche algebraische Flächen konstruiert. Ein Bündelmodell über
\(\mathbf P^1\times\mathbf P^1\) stellt seine Gleichung als Hessekubik in
\(r^2,s^2,z^2\) dar. Für \(\psi^3=1/2,\lambda^3=i\) lautet sie
\[
(a^6+1)r^6+(a^6-1)s^6+(w^6+1)z^6
-6\psi\lambda a^2w\,r^2s^2z^2=0.
\]
Die Diskriminante faktorisiert in zwei glatte Kurven vom Bidegrad \((6,3)\):
\[
\bigl((a^6+1)w^3+i(a^6-1)\bigr)
\bigl((a^6-1)w^3-i(a^6+1)\bigr)=0.
\]
Über jeder Kurve zerfällt die Sextikfaser in drei explizite Kegelschnitte. Ihre Abschlüsse sind algebraische Flächen \(S_0,S_1,S_2\). Die zweite Rulung der Quadrik liefert zwei weitere solche Dreiersysteme.

Die genaue Nichtnullprüfung betrifft Differenzen \(D=S_j-S_k\). Für einen nodalen Divisor der Klasse \(2h\) in einer glatten Vierfalt ergibt die Ambient-Punktaufblasung
\[
(f_*D)^2=2\int hD^2+\sum_p q_p(D)^2,
\]
wobei \(q_p\) der Unterschied der beiden Rulungsgrade auf der Ausnahmequadric ist. In unserem Modell sind
\[
\int hD^2=-144,\qquad
\sum_{\text{432 Torusknoten}}q_p(D)^2=864.
\]
Die sechs Vertexknoten tragen für diese Differenzen null bei: Eine Untergruppe hält jede kleine Ausnahmekurve fest und permutiert die drei Flächen, sodass ihre Schnittgrade dort gleich sind. Auch die zusätzliche Kurvenaufblasung ist berücksichtigt; alle drei Flächen enthalten ihr Zentrum mit gleicher Multiplizität eins, sodass die Differenz ein exakter Pullback bleibt. Daher
\[
\boxed{(f_*D)^2=576.}
\]

Die acht Differenzrichtungen haben paarweise getrennte Charakterträger. In einer tatsächlichen rationalen Zyklusbasis besteht ihre Gram-Matrix aus vier Blöcken
\[
\begin{pmatrix}576&-288\\-288&576\end{pmatrix},
\qquad
\det=2^{40}3^{20}\ne0.
\]
Damit besitzt der Schnitt ein primitives Pushforward-Bild vom Rang acht, mit ambientem Anteil insgesamt Rang neun. Die vollständige geometrische Prüfung steht in r14_exceptional_pushforward.md; der unabhängige Audit prüft insbesondere das Aufblasungsmodell, Nennerstellen und sämtliche Ausnahmebeiträge. Dabei wurde eine falsche spezielle Wahl der dritten Einheitswurzel korrigiert: Sie wird unabhängig primitiv gewählt, statt dies aus \(\lambda^4\) für jede mögliche \(\lambda\) abzuleiten.

**Offen bleibt die Projektion dieser acht Klassen auf den gemischten \(G\)-Block \(000222\).** Rang acht allein beweist weder einen Hodge-Sprung noch acht Klassen außerhalb des bereits bekannten reinen Anteils. Die Klassen haben keinen primitiven invarianten Beitrag. Durch die motivische Reduktion aus Abschnitt 2 ist der gesamte nichtinvariante Bereich hinsichtlich Algebraizität ohnehin abgedeckt; die explizite Konstruktion löst deshalb nicht die verbleibende Rang-fünf-Frage.

Am positiven Spezialwert \(\psi=2^{-1/3}\) greift zusätzlich die Normsperre aus Abschnitt 5. Sie schließt dort jede Linie in der ganzen Monodromiebahn von \(\mathbf Q\alpha\) aus. Ob eine andere rationale invariante Hodge-Linie existiert, ist nicht entschieden.

## 8. Was für die allgemeine Suche wirklich übrig bleibt

Für unsere Sextikfamilie ist die zentrale offene Frage jetzt präziser als nach R13:
\[
\text{Ist jede rationale Hodge-Linie im primitiven invarianten Rang-fünf-System algebraisch?}
\tag{8.1}
\]
Das ist nur an besonderen Parametern relevant. Der Hodgeort jeder festen nichtnull rationalen invarianten Klasse ist diskret; über alle Markierungen und Klassen bleibt die Gesamtausnahme höchstens abzählbar. Ein gesonderter Ausschluss sämtlicher nichtinvarianter Hodgepunkte wird für die Hodge-Vermutung dieser Familie nicht mehr benötigt.

Auf dem untersuchten reellen Intervall kann man (8.1) weiter in zwei Schritte teilen. Zuerst muss die exakte Rationalität beider Koordinaten \(A(\psi),C(\psi)\) bewiesen werden. Anschließend müsste man für die dadurch erhaltene rationale Klasse einen algebraischen Zyklus konstruieren oder rigoros zeigen, dass kein rationaler algebraischer Zyklus sie erzeugt. Eine Dezimalnäherung oder ein fehlender Zyklus in unserer bisherigen Sammlung entscheidet keinen dieser Schritte.

Ein tatsächlicher Gegenbeweis müsste die Nichtexistenz einer Darstellung im gesamten rationalen Zyklusklassenbild zeigen. Der Ausschluss einer Klasse als Hodgeklasse ist kein Gegenbeispiel. Ebenso zeigt die fehlende rationale Struktur eines komplexen reinen Blocks gerade, dass dieser Block nicht als rationaler Gegenbeispielkandidat dienen kann.

Nächste sachliche Priorität ist deshalb eine bewiesene Perioden- oder motivische Beziehung für eine verbleibende invariante Linie. Der frühere naive Spin-/Siegeltransfer bleibt wegen seiner ungeklärten beziehungsweise bereits widerlegten Holomorphieannahme unzulässig. Mehr Numerik ersetzt diese strukturelle Lücke nicht.

Die Aussagen über diese Familie ergeben keine prozentuale Nähe zur allgemeinen Hodge-Vermutung. Auch eine vollständige Lösung aller Dwork-Sextiken würde noch keinen allgemeinen Beweis für jede glatte projektive Varietät liefern.

## 9. Reproduzierbarkeit und Prüfstatus

Die sechs Rechenprogramme dieser Runde wurden tatsächlich ausgeführt und endeten sämtlich mit Exitcode null:

| Programm | Tatsächlich kontrollierter Inhalt |
|---|---|
| hodge_r14_jetpruefung.py | Alle 2562 Jets, zwei Reduktionsreihenfolgen, geschlossene Koeffizientenformel, 1435 explizite Zielzeugen |
| r14_generic_jets_audit.py | Unabhängige vollständige Jet- und Charakterrechnung |
| r14_psi_monodromy_audit.py | Zehn volle gemischte Monodromiealgebren auf der wirklichen Basis, reiner Kontrollblock |
| r14_perioden_spezialpunkt.py | Gamma-Produkte, geometrische Gram-Matrix, sechs ganzzahlige Spiegelungen, Normidentität und unendliche Teilbahn |
| r14_d8_galoisbeispiel.py | Alle 32 Fälle des rationalen Galoisgegenchecks |
| r14_exceptional_pushforward.py | Hessefaktoren, 432 Knoten, acht Charaktere und Arithmetik der geometrisch hergeleiteten Gram-Matrix |

Python 3.12.16 und SymPy 1.14.0 wurden für den dokumentierten Lauf verwendet. Die Jet- und Charakterprogramme benötigen nur die Standardbibliothek; die exakte Normprüfung verwendet SymPy. Die optionalen numerischen Spezialpunktauswertungen sind keine Eingabe in die bewiesenen Schlüsse.

hodge_r14_jetzertifikat.json enthält für jede gemischte Fermatlinie eine konkrete Quelle, Ableitungsordnung und einen exakten nichtnull Reduktionskoeffizienten sowie den Hinweis, ob Konjugation verwendet wird. Die unveränderten tatsächlichen Standardausgaben stehen in r14_logs.

Zusätzlich wurden die logischen Übergänge zu den abzählbaren Ausnahmen, alle Kodimensionen, die rationalen R13-Zyklusspannen und die motivische Reduktion unabhängig gegengeprüft. Ein Programm prüft dabei konkrete algebraische Rechnungen; es ersetzt nicht die geometrischen und analytischen Beweise.

## 10. Primärquellen

[Q1] Clay Mathematics Institute, Hodge Conjecture, aktueller Problemstatus. [Offizielle Seite](https://www.claymath.org/millennium/hodge-conjecture/).

[Q2] André Chatzistamatiou, First coniveau notch of the Dwork family and its mirror, Mathematical Research Letters 16 (2009), 563–575; insbesondere Definitionen §1.1, Proposition 1.2 und ihr Beweis sowie Theorem 2.3. [Primärtext](https://arxiv.org/pdf/0804.2472).

[Q4] Nicholas M. Katz, Another Look at the Dwork Family; §3 und Lemma 3.1 zur Charakter- und Hodgegradbeschreibung, Theorem 5.3 zur hypergeometrischen Identifikation, Theorem 8.6 zur invarianten Monodromie auf der ursprünglichen Basis. [Primärtext](https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf).

[Q5] Adrian Clingher, Charles F. Doran, Jacob Lewis und Ursula Whitcher, Normal Forms, K3 Surface Moduli, and Modular Parametrizations; §2.2.1 zur Griffiths-Dwork-Reduktion und zum Differenzieren von Residuen. [Primärtext](https://public.websites.umich.edu/uaw/research/cdlw_normalforms.pdf). Ergänzend Phillip A. Griffiths, The Residue Calculus and Some Transcendental Results in Algebraic Geometry, I. [Primärtext](https://publications.ias.edu/sites/default/files/residuecalci.pdf).

[Q6] Frits Beukers und Gert Heckman, Monodromy for the hypergeometric function nFn−1, Inventiones Mathematicae 95 (1989), 325–354; Proposition 3.2 und Theorem 3.5. [Primärtext](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf).

[Q7] NIST Digital Library of Mathematical Functions, Gleichung 5.5.3, Gamma-Reflexionsformel. [Primärreferenz](https://dlmf.nist.gov/5.5#E3).

[Q8] Roberto Villaflor Loyola, Periods of complete intersection algebraic cycles; Theorem 1.1 für die in R13 verwendeten tatsächlichen Zyklusklassen. [Primärtext](https://arxiv.org/pdf/1812.03964).

Die neuen konkreten Rechnungen und ihre Anwendungen sind im Text ausgeführt. Die zitierten Arbeiten werden nicht als Belege für eine Lösung der allgemeinen Hodge-Vermutung dargestellt.
