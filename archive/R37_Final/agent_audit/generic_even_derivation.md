# R37-C: vier symmetrische gerade notwendige Gleichungen

## Zweck und Prüfstatus

Dieser Baustein rekonstruiert die vier geraden Gleichungen, die in den späteren Oktik- und Niedriggradzertifikaten verwendet werden. Die Gleichungen selbst sind notwendig; ihr bloßes Vorliegen behauptet keine Leerheit. Der eigenständige Prüfer `verify_generic_even.py` kontrolliert ihre Herkunft aus den ursprünglichen Potenzvektoren, sämtliche Nennerdarstellungen und die tatsächlich vorgenommenen Kürzungen. Er verwendet keine Gröbner-Berechnung.

## 1. Symmetrische Parameter und Nenner

Auf dem im Hauptbeweis hergeleiteten generischen Zweig setze

\[
S=d+h,\quad p=dh,\quad D=S^2-2p,\quad K=p^2+3D+1,
\quad A=K-4D=(p+1)^2-S^2.
\]

Dann sind

\[
k=\frac{4D}{K},\qquad B=2(1-k)=\frac{2A}{K},
\qquad C(t)=k(t^2+1)-2t.
\]

Die Größen \(K,D,S,A\) sind auf diesem generischen Zweig nach den gesonderten Fallunterscheidungen nicht null. **Für \(p=dh\) wird keine Nichtnullbedingung angenommen.**

Schreibe

\[
Z_N=-\bigl((16D^2-5K^2)SD+64DK(S^2-p+1)
                  -(288D^2+6K^2)S\bigr),
\]
\[
Z_D=64A^2SD,\qquad Z=KZ_N,
\qquad M=(8K-24D)Z_N+8Z_D.
\]

Die im Hauptbeweis konstruierte Kernquartik nach Division durch \(Q\) hat die quadratische Gestalt

\[
R(U,V)=zU^2+mUV+(z+1)V^2,
\qquad z=\frac{Z_N}{Z_D},\quad m=\frac{M}{KZ_D}.
\]

Weil ihr Produktfaktor \((U+aV)(U+\beta V)\) lautet, gilt

\[
\beta=\frac{m}{z}-a=\frac{M-aZ}{Z},\qquad
Q_a=Za^2-Ma+Z+KZ_D=0.
\]

Das Minuszeichen beim mittleren Term von \(Q_a\) ist wesentlich: Die Nullstellen von \(R(t,1)\) sind \(-a,-\beta\), nicht \(a,\beta\). Auf dem betrachteten generischen Zweig ist \(z\ne0\), also auch \(Z_N,Z\ne0\).

## 2. Der symmetrische gerade Vektor

Sei \(E_t\) der gerade Anteil von \((x^2+cxy+ty^2)^5\), als binäre Quintik in \(U=x^2,V=y^2\), mit \(c^2=C(t)\). Seine sechs Koeffizienten sind

\[
\begin{aligned}
e_0(t)&=1,\\
e_1(t)&=5t+10C(t),\\
e_2(t)&=10t^2+30tC(t)+5C(t)^2,\\
e_3(t)&=t e_2(t),\\
e_4(t)&=t^3e_1(t),\\
e_5(t)&=t^5.
\end{aligned}
\]

Die reine ungerade Relation bestimmt, mit \(r=e/c\), den relativen Koeffizienten der beiden letzten Formen als

\[
-\,r\frac{h^4-1}{d^4-1},\qquad
r=\frac{h-\beta}{\beta-d}.
\]

Multipliziert man den entsprechenden geraden Vektor mit dem auf diesem Zweig nichtnulligen Faktor \((\beta-d)(d^4-1)\), entsteht

\[
F_{\rm sym}=(\beta-d)(d^4-1)E_h
             +(\beta-h)(h^4-1)E_d.
\]

Dieser Ausdruck ist unter \(d\leftrightarrow h\) symmetrisch. Er muss im Spann von

\[
G_a=(U+aV)^5,\qquad E_1(B)
\]

liegen.

## 3. Rekonstruktion durch Potenzsummen

Definiere \(P_n=d^n+h^n\) durch

\[
P_0=2,\quad P_1=S,\quad P_n=SP_{n-1}-pP_{n-2}.
\]

Für alle nichtnegativen \(m,n\) gilt

\[
d^m h^n+h^m d^n=p^{\min(m,n)}P_{|m-n|}.
\]

Setze \(\widetilde e_j(t)=K^2e_j(t)\in\mathbb Q[S,p,t]\) und schreibe \(\widetilde e_j(t)=\sum_\ell c_{j\ell}t^\ell\). Dann sind

\[
\mathcal A_j=\sum_\ell c_{j\ell}
 \bigl(p^{\min(4,\ell)}P_{|4-\ell|}-P_\ell\bigr),
\]
\[
\mathcal B_j=\sum_\ell c_{j\ell}
 \bigl(p^{\min(5,\ell)}P_{|5-\ell|}
       -p^{\min(1,\ell)}P_{|1-\ell|}\bigr).
\]

Damit besitzt der symmetrische Vektor \(K^2 ZF_{\rm sym}\) die polynomialen Koeffizienten

\[
\overline F_j=(M-aZ)\mathcal A_j-Z\mathcal B_j.
\]

Diese sechs Polynome sind vollständig in `generic_even_system.json` gespeichert. Der unabhängige Prüfer bestätigt die Potenzsummenidentitäten zunächst mit freien \(d,h,k\), also vor jeder rationalen Parametersubstitution, und kontrolliert danach die Nennerbeseitigung.

## 4. Die vier gekreuzt multiplizierten Gleichungen

Schreibe

\[
L=K+4A=5K-16D,\qquad J=aK-L.
\]

Der erste gerade Potenzvektor hat Koeffizienten \(G_{a,j}=\binom5j a^j\). Der zweite hat nach Multiplikation mit \(K^2\) die Koeffizienten

\[
\overline E=(K^2,5KL,10K^2+60AK+20A^2,
                    10K^2+60AK+20A^2,5KL,K^2).
\]

Definiere

\[
\mathcal U=K\overline F_1-5L\overline F_0,
\qquad \mathcal V=5a\overline F_0-\overline F_1.
\]

Aus der Zugehörigkeit von \(\overline F\) zum Spann von \(G_a,E_1(B)\) folgen für \(j=2,3,4,5\) die vier notwendigen Gleichungen

\[
R_j=5JK\overline F_j
    -K\mathcal U\binom5j a^j
    -\mathcal V\overline E_j=0.
\]

Die Zeilen \(j=0,1\) verschwinden identisch. **Diese Notwendigkeit gilt auch bei \(J=0\)**: Ist \(\overline F=uG_a+vE_1(B)\), dann gelten die polynomialen Identitäten

\[
\mathcal U=5Ju,\qquad K\mathcal V=5Jv,
\]

und damit \(R_j=0\), ohne durch \(J\) zu dividieren.

Nur für die Umkehrung und die eindeutige Rekonstruktion von \(u,v\) ist \(J\ne0\) erforderlich. Der spätere Ausschluss durch Einheitszertifikate braucht ausschließlich die notwendige Richtung.

## 5. Tatsächlich gekürzte Faktoren und Verwendung

Aus den vier \(R_j\) wurden ausschließlich folgende Faktoren entfernt:

| Zeile \(j\) | Entfernter Faktor | Grad der verbleibenden Gleichung | Monome |
|---|---:|---:|---:|
| 2 | \(50K\) | 22 | 838 |
| 3 | \(50K\) | 23 | 1053 |
| 4 | \(25K^2\) | 22 | 860 |
| 5 | \(5K^3\) | 21 | 681 |

Die Nichtnullbedingung \(K\ne0\) ist im generischen Zweig bewiesen. Weder \(p\) noch \(J\), ein Relationskoeffizient oder eine zusätzliche Koordinate wurden gekürzt. Die Oktikzertifikate verwenden bereits die erste dieser Gleichungen zusammen mit \(Q_a\). Die Niedriggradzertifikate verwenden die gespeicherte Folge, bis die jeweilige Einheitsidentität erreicht ist.

Der Koeffizient vor \(E_1(B)\) ist proportional zu \(\rho_1+\rho_2\). Diese Summe darf trotz \(\rho_1,\rho_2\ne0\) null sein. Eine Nichtnullbedingung dafür wird weder vorausgesetzt noch zur Kürzung benutzt. Insbesondere darf bei \(J=0\) auch aus einem vollen ursprünglichen Relationskoeffizienten keine Nichtnullbedingung für \(\mathcal U\) abgeleitet werden.

- `generic_even_prepare.py` und `generic_even_system.json`: exakte Konstruktion und vollständig gespeicherte Gleichungen;
- `verify_generic_even.py`, `verify_generic_even.log`, `generic_even_verification.json`: unabhängige Rekonstruktion und Prüfung;
- `generic_even_scope_audit.md`: Audit der Erweiterung auf den verschwindenden geraden Pivot.

Die späteren Dateien zu linearen Resten, bivariaten Minoren und endlichen-Körper-Diagnostik sind Erkundungsartefakte und werden für den abgeschlossenen Ausschluss nicht benötigt.
