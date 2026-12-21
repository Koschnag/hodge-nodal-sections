# R37: unabhängiger Sekantenbeweis für den Ast e = −c

**Datum:** 2026-12-05.
**Status:** überprüftes algebraisches Teillemma; kein Hodge-Lösungskandidat.
**Prüfbereich:** Charakteristik null. Der Beweis benötigt keine Rangminor-Bedingung und insbesondere nicht Δ₆ ≠ 0.

## Präzise Aussage

Es seien

\[
\begin{aligned}
g_0&=x^2+ay^2,&g_1&=x^2+bxy+y^2,&g_2&=x^2-bxy+y^2,\\
g_3&=x^2+cxy+dy^2,&g_4&=x^2-cxy+hy^2
\end{aligned}
\]

über einem Körper der Charakteristik null gegeben. Es gelte
\(abc(h-d)\ne0\). Angenommen, es existieren Koeffizienten \(r_i\) mit

\[
\sum_{i=0}^4r_i g_i^5=0,\qquad r_3r_4\ne0,
\qquad P:=\prod_{i=0}^4g_i\in\operatorname{span}(g_0^5,\ldots,g_4^5).
\]

Dann ist mindestens eine der Formen \(g_3,g_4\) gleich \(g_1\) oder \(g_2\). Insbesondere existiert unter diesen Voraussetzungen keine Konfiguration mit zehn verschiedenen projektiven Wurzeln.

Die Behauptung setzt weder Rang vier der fünften Potenzen noch die Eindeutigkeit der Relation voraus. Die ursprünglichen Voraussetzungen einer eindeutigen Relation mit fünf von null verschiedenen Koeffizienten implizieren die hier verwendete schwächere Voraussetzung.

## 1. Ungerade Koeffizienten und die Sekante

Für eine homogene Form vom Grad zehn betrachten wir nur die Koeffizienten von
\(x^9y,x^7y^3,x^5y^5,x^3y^7,xy^9\). Die ungerade Komponente von
\((x^2+u xy+v y^2)^5\), dividiert durch \(5u\), hat den Koeffizientenvektor

\[
D(v,Z)=\left(1,\ 4v+2Z,\ 6v^2+4vZ+Z^2/5,\ 4v^3+2v^2Z,\ v^4\right),
\quad Z=u^2.
\]

Setze \(B=b^2,C=c^2,s=d+h,p=dh\). Die ungerade Komponente der Potenzrelation lautet

\[
b(r_1-r_2)D(1,B)+c r_3D(d,C)-c r_4D(h,C)=0.
\]

Die Vektoren \(D(d,C),D(h,C)\) sind unabhängig: Beide beginnen mit 1, und ihre zweiten Einträge unterscheiden sich um \(4(h-d)\ne0\). Folglich kann \(r_1-r_2\) nicht null sein; andernfalls wären \(r_3=r_4=0\). Somit liegt
\(D(1,B)\) im Spann dieser beiden Vektoren.

Ihr dividierter Differenzenvektor ist

\[
V=\frac{D(h,C)-D(d,C)}{h-d}
=\left(0,4,4C+6s,2Cs+4(s^2-p),s(s^2-2p)\right).
\]

Mit \(t=(B-C+2)/2\) folgt aus den ersten beiden Koordinaten

\[
D(1,B)=D(d,C)+(t-d)V.
\]

Die drei verbleibenden Koordinaten dieser Gleichung sind die unten verwendeten Potenzbedingungen.

## 2. Produktbedingungen ohne Rangminor

Direktes Ausmultiplizieren ergibt

\[
P_{\rm odd}=c(h-d)xy^3(x^2+ay^2)
\bigl((x^2+y^2)^2-Bx^2y^2\bigr).
\]

Der zugehörige Koeffizientenvektor, dividiert durch \(c(h-d)\), lautet

\[
W=(0,1,a+2-B,1+a(2-B),a).
\]

Weil \(P\) im Potenzspann liegt, liegt \(W\) im Spann von \(D(d,C),D(h,C)\). Die erste Koordinate null erzwingt ein Vielfaches von \(V\); die zweite Koordinate bestimmt es eindeutig als \(V/4\). Daher

\[
a+2-B=C+\frac32s,\qquad
1+a(2-B)=s^2-p+\frac12Cs,\qquad
4a=s(s^2-2p). \tag{1}
\]

Hier wurde weder \(\Delta_6\) noch irgendein anderer Potenzminor dividiert. Da \(a\ne0\), folgt aus der letzten Gleichung \(s\ne0\).

## 3. Kleines exaktes Eliminationszertifikat

Ersetze

\[
B=C+2t-2,\qquad a=2C+\frac32s+2t-4,
\qquad p=s^2+\frac12Cs-1-a(2-B). \tag{2}
\]

Nach diesen Ersetzungen seien die folgenden vier Polynome in \(\mathbb Q[C,t,s]\) mit \(F_0,\ldots,F_3\) bezeichnet:

\[
\begin{aligned}
F_0&=4a-s(s^2-2p),\\
F_1&=\bigl(B^2+20B+30-C^2+30p-5(6s+4C)t\bigr)/2,\\
F_2&=\bigl(2B+4+(4s+2C)p-[4(s^2-p)+2Cs]t\bigr)/2,\\
F_3&=1+p(s^2-p)-s(s^2-2p)t.
\end{aligned}
\]

Die erste Gleichung stammt aus (1), die letzten drei aus der Sekantenbedingung. Alle vier Polynome müssen verschwinden.

Die folgenden fünf Polynome gehören zu \((F_0,F_1,F_2,F_3)\):

\[
\begin{aligned}
K_0&=s(s-2)(t-1),\\
K_1&=-24C+3s^3-6s^2-4st-8s-24t+48,\\
K_2&=30C^2+30Cs-90C+15s^2-23st-37s+6t+54,\\
K_3&=(t-1)(10C+11s-22),\\
K_4&=(t-1)(3s-5t-1).
\end{aligned} \tag{3}
\]

**Exakte Nachweise:** `odd_membership.json` enthält für jedes \(j\) vier explizite rationale Polynome \(U_{ji}\) mit
\(K_j=\sum_{i=0}^3U_{ji}F_i\). Jeder Summand hat Gesamtgrad höchstens sieben. Das Prüfskript verifiziert diese fünf Identitäten durch vollständiges Ausmultiplizieren über \(\mathbb Q\). Die sehr großen, aber rein rationalen Koeffizienten werden in der JSON-Datei vollständig bereitgestellt und hier nicht abgekürzt als angeblicher Beweis verwendet. Zusätzlich berechnet das Skript die reduzierten Gröbnerbasen beider Ideale für grevlex in \((C,t,s)\) und prüft ihre Gleichheit. Für die Schlussfolgerung sind bereits die expliziten Idealmitgliedschaften ausreichend.

## 4. Vollständiger Abschluss des unsymmetrischen Astes

Es gilt \(s\ne0\). Falls \(t\ne1\), folgt aus \(K_0=0\) zunächst \(s=2\). Dann wird \(K_4=-5(t-1)^2\), ein Widerspruch. Also \(t=1\).

Aus \(K_1=0\) ergibt sich nun

\[
C=\frac{(s-2)^2(s+2)}8.
\]

Da \(C=c^2\ne0\), gilt \(s\ne2\). Nach dieser Ersetzung faktorisiert \(K_2\) exakt als

\[
K_2=\frac{15}{32}s(s-2)^3(s^2+2s+4).
\]

Damit muss \(s^2+2s+4=0\) gelten. Die Rekonstruktionsformeln reduzieren sich zu

\[
B=C=3,\qquad a=4+\frac32s,\qquad p=s-1.
\]

Da \(d+h=s\) und \(dh=p\), folgt

\[
(z-d)(z-h)=z^2-sz+s-1=(z-1)(z-s+1).
\]

Also ist mindestens eines von \(d,h\) gleich 1. Außerdem ist \(c=\pm b\), weil \(c^2=b^2=3\). Für \(d=1\) ist \(g_3\) eine der Formen \(g_1,g_2\), für \(h=1\) ist \(g_4\) eine davon. Dies beweist die behauptete Wiederholung und den Widerspruch zur Verschiedenheit aller zehn Wurzeln. □

## Reichweite und Anschluss an den Forschungsstand

**Hier vollständig überprüft:** Der Ast \(e=-c,c\ne0,h\ne d\) ist unter den Wurzel-, Relations- und Produktvoraussetzungen ausgeschlossen, auch auf \(\Delta_6=0\). Unter zehn verschiedenen Wurzeln sind \(a,b\ne0\) automatisch: Bei \(a=0\) hätte \(g_0\) eine doppelte Wurzel, bei \(b=0\) wären \(g_1=g_2\).

**Separat zuzuordnende bekannte Projektresultate:** Für \(h=d\) stabilisiert \(x\mapsto-x\) die fünf Formen mit zwei vertauschten Paaren und einer festen Form. Für \(c=0\) stabilisiert dieselbe Involution die Formen mit einem vertauschten Paar. Die früheren Ausschlusssätze für solche stabilisierten Konfigurationen können nach Kontrolle ihrer Voraussetzungen hinzugenommen werden. Sie werden in diesem unabhängigen Zertifikat nicht erneut bewiesen. Zusammen mit diesen Resultaten wäre der gesamte Ast \(e=-c\) des monischen Sechsparameteransatzes erledigt.

**Genau der nächste Test aus Sicht dieses Teillemmas:** Im verbleibenden monischen Sechsparameteransatz die vorbereiteten Potenz- und Produktgleichungen unter \(e+c\ne0\) sowie den ursprünglichen Offenbedingungen untersuchen. Der hier benutzte lineare Sekantenansatz setzt \(e=-c\) voraus und darf auf diesen Rest nicht unverändert übertragen werden.

## Tatsächlich ausgeführte Prüfungen und Grenzen

`odd_secant_certificate.py` leitet die ungeraden Potenz- und Produktkoeffizienten direkt aus den Formen ab, überprüft die dividierten Differenzen und alle Rekonstruktionsgleichungen, prüft die fünf expliziten Idealidentitäten und die kleine Gröbnerbasis, und prüft die abschließenden Faktorisierungen. Es gibt keine Gleitkommarechnung und keine endliche Punktsuche. Die Resultatdatei hält alle tatsächlich bestandenen Assertions fest.

Der Beweis benötigt keine externe Aussage zur Hodge-Vermutung, zu algebraischen Zykeln oder zu den vollständigen Gleichungssystemen des Vorgängerlaufs. Er ist eine eigenständige algebraische Eliminierung innerhalb des untersuchten Konfigurationsansatzes. Daraus folgt keine allgemeine Lösung der rationalen Hodge-Vermutung.
