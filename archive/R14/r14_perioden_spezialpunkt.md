# R14 — Eine Normsperre für die ganze Fermat-Monodromiebahn; der Spezialpunkt bleibt offen

4. Dezember 2026. Fortsetzung der R13-Rationalitätskurve im primitiven invarianten Rang-5-System der Dwork-Sextik. Diese Note ändert den Hauptstatus nicht.

## 1. Neuer Satz

Sei \(I=(0,1)\), und verwende die tatsächlich geometrisch markierte rationale Basis
\[
(\alpha,\beta_0,\beta_1,\beta_2,\beta_3)
\]
aus R11. Dabei ist \(\alpha\) die feste Fermat-Hodgeklasse mit
\(Q(\alpha,\alpha)=1/6\), und \(\beta_j=T_j\alpha\) entsteht durch eine radial markierte Konifoldschleife um \(\zeta_6^j\).

Definiere das volle rationale Gitter
\[
L=\mathbf Z\alpha+\mathbf Z\beta_0+\mathbf Z\beta_1+
  \mathbf Z\beta_2+\mathbf Z\beta_3\subset V_{\mathbf Q}.
\tag{1}
\]
Dies ist eine ganzzahlige Koordinatenspanne in einem rationalen Raum; es wird nicht als das integrale Kohomologiegitter bezeichnet.

**Satz A — Normsperre.** Jeder nichtnull Vektor \(v\in L\), der an irgendeinem Punkt von \(I\) Hodge ist, erfüllt
\[
\boxed{Q(v,v)\ge\frac{310}{9}.}
\tag{2}
\]
Insbesondere enthält die monodromiestabile, unendliche Menge
\[
\{v\in L\setminus\{0\}:Q(v,v)<310/9\}
\]
auf diesem Intervall keinen Hodgevektor.

**Satz B — Ausschluss der gesamten Fermat-Monodromiebahn.** Sei \(\Gamma\) die volle Monodromiegruppe der glatten endlichen Dworkbasis, mit der angegebenen Markierung am Basispunkt. Für jedes \(g\in\Gamma\), jedes \(q\in\mathbf Q^\times\) und jedes \(\psi\in I\) gilt
\[
\boxed{q(g\alpha)_\psi\notin H^{2,2}(X_\psi).}
\tag{3}
\]
Es gibt unendlich viele verschiedene rationale Linien \(\mathbf Qg\alpha\), sogar schon innerhalb des bislang offenen Dreierraums
\(\operatorname{span}_{\mathbf Q}(\alpha,\beta_0,\beta_3)\). Ihre Koordinatenhöhen sind unbeschränkt.

Damit wird eine natürliche unendliche Klasse von Kandidaten vollständig ausgeschieden. Es geht um beliebige Monodromiewörter und beliebig große Koeffizienten, nicht um eine kleine Erweiterung des R13-Höhentests.

Für \(\psi^6=1/4\), also \(\psi=2^{-1/3}\in I\), gilt dieser Ausschluss ebenfalls. Die Existenz einer anderen rationalen Hodge-Linie an diesem Punkt bleibt offen.

## 2. Die Eingabe aus R13 und ihre genaue Reichweite

R13 beweist auf \(I\):

1. Jede reelle Hodgeklasse im ganzen invarianten Rang-5-System liegt im festen Dreierraum \(\operatorname{span}_{\mathbf R}(\alpha,\beta_0,\beta_3)\).
2. Ihr \(\beta_3\)-Koeffizient ist nicht null.
3. Mit der Normierung dieses Koeffizienten auf eins lautet der Hodgegenerator
   \[
   A(\psi)\alpha+C(\psi)\beta_0+\beta_3,
   \]
   und es gelten die strikten globalen Ungleichungen
   \[
   C<-1,\qquad A+C>\frac{61}{3}.
   \tag{4}
   \]

Die erste Aussage folgt aus einer invertierbaren reellen Imaginärteilmatrix für die beiden komplexen Perioden von \(\beta_1,\beta_2\). Die zweite folgt aus dem positiven Zweier-Wronskian. Die dritte wurde über den positiven dritten Wronskian, die Randpunktanalyse und eine exakte Gamma-/Reihenmajorante bewiesen. Diese Schritte wurden im Schlussaudit `r12_perioden_abschlussaudit.md` nochmals geprüft.

Die neue Arbeit ist die Verknüpfung von (4) mit einer **geometrisch gesicherten monodromiestabilen rationalen Gitterstruktur und ihrer exakten quadratischen Form**. Die dazu nötigen Matrixeinträge werden im Folgenden direkt aus den markierten Perioden abgeleitet. Ein ungeprüfter Companionindex-Abgleich wird vermieden.

## 3. Direkte Herleitung der geometrischen Gram-Matrix

### 3.1 Die Fermat-Periodenbasis und ihre Paarung

Seien \(f_m(\psi)=\psi^m+O(\psi^{m+6})\), \(m=0,\ldots,4\), die normierten Fermatlösungen aus R11. Es gibt eindeutige komplexe flache Klassen \(u_m\) mit
\[
Q(u_m,\omega_\psi)/c=f_m(\psi)
\tag{5}
\]
für denselben einzigen festen Skalar \(c\), der auch \(Q(\alpha,\omega_\psi)/c=f_2\) normiert. Insbesondere \(u_2=\alpha\). Die \(u_m\) werden nur zur Rechnung verwendet; ihre Rationalität wird nicht vorausgesetzt.

Setze
\[
W_k=\left.\nabla_\psi^k\omega_\psi\right|_{\psi=0},
\qquad k=0,\ldots,4.
\]
Diese fünf Klassen bilden nach R05 eine Basis des invarianten de-Rham-Raums.
Die folgenden beiden Argumente bestimmen ihre Paarung ohne Wahl einer speziellen Residuenpaarungskonvention.

Erstens ist die Fermatautomorphie \(R:x_0\mapsto\zeta^{-1}x_0\) bei \(\psi=0\) eine Isometrie. Aus der geometrischen Familienidentität
\(R^*\omega_{\zeta\psi}=\zeta^{-1}\omega_\psi\) folgt nach \(k\)-maligem kovariantem Ableiten
\[
R^*W_k=\zeta^{-(k+1)}W_k.
\]
Deshalb ist \(Q(W_m,W_n)=0\), außer wenn \(m+n+2\) durch sechs teilbar ist. Für \(0\le m,n\le4\) bedeutet dies genau \(m+n=4\). Insbesondere verschwinden auch alle Einträge unterhalb der Antidiagonale; das ist für die folgende Matrixinversion wesentlich.

Zweitens gibt Griffiths-Transversalität
\(\nabla^m\omega\in F^{4-m}\). Aus der orthogonalen Hodgefiltration folgt
\[
Q(\nabla^m\omega,\nabla^n\omega)=0\qquad(m+n\le3)
\]
als Identität in einer Umgebung des Fermatpunktes. Leitet man diese Gleichung für \(m+n=3\) ab, erhält man
\[
Q(W_{m+1},W_n)+Q(W_m,W_{n+1})=0.
\]
Somit gibt es ein \(K\ne0\) mit
\[
Q(W_m,W_n)=0\quad(m+n\ne4),\qquad
Q(W_m,W_{4-m})=(-1)^m K.
\tag{6}
\]
Die Nichtnullheit von \(K\) folgt aus der nichtdegenerierten Paarung und der Basiseigenschaft der \(W_k\).

Aus (5) folgen die exakten Periodenjets
\[
Q(u_m,W_n)=c\,n!\,\delta_{mn}.
\]
Inversion der vollständigen antidiagonalen Matrix (6) ergibt
\[
Q(u_m,u_{4-m})
=\frac{c^2}{K}(-1)^m m!(4-m)!.
\]
Da \(u_2=\alpha\) und \(\alpha^2=1/6\), ist \(c^2/K=1/24\). Damit
\[
\boxed{
Q(u_m,u_n)=0\ (m+n\ne4),\qquad
Q(u_m,u_{4-m})=
\frac{(-1)^m m!(4-m)!}{24}.}
\tag{7}
\]
Die drei antidiagonalen Werte sind also \(1,-1/4,1/6\). Die Rechnung ist bilinear; es wird keine sesquilineare Paarung eingesetzt. Als unabhängiger Vergleich reproduziert die explizite Fermat-Residuenformel [1, Gleichung (2.12)] dieselben relativen Einträge. Der Beweis von (7) hängt jedoch nur von der geometrischen Symmetrie, Filtrationsorthogonalität und bereits fixierten Norm der Fermatklasse ab.

### 3.2 Zwei exakte Gamma-Produkte

R11 gibt
\[
B_0:=Q(\beta_0,\omega_\psi)/c
=-2d_0f_0+2d_1f_1-\frac{29}{3}f_2
 +2d_3f_3-2d_4f_4,
\tag{8}
\]
mit \(d_m>0\) und \(d_2=16/3\). Für die vier übrigen Konstanten gilt mit
\[
\mathcal C=\frac1{18\pi^2}\prod_{k=1}^5\Gamma(k/6)
=\frac{2\sqrt\pi}{9\sqrt3}
\]
die ausgeschriebene R11-Formel
\[
\begin{aligned}
d_0&=\mathcal C
 \frac{\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)}
      {\Gamma(5/6)^5},\\
d_1&=6\mathcal C
 \frac{\Gamma(5/6)\Gamma(1/6)\Gamma(1/3)\Gamma(1/2)}
      {\Gamma(2/3)^5},\\
d_3&=36\mathcal C
 \frac{\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)\Gamma(1/6)}
      {\Gamma(1/3)^5},\\
d_4&=54\mathcal C
 \frac{\Gamma(1/3)\Gamma(1/2)\Gamma(2/3)\Gamma(5/6)}
      {\Gamma(1/6)^5}.
\end{aligned}
\tag{9}
\]
Die Gamma-Reflexionsformel [2] gibt
\[
\Gamma(1/6)\Gamma(5/6)=2\pi,\quad
\Gamma(1/3)\Gamma(2/3)=2\pi/\sqrt3,\quad
\Gamma(1/2)^2=\pi.
\]
Einsetzen in (9) liefert exakt
\[
\boxed{d_0d_4=2/27,\qquad d_1d_3=8.}
\tag{10}
\]
Es werden keine numerischen Gammawerte gebraucht.

### 3.3 Die Phasen bleiben geometrisch festgelegt

Für alle sechs radial markierten Klassen gilt aus R11
\[
B_j(\psi)=\zeta^{2j}B_0(\zeta^{-j}\psi),
\qquad \zeta=e^{2\pi i/6}.
\tag{11}
\]
Der Koeffizient von \(u_m\) in \(\beta_j\) ist daher der entsprechende Koeffizient aus (8), multipliziert mit \(\zeta^{(2-m)j}\).

Mit (7) und (10) erhält man unmittelbar
\[
Q(\alpha,\beta_j)=-29/18
\tag{12}
\]
und für \(\ell=j-k\)
\[
Q(\beta_j,\beta_k)
=\frac8{27}(\zeta^{2\ell}+\zeta^{-2\ell})
-8(\zeta^\ell+\zeta^{-\ell})+\frac{841}{54}.
\tag{13}
\]
Die sechs Abstände \(\ell=0,\ldots,5\) ergeben
\[
18Q(\beta_j,\beta_k)=(3,131,419,579,419,131)_\ell.
\tag{14}
\]

In der wirklichen rationalen Basis aus (1) lautet die Form folglich
\[
\boxed{
G=\frac1{18}
\begin{pmatrix}
3&-29&-29&-29&-29\\
-29&3&131&419&579\\
-29&131&3&131&419\\
-29&419&131&3&131\\
-29&579&419&131&3
\end{pmatrix}.}
\tag{15}
\]
Sie stimmt mit der älteren Companionrechnung überein, wurde hier aber über die tatsächlich markierten Perioden und die geometrische Norm von \(\alpha\) unabhängig identifiziert.

## 4. Alle sechs geometrischen Generatoren bewahren L

### 4.1 Die beiden fehlenden Klassen sind ganzzahlige Kombinationen

Summiert man (11) über die geraden oder die ungeraden \(j\), verschwinden alle Fermatmodi außer \(m=2\). Für diesen Modus ist der Koeffizient \(-29/3\). Deshalb
\[
B_0+B_2+B_4=-29P,\qquad
B_1+B_3+B_5=-29P.
\]
Die Periodenabbildung ist injektiv; ihre fünf Anfangsableitungen sind eine Basis. Daher gelten die **Klassenidentitäten**
\[
\boxed{
\beta_4=-29\alpha-\beta_0-\beta_2,\qquad
\beta_5=-29\alpha-\beta_1-\beta_3.}
\tag{16}
\]
Insbesondere gehören alle sechs \(\beta_j\) zu \(L\).

### 4.2 Die tatsächlichen Konifoldmonodromien sind ganzzahlig

Die geometrische lokale Monodromie \(T_j\) ist im invarianten Rang-5-System eine Spiegelung; dies ist die bereits in R05/R06 verwendete Picard–Lefschetz-Aussage für die sechs Konifoldstellen. Da \(T_j\alpha=\beta_j\ne\alpha\), ist ihre \((-1)\)-Eigenlinie
\[
\mathbf Q\delta_j,\qquad \delta_j=\alpha-\beta_j.
\]
Aus (12) und \(\alpha^2=\beta_j^2=1/6\) folgt
\[
Q(\delta_j,\delta_j)=32/9.
\]
Deshalb lautet die Spiegelung mit exakt dieser geometrischen Normierung
\[
T_j(v)=v-\frac9{16}Q(v,\delta_j)\delta_j.
\tag{17}
\]
Für die sechs markierten Klassen ergibt (14)
\[
\boxed{
T_j\beta_k=\beta_k+
m_{k-j}(\alpha-\beta_j),\qquad
(m_0,\ldots,m_5)=(1,5,14,19,14,5),}
\tag{18}
\]
wobei die Indizes modulo sechs genommen werden. Für \(k=j\) steht hier \(T_j\beta_j=\alpha\), wie es sein muss. Außerdem \(T_j\alpha=\beta_j\).

Aus (16)–(18) folgt \(T_jL\subset L\) für jedes \(j\). Da \(T_j^2=1\), gilt sogar \(T_jL=L\). Das beigefügte Zertifikat enthält die sechs vollständigen ganzzahligen \(5\times5\)-Matrizen; sie wurden aus (17) berechnet und auf Involution, Determinante \(-1\), Formerhaltung und sämtliche Identitäten (18) geprüft.

Die sechs radialen Konifoldschleifen erzeugen die Fundamentalgruppe der endlichen glatten Basis \(\mathbf A^1\setminus\mu_6\). Eine Schleife um unendlich ist ihr Produkt beziehungsweise inverses Produkt und kein fehlender zusätzlicher Generator. Somit
\[
\boxed{\Gamma L=L.}
\tag{19}
\]

## 5. Der Normbeweis auf dem gesamten Intervall

Sei \(0\ne v\in L\) an einem \(\psi\in I\) Hodge. Nach §2 und der festen Basis hat er die Form
\[
v=a\alpha+b\beta_0+d\beta_3,\qquad
a,b,d\in\mathbf Z,\quad d\ne0.
\]
Wähle das gemeinsame Vorzeichen so, dass \(d\ge1\). Setze
\[
t=-b,\qquad k=a+b.
\]
Aus (4) folgen exakt
\[
t\ge d+1,\qquad
k\ge\left\lfloor\frac{61d}{3}\right\rfloor+1.
\tag{20}
\]

Die Einschränkung von (15) auf diesen Dreierraum ist
\[
\frac1{18}\begin{pmatrix}3&-29&-29\\-29&3&579\\-29&579&3\end{pmatrix}.
\]
Mit \(a=k+t,b=-t\) ergibt sich
\[
18Q(v,v)=
3k^2+64kt-58kd+64t^2-1216td+3d^2.
\tag{21}
\]
Setze weiter
\[
u=k-\frac{61d}{3}>0,\qquad
w=t-d\ge1.
\]
Dann ist (21) identisch mit
\[
\boxed{
18Q(v,v)=
\frac{640}{3}d^2+128du+\frac{640}{3}dw
+3u^2+64uw+64w^2.}
\tag{22}
\]
Alle Koeffizienten sind positiv.

Für \(d=1\) zwingt die Ganzzahligkeit \(k\ge21\), also \(u\ge2/3\). Die rechte Seite wächst in \(u,w\), und ihr Minimum bei \(u=2/3,w=1\) ist \(620\). Daher
\[
Q(v,v)\ge620/18=310/9.
\]
Für \(d\ge2\) erhält man bereits durch Weglassen der positiven \(u\)-Terme
\[
18Q(v,v)>
\frac{640}{3}d^2+\frac{640}{3}d+64\ge1344,
\]
also \(Q(v,v)>224/3>310/9\). Satz A ist bewiesen.

Es wird nicht behauptet, dass die untere Schranke von einer tatsächlichen Hodgeklasse angenommen wird. Die minimale Ecke des schwächeren rationalen Kegels ist \((a,b,d)=(23,-2,1)\); die echte Rationalitätskurve kann auch diese Ecke verfehlen.

## 6. Die ganze unendliche Monodromiebahn fällt weg

Für jedes \(g\in\Gamma\) gelten nach (19) und der Formerhaltung
\[
g\alpha\in L,\qquad Q(g\alpha,g\alpha)=1/6.
\]
Da \(1/6<310/9\), kann \(g\alpha\) nach Satz A an keinem Punkt von \(I\) Hodge sein.

Ist ein nichtnull rationales Vielfaches \(qg\alpha\) Hodge, so wäre wegen der Linearität der Hodgekomponente auch \(g\alpha\) Hodge. Deshalb werden zugleich alle rationalen Linien \(\mathbf Qg\alpha\) ausgeschlossen. Auf diese Weise wird keine unzulässige Normschranke für beliebig skalierte rationale Vektoren behauptet: Die Normsperre wird auf den fest vorhandenen Vertreter \(g\alpha\in L\) angewendet.

### Ein ausdrücklich unendlicher Teil schon im Dreierraum

Die beiden Spiegelungen \(T_0,T_3\) bewahren den Dreierraum. In der Basis \((\alpha,\beta_0,\beta_3)\) lauten ihre Matrizen
\[
T_0=\begin{pmatrix}0&1&19\\1&0&-19\\0&0&1\end{pmatrix},
\qquad
T_3=\begin{pmatrix}0&19&1\\0&1&0\\1&-19&0\end{pmatrix}.
\]
Das Produkt
\[
R=T_0T_3=
\begin{pmatrix}
19&-360&0\\
-19&380&1\\
1&-19&0
\end{pmatrix}
\tag{23}
\]
besitzt das charakteristische Polynom
\[
(\lambda-1)(\lambda^2-398\lambda+1)
\]
und die Eigenwerte \(1,199\pm60\sqrt{11}\). Es ist diagonalisierbar; die letzten beiden Eigenwerte sind positiv, verschieden von eins und keine Einheitswurzeln.

Die ersten Koordinatenvektoren von \(R^n\alpha\) sind
\[
\begin{array}{c|rrr}
n&a&b&d\\ \hline
0&1&0&0\\
1&19&-19&1\\
2&7201&-7580&380\\
3&2865619&-3016839&151221
\end{array}
\]
und alle besitzen Norm \(1/6\).

Würde die rationale Linie sich wiederholen, hätte \(R^m\alpha=q\alpha\) für ein \(m>0\). Formerhaltung gäbe \(q=\pm1\). Wegen der positiven Eigenwerte ist \(-1\) ausgeschlossen; der Eigenraum von \(R^m\) zum Wert eins ist derselbe wie der von \(R\). Das würde \(R\alpha=\alpha\) erzwingen, im Widerspruch zu (23). Also sind alle diese Linien verschieden. Ihre ganzzahligen primitiven Koordinaten haben unbeschränkte Höhe.

Dieser Teil der Bahn wird nicht allein durch den R11-Ausschluss der \(\beta_1,\beta_2\)-Richtungen erledigt: Er liegt bereits im verbleibenden Dreierraum. Der neue Normschluss behandelt ihn trotzdem vollständig.

## 7. Prüfung des Spezialwerts \(\psi^6=1/4\)

Der positive Spezialwert ist
\[
\psi_*=2^{-1/3}.
\]
Es wurde weder eine exakte zusätzliche Symmetrie des invarianten Systems noch eine bewiesene Periodentransformation gefunden, die hier \(A,C\in\mathbf Q\) erzwingt. Die beiden schon konstruierten R13-Flächenfamilien tragen ausschließlich nichttriviale \(G\)-Charaktermuster; ihre bekannten flachen Klassen haben auch an diesem Punkt keine Komponente im invarianten Rang-5-System. Ein neuer invarianter Zyklus müsste zusätzliche Information liefern.

Als ausdrücklich **explorative, nicht beweisende** Auswertung der bereits exakt definierten Perioden erhält man
\[
A(\psi_*)\approx48.6697895907544503963082541198,
\]
\[
C(\psi_*)\approx-7.27242590203485320306707784064.
\]
Diese Dezimalzahlen beweisen weder Rationalität noch Irrationalität. Sie werden an keiner Stelle des Norm- oder Monodromiebeweises verwendet.

Bei Literaturvergleichen muss der Parameter beachtet werden: Für die gewöhnliche Dwork-Hypergeometrie ist \(z=\psi^{-6}\), hier also \(z=4\), während die Fermatentwicklungen \(f_m\) in \(t=\psi^6=1/4\) geschrieben werden. Eine Formel bei hypergeometrischem Argument \(1/4\) darf deshalb nicht ohne Transformationsbeweis auf diesen Spezialwert übertragen werden.

Die geprüften Primärarbeiten [3] und [4] liefern für diesen Punkt keinen anwendbaren Hodgeklassensatz. Insbesondere sind die Asai-Zerlegungen in [3] als Vermutungen gekennzeichnet, und die Untersuchung der Mirror-Sextik in [4, Appendix E.3] ist keine Klassifikation rationaler mittlerer Hodgeklassen. Aus einzelnen linearen Frobeniusfaktoren wird hier nichts abgeleitet.

**Exakte neue Aussage am Spezialpunkt:** Keine rationale Linie in der ganzen Monodromiebahn der Fermatlinie ist bei \(\psi_*\) Hodge. Ob die wirkliche Linie \((A(\psi_*),C(\psi_*),0,0,1)\) andere rationale Koordinaten besitzt, bleibt offen.

## 8. Was für die Rationalitätskurve übrig bleibt

Die exakte offene Frage
\[
A(C^{-1}(b))\in\mathbf Q,\qquad b\in\mathbf Q,\quad b<-1,
\]
wird durch diese Runde nicht insgesamt entschieden. Der neue Satz schließt die ganze unendliche Kandidatenfamilie aus, die man durch beliebige Monodromie aus der bekannten Fermat-Hodgeklasse erzeugen könnte. Ein Hodgepunkt im offenen Intervall müsste eine andere rationale Linie verwenden.

Die Aussagen gelten für den invarianten primitiven Rang-5-Block und das fest markierte reelle Intervall. Sie sind weder ein Beweis noch ein Gegenbeweis der allgemeinen Hodge-Vermutung. Auch die Algebraizität beliebiger möglicher neuer rationaler Hodgeklassen wird nicht aus der Normsperre geschlossen.

## 9. Reproduktion

```bash
python r14_perioden_spezialpunkt.py
```

Dieser Standardlauf benutzt ausschließlich exakte SymPy-Arithmetik. Er kontrolliert die Gamma-Produkte nach exakter Reflexionssubstitution, beide geometrischen Fourierrelationen, alle Gram-Abstände, die sechs tatsächlichen Spiegelungsmatrizen, ihre Gitter- und Formerhaltung, die positive Normpolynomidentität und das unendliche Dreierraum-Beispiel.

Optional:
```bash
python r14_perioden_spezialpunkt.py --numerics
```
fügt die ausdrücklich als explorativ markierte Auswertung bei \(\psi^6=1/4\) hinzu. Der ausgeführte Lauf bestand mit Exitcode null. Ausgabe: `r14_perioden_spezialpunkt_zertifikat.json`.

Die symbolische Kontrolle ergänzt die ausgeschriebenen geometrischen und analytischen Beweise. Sie ist keine formale Beweisassistentenzertifizierung.

## 10. Primärquellen und lokale Voraussetzungen

1. A. P. Braun, H. Fortin, D. López García, R. Villaflor Loyola, *More on G-flux and General Hodge Cycles on the Fermat Sextic*, arXiv:2401.00470v2, insbesondere Gleichung (2.12) zur Fermat-Residuenpaarung: https://arxiv.org/html/2401.00470v2 .
2. NIST Digital Library of Mathematical Functions, Gleichung 5.5.3, Gamma-Reflexionsformel: https://dlmf.nist.gov/5.5#E3 .
3. L. Dembélé, A. Panchishkin, J. Voight, W. Zudilin, *Special hypergeometric motives and their L-functions: Asai recognition*, arXiv:1906.07384v3, Example 3.15 und Conjecture 5.1: https://arxiv.org/pdf/1906.07384 .
4. H. Jockers, S. Kotlewski, P. Kuusela, *Modular Calabi–Yau Fourfolds and Connections to M-Theory Fluxes*, arXiv:2312.07611v3, Appendix E.3: https://arxiv.org/pdf/2312.07611 .

Lokale geometrische Grundlagen: `hodge_r05_dwork_beweis.md` (\(\alpha^2=1/6\), Konifoldspiegelungen und reelle Hodgebedingung), `r10_periods_viererausschluss.md` (R11: tatsächliche Markierung, Phasen, Gammakonstanten), `r12_perioden_rationalitaet.md` und `r12_perioden_abschlussaudit.md` (R13: die globalen Kegelungleichungen).

Die neue Herleitung von (15) über (6)–(14) stellt insbesondere sicher, dass der Normschluss die wirkliche geometrische Basis trifft und nicht nur eine abstrakt isomorphe rationale Darstellung.
