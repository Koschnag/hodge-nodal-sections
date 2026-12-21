# R37-B: Ausschluss von \(h=-d\) auf \(T_d=T_h=0\)

## Ergebnis

Im vorbereiteten offenen Chart der gerad-fixierten Sechsparameterfamilie ist der gesamte Zweig

\[
h=-d,\qquad T_d=T_h=0,
\]

unter den bisherigen Annahmen ausgeschlossen. Hier

\[
T_d=B(d^2+1)+2C-2(d-1)^2,\quad
T_h=B(h^2+1)+2E-2(h-1)^2,
\]

mit \(B=b^2,C=c^2,E=e^2\). Der Beweis verwendet die reine Relation mit vollem Träger, die Produktbedingung, die Zehnnullstellenbedingung für den Rand \(d=h=0\) sowie die Unabhängigkeit der ersten zwei ungeraden Potenzvektoren. Er benötigt den Symmetriesatz R34 nicht.

## 1. Vollständige Zerlegung dieses Zweiges

Setze \(k=1-B/2\). Die Gleichungen \(T_d=T_h=0\) lauten

\[
C=k(d^2+1)-2d,\qquad E=k(h^2+1)-2h.
\]

Bereits aus der ungeraden reinen Relation folgt \(e\ne0\): Wäre \(e=0\), so ergäbe sie eine Abhängigkeit von \(H_1(B)\) und \(H_d(C)\) mit dem nichtnulligen Koeffizienten \(c\rho_3\); deren Unabhängigkeit folgt aus \(q\ne0\). Diese Beobachtung rechtfertigt die nachfolgende Auflösung nach dem vierten ungeraden Vektor.

Für \(h=-d\) haben die normierten ungeraden Quartiken

\[
H_j(p)=(U+jV)^4+2p(U+jV)^2UV+\frac{p^2}{5}U^2V^2
\]

bei \((j,p)=(d,C)\) und \((-d,E)\) dieselben ersten beiden Koeffizienten. Aus der reinen Relation gehört \(H_{-d}(E)\) zum Spann von \(H_1(B),H_d(C)\). Die beiden Letzteren sind wegen

\[
q=B-C-2d+2\ne0
\]

unabhängig. Daher müssen \(H_{-d}(E)=H_d(C)\) gelten. Ihr einziger möglicherweise nichtverschwindender Differenzkoeffizient ist

\[
[U^2V^2]\bigl(H_{-d}(E)-H_d(C)\bigr)
=-\frac{32}{5}kd(d^2+1).
\]

Folglich gilt \(kd(d^2+1)=0\). Für \(d=0\) wäre auch \(h=0\); dann hätten \(g_3,g_4\) die gemeinsame Nullstelle \(x=0\), entgegen zehn verschiedenen Nullstellen. Somit bleiben genau

\[
k=0\quad(B=2),\qquad\text{oder}\qquad d^2=-1.
\]

In beiden Fällen ist

\[
C=-2d,\quad E=2d,\quad c,e\ne0.
\]

Definiere \(r=e/c\). Dann \(r^2=-1\), und für \(t=rd\) gilt \(d=-rt\). Insbesondere ist \(1-r\ne0\) und \(1+r\ne0\).

## 2. Gemeinsame reduzierte Relationen

Jetzt sind die beiden nichttrivialen ungeraden Quartiken identisch:

\[
H_d(-2d)=H_{-d}(2d)
=U^4-\frac65d^2U^2V^2+d^4V^4.
\]

Aus der reinen Relation \(\sum\rho_i g_i^5=0\), normiert durch \(\rho_4=1\), folgen

\[
\rho_1=\rho_2,\qquad \rho_3=-r.
\]

Der Grund ist die Unabhängigkeit von \(H_1(B)\) und \(H_d(-2d)\), deren zweiter Koeffizientenunterschied \(2(B+2)=2q\ne0\) ist.

Die geraden Potenzanteile erfüllen

\[
E_{-d}(2d)-rE_d(-2d)=(1-r)F_t,
\]

wobei die Koeffizienten von \(F_t\) in \(U^5,U^4V,\ldots,V^5\) gleich

\[
(1,\ 15t,\ 30t^2,\ -30t^3,\ -15t^4,\ -t^5)
\]

sind. Mit

\[
u=\frac{\rho_0}{1-r},\qquad v=\frac{2\rho_1}{1-r}
\]

lautet die reine gerade Relation

\[
u(U+aV)^5+vE_1(B)+F_t=0.\tag{R}
\]

Insbesondere sind \(u,v\ne0\) unter vollem Träger.

Der ungerade Produktanteil, dividiert durch \(w=xy\), ist

\[
c(1+r)(U+aV)(U+tV)Q,
\qquad Q=U^2+(2-B)UV+V^2.
\]

Daher muss die Quartik

\[
K=(U+aV)(U+tV)Q
\]

im Spann von \(H_1(B),H_d(-2d)\) liegen.

## 3. Fall \(d^2=-1\): nur Endkoeffizienten nötig

Nun sind \(d^4=t^2=1\). Beide normierten ungeraden Potenzvektoren haben ersten und letzten Koeffizienten eins. Da \(K\) ersten Koeffizienten eins und letzten Koeffizienten \(at\) hat, folgt

\[
at=1,\qquad a=t\in\{1,-1\}.
\]

Die erste und letzte Gleichung von (R) sind

\[
u+v+1=0,\qquad ua^5+v-t^5=0.
\]

Für \(a=t=1\) widersprechen sie sich um die nichtnullige Konstante zwei. Für \(a=t=-1\) folgt \(u=0\), entgegen \(\rho_0\ne0\). Damit ist dieser gesamte komplexe Zweig ausgeschlossen; die beiden Quadratwurzeln von \(-1\) werden vollständig erfasst.

## 4. Fall \(B=2\): kleines Einheitszertifikat

Hier ist \(Q=U^2+V^2\), und der gerade Potenzvektor \(E_1(2)\) besitzt die Koeffizienten

\[
(1,25,90,90,25,1).
\]

Die ersten beiden Gleichungen von (R) ergeben ohne Division

\[
(a-5)u=5-3t,\qquad (a-5)v=-(a-3t).
\]

Multipliziert man die weiteren vier Gleichungen von (R) mit \(a-5\), erhält man vier notwendige Polynome \(F_2,F_3,F_4,F_5\in\mathbb Q[a,t]\). Diese Notwendigkeit gilt auch bei \(a=5\); für den folgenden Ausschluss wird durch diesen Faktor nicht dividiert.

Eine explizite rationale Polynomidentität zeigt

\[
L:=a-3t\in(F_2,F_3,F_4,F_5).
\]

Die zugehörigen vier Multiplikatoren mit zusammen 49 Monomen stehen in `opposite_endpoints_pure_bezout.json` und werden direkt geprüft.

Zusätzlich liefert der ungerade Produktvergleich die notwendigen Gleichungen

\[
P_1=at^4+8at-a+t^5-8t^4-t=0,
\]
\[
P_2=3at^2+20at-37a+3t^3-24t^2-37t+20=0.
\]

Für eine kompakte Darstellung des Einheitszertifikats genügen \(F_2,P_2,L\). Setze

\[
G=t^2(3t-5),\qquad f=3t^3+9t^2-37t+5.
\]

Die folgenden Identitäten sind unmittelbar nachprüfbar:

\[
F_2+60G
=10L\bigl((5-3t)a-6t^2+15t-9\bigr),
\]
\[
P_2-4f=L(3t^2+20t-37),
\]
\[
\frac{3921t^2+12378t-46289}{4000}\,G
+\frac{-3921t^2+5920t+800}{4000}\,f=1.
\]

Somit ist eins im Ideal der sechs notwendigen Gleichungen. Dieses Ideal hat über \(\overline{\mathbb Q}\), also auch über \(\mathbb C\), keine Nullstelle. Es handelt sich um ein exaktes Zertifikat in Charakteristik null, nicht um eine Folgerung aus einer endlichen Suche oder einer Reduktion modulo einer Primzahl.

Als zusätzlicher direkter Prüfweg enthält `opposite_endpoints_unit_bezout.json` eine vollständig ausmultiplizierte Darstellung von eins durch die sechs Ausgangspolynome, mit insgesamt 92 Multiplikatormonomialen.

## 5. Reproduktion und Grenzen

`verify_opposite_endpoints.py` prüft ohne Gröbner-Berechnung:

- die Zerlegung \(kd(d^2+1)=0\) direkt anhand der Quartiken;
- die Transformation \(r^2=-1,d=-rt\) und den geraden Vektor \(F_t\);
- die beiden komplexen Endkoeffizientenfälle;
- die Herkunft der vier geraden und zwei Produktgleichungen;
- die 49-Monom- und 92-Monom-Bézout-Identitäten;
- das kompakte euklidische Einheitszertifikat.

Ergebnis und Reichweite stehen in `opposite_endpoints_verification.json`, der vollständige kurze Lauf in `verify_opposite_endpoints.log`. `opposite_endpoints_probe.py/.json/.log` und `opposite_endpoints_certificate.py/.log` dokumentieren die Herleitung der Zertifikate.

Dieser Teilbeweis schließt den Zweig \(h=-d,T_d=T_h=0\). Er behauptet weder die Leerheit der anderen Zweige des Sechsparameteransatzes noch die Leerheit der allgemeinen Siebenparameterfamilie und verwendet keine neue Literaturbehauptung.
