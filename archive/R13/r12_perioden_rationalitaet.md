# R12 — Strikte Konvexität der Rationalitätskurve und globale Eindeutigkeit von Hodgepunkten

Manuelle Fortsetzung, 4. Dezember 2026. Diese Notiz baut auf der geometrischen rationalen Basis und der Dreierraumreduktion aus R11 auf. Sie liefert neue globale Aussagen auf \(I=(0,1)\), aber keinen neuen rationalen Hodgepunkt und keinen allgemeinen Beweis oder Gegenbeweis der Hodge-Vermutung.

## 1. Ergebnisse

Seien \(\alpha,\beta_0,\beta_1,\beta_2,\beta_3\) die geometrisch markierte rationale Basis des primitiven invarianten Rang-fünf-Blocks \(V\) der Dwork-Sextik aus R11. Die \(\beta_j\) entstehen durch radial festgelegte Schleifen um \(\zeta_6^j\). Auf \(I\) liegt jede rationale Hodgeklasse in
\[
S_{\mathbf Q}=\operatorname{span}_{\mathbf Q}(\alpha,\beta_0,\beta_3).
\]
Mit einem einzigen festen geometrischen Skalar normieren wir
\[
P=Q(\alpha,\omega_\psi)/c,\qquad
B=Q(\beta_0,\omega_\psi)/c,\qquad
N=Q(\beta_3,\omega_\psi)/c=B(-\psi).
\]
Alle drei Funktionen sind auf \(I\) reell.

**Satz A.** Jede nichttriviale reelle Kombination von \(P,B,N\) hat auf \(I\) höchstens zwei Nullstellen, mit Vielfachheiten gezählt. Insbesondere besitzt jede feste nichtnull rationale Klasse des gesamten Rang-fünf-Blocks dort höchstens einen Hodgepunkt.

**Satz B.** Für
\[
r=B/P,\qquad s=N/P
\]
ist \(r:I\to(-\infty,1)\) eine streng wachsende Bijektion. Als Funktion von \(r\) ist \(s\) strikt konvex. Die R11-Koeffizienten
\[
C=-\frac{ds}{dr},\qquad A=r\frac{ds}{dr}-s
\]
erfüllen
\[
C:I\xrightarrow{\sim}(-\infty,-1)
\]
streng fallend. \(A\), als Funktion von \(C\), ist strikt konvex.

**Satz C.** Es gibt eine endliche Konstante
\[
K=-N(1^-)/P(1^-)>\frac{61}{3}
\]
mit
\[
C<-1,\qquad A+C>K>\frac{61}{3}.
\]
Die Summe \(A+C\) fällt streng von \(+\infty\) nach \(K\).

**Ganzzahlige Folgerung.** Wählt man für eine mögliche Hodge-Linie primitive ganzzahlige Koeffizienten in der festen R11-Basis und das Vorzeichen so, dass der \(\beta_3\)-Koeffizient \(d\) positiv ist, gilt
\[
b<-d,\qquad 3(a+b)>61d,\qquad
a\ge\left\lfloor\frac{61d}{3}\right\rfloor+d+2\ge23.
\]
Die \(\beta_1,\beta_2\)-Koeffizienten sind nach R11 null. Damit gibt es auf \(I\) keine nichtnull rationale Hodge-Linie mit sämtlichen primitiven ganzzahligen Koeffizienten vom Betrag höchstens 22. Die Höhe bezieht sich auf diese ausdrücklich angegebene rationale Basis, nicht auf algebraische Zyklusgrade oder eine basisunabhängige Höhe.

## 2. Benutzte Grundlagen

Aus R05, R09 und R11 werden folgende ausgeschriebene Ergebnisse verwendet:

- \(P=f_2>0\) und \(W_2=PB'-P'B>0\) auf \(I\).
- Für jede reelle flache Klasse \(v\in V\) gilt
  \[
  v_\psi\text{ ist Hodge}\ \Longleftrightarrow\
  Q(v,\omega_\psi)=\frac{d}{d\psi}Q(v,\omega_\psi)=0.
  \]
- Für eine nichtnull solche Klasse ist die zweite Periodenableitung am Hodgepunkt ungleich null: \(\nabla_\psi^2\omega\) hat eine nichtnull Komponente in \(F^2/F^3\), proportional zu \(M^2\) im Jacobi-Ring, und die Paarung auf der eindimensionalen \((2,2)\)-Linie ist nichtdegeneriert. Dieses Argument gilt für reelle wie für rationale Klassen.
- Die \(\alpha,\beta_0,\beta_3\) sind Teil einer tatsächlichen rationalen Betti-Basis und daher auch reell unabhängig.
- Die normierten Fermatentwicklungen lauten
  \[
  f_m(\psi)=\psi^m H_m(\psi^6),\qquad
  H_m(t)=\sum_{n\ge0}c_{m,n}t^n,
  \]
  \[
  c_{m,n}=
  \frac{((m+1)/6)_n^5}
  {\prod_{\ell=1}^5((m+1+\ell)/6)_n}>0.
  \]
  Es gibt positive Konstanten \(d_m\), mit \(d_2=16/3\), sodass
  \[
  D=\sum_{m=0}^4(-1)^m d_m f_m,\qquad B=P-2D.
  \]
  Weil \(c_{m,n}\sim C_m n^{-5/2}\), konvergieren alle \(H_m\) und ihre ersten Ableitungen bis \(t=1\).
- Bei \(\psi\uparrow1\) gilt für eine positive Konstante \(\kappa\)
  \[
  D(\psi)=\kappa(1-\psi)^{3/2}(1+O(1-\psi)).
  \]
  Die feste Simplexform der R09-Faltung liefert auch die differenzierte Asymptotik. Insbesondere \(D(1^-)=D'(1^-)=0\).

Der gemeinsame Skalar \(c\) bleibt fest. Auch wenn er komplex ist, wird jede Periodenbedingung gemeinsam durch \(c\) dividiert; es werden keine individuellen Phasen verändert.

## 3. Der dritte Wronskian ist überall positiv

Setze
\[
W_3(\psi)=
\det\begin{pmatrix}
P&B&N\\P'&B'&N'\\P''&B''&N''
\end{pmatrix}.
\]
Wäre \(W_3(\psi_*)=0\) an einem \(\psi_*\in I\), gäbe es wegen der reellen Matrix reelle Zahlen \((a,b,d)\ne0\), sodass die Periode der nichtnull Klasse \(v=a\alpha+b\beta_0+d\beta_3\) an \(\psi_*\) zusammen mit ihren ersten zwei Ableitungen verschwindet. Die ersten beiden Gleichungen machen \(v_{\psi_*}\) zu einer nichtnull Hodgeklasse. Die dritte widerspricht der nichtverschwindenden mittleren Higgs-Komponente. Also ist \(W_3\) auf ganz \(I\) von null verschieden.

Am gewöhnlichen Punkt \(\psi=0\) sind
\[
\begin{aligned}
P&=\psi^2+O(\psi^8),\\
B&=-2d_0+2d_1\psi+(1-2d_2)\psi^2+O(\psi^3),\\
N&=-2d_0-2d_1\psi+(1-2d_2)\psi^2+O(\psi^3).
\end{aligned}
\]
Deshalb
\[
W_3(0)=16d_0d_1>0.
\]
Stetigkeit und Nichtverschwindung ergeben
\[
\boxed{W_3(\psi)>0\quad(0<\psi<1).}
\tag{1}
\]
Das globale Argument beruht auf der Hodgegeometrie, nicht auf numerischen Stichproben.

## 4. Konvexität und globale Nullstellenzahl

Aus \(P>0\) und \(W_2>0\) folgt
\[
r'=\frac{W_2}{P^2}>0.
\]
R09 liefert \(r(0^+)=-\infty\), \(r(1^-)=1\). Somit ist \(r\) eine reell analytische Koordinate auf \(I\).

Eine direkte Determinantenrechnung zeigt
\[
W_3=P^3(r's''-r''s'),
\]
also
\[
\boxed{
\frac{d^2s}{dr^2}
=\frac{r's''-r''s'}{(r')^3}
=\frac{W_3}{P^3(r')^3}>0.
}
\tag{2}
\]

Die durch \(P\) dividierte Periode einer festen Klasse im Dreierraum lautet
\[
g(r)=a+br+d\,s(r).
\]
Wenn \(d\ne0\), besitzt \(g''=d\,s_{rr}\) überall strikt dasselbe Vorzeichen. Zweimalige Anwendung von Rolle zeigt, dass \(g\) höchstens zwei Nullstellen einschließlich Vielfachheiten haben kann. Eine Nullstelle höherer Ordnung wäre ebenfalls ausgeschlossen. Für \(d=0\) ist \(g\) eine nichttriviale affine Funktion und hat höchstens eine Nullstelle.

Multiplikation mit dem nichtverschwindenden \(P\) und die Koordinatenänderung erhalten Nullstellenvielfachheiten. Damit ist Satz A für den Dreierraum bewiesen. Ein Hodgepunkt ist eine doppelte Periodennullstelle; zwei Hodgepunkte derselben nichtnull Klasse wären somit unmöglich. Außerhalb des Dreierraums gibt es nach R11 für rationale Klassen überhaupt keinen Hodgepunkt auf \(I\). Die Eindeutigkeitsaussage gilt daher für den gesamten Rang-fünf-Block.

## 5. Die Rationalitätskurve ist die Kurve der Tangenten

Normiere den \(\beta_3\)-Koeffizienten auf eins. Die Hodgegleichungen sind
\[
A+Cr+s=0,\qquad C+s_r=0.
\]
Daher
\[
\boxed{C=-s_r,\qquad A=r\,s_r-s.}
\tag{3}
\]
Aus (2) folgt
\[
C'=-s_{rr}r'<0,\qquad A'=-rC'.
\tag{4}
\]

Die Fermatentwicklungen ergeben exakt
\[
C(\psi)=-1-\frac{d_1}{d_0}\psi+O(\psi^2),\qquad
A(\psi)=\frac{2d_1}{\psi}+O(1).
\tag{5}
\]
Insbesondere \(C<-1\) auf \(I\).

Weil \(C'\ne0\), lässt sich \(A\) als reell analytische Funktion von \(C\) schreiben. Dann
\[
\boxed{
\frac{dA}{dC}=-r,\qquad
\frac{d^2A}{dC^2}=-\frac{r'}{C'}>0.
}
\tag{6}
\]
Damit ist die Rationalitätskurve streng konvex. Als Funktion von \(\psi\) hat \(A\) genau ein Minimum, beim eindeutigen Nullpunkt \(r=0\) von \(B\).

## 6. Vollständiger Endpunktbeweis für \(C(1^-)=-\infty\)

Ein numerisches Bild würde hier nicht genügen. Wir beweisen eine gleichmäßig negative Schranke für die Ableitung des ungeraden Periodenquotienten.

### 6.1 Gerade und ungerade Beiträge

Setze
\[
E=d_0f_0+d_2P+d_4f_4,\qquad
O=d_1f_1+d_3f_3.
\]
Dann
\[
D=E-O,\quad B=P-2E+2O,\quad N=P-2E-2O.
\]
Für \(v=O/P\) folgt
\[
s=r-4v,\qquad s'=r'-4v'.
\tag{7}
\]
Die Reihen \(H_m\) und ihre ersten Ableitungen konvergieren bis \(t=1\); deshalb haben \(v,v'\) endliche Grenzwerte dort.

### 6.2 Exakte Gamma-Schranke

Die R11-Gammakonstanten ergeben
\[
\frac{d_1}{d_3}
=\frac16\left(\frac{\Gamma(1/3)}{\Gamma(2/3)}\right)^6.
\]
Sei \(X\) Gamma-verteilt mit Formparameter \(4/3\) und Skalenparameter eins. Die Gamma-Integraldarstellung und die strikte Jensen-Ungleichung liefern
\[
\frac{\Gamma(5/3)}{\Gamma(4/3)}
=\mathbb E[X^{1/3}]
<(\mathbb E[X])^{1/3}=(4/3)^{1/3}.
\]
Die Ungleichung ist strikt, weil \(X\) nicht konstant und \(x^{1/3}\) strikt konkav ist. Mittels Gamma-Rekursion
\[
\frac{\Gamma(2/3)}{\Gamma(1/3)}
=\frac12\frac{\Gamma(5/3)}{\Gamma(4/3)}
<\frac12(4/3)^{1/3},
\]
also
\[
\boxed{d_1/d_3>6.}
\tag{8}
\]

### 6.3 Exakte Schranke für \(H_3+6tH_3'\)

Definiere
\[
h_n=\frac{\binom{2n}{n}}{4^n(n+1)^2},
\qquad
\frac{h_{n+1}}{h_n}=
\frac{(2n+1)(n+1)}{2(n+2)^2}.
\]
Für den Koeffizientenquotienten \({\cal R}_3(n)\) von \(H_3\), also \(a_3=2/3\), gilt exakt
\[
\frac{h_{n+1}}{h_n}-{\cal R}_3(n)
=
\frac{3672n^5+17280n^4+30747n^3+26266n^2+10843n+1732}
{18(n+1)(n+2)^2(2n+3)(3n+4)(6n+5)(6n+7)}
>0.
\tag{9}
\]
Da \(c_{3,1}=64/945\) und \(h_1=1/8\), folgt induktiv für \(n\ge1\)
\[
c_{3,n}\le\eta h_n,\qquad \eta=\frac{512}{945}.
\]

Sei \(T=\sum_{n\ge0}h_n\). Integration der binomischen Reihe mit nichtnegativen Koeffizienten ergibt
\[
\sum_{n\ge0}(n+1)h_n
=\sum_{n\ge0}\frac{\binom{2n}{n}}{4^n(n+1)}
=\int_0^1(1-x)^{-1/2}\,dx=2.
\]
Wegen \(T\ge1\) ist
\[
\sum_{n\ge1}(1+6n)h_n
=(T-1)+6(2-T)=11-5T\le6.
\]
Folglich gilt für \(0\le t\le1\)
\[
\boxed{
H_3(t)+6tH_3'(t)
\le1+6\eta=\frac{1339}{315}<6.
}
\tag{10}
\]

### 6.4 Negativität von \(v'\) bis zum Endpunkt

Die Quotienten \(c_{m,n+1}/c_{m,n}\) wachsen strikt mit \(m\). Daher wächst \(H_2/H_1\) für \(t>0\): In \(H_1H_2'-H_1'H_2\) kann man die Doppelreihe nach \(j>i\) paaren; jeder Beitrag ist ein positiver Faktor mal
\[
c_{1,i}c_{2,j}-c_{1,j}c_{2,i}>0.
\]
Also fällt \(H_1/H_2\).

Mit \(t=\psi^6\) ist
\[
v=d_1\psi^{-1}\frac{H_1(t)}{H_2(t)}
+d_3\psi\frac{H_3(t)}{H_2(t)}.
\]
Bei der ersten Ableitung ist der Quotiententerm nichtpositiv. Bei der zweiten kann der negative Nennerableitungsterm weggelassen werden. Somit
\[
v'\le
\frac{-d_1\psi^{-2}H_1(t)
+d_3[H_3(t)+6tH_3'(t)]}{H_2(t)}.
\]
Aus \(H_1\ge1\), \(\psi^{-2}\ge1\), (8) und (10) folgt für \(0<\psi\le1\), am Endpunkt als einseitiger Grenzwert,
\[
\boxed{
v'(\psi)<
-\frac{551}{315}\frac{d_3}{H_2(\psi^6)}<0.
}
\tag{11}
\]
Insbesondere ist \(v'(1^-)<0\), mit endlichem Wert.

Nach R09 gilt \(r'=-2(D/P)'\to0^+\) bei \(\psi\uparrow1\). Gleichung (7) liefert deshalb
\[
s'(1^-)=-4v'(1^-)>0.
\]
Schließlich
\[
C=-s'/r'\longrightarrow-\infty.
\tag{12}
\]
Zusammen mit (4), (5) ist \(C:I\to(-\infty,-1)\) eine streng fallende Bijektion. Für jedes feste rationale \(b<-1\) gibt es daher genau einen möglichen Parameter \(\psi_b\), an dem eine normierte Klasse \(a\alpha+b\beta_0+\beta_3\) Hodge sein kann. Ob \(A(\psi_b)\) rational ist, bleibt eine separate offene Frage.

## 7. Eine streng fallende Summe und ein rationaler Ausschlusskegel

Gleichung (4) ergibt
\[
(A+C)'=(1-r)C'<0,
\]
denn \(r<1\). Nach (5) geht \(A+C\) am linken Endpunkt gegen \(+\infty\).

Weil \(N(1^-)\) und \(P(1^-)>0\) endlich sind, besitzt \(s\) für \(r\uparrow1\) einen endlichen Grenzwert \(s_1\). Aus (3)
\[
A+C=(r-1)s_r-s.
\]
Da \(s_r=-C>1\) streng wächst, gilt
\[
0<(1-r)s_r(r)
\le \int_r^1s_r(u)\,du=s_1-s(r)\longrightarrow0.
\]
Also
\[
\lim_{\psi\uparrow1}(A+C)=-s_1=:K.
\]

Bei \(\psi=1\) folgt aus \(D=E-O=0\), dass \(E=O\), und somit
\[
K=-N/P=4E/P-1.
\]
Der positive gerade Beitrag enthält \(d_2P\), mit \(d_2=16/3\); seine übrigen beiden Summanden sind strikt positiv. Daher
\[
\boxed{
K=\frac{61}{3}
+4\frac{d_0f_0(1)+d_4f_4(1)}{P(1)}
>\frac{61}{3}.
}
\tag{13}
\]
Für jeden inneren Parameter gilt folglich
\[
\boxed{C<-1,\qquad A+C>K>\frac{61}{3}.}
\tag{14}
\]

Diese strikten globalen Bedingungen schließen sämtliche rationalen Kombinationen aus, die nach Normierung des \(\beta_3\)-Koeffizienten auf eins eine der Ungleichungen verletzen.

### Ganzzahlige Konsequenz

Stelle eine mögliche nichtnull rationale Hodge-Linie in der festen R11-Basis durch primitive ganzzahlige Koeffizienten dar. Nach R11 hat sie die Form
\[
a\alpha+b\beta_0+d\beta_3,\qquad d\ne0.
\]
Wähle das Vorzeichen so, dass \(d\ge1\). Aus (14):
\[
b<-d,\qquad 3(a+b)>61d.
\]
Da die Koeffizienten ganzzahlig sind,
\[
b\le-d-1,\qquad
a+b\ge \lfloor61d/3\rfloor+1.
\]
Daraus folgt
\[
\boxed{
a\ge \lfloor61d/3\rfloor+d+2\ge23.
}
\tag{15}
\]
Dies ist ein analytischer Ausschluss sämtlicher primitiver Koeffizientenvektoren mit maximalem Betrag höchstens 22 auf dem ganzen Intervall. Er beruht nicht auf einer endlichen Gleitkommasuche.

## 8. Was weiterhin offen bleibt

Die rationale Hodge-Linie existiert genau dann, wenn \(A(\psi)\) und \(C(\psi)\) zugleich rational sind. Die strikte Konvexität einer reellen Kurve beweist weder das Fehlen noch die Existenz rationaler Punkte auf ihr.

Die Bijektion \(C:I\to(-\infty,-1)\) reduziert die Frage auf
\[
\text{Für welches }b\in\mathbf Q,\ b<-1,
\text{ ist }A(C^{-1}(b))\in\mathbf Q?
\]
Es wird kein solcher Wert als neu gefunden behauptet. Für die Gegenbeweisroute wäre zusätzlich die Transzendenz von \(C^{-1}(b)\) über \(\mathbf Q\) nachzuweisen. Auch das ist offen.

Die globale Eindeutigkeit pro fester Klasse gilt auf dem untersuchten reellen Segment. Rotation liefert die entsprechende Aussage auf jedem der sechs radialen Segmente in der jeweils rotierten geometrischen Basis. Andere komplexe Parameter und andere Charakterblöcke sind nicht behandelt.

## 9. Reproduktion und Quellen

r12_perioden_rationalitaet.py prüft die Wronskianidentitäten, den exakten Anfangswert, das positive Polynom in (9), die rationalen Schranken, die Fermat-Asymptotik und die ganzzahlige Folgerung. Das globale Nichtverschwinden von \(W_3\) folgt aus der ausgeschriebenen Hodgegeometrie.

Vorarbeiten:

- hodge_r05_dwork_beweis.md, Abschnitt 3: reelle Hodgebedingung und nichtverschwindende zweite Ableitung.
- r06m_proof_monodromie_ausschluss.md: positiver Zweier-Wronskian und Endpunktasymptotik der Faltung.
- r10_periods_viererausschluss.md (R11): tatsächliche rationale Basis, Dreierraumreduktion und Gammakonstanten.

Standardgrundlagen, deren Anwendung oben ausgeschrieben ist:

- NIST DLMF, §5.2, Gleichung 5.2.1: Gamma-Integraldarstellung, https://dlmf.nist.gov/5.2
- NIST DLMF, §5.11(iii), Gleichung 5.11.12: Gammaquotienten-Asymptotik, https://dlmf.nist.gov/5.11

Keine Behauptung über erstmalige Entdeckung, keine formale Beweisassistentenprüfung und kein allgemeiner Hodge-Beweis.
