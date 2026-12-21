# R05 – geprüfter Periodenausschluss und eine geometrische rationale Bettibasis

## 1. Gegenstand und genaues Ergebnis

Wir betrachten

\[
X_\psi:\quad F_\psi=\sum_{i=0}^5x_i^6-6\psi M=0,
\qquad M=x_0x_1x_2x_3x_4x_5,
\]

über \(B=\mathbf C\setminus\mu_6\). Der effektive fasererhaltende diagonale Automorphismenverband ist

\[
G=\{(\zeta_i)\in\mu_6^6:\prod_i\zeta_i=1\}/\mu_6
\cong(\mathbf Z/6)^4.
\]

Der **primitive** invariante rationale lokale Raum
\(V_\mathbf Q=(R^4\pi_*\mathbf Q)_{\mathrm{prim}}^G\)
hat Rang fünf und Hodgezahlen \((1,1,1,1,1)\). Die zusätzliche globale Klasse \(h^2\) gehört nicht zu diesem primitiven Raum.

Sei \(0\ne\alpha\in V_{\mathbf Q,0}^{2,2}\) die rationale Fermatklasse. Für ihren eindeutigen flachen Transport auf

\[
U=\{\psi\in\mathbf C:\psi^6\notin[1,\infty)\}
\]

gilt:

> **Der einzige Hodgepunkt dieses transportierten Vektors auf \(U\) ist \(\psi=0\).**

Das schließt weder andere rationale Bettivektoren noch andere Monodromiezweige aus. Es ist kein Beweis der allgemeinen Hodge-Vermutung.

## 2. Die exakten algebraischen Grundlagen

Im Jacobi-Ring

\[
R_\psi=\mathbf C[x_0,\ldots,x_5]/(g_0,\ldots,g_5),
\qquad g_i=x_i^5-\psi\prod_{j\ne i}x_j,
\]

ist \(x_i^6=\psi M\). Ein invariantes Monom vom Grad \(6q\), \(0\le q\le4\), reduziert daher auf ein Vielfaches von \(M^q\). Exakt gilt

\[
\det\left(\frac{\partial g_i}{\partial x_j}\right)
\equiv5^6(1-\psi^6)M^4\pmod{(g_i)}.
\]

Beweis der Identität: Der Identitätsterm der Determinante ist \(5^6M^4\). Ein anderer Permutationsterm mit \(m\ge2\) nichtfixierten Indizes reduziert auf sein numerisches Vorzeichen mal \(5^{6-m}(-1)^m\psi^6M^4\). Die Summe dieser numerischen Koeffizienten ist \(-5^6\), weil die Matrix mit Diagonale fünf und sämtlichen Nebendiagonaleinträgen minus eins gleich \(6I-J\) ist und Determinante null besitzt.

Für \(\psi^6\ne1\) bilden die \(g_i\) eine reguläre Folge. Ihr Jacobi-Determinant erzeugt den nichtnull Gorenstein-Sokel vom Grad 24. Folglich \(M^4\ne0\), und damit \(M^q\ne0\) für alle \(q\le4\). Griffiths' Residuenbeschreibung ergibt

\[
V_\psi^{4-q,q}\simeq(R_{\psi,6q})^G=\mathbf C M^q.
\]

Die Higgsabbildungen in Richtung \(\partial_\psi\) sind bis auf nichtnull Faktoren Multiplikation mit \(M\). Insbesondere ist
\(V^{2,2}\to V^{1,3}\) an **jedem** endlichen glatten Parameter nichtnull, einschließlich \(\psi=0\).

Für \(\Omega_\psi=\operatorname{Res}(\Omega_{\mathbf P^5}/F_\psi)\), eine rationale flache Klasse \(v\), und \(f_v(\psi)=Q(v,\Omega_\psi)\) folgt

\[
v_\psi\text{ vom Typ }(2,2)
\quad\Longleftrightarrow\quad
f_v(\psi)=f_v'(\psi)=0.
\]

Hier wird benutzt, dass \(\Omega,\nabla\Omega\) das zweidimensionale \(F^3V\) aufspannen und eine rationale Klasse reell ist. An einem solchen Punkt einer nichtnull Klasse gilt außerdem \(f_v''\ne0\): Die zweite Ableitung hat nichtnull \((2,2)\)-Komponente, und die Paarung auf dieser Linie ist über \(M^2M^2=M^4\ne0\) nichtentartet. Jeder solche Hodgepunkt ist daher isoliert und reduziert.

## 3. Exakter Ausschluss für die Fermatklasse

Die unskalierte Periode erfüllt den bei \(\psi=0\) regulären Picard–Fuchs-Operator

\[
\partial_\psi^5 f-\psi(\psi\partial_\psi+1)^5f=0.
\]

Für \(f=\sum a_n\psi^n\) ist deshalb

\[
a_5=0,\qquad
\frac{a_{n+6}}{a_n}
=\frac{(n+1)^5}{(n+2)(n+3)(n+4)(n+5)(n+6)}.
\]

Die Fermat-Automorphie \(x_0\mapsto\zeta_6x_0\) besitzt auf den fünf invarianten Hodge-Linien die Eigenwerte \(\zeta_6,\ldots,\zeta_6^5\). Die \((2,2)\)-Linie ist genau ihre rationale \((-1)\)-Eigenlinie. Für ihre Periode erzwingt die Symmetrie ausschließlich Exponenten \(n\equiv2\pmod6\); außerdem ist \(a_2\ne0\). Damit

\[
f_\alpha(\psi)=C\psi^2\Phi(\psi^6),\qquad C\ne0,
\]

\[
\Phi(z)={}_5F_4\left(
\begin{matrix}\tfrac12,\tfrac12,\tfrac12,\tfrac12,\tfrac12\\
\tfrac23,\tfrac56,\tfrac76,\tfrac43
\end{matrix};z\right).
\]

Die Koeffizienten stimmen auch direkt mit Fermat-Reduktion überein: Der Reduktionsfaktor der Residuen mit Exponent \(6k+2\) relativ zum Exponenten zwei ist \(2(1/2)_k^6/(6k+2)!\). Zusammen mit dem Faktor \(6^{6k}\) der Periodenentwicklung ergibt dies die angegebene Hypergeometrie.

Seien unabhängig

\[
T_j\sim\operatorname{Beta}(\tfrac12,b_j-\tfrac12),
\qquad (b_j)=(\tfrac23,\tfrac56,\tfrac76,\tfrac43).
\]

Alle Parameter sind positiv; die zweiten Parameter sind \(1/6,1/3,2/3,5/6\). Wiederholte Euler-Integration liefert auf dem Hauptzweig

\[
\Phi(z)=\mathbb E\left[(1-zT_1T_2T_3T_4)^{-1/2}\right],
\qquad z\in\mathbf C\setminus[1,\infty).
\]

Jeder Integrand hat strikt positiven Realteil: Das Argument von \(1-zT\) liegt zwischen \(-\pi\) und \(\pi\), somit das Argument seiner inversen Quadratwurzel zwischen \(-\pi/2\) und \(\pi/2\). Also \(\operatorname{Re}\Phi(z)>0\). Der Bereich \(U\) ist sternförmig um null; dort ist der gewählte flache Transport eindeutig. Für \(\psi\ne0\) in \(U\) ist bereits \(f_\alpha(\psi)\ne0\), weshalb die Hodgebedingung scheitert.

## 4. Fünf echte geometrische Transporte geben eine rationale Bettibasis

Hier ist **keine willkürliche rationale Frobenius- oder Taylorbasis** zulässig. Eine Basis lässt sich dennoch aus der bekannten rationalen Fermatklasse geometrisch zertifizieren.

Auf dem Chart \(z=\psi^{-6}\) erfüllt die skalierte Periode \(\psi f_v(\psi)\) den Operator

\[
\theta^5-z\prod_{k=1}^5(\theta+k/6),\qquad\theta=z\partial_z.
\]

Levelts Satz liefert für Standardgeneratoren \(h_\infty h_1h_0=1\) simultan, bis auf **eine** komplexe Konjugation,

\[
h_\infty=A,\qquad h_0=B^{-1},\qquad h_1=C=A^{-1}B,
\]

wobei \(A=\operatorname{Comp}(X^5+X^4+X^3+X^2+X+1)\) und \(B=\operatorname{Comp}((X-1)^5)\). Wir verwenden Spalten-Companions mit Einsen unter der Diagonale. Es gilt

\[
C=\begin{pmatrix}
1&0&0&0&-6\\0&1&0&0&9\\0&0&1&0&-11\\
0&0&0&1&4\\0&0&0&0&-1
\end{pmatrix},\qquad
v=(1,0,1,0,1)^t\in\ker(A+I).
\]

Die Fermatklasse entspricht dieser eindeutig bestimmten Eigenlinie: Ihre skalierte Periode beginnt bei \(z=\infty\) mit \(Cz^{-1/2}\). Setze \(T_j=A^jCA^{-j}\). Exakte rationale Rechnung ergibt

\[
\det[v,T_0v,T_1v,T_2v,T_3v]=243\ne0.
\]

Auch fünf nichttriviale Transporte sind möglich:
\(\det[T_0v,T_1v,T_2v,T_3v,T_4v]=-7047\ne0\).

**Geometrische Schleifen:** Wähle einen hinreichend kleinen Basispunkt \(0<b<1\) im \(\psi\)-Raum und einen Standardzugang zu \(z=\infty\), der dem radialen Zugang zu \(\psi=0\) entspricht. Die Wörter

\[
w_j=h_\infty^j h_1h_\infty^{-j}\quad(j=0,\ldots,5)
\]

liegen im Deckkernel des sechsfältigen Covers \(\psi\mapsto\psi^{-6}\). Ihre Lifts sind **geschlossene** Schleifen im glatten \(\psi\)-Raum um die entsprechend angeordneten Konifoldpunkte. Transportiere \(\alpha\) zunächst von null nach \(b\), führe die jeweilige Schleife aus und kehre radial zurück. Das ergibt rationale Klassen \(\alpha_j\), weil topologische Monodromie die rationale Bettistruktur erhält.

Die Konjugation aus Levelts Satz muss nicht explizit bekannt sein: Sie bildet \(v\) auf ein nichtnull Vielfaches von \(\alpha\) ab, und erhält die bewiesene lineare Unabhängigkeit. Somit ist

\[
\alpha,\alpha_0,\alpha_1,\alpha_2,\alpha_3
\]

eine echte rationale Basis des Rang-fünf-Bettiraums. \(A\) selbst ist **keine** geschlossene Schleife um \(\psi=0\); verwendet werden seine geschlossenen Konjugatwörter. Änderungen üblicher Schleifenkonventionen ändern die simultane Konjugation oder kehren die zyklische Nummerierung um, nicht die Unabhängigkeit.

Eine alternative Wahl verwendet nur Potenzen einer einzigen geschlossenen Schleife: \(h_0^{-6}\) hebt zu einem geschlossenen \(\psi\)-Weg und hat Matrix \(B^6\). Die Klassen \(\alpha,B^6\alpha,B^{12}\alpha,B^{18}\alpha,B^{24}\alpha\) sind ebenfalls unabhängig, denn die entsprechende Companion-Determinante ist \(243\cdot6^{10}\). Auch hier bezeichnet \(B^{6j}\alpha\) einen tatsächlichen geometrischen Transport, keine frei gewählte rationale Koordinatenbasis.

## 5. Präzise R06-Frage

Setze \(\beta_0=\alpha\) und \((\beta_1,\ldots,\beta_4)=(\alpha_0,\ldots,\alpha_3)\). Transportiere diese geometrisch zertifizierte rationale Basis auf \(U\). Für \(g(\psi)=\psi^2\Phi(\psi^6)\) und die oben bei null basierten Schleifen \(\gamma_j\) seien

\[
g_0=g,\qquad
g_{j+1}=\mathcal A_{\gamma_j}g\quad(j=0,1,2,3).
\]

Dabei bedeutet \(\mathcal A_{\gamma_j}\): den analytischen Keim bei null entlang der **tatsächlichen \(\psi\)-Schleife** fortsetzen, den zurückgekehrten Keim wählen und anschließend eindeutig auf dem einfach zusammenhängenden Gebiet \(U\) fortsetzen. Die Perioden sind dann exakt \(p_i=Q(\beta_i,\Omega)=C g_i\), mit demselben nichtnull Faktor \(C\) für alle fünf. Dieser gemeinsame Faktor fällt aus den Hodgegleichungen heraus; eine unbekannte relative Vergleichsmatrix wird nicht eingeführt.

Der positive Realteil der Beta-Integraldarstellung gilt ausschließlich für \(\Phi\) auf dem genannten Saatzweig. Er wird **nicht** für die anderen analytisch fortgesetzten Perioden \(g_i\) behauptet.

**R06:** Bestimme oder schränke rigoros die Parameter \(\psi\in U\setminus\{0\}\) und projektiven rationalen Vektoren \([r_0:\cdots:r_4]\in\mathbf P^4(\mathbf Q)\) ein, für die

\[
\sum_{i=0}^4r_ip_i(\psi)=0,
\qquad
\sum_{i=0}^4r_ip_i'(\psi)=0.
\]

R05 schließt nur die Linie \([1:0:0:0:0]\) aus. Ein numerischer kleiner Wert oder eine PSLQ-Relation ist kein Nullstellen- oder Rationalitätsbeweis. Ein gefundenes Beispiel muss seine tatsächliche rationale Bettiklasse und die exakten Periodenbedingungen zertifizieren; für einen Hodge-Gegenbeweis wäre zusätzlich Nichtalgebraizität erforderlich. Die allgemeine Hodge-Vermutung bleibt offen.

## Primärquellen

- Nicholas M. Katz, *Another Look at the Dwork Family*, besonders §§3 und 8, Theorem 8.4 und Lemma 8.8: https://web.math.princeton.edu/~nmk/dworkfamilyfinal.pdf
- Ryo Negishi, *Picard–Fuchs equations of the generalized Dwork family*, Theoreme 3.1–3.2, 3.8, 3.11: https://arxiv.org/pdf/2208.01531
- F. Beukers und G. Heckman, *Monodromy for the hypergeometric function nFn−1*, Invent. Math. 95 (1989), 325–354, Proposition 3.2 und Theorem 3.5: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf
- L. Dembélé, A. Panchishkin, J. Voight und W. Zudilin, *Special hypergeometric motives and their L-functions: Asai recognition*, Beispiel 3.15 für den sextischen Picard–Fuchs-Operator: https://arxiv.org/pdf/1906.07384

Die Herleitungen und konkreten Determinanten in dieser Notiz sind eigene Überprüfungen bekannter Methoden; es wird kein Neuheitsanspruch erhoben.
