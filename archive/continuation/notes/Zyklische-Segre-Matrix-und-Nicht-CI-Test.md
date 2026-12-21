# Konkreter nicht vollständiger Durchschnitt und Test für den Dwork-Parameter

6. Dezember 2026. Als konstruktiven Suchraum betrachten wir die Dreifaltigkeit \(T\) der \(2\times2\)-Minoren der Matrix
\[
 \begin{pmatrix}x_0+\alpha x_4&x_1+2x_5&x_2+3x_3\\x_3+2x_1&x_4+3x_2&x_5+\beta x_0\end{pmatrix}.
\]
Für \(\Delta=1-36\alpha\beta\ne0\) sind die sechs Einträge lineare Koordinaten und \(T\) ist ein Segre-\(\mathbf P^1\times\mathbf P^2\). Setze die Einträge gleich \((sz_0,sz_1,sz_2;tz_0,tz_1,tz_2)\). Die entstehenden bilinearen Formen \(\nu_j=\Delta x_j\) sind
\[
\begin{aligned}
 \nu_0&=(s-9\alpha t)z_0+\alpha(18s-t)z_1+3\alpha(s-12t)z_2,\\
 \nu_5&=\Delta tz_2-\beta\nu_0,\ &\nu_1&=\Delta sz_1-2\nu_5,\\
 \nu_3&=\Delta tz_0-2\nu_1,&\nu_2&=\Delta sz_2-3\nu_3,\quad
 \nu_4=\Delta tz_1-3\nu_2 .
\end{aligned}
\]
Gesucht ist eine Identität \(\sum\nu_j^6-10\prod\nu_j=Q_{2,2}R_{4,4}\). Es sind 196 Koeffizientengleichungen bei 18 Koeffizienten von \(Q\), 75 von \(R\), zwei Matrixparametern und einer Produktskalierung. \(Q\) und \(R\) lassen sich als ambientale Formen vom Grad zwei bzw. vier schreiben, da die Segre-Einbettung projektiv normal ist. Geprüft wurde die Parametrisierung einschließlich der nicht ausgearteten Faser \((\alpha,\beta)=(2,3)\). Ein solches Faktorpaar bei \(k=10\) ist in diesem Ansatz noch zu finden.

## Norm und Erstordnungsprüfung bei einem Treffer

Für \(H=\mathcal O_T(1,1)\) und einen glatten \(S=V_T(Q)\) gilt \(\deg S=6,\ K_S=-\mathcal O_T(0,1)|_S,\ K_S^2=2,\ \int c_2(S)=10\) nach Adjunktion. Auf einer glatten Sextik-Vierfaltigkeit \(X\) mit \(S\subset X\) ergeben die Normalbündelsequenz und \(c_2(X)=15H^2\)
\[
      S^2=15\deg S-\int c_2(S)+K_S^2=82,\quad [S]_{\rm prim}^2=76.
\]
Auf \(X_{10}\) würde eine positive projizierte Norm deshalb den überprüfbaren Werten \(D(S)=82080m^2,\ 1\le |m|\le29\) unter der Normbedingung in Notiz 8236 unterliegen: \(e\) ist auf primitiven \((2,2)\)-Klassen ein orthogonaler Projektor und \(6^4\,76/114=864\). Für die Residualfläche gilt \([R]=3H^2-[S]\), also \(S\cdot R=-64,\ R^2=100\). Sind \(Q=R=0\) auf \(T\) transversal und beide Flächen glatt, hat ihre gemeinsame Kurve Grad 24. Insbesondere wäre das bloße Zählen einzelner Schnittpunkte für diesen Test falsch. Schnittform und Normbedingungen

Die Hilbert–Burch-Auflösung des Segre-Ideals liefert nach Schnitt mit \(q_2\) die Betti-Folge
\[
 0\longrightarrow\mathcal O(-5)^2\longrightarrow
 \mathcal O(-3)^2\oplus\mathcal O(-4)^3\longrightarrow
 \mathcal O(-2)^4\longrightarrow\mathcal O\longrightarrow\mathcal O_S\longrightarrow0.
\]
Das Segre-Normalbündel ist \(T_{\mathbf P^1}\boxtimes T_{\mathbf P^2}\). Seine Einschränkung auf \(S\) hat 24 Schnitte und kein \(H^1\), denn der Twist um \((-2,-2)\) ist nach der Eulerfolge azyklisch. Dazu kommen 17 Schnitte von \(\mathcal O_S(2H)\). Folglich ist \(h^0(N_{S/\mathbf P^5})=41,\ h^1=0\). Bei einem Treffer prüfe in \(H^0(S,\mathcal O_S(6H))\) der Dimension \(196-75=121\), ob \(M=\prod x_i\) im Spann der restringierten \(x_j\partial_iF\) und \(r_4\) mal der quadratischen Monome liegt. Die erste Gruppe liefert alle Segre-Bewegungen, die zweite alle Bewegungen innerhalb von \(T\). Liegt \(M\) außerhalb, ist eine eingebettete Deformation des konkreten \(S\) in Richtung des Dwork-Parameters bereits erster Ordnung verhindert. Der Test entscheidet die Projektornorm für sich allein nicht.

Die vorgeschlagene Verknüpfung eines lokalen vollständigen Durchschnitts mit einer globalen Residuenformel bleibt für diesen nicht vollständigen Durchschnitt offen. Sie erfordert das Verkleben der lokalen Klassen oder eine globale Schnittrechnung. Die bereits bewiesene Determinantenformel verwendet eine andere Voraussetzung. Formel für vollständige Durchschnitte
