# R18: bekannte Spinbrücke, korrigierter YY-Operator und ein genauer Prüfpunkt

Stand: 5. Dezember 2026. Sie trennt bekannte Literatur, im Projekt exakt nachgerechnete Identitäten und weiterhin unbewiesene Periodenwerte.

## 1. Entscheidung nach Literaturprüfung

Die Rang-fünf-Struktur der Dwork-Sextik ist bereits ausdrücklich Gegenstand von Spin- und motivischen Hebungssätzen. Auch ihr Yifan–Yang-Operator ist seit langem bekannt. Eine erneute Konstruktion dieser Objekte allein würde keinen neuen rationalen Hodgepunkt liefern.

Der sinnvolle zusätzliche Schritt dieses Laufs ist konkreter: Für den Literaturparameter \(\psi=5/3\) liegt nun ein bestimmter rationaler Betti-Vektor als numerischer Kandidat vor. Seine beiden Periodenbedingungen lassen sich **exakt**, durch Barnes-Fortsetzung, in zwei konvergierende Reihenidentitäten umschreiben. Diese sind durch eine stärkere alte Ramanujan-Vermutung impliziert; deren Gültigkeit wird hier nicht bewiesen. Daneben wurde ein tatsächlicher Vorzeichenfehler in einer abgedruckten Operatorformel erkannt und durch eine vollständige rationale Operatorrechnung umgangen.

| Ebene | Gesicherter Umfang | Noch fehlender Schritt |
|---|---|---|
| Differentialgleichung | Expliziter Rang-vier-Operator mit reduziertem äußeren Quadrat gleich dem Sextiksystem, bis auf algebraischen Faktor | Kein automatischer Transfer von Betti-Koordinaten oder Zyklen |
| Rationale Spin-Hodge-Struktur | R13 konstruiert sie nach geeigneter endlicher Überlagerung; Gewicht drei | Kein Gewicht-eins-Modularitätsmodell der ganzen Familie |
| Motivischer Ursprung | Patrikis behandelt die Sextik ausdrücklich in der Kategorie motivierter Motive | Keine in dieser Aussage konstruierte Chow-Korrespondenz für den gesuchten Hodgevektor |
| Punkt \(\psi=5/3\) | Stabiler numerischer Vektor; exakte Norm; exakte Barnes-Reduktion | Beweis zweier konkreter Nullidentitäten |
| Hodgevermutung | Kein neuer algebraischer Zyklus und kein Gegenbeispiel | Selbst nach Punktnachweis wäre die Algebraizität seiner Klasse zu entscheiden |

## 2. Literatur und präzise Reichweite

### 2.1 Spin ist in diesem Beispiel schon motivisch untersucht

Patrikis, *Generalized Kuga–Satake theory and rigid local systems I: the middle convolution*, Theorem 1.4 und Example 3.5, behandelt genau

\[
M_\psi=\operatorname{Prim}^4(X_\psi)^G(2).
\]

Für algebraische glatte Parameter konstruiert der Satz nach Zahlkörpererweiterung und mit Koeffizienten in \(\mathbf Q(\zeta_{24})\) einen motivischen Spin-Lift in André's Kategorie. Die konkrete Aussage vergleicht \(\lambda\)-adische Realisierungen. Example 3.5 führt die Sextik durch quadratischen Twist, Spinhebung, mittlere Faltung und ein starres Hilfslokalsystem auf geometrische Konstruktionen zurück. Das ist erheblich mehr als eine abstrakte reelle Gruppenisomorphie. Es ist aber weder ein Satz, dass alle Hodge-Endomorphismen des Spinfaktors algebraische Korrespondenzen sind, noch eine Konstruktion der hier gesuchten Fläche in \(X_\psi\).

Primärquelle: [arXiv:1407.1942](https://arxiv.org/pdf/1407.1942), PDF-S. 3–5 und 15–16; publiziert 2016 in *Recent Advances in Hodge Theory*, S. 368–392, [DOI](https://doi.org/10.1017/CBO9781316387887.016).

### 2.2 Der konkrete YY-Operator ist bekannt

Bogner–Reiter, Theorem 6.2, beschreibt die relevante Familie \(P_1(4,8,4)\) durch geometrische Operationen. Die Sextik entsteht bei ihren Parametern \(a=-1/6,b=-1/12\). Doran–Malmendier identifiziert in Proposition 3.16, Corollary 8.17 und Table 16 das Paar \((p,q)=(1/6,1/3)\) mit dem YY-Fall \(\widetilde8\), dort AESZ (95). Die Aussagen über geometrischen Ursprung sind von einer konkreten algebraischen Korrespondenz zwischen der ursprünglichen Sextik und dem äußeren Quadrat einer bestimmten Dreifaltigkeit zu unterscheiden. Eine solche Korrespondenz für unseren Hodgevektor wird hier nicht aus dem Operatornamen gefolgert.

Primärquellen: [Bogner–Reiter, arXiv:1105.1136](https://arxiv.org/pdf/1105.1136), Theorem 6.2 und §6.1(ii); [Doran–Malmendier, arXiv:1503.07500v4](https://arxiv.org/pdf/1503.07500), Proposition 3.16, Corollary 8.17, Table 16.

### 2.3 Gewichte und rationale Strukturen

Das R13-Modell ergibt

\[
V\simeq\Lambda^2_0S(1),\qquad
V(2)\simeq\Lambda^2_0S(3)\subset\operatorname{End}(S).
\]

Dabei hat \(V\) Gewicht vier und Hodgezahlen \((1,1,1,1,1)\), \(S\) Gewicht drei und Hodgezahlen \((1,1,1,1)\). Die reduzierte äußere Potenz von \(S\) hat zunächst Gewicht sechs; der Twist \((1)\) macht daraus Gewicht vier. Ein Hodgevektor in \(V^{2,2}\) entspricht einem rationalen, spurfreien, symplektisch selbstadjungierten Hodge-Endomorphismus von \(S\).

Eine vierte Differentialgleichung mit rationalen Koeffizienten fixiert für sich allein noch nicht die konkrete rationale Betti-Markierung unserer Familie. Ein Isomorphismus komplexer Lösungssysteme ist auch noch keine algebraische Korrespondenz. Diese beiden Unterschiede dürfen beim Übergang zwischen Operator, Hodge-Struktur und Motiv nicht übersprungen werden.

**Korrektur eines möglichen Fehlschlusses:** Die Hodgezahlen \((1,1,1,1,1)\) allein schließen abelschen Motivursprung nicht aus. \(\operatorname{Sym}^4H^1(E)\) hat genau diese Hodgezahlen. Die tatsächliche volle zusammenhängende Monodromie der Sextik hat jedoch Dimension zehn; die symmetrische vierte Potenz eines Rang-zwei-Systems hat Monodromie in einem höchstens dreidimensionalen Bild von \(\mathrm{SL}_2\). Damit ist diese Familienidentifikation ausgeschlossen, auch nach endlichem Basiswechsel. Das sagt nichts gegen besondere einzelne Fasern. Insbesondere wird keine pauschale Nichtabelschheitsaussage für die Fermatfaser benutzt.

Die R13-Higgsrechnung liefert das weitere konkrete Hindernis gegen einen direkten Siegelraumtransfer: \(F^2S\) ist ein holomorpher indefiniter Lagrange-Unterraum; die positive Weil-Lagrangeebene ist wegen der nicht verschwindenden mittleren Higgsabbildung nicht holomorph. Eine elliptische oder abelsche Modularisierung der gesamten Kurve folgt daher nicht aus \(\operatorname{Spin}(3,2)\simeq\operatorname{Sp}_4\).

## 3. Exakter YY-Operator und die abgedruckte Vorzeichenabweichung

Setze

\[
z=\psi^{-6},\qquad\lambda=\frac{z}{6^6}=(6\psi)^{-6},
\qquad\theta=z\partial_z=\lambda\partial_\lambda.
\]

Die hypergeometrische Sextikgleichung lautet

\[
L_5=\theta^5-z\prod_{j=1}^5(\theta+j/6).
\tag{1}
\]

Der passende vierte Operator ist

\[
\begin{aligned}
L_4={}&\theta^4-z\left(2\theta^4+4\theta^3+
\frac{337}{72}\theta^2+\frac{193}{72}\theta+\frac{755}{1296}\right)\\
&+z^2(\theta+3/4)(\theta+5/4)(\theta+11/12)(\theta+13/12).
\end{aligned}
\tag{2}
\]

Für beliebige lokale Lösungen \(y,v\) von (2) gilt

\[
L_5\left((1-z)^{3/2}(y\theta v-v\theta y)\right)=0.
\tag{3}
\]

`r18_yy_operator.py` prüft (3) über dem rationalen Funktionenkörper: Aus dem \(\theta\)-Begleitsystem wird die sechsdimensionale äußere Potenz gebildet. Auf deren Wronskianzeile wird (1), konjugiert mit dem algebraischen Faktor, angewandt. Alle sechs Residuen verschwinden identisch. Fünf aufeinanderfolgende Zeilen haben bereits bei \(z=2\) Rang fünf. Damit ist der Bildrang wirklich fünf. Außerdem stimmt (2) exakt mit der unabhängigen Spezialisierung von Bogner–Reiter überein.

In der visuell kontrollierten Doran–Malmendier-Formel (3.21), ebenso (8.26), steht beim letzten konstanten Term **\(+p^2q^2\)**. Mit den dortigen übrigen Termen ergibt dies \(757/1296\) statt \(755/1296\). Der richtige Term ist **\(-p^2q^2\)**. Schon die erste Frobeniuskontrolle erkennt den Unterschied: Für \(y_0=1+c_1z+\cdots\), \(y_1=y_0\log z+d_1z+\cdots\) müssen

\[
c_1=755/1296,\quad d_1=227/648,\quad
y_0\theta y_1-y_1\theta y_0=1+(491/324)z+\cdots
\]

gelten, weil die rechte Seite gleich \((1-z)^{-3/2}{}_5F_4(z)\) ist. Die abgedruckte Konstante liefert stattdessen \(490/324\). Almkvist–Guillera, Appendix 1, enthält ebenfalls ausdrücklich die Konstante 755. Diese lokale Korrektur ist keine Bewertung der übrigen geometrischen Sätze der Arbeit.

## 4. Der konkrete Kandidat und seine exakte Norm

Im R18-Hauptlauf wurde bei \(\psi_0=5/3\), nach Fortsetzung oberhalb von \(\psi=1\), der Kandidat

\[
v=157\alpha+28\beta_0+20\beta_1-7\beta_2+10\beta_3
\tag{4}
\]

rekonstruiert. Die Nullbedingungen für \(W_v=Q(v,\omega)/c\) und \(W_v'\) wurden bei 80 und 120 Dezimalstellen numerisch bestätigt. Eine getrennte Taylor-Fortsetzung der ursprünglichen Differentialgleichung bestätigt die kleinen Residuen. Details und Grenzen stehen in `r18_betti_audit.md`.

Exakt gilt

\[
Q_{\rm geom}(v,v)=1824.
\]

R13 verwendet für die Cliffordmatrix den Skalar \(q=486Q_{\rm geom}\). Daher

\[
J_v^2=486\cdot1824\,I=216^2\cdot19\,I.
\tag{5}
\]

**Falls** (4) eine Hodgeklasse ist, erzeugt \(J_v/216\) folglich eine Kopie von \(\mathbf Q(\sqrt{19})\) in den Hodge-Endomorphismen von \(S\). Die Normrechnung beweist nicht die Voraussetzung.

Der Parameter selbst stammt aus älteren Ramanujan-/Asai-Daten: Dembélé–Panchishkin–Voight–Zudilin führen in Conjecture 5.1 und Table 5.2, Zeile 12, genau \(z=(3/5)^6\) für die Sextikparameter auf. Dort wird eine Tate-plus-Asai-Zerlegung vermutet; die Hilbertform hat Gewicht \((2,4)\) über \(\mathbf Q(\sqrt{19})\). Eine Definition über diesem quadratischen Körper ist für sich allein keine Aussage über das Endomorphismenfeld eines Betti-Motivs. Erst die unabhängige Rechnung (5) macht die Übereinstimmung hier zu einer konkreten Konsistenzkontrolle.

Quelle: [Dembélé–Panchishkin–Voight–Zudilin, arXiv:1906.07384v3](https://arxiv.org/pdf/1906.07384), Example 3.15, Conjecture 5.1 und Table 5.2. Die zusätzliche Charakterkorrektur der veröffentlichten Errata ist bei Verwendung der lokalen L-Faktoren zu beachten; hier werden keine solchen Faktoren zum Hodgebeweis benutzt.

## 5. Exakte Barnes-Brücke für den Vektor (4)

Dieser Abschnitt beweist eine funktionale Identität für alle reellen \(\psi>1\) mit dem festgelegten oberen Randwert. Er beweist noch nicht das Verschwinden an \(5/3\).

### 5.1 Konvergierende Reihe am unendlichen Punkt

Definiere für \(x\) nahe null und \(0<6^6\lambda<1\)

\[
G(x,\lambda)=\sum_{n\ge0}
\frac{\Gamma(6(n+x)+1)}{\Gamma(n+x+1)^6}\lambda^{n+x},
\qquad G_j(\lambda)=[x^j]G(x,\lambda).
\tag{6}
\]

Wir nehmen den reellen Logarithmus von \(\lambda\). Die Reihe und die benötigten Ableitungen konvergieren lokal gleichmäßig in \(x\). Setze

\[
R(\lambda)=3G_4(\lambda)-19\pi^2G_2(\lambda)+56\pi^4G_0(\lambda).
\tag{7}
\]

Dann lautet die genaue Brücke

\[
\boxed{\quad W_v(\psi)=-\frac{i}{3\pi^2\psi}\,
R\big((6\psi)^{-6}\big),\qquad\psi>1\quad}
\tag{8}
\]

für die obere Fortsetzung und die R11-Normierung \(Q(\alpha,\omega)/c=f_2\). Insbesondere ist (4) bei \(5/3\) genau dann vom Typ \((2,2)\), wenn

\[
\boxed{R(10^{-6})=(\theta R)(10^{-6})=0.}
\tag{9}
\]

Die gewöhnliche Ableitung von (8) ist

\[
W_v'(\psi)=\frac{i}{3\pi^2\psi^2}(R+6\theta R).
\]

### 5.2 Barnesrechnung mit allen Normierungsfaktoren

Schreibe \(a_m=(m+1)/6\) und

\[
\kappa_m=\frac{\prod_{1\le k\le5,\ a_m+k/6\ne1}
\Gamma(a_m+k/6)}{\Gamma(a_m)^5}.
\]

Die in R11 verwendeten Lösungen sind

\[
f_m(\psi)=\psi^m,{}_5F_4\left(
\begin{matrix}a_m,a_m,a_m,a_m,a_m\\
a_m+k/6\ (1\le k\le5,\ a_m+k/6\ne1)
\end{matrix};\psi^6\right).
\]

Die verwendete Barnesdarstellung ist [DLMF 16.5.1](https://dlmf.nist.gov/16.5.E1), mit der dort angegebenen Trennung der Pole und analytischen Fortsetzung für \(p=q+1\). Die Gammaidentitäten sind [DLMF 5.5.3 und 5.5.6](https://dlmf.nist.gov/5.5).

In der Barnesdarstellung haben die links liegenden Pole \(s=-a_m-n\) Ordnung fünf. Für \(s=-a_m-n+\epsilon\) wird ihr Residuum durch den Koeffizienten von \(\epsilon^4\) bestimmt. Die Potenz \((-\psi^6)^s\) verwendet für den oberen Randwert

\[
\log(-\psi^6)=6\log\psi-i\pi.
\]

Die Gamma-Rekursion gibt als gemeinsame hypergeometrische Reihe

\[
H(\epsilon,z)=\sum_{n\ge0}
\frac{\prod_{j=1}^5(j/6-\epsilon)_n}{(1-\epsilon)_n^5}z^n,
\qquad z=\psi^{-6}.
\]

Die Vorzeichen aus den fünf Gammaresiduen und aus \((-\psi^6)^{-n}\) heben einander auf. Der eine fehlende Gammafaktor im Nenner wird durch die Reflexionsformel ergänzt:

\[
\Gamma(a_m-\epsilon)\Gamma(1-a_m+\epsilon)
=\frac\pi{\sin\pi(a_m-\epsilon)}.
\]

Mit \(A(x)=\Gamma(1+6x)/\Gamma(1+x)^6\) gilt

\[
H(\epsilon,z)=\lambda^\epsilon G(-\epsilon,\lambda)/A(-\epsilon).
\]

Die Multiplikationsformel für Gamma und \(6^6\lambda\psi^6=1\) vereinfachen damit sämtliche übrigen Faktoren zu

\[
f_m(\psi)=\frac{\sqrt3\,\kappa_m}{4\pi^{3/2}\psi}
[\epsilon^4]\left\{
B(\epsilon)\big(\cot\pi(a_m-\epsilon)+i\big)
G(-\epsilon,\lambda)\right\},
\tag{10}
\]

\[
B(\epsilon)=
\frac{\Gamma(1+\epsilon)^6\Gamma(1-\epsilon)^6}
{\Gamma(1+6\epsilon)\Gamma(1-6\epsilon)}
=1-5\pi^2\epsilon^2+\frac{16}{3}\pi^4\epsilon^4+O(\epsilon^6).
\tag{11}
\]

Diese Rechnung kann zunächst im offenen oberen Sektor erfolgen, wo der Barneszweig eindeutig ist; die konvergierende Reihe für \(|z|<1\) erlaubt anschließend den Randwert. Sie ist eine analytische Fortsetzungsrechnung und keine Identifizierung anhand numerischer Übereinstimmung.

### 5.3 Einsetzen der markierten Klasse

Für \(b=(28,20,-7,10)\) sind die Koeffizienten von \(f_m\) in \(W_v\)

\[
q_m=208\delta_{m2}-2(-1)^m d_m
\sum_{j=0}^3b_j\zeta^{(2-m)j}.
\]

Reflexion und Duplikation liefern exakt

\[
\kappa_2=\frac2{9\sqrt{3\pi}},\qquad
\left(\frac{d_m\kappa_m}{\kappa_2}\right)_{m=0}^4
=\left(\frac1{12},\frac94,\frac{16}3,\frac94,\frac1{12}\right).
\]

Folglich sind die fünf Gewichte \(q_m\kappa_m/\kappa_2\)

\[
\left(-\frac{21}4-\frac{9i\sqrt3}4,
\frac{567}4+\frac{117i\sqrt3}4,-336,
\frac{567}4-\frac{117i\sqrt3}4,
-\frac{21}4+\frac{9i\sqrt3}4\right).
\]

Für ihre Kombination der Kotangenten in (10) ergeben sich bis Ordnung vier die Koeffizienten

\[
(-18i,\ 0,\ 24i\pi^2,\ 0,\ -120i\pi^4).
\]

Nach Multiplikation mit (11) werden daraus

\[
(-18i,\ 0,\ 114i\pi^2,\ 0,\ -336i\pi^4).
\]

Der gemeinsame Vorfaktor ist
\(\sqrt3\kappa_2/(4\pi^{3/2}\psi)=1/(18\pi^2\psi)\).
Damit folgt (8) unmittelbar. Sämtliche Gamma- und Taylor-Vereinfachungen dieses Absatzes prüft `r18_barnes_bruecke.py` exakt mit rationaler Algebra und formalen Symbolen für \(\pi\) und \(\Gamma(1/3)\).

## 6. Was die Ramanujan-Vermutung tatsächlich implizieren würde

Almkvist–Guillera führen in §2, Gleichung (2), eine **vermutete** Entwicklung einer verschobenen Ramanujan-Reihe ein. Für die Sextikzeile ihrer Table 3 sind

\[
k=8/3,\quad j=160,\quad
(a,b,c)=\frac1{375}(36,504,2128),\quad\lambda_0=10^{-6}.
\]

Mit \(P=a+b\theta+c\theta^2\) lautet die betreffende stärkere Behauptung

\[
(PG)(x,\lambda_0)=\frac1{\pi^2}-\frac43x^2
+\frac{20}3\pi^2x^4+O(x^5).
\tag{12}
\]

Die erste Koeffizientengleichung ist die bekannte vermutete Auswertung

\[
\sum_{n\ge0}\frac{(6n)!}{n!^6}
(532n^2+126n+9)10^{-6n}=\frac{375}{4\pi^2}.
\]

Die weiteren vier Koeffizienten in (12) sind zusätzliche Aussagen. Gerade sie dürfen nicht stillschweigend aus der einzelnen Auswertung gefolgert werden. Die Quelle beschreibt eine numerische Suche über \(k\); ein Beweis von (12) für diese Zeile wird dort nicht gegeben.

Quelle: [Almkvist–Guillera, arXiv:1009.5202v3](https://arxiv.org/pdf/1009.5202), §2 Gleichung (2), §3.1 und Table 3. Als ausdrückliche Statusbestätigung nennt Guillera die einzelne Formel in seinem [Autorvortrag 2016](https://anamat.unizar.es/jguillera/talks/Pi-Logro-2016.pdf), Folie 54, unter den vermuteten Formeln. Eine spätere rigorose Lösung dieser konkreten Identität wurde in der gezielten Recherche nicht gefunden; dies ist keine Behauptung einer erschöpfenden Negativbibliographie.

### 6.1 Die benötigte Bilinearidentität

Setze \(\mathbf G=(G_0,\ldots,G_4)^t\). Die zugehörige konstante symmetrische Form ist

\[
J=\begin{pmatrix}
\frac{16}3\pi^4&0&-5\pi^2&0&1\\
0&5\pi^2&0&-1&0\\
-5\pi^2&0&1&0&0\\
0&-1&0&0&0\\
1&0&0&0&0
\end{pmatrix}.
\tag{13}
\]

Es gilt identisch

\[
\mathbf G^tJ\mathbf G=0,
\qquad(\theta\mathbf G)^tJ(\theta\mathbf G)=0.
\tag{14}
\]

Hier ist eine unabhängige Herleitung: Die bei \(\lambda=0\) normalisierten Frobeniuslösungen \(w_j=[x^j](G/A(x))\) haben Anfangsterme \(\log^j\lambda/j!\). Aus (3), angewandt auf die entsprechend normalisierten vier Lösungen \(y_0,\ldots,y_3\), sind sie

\[
(w_0,w_1,w_2,w_3,w_4)
=g(W_{01},W_{02},W_{03},W_{13}/2,W_{23}/2),
\]

mit \(g=(1-z)^{3/2}\) und \(W_{ij}=y_i\theta y_j-y_j\theta y_i\). Ebenso gilt \(W_{03}=W_{12}\): Beide zugehörigen fünften Lösungen haben dieselben vollständigen logarithmischen Anfangsterme, was sie am MUM-Punkt eindeutig bestimmt. Die Plückeridentität liefert

\[
2w_0w_4-2w_1w_3+w_2^2=0.
\]

Auch der abgeleitete Plückervektor ist zerlegbar: Für \(Y=(y_0,\ldots,y_3)\) ist \(\theta(gY\wedge\theta Y)=Y\wedge((\theta g)\theta Y+g\theta^2Y)\). Das ergibt dieselbe quadratische Nullgleichung für \(\theta\mathbf w\).

Schließlich

\[
A(x)^{-1}=1-\frac52\pi^2x^2+70\zeta(3)x^3
-\frac{11}{24}\pi^4x^4+O(x^5).
\]

Der konstante Dreiecksbasiswechsel \(\mathbf G\mapsto\mathbf w\) transformiert die antidiagonale Form \(\operatorname{antidiag}(1,-1,1,-1,1)\) genau in (13). Die \(\zeta(3)\)-Terme heben sich auf. Auch dieser vollständige Matrixwechsel wird im exakten Programm geprüft.

### 6.2 Der bedingte Schluss ist jetzt transparent

Aus (14) und ihren Ableitungen folgt

\[
\mathbf G^tJ(P\mathbf G)=0,
\qquad(\theta\mathbf G)^tJ(P\mathbf G)=0
\tag{15}
\]

für jeden Operator \(P=a+b\theta+c\theta^2\) mit am jeweiligen Punkt skalaren Koeffizienten. Denn die Paarungen von \(\mathbf G\) beziehungsweise \(\theta\mathbf G\) mit \(\mathbf G,\theta\mathbf G,\theta^2\mathbf G\) verschwinden sämtlich.

Die Behauptung (12) setzt bei \(\lambda_0\)

\[
P\mathbf G=\eta=
\left(\pi^{-2},0,-4/3,0,(20/3)\pi^2\right)^t.
\]

Direkt berechnet man

\[
J\eta=\left((56/3)\pi^2,0,-19/3,0,\pi^{-2}\right)^t,
\]

also

\[
\mathbf G^tJ\eta=R/(3\pi^2),\qquad
(\theta\mathbf G)^tJ\eta=(\theta R)/(3\pi^2).
\]

Damit impliziert (12) rigoros (9), und (9) ist durch (8) genau der Nachweis der Hodgeklasse (4). **Der unbewiesene Eingang ist (12), nicht die anschließende lineare Algebra.** Ein isolierter Beweis nur der ersten Ramanujan-Auswertung würde diesen Eingang nicht ersetzen.

Zur Normkonsistenz: \(\eta^tJ\eta=304/9\), genau der Eintrag \(\tau^2\) der alten Tabelle. Der markierte Vektor erfüllt \(Q_{\rm geom}(v,v)=54\cdot304/9=1824\). Die Körperübereinstimmung mit \(\mathbf Q(\sqrt{19})\) ist folglich bereits in den älteren Ramanujan-Daten angelegt.

## 7. Prüfstatus und nächste mathematische Entscheidung

`r18_yy_operator.py` und `r18_yy_operator_zertifikat.json` enthalten die exakte Kontrolle des vierten Operators, seines äußeren Quadrats und des abgedruckten Vorzeichenfehlers. `r18_barnes_bruecke.py` und die zugehörige Zertifikatsdatei enthalten die exakten Gamma-, Kotangens- und Polarisationsrechnungen. Der analytische Barnesbeweis und die MUM-/Plückerargumente sind ausgeschriebene Mathematik, keine maschinenformalisierten Beweise.

Die zusätzliche numerische Barnesauswertung arbeitet direkt bei \(\lambda=10^{-6}\) und bestätigt den konkreten Kandidaten mit einer anderen konvergierenden Reihe. Die beiden Werte von \(R\) und \(\theta R\) liegen bei 65 Dezimalstellen in der Größenordnung \(10^{-62}\). Ein Vergleich bei \(\psi=2\), wo \(W_v\ne0\), bestätigt Vorzeichen und Normierung auf dieselbe Präzision. Diese Tests sind ausdrücklich kein Nachweis einer exakten Null.

Die nächste zielgerichtete Aufgabe ist somit nicht ein größerer Höhenscan: Man müsste (9) direkt beweisen, die stärkere Entwicklung (12) beweisen oder einen algebraischen Zyklus konstruieren, dessen Klasse (4) ist. Ohne einen solchen Schritt bleibt \(5/3\) ein sehr gut begründeter, in der Literatur bereits ausgezeichneter Kandidat. Selbst ein erfolgreicher Hodgepunktnachweis wäre ein spezieller Fortschritt an dieser Familie und keine allgemeine Lösung der Hodgevermutung.
