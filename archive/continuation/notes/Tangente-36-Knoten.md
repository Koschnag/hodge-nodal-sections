# Tangentiale Hyperebenen und ein Schnitt mit 36 Knoten

6. Dezember 2026. **Auch auf einem echten tangentialen Hyperplanenschnitt der Dwork-Sextik konnte die gesuchte Klasse ausgeschlossen werden.** Für
\[
 a+b+\tfrac23\sqrt{-3}\,c=0,\qquad (a,b,c)=(x_0,x_1,x_2),
\]
hat der Schnitt genau 36 gewöhnliche Doppelpunkte. Jede algebraische Fläche auf diesem singulären Schnitt hat nach Projektion auf \(G\)-invariantes primitives \(H^4(X_{10},\mathbf Q)\) die Klasse null. Der Beweis gilt allgemeiner bei einem oder zwei unten präzisierten Kontakten. Die vier beteiligten ebenen Kurven

## Die zweite Ableitung

Schreibe \(B=abc,\ w=def\) für die drei verbleibenden Koordinaten \(y=(d,e,f)\). Am torischen kritischen Punkt ist \(h=d^6=e^6=f^6=10Bw/6\ne0\). Für die Hesse-Matrix muss die ursprüngliche Gleichung \(S+\sum y_i^6-10Bw\) differenziert werden. In den drei Logarithmen der \(y_i\) ist der Block
\[
 36h I_3-6h J_3 ,
\]
wobei jeder Eintrag von \(J_3\) gleich 1 ist. Der erste Summand entsteht aus den drei sechsten Potenzen. Der zweite kommt vom Produkt. Die Eigenwerte sind \(36h,36h,18h\); alle drei sind ungleich null. Die Vorrechnung hatte stattdessen die am kritischen Punkt gültige Hilfsgröße \(h\) differenziert und daraus einen singulären Block abgeleitet. Die vollständige  und die Korrektur stehen in der ursprünglichen Rechnung.

Daher lassen sich die drei kritischen Gleichungen der freien Variablen lokal analytisch auflösen. Auf diesem kritischen Ast ist \(w=(5/3)\zeta B,\ \zeta^3=1\), und der kritische Wert ist genau \(C_\zeta|_L=(S-(25/3)\zeta B^2)|_L\). Nach dem holomorphen Morse-Lemma mit Parameter spalten drei unabhängige Quadrate ab. Ein Berührpunkt der Ordnung genau zwei zwischen der Geraden und \(C_\zeta\) ergibt daher bei jeder seiner 36 Hebungen einen gewöhnlichen Doppelpunkt.

## Explizite Tangente

Der Punkt \((1,1,\sqrt{-3})\) liegt auf \(C_1\); seine Tangente ist die im Titel angegebene Gerade. Mit \(a=t,\ b=1\) lauten die binären Polynome bis auf Skalierung
\[
 S_0=64(t^6+1)-27(t+1)^6,\qquad F_z=S_0+400z\,t^2(t+1)^2 .
\]
Für \(z=1\) erhält man
\[
 F_1=(t-1)^2(37t^4-88t^3-218t^2-88t+37),\qquad \gcd(F_1,F_1')=t-1.
\]
Ferner ist \(\gcd(S_0,S_0')=1\) und \(\gcd(\mathrm{Res}_t(F_z,F_z'),z^2+z+1)=1\). Der Leitkoeffizient 37 schließt eine übersehene Nullstelle bei \(b=0\) aus. Es gibt also genau einen einfachen Berührpunkt im Torus, und keine Berührung an der Fermatkurve.

Die ausgeführte PARI-Rechnung lautet

~~~gp
S=64*(x^6+1)-27*(x+1)^6; F=S+400*z*x^2*(x+1)^2;
R=polresultant(F,deriv(F,x),x);
print(factor(R));
print([gcd(S,deriv(S,x)),factor(subst(F,z,1)),
       gcd(subst(F,z,1),deriv(subst(F,z,1),x)),
       gcd(R,z^2+z+1),polcoef(F,6)]);
~~~

Die Faktoren des Resultanten sind bis auf eine Konstante \(z-1\) mit Exponent 1 und \(4625z^3+8460z^2-10800z-4833\) mit Exponent 2.

## Wann die 36 oder 72 Knoten keine invariante Flächenklasse beitragen

Sei \(L\) eine Gerade mit genau einem oder zwei verschiedenen Torus-Berührpunkten an den zusammen betrachteten drei Kurven \(C_\zeta\), jeweils mit Berührordnung zwei. Alle übrigen Schnitte seien transversal, einschließlich des Schnitts mit der Fermatkurve. Jeder Berührpunkt trägt einen freien Orbit von 36 Knoten für \(K=\{\operatorname{diag}(1,1,1,\xi_1,\xi_2,\xi_3):\prod\xi_i=1,\ \xi_i^6=1\}\subset G\). Bei \(s\) Berührpunkten hat der \(K\)-invariante Teil der direkten Summe der lokalen verschwindenden \(H^3\) deshalb Dimension \(s\).

Wähle eine Linearform \(U(a,b,c)\), die an allen Berührpunkten von null verschieden ist. Die Glättung \(F-\tau U^6\) ist \(K\)-invariant. Der Gesamtraum ist an jedem Knoten glatt, und für hinreichend kleine \(\tau\ne0\) sind die Fasern glatt. Auf der glatten Faser betrachten wir die \(K\)-invarianten holomorphen Formen \(\omega_\ell=\operatorname{Res}(\ell\Omega/(F-\tau U^6))\) mit linearem \(\ell(a,b,c)\).

Im Chart \(U=1\) und in holomorphen Morsekoordinaten ist die lokale Funktion die Summe vierer Quadrate. Die Integration auf der reellen Standardsphäre \(\sum z_i^2=\tau>0\) in diesen lokalen Koordinaten ergibt als führenden Term der lokalen Periode \(c_i\,(\ell/U)(x_i)\,\tau\), \(c_i\ne0\), mit Fehler \(O(\tau^{3/2})\). Das folgt durch die Skalierung \(z=\sqrt{\tau}\,z'\). Der konstanten Zählerdichte entspricht ein von null verschiedenes Vielfaches des Volumens der Einheitssphäre, der Koordinatenwechsel hat nichtverschwindende Jacobi-Determinante. Lineare Formen auf der Projektivgeraden erlauben unabhängige Werte an bis zu zwei verschiedenen Punkten. Die Matrix dieser Perioden hat daher für kleine \(\tau>0\) Rang \(s\).

Die Spezialisierungsfolge ist damit auf den invarianten lokalen Raum surjektiv. Wie im Beweis zu den 216 Knoten ist \(H^4(Y,\mathbf C)^K\) eindimensional, ebenso \(H_4(Y,\mathbf Q)^K\). Die Hyperplaneschnittfläche erzeugt diesen Raum und geht beim Vorschieben in \(h^2\) über. Das beweist die behauptete Verschwindung für die genannten tangentialen Schnitte. Spezialisierungsargument im Detail · [Maxim, Păunescu und Tibăr](https://www.numdam.org/item/10.5802/aif.3486.pdf)

Offen sind unter anderem höhere Berührordnung, mindestens drei Kontakte, Tangenz an der Fermatkurve und anders getragene Zyklen. Die lokale Periodenrechnung mit linearen Zählern hat auf der Projektivgeraden nur zwei unabhängige Werte. Sie erbringt für mehr Berührpunkte allein keinen entsprechenden Rangnachweis.
