# Mathe Forschung — R36-M

## Vollständiger Ausschluss der vorbereiteten Fünfparameterfamilie

**Stand: 6. Dezember 2026; Arbeitsbeginn am 5. Dezember.**

**Ergebnis.** Das in R35 vorbereitete Existenzproblem ist in Charakteristik
null geschlossen. Die gesamte unten angegebene Fünfparameterfamilie besitzt
keine Konfiguration aus paarweise nicht proportionalen Formen, die zugleich
eine reine Relation mit fünf nichtnull Koeffizienten und die geforderte
Produktzugehörigkeit erfüllt. Der Ausschluss umfasst auch die in R35
ausgenommenen Fälle \(\Delta=0\) und \(d=1\).

Der Beweis benötigt weder zehn verschiedene Nullstellen noch ausdrücklich
Potenzrang vier, Eindeutigkeit der Relation oder Formenrang drei. Er gilt
damit unter schwächeren Voraussetzungen als der ursprüngliche Suchauftrag.
Er beruht auf einer vollständigen algebraischen Fallunterscheidung und fünf
beiliegenden, direkt überprüften Polynomidentitäten über \(\mathbf Q\).

Die allgemeine Siebenparameterkonfiguration bleibt offen. Aus dem Ergebnis
folgen weder ein allgemeiner Hodge-Satz noch ein algebraischer Repräsentant
von \(v_{11}\), ein Nichtalgebraizitätsnachweis oder eine Konikexistenz.

## 1. Ausgangsstand und exakt bearbeitete Frage

- R33 hatte den Vierträgerast bereits klassifiziert.
- R34 hatte für den verbleibenden zulässigen Fünfträgerast einen trivialen
  projektiven Formenstabilisator bewiesen und das allgemeine Rangsystem
  vorbereitet.
- R35 hatte zusätzlich den Fall einer Fermat-Ebene mit Gerade ausgeschlossen.
  Der zur Konik residuale kubische Faktor muss unter den dortigen
  Voraussetzungen geometrisch irreduzibel sein.
- Als konkreten nächsten Test hatte R35 vierzehn Gleichungen für eine
  Fünfparameter-Spezialisierung vorbereitet, ohne deren Sättigung zu lösen.

Diese früheren Ergebnisse werden hier als Vorgeschichte erhalten. Der neue
Ausschluss verwendet den R34-Symmetriesatz und die geometrische
Klassifikation aus R35 nicht als Beweisschritte.

Die bearbeiteten Formen sind

\[
\begin{aligned}
f_0&=xy,\\
f_1&=x^2+bxy+y^2,&
f_2&=x^2-bxy+y^2,\\
f_3&=x^2+cxy+dy^2,&
f_4&=x^2+exy+hy^2.
\end{aligned}
\]

Gesucht waren eine reine Relation

\[
\sum_{i=0}^4 r_i f_i^5=0,\qquad r_i\ne0\quad\text{für jedes }i,
\tag{1}
\]

und gleichzeitig

\[
P:=\prod_{i=0}^4 f_i\ \in\
\operatorname{span}(f_0^5,\ldots,f_4^5).
\tag{2}
\]

Der ursprüngliche R35-Patch setzte

\[
\Delta(d-1)\ne0,\qquad
\Delta=-50b(d+2c^2-1-2b^2),
\]

zusammen mit den Rang-, Träger-, Diskriminanten- und Resultantenbedingungen
voraus. Der vorliegende Satz löst die Frage für alle fünf Parameter, sobald
die fünf Formlinien verschieden sind.

## 2. Präziser neuer Satz

**Satz R36.** Sei \(k\) ein Körper der Charakteristik null. Für die oben
angegebenen fünf Formen seien die projektiven Formlinien paarweise
verschieden. Dann können (1) und (2) nicht gleichzeitig gelten.

Die Aussage bleibt bei Erweiterung des Koeffizientenkörpers gültig.
Insbesondere umfasst sie geometrische Punkte über
\(\overline{\mathbf Q}\) und \(\mathbf C\).

Die Nichtproportionalität erzwingt bereits \(b\ne0\). Es wird im Beweis
nicht durch \(d\), \(h\), eine Diskriminante, eine Resultante oder einen
ungeprüft von null verschiedenen Pivot dividiert.

### Vollständige Fallabdeckung

| Fall | Zwingende Folgerung | Widerspruch |
|---|---|---|
| \(c=e=0\) | \(r_1=r_2\), danach \(r_0=0\) | Voller Träger |
| \(e=-c,\ c\ne0\) | \(h=d\), anschließend verschwindet der zentrale Potenzunterschied | \(r_0=0\) |
| \(c+e\ne0,\ d=h=1\) | Ein expliziter \(5\times5\)-Potenzminor ist nicht null | Potenzrang fünf |
| \(c+e\ne0,\ (d,h)\ne(1,1)\) | Nach möglichem Tausch \(d\) primitive fünfte Einheitswurzel und \(h=d^k\) | Fünf Zertifikate erzwingen \(c+e=0\) |

Die Reduktion auf diese Fälle und sämtliche Randargumente werden im
Folgenden ausgeführt.

## 3. Gemeinsame Koeffizientenrechnung

Wegen \(r_4\ne0\) darf jede Produktdarstellung entlang der reinen Relation
verschoben werden. Daher lässt sich (2) so schreiben, dass der
\(f_4^5\)-Koeffizient null ist:

\[
P=\lambda_0f_0^5+\lambda_1f_1^5+
\lambda_2f_2^5+\lambda_3f_3^5.
\tag{3}
\]

Setze

\[
T=d-1+2c^2-2b^2,\qquad \Delta=-50bT.
\]

Die Koeffizienten von \(x^{10}\), \(x^8y^2\) und \(y^{10}\) in (3)
ergeben

\[
\lambda_1+\lambda_2+\lambda_3=0,
\]
\[
c+e=5T\lambda_3,\qquad
(d^5-1)\lambda_3=0.
\tag{4}
\]

Der Vergleich der beiden Endkoeffizienten in (1) gibt außerdem

\[
(d^5-1)r_3+(h^5-1)r_4=0.
\tag{5}
\]

**Folgerung für \(c+e\ne0\):** Aus (4) folgen \(\lambda_3\ne0\),
\(T\ne0\), \(\Delta\ne0\) und \(d^5=1\). Gleichung (5) liefert wegen
\(r_4\ne0\) auch \(h^5=1\).

Damit liegt dieser Zweig automatisch im nichtsingulären Pivotbereich.
Für die globale Aussage bleibt dennoch der gesamte Zweig \(e=-c\)
einschließlich \(T=0\) zu behandeln.

## 4. Vollständiger Ausschluss von \(e=-c\)

### 4.1 Der Fall \(c=e=0\)

Hier sind \(f_3^5\) und \(f_4^5\) gerade bezüglich \(x\mapsto-x\).
Der Koeffizient von \(x^9y\) in (1) ist
\(5b(r_1-r_2)\). Also gilt \(r_1=r_2\).
Danach heben sich auch sämtliche ungeraden Beiträge von \(f_1^5,f_2^5\)
auf. Der Koeffizient von \(x^5y^5\) ist folglich \(r_0\).
Dies widerspricht \(r_0\ne0\).

### 4.2 Gerade und ungerade Teile

Schreibe

\[
U=x^2,\quad V=y^2,\quad w=xy,\quad w^2=UV.
\]

Für \(S=U+tV\) gilt

\[
(S+aw)^5=E_{t,a}+wO_{t,a},
\]
\[
E_{t,a}=S^5+10a^2S^3UV+5a^4SU^2V^2,
\]
\[
O_{t,a}=5aS^4+10a^3S^2UV+a^5U^2V^2.
\tag{6}
\]

Die gerade reine Relation lautet

\[
(r_1+r_2)E_{1,b}+r_3E_{d,c}+r_4E_{h,e}=0.
\tag{7}
\]

Wegen \(r_4\ne0\) liegt \(E_{h,e}\) im Spann der ersten beiden
Erzeuger. Der gerade Produktteil liegt somit ebenfalls darin. Direktes
Ausmultiplizieren liefert mit
\(Q=(U+V)^2-b^2UV\):

\[
P_{\mathrm{even}}
=UVQ\bigl((c+e)U+(ch+ed)V\bigr).
\tag{8}
\]

Für \(e=-c\) ist dies \(c(h-d)UV^2Q\).

### 4.3 Erzwingen von \(h=d\), auch am singulären Pivot

Es sei nun \(c\ne0\). Die ersten beiden Koeffizienten von \(E_{t,a}\)
in der Basis \(U^5,U^4V,\ldots,V^5\) sind \(1\) und \(5(t+2a^2)\).

Wenn \(T\ne0\), bilden die ersten beiden Koeffizienten eine injektive
Abbildung auf \(\operatorname{span}(E_{1,b},E_{d,c})\). Beide
Koeffizienten des Ausdrucks \(c(h-d)UV^2Q\) sind null. Aus der
Produktzugehörigkeit folgt daher, dass dieser Ausdruck identisch null
ist. Also gilt \(h=d\).

Wenn \(T=0\), werden stattdessen die ersten beiden Gleichungen aus
(7) verwendet. Subtraktion des passenden Vielfachen der ersten von der
zweiten ergibt

\[
T r_3+(h-1+2e^2-2b^2)r_4=0.
\]

Mit \(e^2=c^2\) und \(T=0\) ist dies \((h-d)r_4=0\). Wieder folgt
\(h=d\). Die Ausnahme \(\Delta=0\) ist damit ausdrücklich geschlossen.

### 4.4 Unabhängigkeit der geraden Potenzteile

Es bleiben zwei Spiegelpaare
\[
U+V\pm bw,\qquad U+dV\pm cw,
\quad bc\ne0.
\]

Die beiden geraden Teile \(E_{1,b}\) und \(E_{d,c}\) sind unabhängig.
Denn bei Abhängigkeit wären sie wegen ihrer Leitkoeffizienten eins
gleich. Setze \(q=t+2a^2\). Die Koeffizienten von \(E_{t,a}\) sind

\[
\left(
1,\ 5q,\
\frac54(q^2+10tq-3t^2),\
\frac{5t}{4}(q^2+10tq-3t^2),\
5t^3q,\ t^5
\right).
\tag{9}
\]

Die Gleichheit würde
\[
q=1+2b^2=d+2c^2,\quad d^5=1,\quad (d^3-1)q=0
\]
erzwingen. Bei \(q\ne0\) folgt aus \(d^3=d^5=1\) bereits \(d=1\).
Bei \(q=0\) ist der dritte Koeffizient von \(E_{1,b}\) gleich
\(-15/4\ne0\); der folgende Koeffizient ist bei \(E_{d,c}\) dessen
\(d\)-faches, sodass ebenfalls \(d=1\) folgt.
Dann ist \(c^2=b^2\), und zwei der ursprünglichen Formen stimmen
überein. Das widerspricht der Voraussetzung.

Aus der Unabhängigkeit folgen für die reine Relation
\(r_1+r_2=r_3+r_4=0\). Weil das Produkt jetzt ungerade ist, gelten
entsprechende Paarsummen auch für jede Produktdarstellung.

### 4.5 Das zentrale algebraische Hindernis

Setze \(B=b^2,C=c^2\) und normiere die ungeraden Teile durch
\[
H_{t,A}=5(U+tV)^4+10A(U+tV)^2UV+A^2U^2V^2.
\]
Ihre Koeffizienten sind
\[
(5,\ 20t+10A,\ 30t^2+20tA+A^2,\
20t^3+10t^2A,\ 5t^4).
\tag{10}
\]

Die reine Relation wird zu
\[
r_0U^2V^2+2r_1bH_{1,B}+2r_3cH_{d,C}=0.
\tag{11}
\]
Der Leitkoeffizient ergibt \(2r_1b+2r_3c=0\). Daher können sich
\(H_{1,B}\) und \(H_{d,C}\) nur im zentralen Koeffizienten
unterscheiden. Insbesondere
\[
g_1=C+2d-B-2=0.
\]

Der zentrale Unterschied ist
\[
K=B^2+20B+30-C^2-20dC-30d^2.
\]

Aus (11) und der Produktzugehörigkeit folgt
\[
\frac P w\in
\operatorname{span}(H_{1,B},U^2V^2),
\]
\[
\frac P w=
\bigl((U+V)^2-BUV\bigr)
\bigl((U+dV)^2-CUV\bigr).
\tag{12}
\]

Der Leitkoeffizient des Produkts ist eins, der von \(H_{1,B}\) ist fünf.
Der letzte und der zweite Koeffizient von (12) liefern daher
\[
g_3=d^2-1=0,\qquad 2d-C-3B-2=0.
\]
Zusammen mit \(g_1=0\) ist dies \(g_2=B-d+1=0\).

Die entscheidende, direkt überprüfte Polynomidentität ist
\[
\boxed{
K=-16(d-1)g_2-10g_3-g_1(2B+4+16d+g_1).
}
\tag{13}
\]

Also ist \(K=0\). Nun stimmen die beiden \(H\)-Polynome vollständig
überein, und (11) reduziert sich auf \(r_0U^2V^2=0\).
Das widerspricht \(r_0\ne0\) und beendet den gesamten Zweig \(e=-c\).

## 5. Ausschluss des verbleibenden Einheitswurzelfalls

Ab jetzt ist \(c+e\ne0\). Abschnitt 3 hat bereits
\(d^5=h^5=1\) gezeigt.

### 5.1 Der Fall \(d=h=1\)

Sei \(M\) die Koeffizientenmatrix der fünf Potenzen, mit Zeilen
\(x^{10-j}y^j\), \(j=0,\ldots,10\). Direkt gilt

\[
\det M_{\{0,1,2,3,5\},\{0,1,2,3,4\}}
=-1000b(c^2-b^2)(e^2-b^2)(e-c).
\tag{14}
\]

Alle Faktoren sind unter paarweiser Nichtproportionalität ungleich null.
Damit hat \(M\) Rang fünf und überhaupt keine reine Relation.
Der Ausdruck ist ein Vandermonde-Minor der vier Formen
\(S+aw\), \(a=b,-b,c,e\), mit \(S=x^2+y^2,w=xy\).
Beide Beschreibungen wurden exakt überprüft.

### 5.2 Reduktion auf fünf algebraische Fälle

Wenn \(d=1\) und \(h\ne1\), werden die Formen \(f_3,f_4\) vertauscht.
Die Voraussetzungen bleiben erhalten und \(c+e\) unverändert.
Man darf daher \(d\ne1\) annehmen.

Nun ist \(d\) eine primitive fünfte Einheitswurzel. Mit
\[
\Phi_5(d)=d^4+d^3+d^2+d+1
\]
gilt \(\Phi_5(d)=0\), und jede fünfte Einheitswurzel \(h\) ist genau
einer der Werte
\[
h=d^k,\qquad k=0,1,2,3,4.
\]
Diese Fallaufteilung umfasst sämtliche komplexen fünften Einheitswurzeln.
Insbesondere wird kein rationalitätsabhängiger Ausschluss komplexer
Parameter verwendet.

### 5.3 Notwendige Produktresiduen

Setze
\[
J=M_{\{0,1,2\},\{1,2,3\}},\quad
v=\operatorname{adj}(J)P_{\{0,1,2\}},\quad
\Delta=\det J=-50bT.
\]
Dabei bezeichnet \(P_j\) den entsprechenden Produktkoeffizienten.
Aus (3) folgt
\[
P_{\{0,1,2\}}=J(\lambda_1,\lambda_2,\lambda_3)^t,
\quad
v=\Delta(\lambda_1,\lambda_2,\lambda_3)^t.
\]
Deshalb sind
\[
R_j=\Delta P_j-
\bigl(M_{:,\{1,2,3\}}v\bigr)_j=0,\qquad
j\in\{3,4,6,7,8,9,10\}.
\tag{15}
\]

Die Rechnung verwendet die Identität
\(\operatorname{adj}(J)J=\Delta I\) und ist als notwendige Bedingung
auch bei \(\Delta=0\) gültig. Im hier verbleibenden Zweig wurde
\(\Delta\ne0\) ohnehin bereits aus (4) bewiesen.
Der letzte Rest ist
\[
R_{10}=10b(c+e)(d^5-1).
\]

Die sieben Produktresiduen wurden unmittelbar aus den fünf Formen
rekonstruiert und mit den in R35 vorbereiteten Ausdrücken verglichen.
Auch die sieben reinen Potenzgleichungen und alle fünf
Relationskoeffizienten des R35-Systems wurden unabhängig abgeglichen.

### 5.4 Die fünf expliziten Zertifikate

Teile jedes \(R_j\) durch \(b\) und seinen nichtnull rationalen Inhalt.
Nach Ersetzung \(b^2=B\) erhält man sieben Polynome
\(G_j\in\mathbf Q[B,c,d,e,h]\).
Für \(h=d^k\) sei \(G_{j,k}\) deren Rest modulo \(\Phi_5(d)\).

Die Dateien cyclo_k0_compact.json bis cyclo_k4_compact.json enthalten
für jedes \(k\) acht explizite Polynome \(A_{j,k}\), für welche

\[
\boxed{
c+e=\sum_{j=1}^{7}A_{j,k}G_{j,k}
     +A_{8,k}\Phi_5(d)
}
\quad\text{in }\mathbf Q[B,c,e,d].
\tag{16}
\]

Der Verifier multipliziert die angegebenen Polynome aus, addiert sie und
prüft sämtliche Koeffizienten der Differenz zu \(c+e\).
Damit ergibt sich an jeder Lösung von (15) mit \(\Phi_5(d)=0\)
die Gleichung \(c+e=0\), im Widerspruch zum verbleibenden Fall.

| \(k\) | \(h\) | Terme in den acht Multiplikatoren | Höchster Gesamtgrad |
|---:|:---|---:|---:|
| 0 | \(1\) | 108 | 7 |
| 1 | \(d\) | 88 | 6 |
| 2 | \(d^2\) | 117 | 7 |
| 3 | \(d^3\) | 117 | 7 |
| 4 | \(d^4\) | 121 | 7 |

Die fünf Zertifikate umfassen zusammen 26.968 Bytes. Zur Erzeugung wurden
lineare Kombinationen der Buchberger-Schritte im zyklotomischen Zahlkörper
mitgeführt und anschließend als rationale Polynomidentitäten ausgegeben.
Die abschließende Prüfung verwendet keine Gröbnerbasis, keinen Zahlkörper
und keine numerischen Näherungswerte.

Zusammen mit Abschnitt 4 und dem Fall \(d=h=1\) ist der Satz vollständig
bewiesen.

## 6. Bedeutung für das ursprüngliche Ideal und die Geometrie

### 6.1 Der R35-Auftrag ist geschlossen

Die vierzehn Gleichungen des ursprünglichen R35-Patches besitzen nach
Lokalisierung an den angegebenen offenen Faktoren keine geometrische
Lösung in Charakteristik null. Der Satz schließt sogar die gesamte
normalisierte Fünfparameterfamilie unter schwächeren Voraussetzungen aus.

Der Nachweis ist eine exakte Fallzerlegung mit Polynomzertifikaten.
Eine einzelne Gröbnerbasis des vollständigen saturierten
Vierzehngleichungsideals wurde nicht berechnet. Dessen Leere folgt aus
dem vorstehenden Beweis und der bereits in R35 geprüften
Rekonstruktion auf dem Patch.

### 6.2 Neue koordinatenfreie Einschränkung

Unter den ursprünglichen Bedingungen mit zehn verschiedenen Nullstellen
gilt folgende Folgerung. Wähle eine der fünf Formlinien. Es gibt genau
eine nichttriviale projektive Involution, deren Fixpunkte ihre beiden
Nullstellen sind. Diese Involution darf keine zwei der übrigen vier
Formlinien vertauschen.

Zur Begründung werden ihre Fixpunkte nach \(0,\infty\) verschoben.
Dann ist die gewählte Form proportional zu \(xy\), die Involution ist
\((x:y)\mapsto(x:-y)\), und ein vertauschtes Paar hat nach Skalierungen
die Gestalt \(x^2\pm bxy+y^2\). Disjunktheit zu den Nullstellen von
\(xy\) sichert hier die nichtnullen Anfangs- und Endkoeffizienten
aller übrigen Formen. Die beiden verbleibenden Formen sind daher
ebenfalls monisch normierbar. Der Satz R36 liefert den Widerspruch.

Variablentransformationen und unabhängige Formskalierungen erhalten
sowohl die Existenz einer vollen reinen Relation als auch die
Produktzugehörigkeit. Die Normalisierung verändert die zu beweisende
Eigenschaft deshalb nicht.

Dies verbietet bereits eine bestimmte Symmetrie eines Teils der
Formkonfiguration. R34 hatte die Erhaltung der gesamten Konfiguration
durch eine nichttriviale Symmetrie ausgeschlossen. Die beiden Aussagen
haben unterschiedliche Reichweite; die vorliegende schließt weiterhin
nicht den allgemeinen unsymmetrischen Existenzort.

## 7. Gegenprüfungen, Literatur und tatsächlicher Prüfstand

Drei parallele Teilaufgaben lieferten den Paritätsbeweis, die
zyklotomischen Zertifikate und eine unabhängige Prüfung der
Voraussetzungen und Randfälle. Im Hauptlauf wurden alle vier
abschließenden mathematischen Verifier ausgeführt:

| Prüfung | Umfang | Ergebnis |
|---|---|---|
| verify_structure.py | R35-Abgleich, Produkt- und Relationsidentitäten, Pivot und Vandermonde-Minor | PASS |
| verify_parity_reduction.py | Gerade/ungerade Teile, \(\Delta=0\), gepaarter Fall und zentrale Identität | PASS |
| verify_cyclotomic_certificates.py | Originalresiduen und fünf direkte rationale Bézout-Identitäten | PASS |
| independent_audit.py | Eigenständig rekonstruierte Endkoeffizienten und minimale Voraussetzungen | PASS |
| prepare_even_fixed_next_test.py | Nur Konstruktion und Pivotprüfung des nächsten Systems | PASS, nur vorbereitet |

Umgebung: Python 3.12.16, SymPy 1.14.0. Der gesamte abschließende Lauf steht
in validation_summary.json und den fünf Dateien unter execution_logs/.
Der portable Zertifikatsgenerator wurde zusätzlich in einem temporären
Verzeichnis ausgeführt; die neu erzeugten Identitäten stimmen nach

Ein anfänglicher struktureller Gleichheitstest für die Adjugiertenidentität
wurde in einen Test der expandierten Koeffizientendifferenz geändert.
Die Identität und der mathematische Beweis änderten sich dadurch nicht.
Zwei nicht abgeschlossene explorative Rechenansätze gehören nicht zur
Beweiskette und sind aus dem maßgeblichen Paket ausgeschlossen.

Ein wichtiger Auditpunkt war die präzise Behandlung von \(d=1\):
Hieraus folgt nur \(h^5=1\); für \(h\ne1\) ist der Tausch von
\(f_3,f_4\) erforderlich. Außerdem wurde beim nächsten System eine
zusätzliche monische Kartenannahme ausdrücklich ausgewiesen.

Die Prüfungen sind exakte Computer-Algebra zusammen mit den ausgeschriebenen
Fallargumenten. Eine formale Lean-/Coq-Verifikation oder externe
Begutachtung wird nicht behauptet. Die frühere Perioden-/Chow-Kette
wurde in dieser Runde nicht erneut geprüft. Es wurden keine
endlichen-Körper-Enumerationen oder numerischen Punktfunde als
Charakteristik-null-Beweis verwendet.

**Literaturabgleich.** Ulas untersucht in Abschnitt 3 dieselbe
Formgestalt für rationale reine Potenzrelationen. Seine
Rationalitätsbeschränkung erlaubt dort, bestimmte komplexe
Eliminationszweige auszulassen. R36 verwendet die zusätzliche
Produktbedingung und prüft die verbleibenden Einheitswurzelfälle selbst.
Der neue Beweis hängt nicht von einem zitierten Gröbnerresultat ab.
Quelle: Maciej Ulas, *Construction of diagonal quintic threefolds with
infinitely many rational points*, arXiv:2401.17369v1,
[Primärquelle, Abschnitt 3](https://arxiv.org/pdf/2401.17369).

## 8. Genau nächster Test: gerade fixierte Form

Als nächste konkrete Spezialisierung wird die gerade fixierte Form einer
partiellen Spiegelung untersucht:

\[
\begin{aligned}
g_0&=x^2+ay^2,\\
g_1&=x^2+bxy+y^2,&
g_2&=x^2-bxy+y^2,\\
g_3&=x^2+cxy+dy^2,&
g_4&=x^2+exy+hy^2.
\end{aligned}
\]

Hier sind \(a,b,c,d,e,h\) sechs Parameter. Die letzten beiden Formen
werden ausdrücklich auf den Bereich mit nichtnull \(x^2\)-Koeffizienten
beschränkt. Diese monische Kartenannahme folgt beim geraden \(g_0\)
nicht aus zehn verschiedenen Nullstellen. Solche Koeffizientenränder
bleiben gesondert offen.

Sei \(M_6\) die \(11\times5\)-Potenzmatrix und \(P_6=\prod_i g_i\).
Für die ersten vier Spalten und die Zeilen \(R=\{0,1,2,3\}\) gilt

\[
J_6=(M_6)_{R,\{0,1,2,3\}},
\]
\[
\boxed{
\Delta_6=500bc(a-2b^2-1)(b^2-c^2-2d+2).
}
\tag{17}
\]

Auf \(\Delta_6\ne0\) setze
\[
u=\operatorname{adj}(J_6)(M_6)_{R,4},
\qquad
v=\operatorname{adj}(J_6)(P_6)_R.
\]
Die sieben übrigen Zeilen \(j=4,\ldots,10\) liefern die vierzehn
Gleichungen
\[
\Delta_6(M_6)_{j,4}-(M_6)_{j,\{0,1,2,3\}}u=0,
\]
\[
\Delta_6(P_6)_j-(M_6)_{j,\{0,1,2,3\}}v=0.
\tag{18}
\]

Die reine Relation hat Koeffizienten \((-u_0,-u_1,-u_2,-u_3,\Delta_6)\).
Für den vollen Träger müssen alle fünf ungleich null sein. Die
Diskriminanten der fünf Formen und ihre zehn paarweisen homogenen
Resultanten müssen ebenfalls ungleich null sein.

Genau diese vierzehn Polynome, alle offenen Faktoren und die
Rekonstruktionsformeln stehen in next_even_fixed_system.json.
prepare_even_fixed_next_test.py erzeugt die Datei aus den Formen und
prüft die Pivotidentitäten.

**Nächste auszuführende Aufgabe:** Das Ideal (18) über \(\mathbf Q\)
an diesen offenen Faktoren saturieren und entweder ein exaktes
Leerezertifikat oder eine zulässige Lösung/Komponente in Charakteristik
null bestimmen.

Dieses System wurde in R36 ausschließlich vorbereitet. Seine Leere,
seine Nichtleere und die außerhalb dieses Patches liegenden Fälle
werden nicht behauptet. Die allgemeine R34-Aufgabe mit sieben
Formenparametern und ihren 120 Rangpatches bleibt daneben offen.
Ein möglicher späterer Existenzfund müsste anschließend die
Gewichts-, Quotienten-Chow- und Galoisabstiegsfragen durchlaufen.
