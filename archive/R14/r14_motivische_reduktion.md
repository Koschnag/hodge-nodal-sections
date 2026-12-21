# R14 — Motivische Reduktion der Dwork-Sextik auf den invarianten Rang fünf

## Ergebnis

Für jede glatte komplexe Dwork-Sextik
\[
X_\psi:\ \sum_{i=0}^5x_i^6-6\psi\prod_{i=0}^5x_i=0,
\qquad \psi^6\ne1,
\]
sind **sämtliche rationalen Hodgeklassen im Summanden \(\ker e_G\subset H^4(X_\psi,\mathbf Q)\) algebraisch**, wobei
\[
e_G=\frac1{|G|}\sum_{g\in G}g^*,
\qquad
G=\ker(\mu_6^6\xrightarrow{\prod}\mu_6)/\mu_6.
\]
Insbesondere sind auch zusätzliche Hodgeklassen in den nichtinvarianten variierenden Blöcken spezieller glatter Fasern erfasst.

Die Aussage ist eine Folgerung eines vorhandenen motivischen Satzes, kein beanspruchtes neues allgemeines Resultat. Die Argumentation wurde unmittelbar am Original und an dessen Korrespondenzkonventionen überprüft.

## 1. Genau verwendete Aussage der Primärquelle

**Quelle:** Andre Chatzistamatiou, *First coniveau notch of the Dwork family and its mirror*, [arXiv:0804.2472v3](https://arxiv.org/pdf/0804.2472), Theorem 2.3 und Beweis von Proposition 1.2(i), insbesondere (1.2.1) und der anschließende Absatz.

Die Quellkonvention ist eine Hypersurface vom Grad \(n+1\) in \(\mathbf P^n\). Hier setzt man \(n=5\), \(\lambda=-6\psi\). Theorem 2.3 zerlegt das Chowmotiv jeder glatten Dworkfaser in den \(G\)-invarianten Teil und einen effektiven, einmal Lefschetz-getwisteten Rest.

Entscheidend ist der konkrete Beweis: Für den tatsächlichen Komplementprojektor \(P=1-e_G\) liefert Proposition 1.2 eine glatte projektive Varietät \(Y\) der Dimension drei, einen eigentlichen Morphismus \(f:Y\to X\) mit Bild in einem Divisor und eine rationale algebraische Korrespondenz
\[
Z\in\operatorname{CH}^{3}(X\times Y)_{\mathbf Q},
\qquad
P=(\operatorname{id}_X\times f)_*Z
\quad\text{in }\operatorname{CH}^{4}(X\times X)_{\mathbf Q}.
\tag{1}
\]
Über \(\mathbf C\) kann \(Y\) als projektive Auflösung der Divisorkomponenten gewählt werden. Eine disjunkte Vereinigung ist unschädlich. Der Satz ist faserweise und setzt keinen allgemeinen Parameter voraus.

## 2. Anwendung auf Hodgeklassen: Grad und Typ vollständig nachgerechnet

Wir verwenden für die Kohomologiewirkung einer Korrespondenz die ausdrückliche Formel
\[
Z_*(\alpha)
=(\operatorname{pr}_Y)_*
 \bigl(\operatorname{pr}_X^*\alpha\smile[Z]\bigr).
\]
Da \(\dim X=4\) und \(\operatorname{codim}Z=3\), gilt
\[
Z_*:H^4(X,\mathbf Q)\longrightarrow H^{4+6-8}(Y,\mathbf Q)
=H^2(Y,\mathbf Q).
\]
Die algebraische Klasse \([Z]\) hat Typ \((3,3)\), und die Projektion integriert über komplexe Dimension vier. Daher wird Typ \((2,2)\) genau zu Typ \((1,1)\).

Sei nun
\[
\alpha\in H^4(X,\mathbf Q)\cap H^{2,2}(X),
\qquad e_G\alpha=0.
\]
Dann ist \(\beta=Z_*\alpha\) eine rationale Klasse vom Typ \((1,1)\). Der Satz von Lefschetz über \((1,1)\)-Klassen liefert einen rationalen Divisorzyklus \(D\in\operatorname{CH}^1(Y)_{\mathbf Q}\) mit
\[
\operatorname{cl}(D)=\beta.
\]
Die zu (1) gehörende Projektionsformel gibt
\[
\begin{aligned}
\operatorname{cl}(f_*D)
&=f_*\operatorname{cl}(D)\\
&=f_*Z_*\alpha\\
&=(1-e_G)\alpha\\
&=\alpha.
\end{aligned}
\]
Dabei ist \(f_*D\) ein rationaler Flächenzyklus auf \(X\). Kontrahierte Divisorkomponenten tragen beim Pushforward null bei; dies beeinträchtigt die Gleichung nicht.

Der Unterschied zwischen Graph- und transponierter Graphkonvention verursacht keinen Fehler: Gleichung (1) bestimmt die verwendete Wirkung unmittelbar. Beim Gruppenmittel stimmen außerdem die Mittel der Pullbacks und der Pushforwards überein, weil \(g\mapsto g^{-1}\) die endliche Gruppe permutiert.

## 3. Exakter verbleibender Rest

Für eine beliebige rationale Hodgeklasse \(\alpha\) ist
\[
\alpha=e_G\alpha+(1-e_G)\alpha.
\]
Beide Summanden sind rational und vom Typ \((2,2)\); der zweite ist durch Abschnitt 2 algebraisch. **„Nichtinvariant“ bezeichnet hier \(\ker e_G\), nicht bloß die Eigenschaft, dass eine Klasse nicht von jedem Gruppenelement fixiert wird.**

Am Fermatpunkt sind die primitiven \(G\)-invarianten Fermatlinien genau
\[
(a,a,a,a,a,a),\qquad a=1,2,3,4,5.
\]
Ihr Rang bleibt in der glatten Familie konstant. Somit
\[
H^4(X_\psi,\mathbf Q)^G
=\mathbf Qh^2\oplus V_\psi,
\qquad \operatorname{rk}V_\psi=5.
\]
Der ambiente Summand \(\mathbf Qh^2\) ist algebraisch. Folglich ist die rationale Hodge-Vermutung für \(X_\psi\) in Kodimension zwei äquivalent zu ihrer Aussage auf \(V_\psi\).

Die übrigen Kodimensionen \(0,1,3,4\) sind durch schwachen Lefschetz, Poincaré-Dualität und die algebraischen Potenzen von \(h\) erledigt; \(\int_Xh^4=6\) sichert deren Nichtverschwinden. Damit ist auch die volle rationale Hodge-Vermutung für diese einzelne glatte Vierfalt auf den primitiven invarianten Rang fünf reduziert.

## 4. Konsequenz für die bisherigen Berichte

Der gesamte nichtinvariante primitive Teil hat Rang \(2605-5=2600\). Die 1170 durchgehend reinen Richtungen aus R13 liegen darin. Die übrigen \(2600-1170=1430\) Richtungen sind nicht sämtlich Hodgeklassen, aber **jede ihrer rationalen Hodgeklassen auf jeder speziellen glatten Faser** ist durch den vorstehenden Schluss algebraisch.

Die frühere Beschreibung, sämtliche zusätzlichen variierenden Charakterblöcke seien hinsichtlich Algebraizität noch offen, ist damit überholt. Die expliziten Flächenfamilien, Rangzertifikate und Monodromiemodule aus R13 bleiben gültige konkrete Konstruktionen. Der abstrakte Algebraizitätsschluss für alle nichtinvarianten Blöcke folgt bereits aus der genannten Primärquelle.

Offen bleibt die Algebraizität eventuell vorhandener rationaler Hodgeklassen im invarianten primitiven \(V_\psi\). Die Reduktion erzeugt keine solche Klasse und entscheidet weder die Rationalitätskurve aus R13 noch deren besondere Parameter. Sie liefert keine Lösung der allgemeinen Hodge-Vermutung.
