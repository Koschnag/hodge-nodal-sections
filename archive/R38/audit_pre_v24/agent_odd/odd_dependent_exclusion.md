# R38: Ausschluss eines abhängigen letzten ungeraden Potenzpaares

**Datum:** 6. Dezember 2026
**Status:** bewiesenes algebraisches Teilresultat im untersuchten binären Ansatz; keine Aussage über die allgemeine Hodge-Vermutung.
**Zertifikate:** `dependent_membership.json`, `odd_dependent_certificate.py`, `odd_dependent_certificate.json`.
**Unabhängige Prüfung:** `../agent_audit/dependent_audit.md` und `../agent_audit/verify_dependent_audit.py`.

## 1. Genaue Aussage

Sei \(K\) ein Körper der Charakteristik null. Für \(a,b,c,d,e,h\in K\) seien

\[
g_0=x^2+ay^2,\quad g_1=x^2+bxy+y^2,\quad
g_2=x^2-bxy+y^2,\quad
g_3=x^2+cxy+dy^2,\quad g_4=x^2+exy+hy^2.
\]

Es gelten folgende Voraussetzungen:

1. Die fünf Formlinien \(K g_i\) sind paarweise verschieden.
2. \(ce(h-d)\ne0\).
3. Es existiert eine Relation \(\sum_{i=0}^4 r_i g_i^5=0\) mit \(r_3r_4\ne0\).
4. Das Produkt \(P=g_0g_1g_2g_3g_4\) liegt im \(K\)-linearen Spann der fünf Potenzen \(g_i^5\).

**Behauptung.** Die ungeraden Teile von \(g_3^5\) und \(g_4^5\), bezüglich \(x\mapsto -x\), sind linear unabhängig.

Es werden weder ein Pivot, der Rang der fünf Potenzen, die Eindeutigkeit der Relation, von null verschiedene \(r_0,r_1,r_2\), noch zehn verschiedene Nullstellen vorausgesetzt. Insbesondere wird keine Hodge-Aussage als Lemma verwendet.

## 2. Klassifikation eines hypothetisch abhängigen Paares

Für die ungeraden Koeffizienten in der Reihenfolge
\(x^9y,x^7y^3,x^5y^5,x^3y^7,xy^9\) gilt

\[
\operatorname{odd}(x^2+uxy+vy^2)^5=5uD(v,u^2),\qquad
D(v,Z)=\left(1,4v+2Z,6v^2+4vZ+\frac{Z^2}{5},4v^3+2v^2Z,v^4\right).
\]

Setze \(B=b^2,C=c^2,E=e^2\). Wegen \(ce\ne0\) und der ersten normierten Koordinate \(1\) bedeutet eine Abhängigkeit genau

\[
D(d,C)=D(h,E).
\]

Aus der zweiten Koordinate folgt \(T=2d+C=2h+E\). Nach Einsetzen von
\(C=T-2d,E=T-2h\) sind die Differenzen der dritten und vierten Koordinate

\[
\frac{d-h}{5}\bigl(16T-6(d+h)\bigr),\qquad
2T(d-h)(d+h).
\]

Da \(d-h\ne0\), folgen \(8T=3(d+h)\) und \(T(d+h)=0\).
Die Identität

\[
3(d+h)^2=8T(d+h)-(d+h)\bigl(8T-3(d+h)\bigr)
\]

zeigt \(d+h=0\), danach \(T=0\). Somit ist jeder mögliche Fall vollständig klassifiziert:

\[
h=-d,\qquad C=-2d,\qquad E=2d,\qquad d\ne0.
\]

Setze \(q=e/c\) und \(k=qd\). Dann \(q^2=-1\), \(k\ne0\), und \(1+q\ne0\);
explizit sind \(q^{-1}=-q\) und \((1+q)^{-1}=(1-q)/2\).
Die gemeinsame normierte ungerade Form ist

\[
D(d,-2d)=\left(1,0,-\frac65d^2,0,d^4\right).
\]

## 3. Unabhängigkeit vom ersten ungeraden Vektor, einschließlich \(B=-2\)

Paarweise verschiedene Formlinien implizieren \(b\ne0\), also \(B\ne0\).
Wären \(D(1,B)\) und \(D(d,-2d)\) abhängig, wären sie wegen ihrer ersten
Koordinate gleich. Die zweite Koordinate gäbe \(B=-2\), die dritte \(d^2=1\).

Bei \(d=1\) gilt \(C=B=-2\), also \(c=\pm b\), und \(g_3=g_1\) oder \(g_3=g_2\).
Bei \(d=-1\) gilt \(h=1,E=B=-2\), also \(e=\pm b\), und \(g_4=g_1\) oder \(g_4=g_2\).
Jeder Fall verletzt die vorausgesetzte Verschiedenheit.

Folglich sind \(D(1,B)\) und \(D(d,-2d)\) unabhängig. Insbesondere wird hier
**nicht** durch \(B+2\) dividiert; der Fall \(B=-2\) ist enthalten.

Der ungerade Teil der Potenzrelation lautet daher

\[
b(r_1-r_2)D(1,B)+c(r_3+qr_4)D(d,-2d)=0,
\]

und erzwingt \(r_1=r_2\), \(r_4=qr_3\).

## 4. Die verbleibende gerade Relation

Schreibe \(U=x^2,V=y^2\), und verwende die Koeffizientenbasis
\(U^5,U^4V,\ldots,V^5\). Es gelten exakt

\[
E_{1,B}=\tfrac12(g_1^5+g_2^5)
=(1,5+10B,10+30B+5B^2,10+30B+5B^2,5+10B,1),
\]

\[
g_3^5+qg_4^5=(1+q)F_k,\qquad
F_k=(1,15k,30k^2,-30k^3,-15k^4,-k^5).
\]

Die zweite Identität folgt durch unmittelbare Expansion unter
\(h=-d,e=qc,c^2=-2d,q^2=-1,k=qd\); sämtliche Koeffizienten werden im Verifier
unmittelbar aus den ursprünglichen Formen geprüft.

Die Relation ist folglich

\[
r_0(U+aV)^5+2r_1E_{1,B}+r_3(1+q)F_k=0.
\]

Da \(r_3(1+q)\ne0\), muss \(F_k\) im Spann der ersten beiden Vektoren liegen.
Insbesondere verschwinden sämtliche \(3\times3\)-Minoren von

\[
N=\begin{pmatrix}
1&1&1\\
5a&5+10B&15k\\
10a^2&10+30B+5B^2&30k^2\\
10a^3&10+30B+5B^2&-30k^3\\
5a^4&5+10B&-15k^4\\
a^5&1&-k^5
\end{pmatrix}.
\]

## 5. Die Produktbedingung erzeugt genau zwei notwendige Zweige

Setze \(Q=(U+V)^2-BUV\). Direkte Multiplikation gibt

\[
P_{\mathrm{odd}}
=c(1+q)xy(U+aV)(U+kV)Q,
\]
\[
P_{\mathrm{even}}=(U+aV)(U-kV)^2Q.
\]

Die ungeraden Teile aller fünf Potenzen liegen im Spann von \(D(1,B)\) und
\(D(d,-2d)\). In beiden Vektoren stimmen die zweite und vierte Koordinate
überein. Dasselbe muss daher für das Koeffiziententupel
\(W=(W_0,\ldots,W_4)\) der Quartik \((U+aV)(U+kV)Q\) gelten. Hier ist

\[
W_3-W_1=(ak-1)(2-B).
\]

Wegen \(c(1+q)\ne0\) folgt aus der Produkt-Spann-Bedingung die notwendige Alternative

\[
B=2\qquad\text{oder}\qquad ak=1.
\]

## 6. Vier explizite Minoren schließen beide Zweige aus

Die folgenden Zertifikate verwenden **genau vier** Minoren von \(N\).
Die Zeilennummern beginnen bei null; stets werden alle drei Spalten benutzt:

\[
m_{012},\qquad m_{013},\qquad m_{014},\qquad m_{023}.
\]

### Zweig \(B=2\)

Setze

\[
(G_1,G_2,G_3,G_4)
=\left(\frac{m_{012}}{50},\frac{m_{013}}{50},
\frac{m_{014}}{25},\frac{m_{023}}{300}\right)\bigg|_{B=2}.
\]

Die Datei `dependent_membership.json` enthält vier vollständige rationale
Polynome \(A_i(a,k)\), für die die explizite Polynomidentität

\[
k^2=A_1G_1+A_2G_2+A_3G_3+A_4G_4
\]

gilt. Die Multiplikatoren besitzen jeweils 17, 10, 5 und 5 Monome.
Alle \(G_i\) verschwinden aufgrund der Relation. Also wäre \(k^2=0\), im
Widerspruch zu \(k\ne0\).

### Zweig \(ak=1\)

Da \(k\ne0\), darf \(a=1/k\) eingesetzt werden. Setze

\[
(H_1,H_2,H_3,H_4)=
\left(\frac{k^2m_{012}}{25},\frac{k^3m_{013}}{25},
\frac{k^4m_{014}}{25},\frac{k^3m_{023}}{50}\right)\bigg|_{a=1/k}.
\]

Dies sind Polynome in \(B,k\). Die gleiche JSON-Datei enthält vier vollständige
rationale Polynome \(J_i(B,k)\) mit der expliziten Identität

\[
B=J_1H_1+J_2H_2+J_3H_3+J_4H_4.
\]

Die Multiplikatoren besitzen jeweils 99, 92, 26 und 78 Monome.
Es folgt \(B=0\), im Widerspruch zu \(B=b^2\ne0\).

Die Zertifikate werden durch Ausmultiplizieren über \(\mathbf Q\) verifiziert,
nicht durch einen Gröbnerbasisaufruf im Verifier. Beide notwendigen Zweige sind
widersprüchlich. Das beweist die Behauptung vollständig.

## 7. Zusätzliche Offenbedingungen auf dem bisherigen Pivot

Dieser Abschnitt gehört zur Anwendung auf den vorhandenen Ansatz; er ist
keine Erweiterung des Hauptlemmas auf alle Randfälle.

Für den bisherigen Pivot

\[
\Delta_6=500bc(a-2b^2-1)(b^2-c^2-2d+2)\ne0
\]

und eine Relation mit \(r_3\ne0\) ist \(e=0\) unmöglich. Bezeichnet \(R_j\) den
Koeffizienten von \(x^{10-j}y^j\) in \(\sum r_i g_i^5\), gilt bei \(e=0\) exakt

\[
R_3-2(b^2+2)R_1=-10c(b^2-c^2-2d+2)r_3\ne0.
\]

Damit erzwingt die volle Relation auf diesem Pivot bereits \(e\ne0\).

Nach dem getrennt bewiesenen Ausschluss von \(h=d\) und dem obigen Hauptlemma
kann zudem

\[
H=e^2-c^2+2(h-d)\ne0
\]

als weitere notwendige Offenbedingung verwendet werden. Wäre \(H=0\), hätten
\(D(d,c^2)\) und \(D(h,e^2)\) dieselben ersten zwei Koordinaten. Der Determinant
der ersten zwei Koordinaten von \(D(1,b^2),D(d,c^2)\) ist

\[
-2(b^2-c^2-2d+2)\ne0.
\]

Die ersten zwei Koordinaten der ungeraden Relation würden dann \(r_1-r_2=0\)
und \(cr_3+er_4=0\) erzwingen. In der vollständigen ungeraden Relation wäre
damit \(D(d,c^2)=D(h,e^2)\), entgegen dem Hauptlemma. Ebenfalls notwendig ist
\(r_1-r_2\ne0\), da andernfalls unmittelbar eine Abhängigkeit der letzten beiden
ungeraden Vektoren entstünde.

## 8. Tatsächlich ausgeführte Prüfungen und Quellenstatus

- Die Formeln für sämtliche ungeraden Potenzkoeffizienten wurden aus den
  ursprünglichen fünf quadratischen Formen exakt rekonstruiert.
- Klassifikation, Kollisionsfälle einschließlich \(B=-2\), alle verwendeten
  rationalen Divisionen, die gerade \(F_k\)-Kombination und beide
  Produktfaktorisierungen wurden symbolisch geprüft.
- Der kleine Generator führte zwei Rechnungen in jeweils zwei Variablen aus:
  13 gespeicherte Basisvektoren und 19 bearbeitete Paare für \(B=2\);
  23 Vektoren und 60 Paare für \(ak=1\). Dies dient nur der Erzeugung der
  vollständig ausgeschriebenen Identitäten.
- Der eigenständige Verifier prüfte **92 exakte Assertions** erfolgreich und
  benötigt zur Kontrolle der Idealidentitäten keine Gröbnerbasisrechnung.
- Ein anderer Agent rekonstruierte die vier Minoren und beide Idealidentitäten
  unabhängig über \(\mathbf Q\); sein Bericht meldet 56 bestandene
  Identitätsprüfungen und keine gefundene Lücke.

Das Hauptlemma verwendet ausschließlich die hier angegebenen, direkt
nachprüfbaren Polynomidentitäten und elementare lineare Algebra. Es benötigt
keine externe Primärquelle als mathematisches Lemma. Die Einordnung des
binären Ansatzes und die Prüfung einschlägiger Primärquellen liegen im
übergeordneten R38-Forschungsbericht; das vorliegende Teilresultat beansprucht
keine bislang unbekannte Literaturpriorität.

## 9. Reichweite und genau nächster Test

**Überprüft:** Das hypothetisch abhängige letzte ungerade Potenzpaar ist unter
den Voraussetzungen aus Abschnitt 1 ausgeschlossen. Die beiden ausdrücklich
angegebenen Algebraidentitäten sind gespeichert und durch unabhängige
Rechnung kontrolliert.

**Hier nicht entschieden:** der allgemeine Fall mit unabhängigen letzten
ungeraden Vektoren; die Fälle \(c=0\) oder \(e=0\) außerhalb des bisherigen
Pivots; die allgemeine rationale Hodge-Vermutung.

**Nächster Test:** Das bestehende 14-Gleichungen-System auf dem verbleibenden
offenen Teil mit
\(e(h-d)(e^2-c^2+2h-2d)\ne0\) prüfen. Zunächst die volle ungerade Relation nach
dem Verhältnis \(r_1-r_2:r_3:r_4\) mit den ersten zwei Koordinaten lösen, die
übrigen drei ungeraden Koordinaten exakt substituieren und die so entstehenden
notwendigen Parameterrelationen mit dem ungeraden Produktvektor vergleichen.
Dabei den neu bewiesenen offenen Faktor \(H\) und den bisherigen Pivot als
zulässige Nenner ausdrücklich protokollieren. Kein Schluss aus einer bloßen
endlichen oder numerischen Suche.
