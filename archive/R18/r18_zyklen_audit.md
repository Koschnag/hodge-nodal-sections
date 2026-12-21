# R18: unabhängiger Gegenaudit der geometrischen Ausschlüsse

Geprüft wurde der ausgeschriebene Beweis in `r18_zyklen_entscheidungen.md`, insbesondere der Ausschluss tangential liegender glatter Quadriken, der Torusfall und der Nichtnulltest für algebraische Flächen. Es erfolgte keine weitere Literatursuche und keine erneute breite numerische Rechnung. **Ergebnis: Die drei geprüften Aussagen tragen unter ihren ausdrücklich genannten Hypothesen. Ein mathematischer Korrekturbedarf wurde nicht gefunden.**

## 1. Quadriken: mindestens 16 gegenüber höchstens 6 Matrixeinträgen

Die Ausgangshypothese ist entscheidend: Jeder nichtnull Koordinatenschnitt muss zerfallen. Daher ist die eingeschränkte Koordinate tatsächlich ein reines Produkt einer linearen Form in jeder der beiden Regelscharen. Für eine glatte Quadrikfläche mit der angegebenen Einbettung müssen die eingeschränkten Koordinaten insgesamt einen vierdimensionalen Raum aufspannen.

Die sechsten Potenzen der höchstens sechs verschiedenen Formen in jeder Variablen sind unabhängig. Der angegebene Vandermondebeweis ist über \(\mathbb C\) gültig; ein generischer Koordinatenwechsel vermeidet den Punkt im Unendlichen für sämtliche endlich vielen Richtungen.

Für das Produktlemma gilt: Jede in einer Expansion aktive Form teilt das Produkt \(A\). Evaluation an ihren Nullstellen ergibt deshalb wirklich das homogene Gleichungssystem mit verschwindender Diagonale. Der gerade Exponent sechs macht die Matrix symmetrisch. Ihre Determinanten bei zwei bzw. drei aktiven Formen sind

\[
-[12]^{12},\qquad
2[12]^6[13]^6[23]^6,
\]

und wegen verschiedener Richtungen nichtnull. Der Fall nur einer aktiven Form widerspricht der eindeutigen Faktorisierung, sobald mindestens zwei Richtungen vorhanden sind. Somit hat jede zulässige Produktentwicklung mindestens vier aktive Koeffizienten.

Die anschließende Tensorargumentation ist korrekt: Aus einem nichtnull reinen Tensor \(A\otimes B\in U\otimes W\) folgt \(A\in U\), \(B\in W\), etwa durch Anwendung der Quotientenabbildungen. Die eindeutige Koeffizientenmatrix muss daher \(C\alpha\beta^{\mathsf T}\) sein. Über einem Körper hat ihre Unterstützung genau die kartesische Produktgröße der beiden Unterstützungen, also mindestens 16. Die sechs Koordinaten können dagegen höchstens sechs Zellen besetzen. Mögliche Auslöschungen innerhalb einer Zelle vergrößern diese Obergrenze nicht.

Die Randfälle sind ebenfalls vollständig behandelt: Bei einer Nullkoordinate oder \(\psi=0\) ist die Matrix null. Jede besetzte Zelle braucht dann mindestens zwei nichtnull Koordinaten. Es bleiben höchstens drei verschiedene Produktformen, was der Spanndimension vier widerspricht. Der Beweis klassifiziert weder allgemeine glatte Quadriken mit irreduziblen Koordinatenschnitten noch Quadrikkegel.

## 2. Torusflächen: die affine Relation ist nichttrivial

Die lineare Unabhängigkeit verschiedener Laurentmonome ist für einen ganzen algebraischen Torus anwendbar. Bei einer Nullkoordinate bleiben höchstens fünf nichtnull Koordinaten; jede Exponentengruppe benötigt mindestens zwei davon. Die höchstens zwei verbleibenden Exponenten liefern Bilddimension höchstens eins.

Sind alle Koordinaten nichtnull und \(\psi\ne0\), ist der Produktkoeffizient nichtnull. Sein Exponent muss deshalb einer der linken Exponenten sein. Alle übrigen Gruppen müssen sich intern auslöschen, woraus \(1+2(k-1)\le6\) und \(k\le3\) folgen. Die Relation

\[
\sum_jm_jb_j-6b_s=0
\]

hat Koeffizientensumme null. Für \(k\ge2\) ist sie nichttrivial, da wenigstens eine nichtzentrale Multiplizität positiv ist. Die affine Spannweite hat daher Dimension höchstens \(k-2\le1\). Ihr Rang entspricht der Dimension der monomialen projektiven Bildabschließung. Die angegebene Grenze auf die festen Dworkkoordinaten ist korrekt und muss erhalten bleiben.

## 3. Der Schwellenwert \(216d^2\)

Für eine wirkliche algebraische Fläche auf einer glatten Faser ist

\[
v=e_G[S]-\frac d6h^2
\]

eine reelle primitive \((2,2)\)-Klasse. Die effektive projektive Diagonalgruppe hat Ordnung \(6^4=1296\). Der Gruppenmittelwert ist idempotent und bezüglich der Schnittform selbstadjungiert. Mit \(h^4=6\) und \([S]\cdot h^2=d\) folgt exakt

\[
v^2=\frac1{1296}\sum_{g\in G}[S]\cdot g^*[S]-\frac{d^2}{6}.
\]

Die Hodge–Riemann-Relationen sind auf primitiven reellen \((2,2)\)-Klassen einer glatten Vierfalt positiv definit. Daher ist \(v\ne0\) genau dann, wenn die Schnittsumme größer als \(1296d^2/6=216d^2\) ist. Gleichheit bedeutet hier \(v=0\).

Die Voraussetzung einer bereits algebraischen Fläche ist unverzichtbar. Eine positive Norm eines lediglich numerisch erkannten rationalen Vektors beweist weder dessen Hodge-Typ noch seine Algebraizität. Ebenso müssen die Schnittzahlen als tatsächliche Schnittprodukte bestimmt werden; nichttransversale Schnitte erlauben keine naive Punktzählung. Beide Grenzen werden in der geprüften Notiz ausreichend berücksichtigt.
