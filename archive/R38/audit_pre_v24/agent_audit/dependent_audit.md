# R38: unabhängige Gegenprüfung des Lemmas über gleiche ungerade Potenzvektoren

Datum: 2026-12-06. Status: **algebraisch überprüftes Ausschlusslemma**.
Der Prüfer wurde tatsächlich ausgeführt: 56 exakte Identitätsprüfungen, Exitcode 0.
Kein Ergebnis über die allgemeine rationale Hodge-Vermutung wird daraus behauptet.

## Aussage mit Voraussetzungen

Sei K ein Körper der Charakteristik null. Die fünf monischen quadratischen Formen

\[
g_0=x^2+ay^2,\quad g_{1,2}=x^2\pm bxy+y^2,\quad
g_3=x^2+cxy+dy^2,\quad g_4=x^2+exy+hy^2
\]

seien paarweise verschieden. Es gelte \(ce(c+e)\ne0\), \(h\ne d\),
\(\sum_{i=0}^4r_i g_i^5=0\) mit \(r_3r_4\ne0\), sowie
\(P=\prod_{i=0}^4g_i\in\operatorname{span}_K(g_0^5,\ldots,g_4^5)\).
Setze \(B=b^2,C=c^2,E=e^2\) und

\[
D(v,Z)=(1,4v+2Z,6v^2+4vZ+Z^2/5,4v^3+2v^2Z,v^4).
\]

Dann ist \(D(d,C)=D(h,E)\) unmöglich. Die Aussage benötigt weder die
Einfachheit der Nullstellen noch die Ränge 3 und 4 oder eine Pivotbedingung.
Da alle Formen monisch sind, bedeutet ihre Verschiedenheit auch die Verschiedenheit
ihrer projektiven Formlinien. Insbesondere ist \(b\ne0\).

## Vollständiger Beweis

### 1. Klassifikation der angenommenen Vektorgleichheit

Der ungerade Koeffizientenvektor der fünften Potenz von
\(x^2+uxy+vy^2\) ist \(5uD(v,u^2)\).
Die zweite Koordinate der angenommenen Gleichheit liefert
\(E=C+2d-2h\). Die vierte Koordinate liefert danach

\[
(d^2-h^2)(4d+2C)=0.
\]

Wäre \(d^2\ne h^2\), so wäre \(C=-2d,E=-2h\). Die dritte Koordinate
wäre dann \(-6d^2/5=-6h^2/5\), ein Widerspruch. Somit \(d^2=h^2\).
Wegen \(h\ne d\) gilt \(h=-d\) und \(d\ne0\).
Nach Einsetzen in die Differenz der dritten Koordinaten erhält man

\[
\frac{32}{5}d(C+2d)=0.
\]

Also \(C=-2d,E=2d\). Setze \(q=e/c\) und \(k=qd\).
Dann \(q^2=-1\), \(k\ne0\) und \(1+q\ne0\).

### 2. Die Relation und ihr gerader Anteil

Die Vektoren \(D(1,B)\) und \(D(d,-2d)\) sind unabhängig.
Andernfalls wären sie wegen ihrer ersten Koordinate 1 gleich.
Die zweite Koordinate erzwingt \(B=-2\), die dritte \(d^2=1\).
Bei \(d=1\) wäre \(g_3\) eines von \(g_1,g_2\), bei \(d=-1\) wäre
\(g_4\) eines von ihnen. Beides widerspricht der Formenverschiedenheit.

Der ungerade Teil der gegebenen Relation ist daher

\[
b(r_1-r_2)D(1,B)+c(r_3+qr_4)D(d,-2d)=0.
\]

Also \(r_1=r_2\) und \(r_4=qr_3\). Der gerade Koeffizientenvektor ist

\[
\mathcal E(v,Z)=(1,5v+10Z,10v^2+30vZ+5Z^2,
10v^3+30v^2Z+5vZ^2,5v^4+10v^3Z,v^5).
\]

Mit

\[
A(a)=(1,5a,10a^2,10a^3,5a^4,a^5),\qquad
F(k)=(1,15k,30k^2,-30k^3,-15k^4,-k^5)
\]

gilt exakt

\[
\mathcal E(d,-2d)+q\mathcal E(-d,2d)=(1+q)F(k).
\]

Der gerade Relationsanteil erzwingt deshalb
\(F(k)\in\operatorname{span}(A(a),\mathcal E(1,B))\), denn
\(r_3(1+q)\ne0\). Die Unabhängigkeit der beiden Vektoren dieses Spans
wird nicht vorausgesetzt; das Verschwinden aller 3×3-Minoren bleibt notwendig.

### 3. Der ungerade Produktanteil erzwingt zwei Fälle

Schreibe \(U=x^2,V=y^2\) und \(Q=(U+V)^2-BUV\). Dann ist

\[
P_{\rm odd}=(c+e)xy(U+aV)Q(U+kV).
\]

Hier wurde lediglich \((q-1)/(1+q)=q\), gültig wegen \(q^2=-1\), benutzt.
Der nach \((c+e)xy\) normalisierte Koeffizientenvektor lautet

\[
W=(1,a+k+2-B,ak+(a+k)(2-B)+1,ak(2-B)+a+k,ak).
\]

Jeder Vektor im ungeraden Potenzspan
\(\operatorname{span}(D(1,B),D(d,-2d))\) hat gleiche zweite und vierte
Koordinate. Aus der Produktmitgliedschaft folgt somit

\[
W_1-W_3=(2-B)(1-ak)=0.
\]

Es bleiben genau die Fälle \(B=2\) und \(ak=1\).

### 4. Beide Fälle durch explizite Polynomidentitäten ausgeschlossen

Betrachte die Matrix mit Spalten \(A(a),\mathcal E(1,B),F(k)\).
Es genügen ihre **vier** Minoren mit nullbasierten Zeilen
\(012,013,014,023\). Die Datei
`../agent_odd/dependent_membership.json` enthält für beide Fälle die
normalisierten Minoren \(G_1,\ldots,G_4\) sowie die vollständigen rationalen
Polynommultiplikatoren \(M_1,\ldots,M_4\). Unabhängig überprüft wurden:

| Fall | Substitution | Beim Normieren entfernte Nenner | Exakte Identität |
|---|---|---|---|
| \(B=2\) | \(B\mapsto2\) | keine | \(\sum M_iG_i=k^2\) |
| \(ak=1\) | \(a\mapsto1/k\) | \(k^2,k^3,k^4,k^3\) | \(\sum M_iG_i=B\) |

Die rationalen Inhalte der vier Minoren sind im ersten Fall
\(50,50,25,300\), im zweiten \(25,25,25,50\); sie sind in Charakteristik
null invertierbar. Die auftretenden Potenzen von \(k\) sind wegen \(k\ne0\)
ebenfalls invertierbar. Da die Minoren verschwinden, erzwingt der erste Fall
\(k^2=0\), der zweite \(B=0\). Dies widerspricht jeweils \(k\ne0\) beziehungsweise
\(b\ne0\). Damit ist die Aussage bewiesen.

## Unabhängig geprüfte Konsequenz auf dem R37-Pivotchart

Der gesondert aus der byteidentischen, im Paket enthaltenen R37-Eingabe
`../inputs/r37_next_even_fixed_system.json` rekonstruierte
Relationsvektor \(K\), normiert durch \(K_4=\Delta\), erfüllt

\[
K_1-K_2=500ce(a-2b^2-1)\Gamma,\qquad
\Gamma=c^2+2d-e^2-2h.
\]

Der Prüfer rekonstruiert den Potenzkoeffizientenblock, bestätigt seine
Determinante \(\Delta\), alle vier Pivotrelationszeilen sowie diese Identität.
Unter den ursprünglichen Rang- und Vollträgerbedingungen folgt:

1. Bei \(e=0\) gilt \(K_1=K_2\). Der ungerade Relationsanteil wäre dann
   \(5cK_3D(d,c^2)=0\), im Widerspruch zu \(cK_3\ne0\).
2. Bei \(\Gamma=0\) gilt wiederum \(K_1=K_2\). Die erste ungerade
   Koordinate liefert \(cK_3+eK_4=0\); die restlichen liefern deshalb
   \(D(d,c^2)=D(h,e^2)\).
3. Der Fall \(h=d\) wurde unabhängig in `equal_outer_exclusion.md`
   ausgeschlossen. Der Fall \(h\ne d\) wird durch das hier geprüfte Lemma
   ausgeschlossen.

Somit ist \(\Gamma\ne0\) eine notwendige Bedingung für einen verbleibenden
Punkt auf dem aktuellen Chart. Dies ist ein konkreter neuer Ausschluss,
keine Entscheidung über das gesamte offene Gleichungssystem.

## Tatsächlich ausgeführte Prüfungen und Abgrenzung

`verify_dependent_audit.py` konstruiert die Koeffizienten unabhängig neu,
prüft die Fallableitung und alle vier Minoren pro Fall und expandiert beide
Idealmitgliedschaften vollständig über \(\mathbb Q\). Die Suche nach den
Multiplikatoren stammt vom parallelen Agenten; ihre Gültigkeit hängt nicht
vom Suchalgorithmus ab. Im unabhängigen Prüfer wird keine Gröbner-Basis
berechnet. Das Ergebnis ist `dependent_audit_certificate.json`; der tatsächliche
Lauf steht in `dependent_audit_verification.log`.

Es wird kein bekanntes offenes Resultat als Lemma eingesetzt. Die allgemeine
Hodge-Vermutung, eine äquivalente Aussage, eine numerische Mustererkennung oder
ein erfolgloser endlicher Suchlauf kommen im Beweis nicht vor.

**Genau nächster Test:** Das bestehende Vierzehngleichungssystem auf dem
Komplement \((h-d)\Gamma\ne0\), zusätzlich zu den bisherigen 21 offenen
Faktoren, exakt auf einen zulässigen Punkt oder ein Unmöglichkeitszertifikat
prüfen. Neu hinzukommen ausschließlich die Faktoren \(h-d\) und \(\Gamma\),
also insgesamt 23 Faktoren. Die Bedingung \(e\ne0\) folgt bereits aus den
bisherigen Voraussetzungen, wie oben gezeigt; sie ist kein zusätzlicher
Sättigungsfaktor. Die hier bewiesenen Ausschlüsse rechtfertigen nur diese Eingrenzung.
