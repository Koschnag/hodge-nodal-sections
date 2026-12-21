# R37: Unabhängige Prüfung und Abschluss der nichtmonischen Randkarte

## Aussage

Über einem algebraisch abgeschlossenen Körper der Charakteristik null gibt es
keine zulässige Konfiguration

\[
 g_0=x^2+ay^2,\quad g_{1,2}=x^2\pm bxy+y^2,\quad
 g_3=x^2+cxy,\quad g_4=xy+ey^2
\]

mit zehn verschiedenen Nullstellen, einer reinen Relation
\(\sum_{i=0}^4r_i g_i^5=0\) mit allen \(r_i\ne0\) und
\(P=\prod_{i=0}^4g_i\in\langle g_i^5\rangle\).

Dies schließt genau die verbleibende nichtmonische Randkarte der Familie mit
einem geraden fixierten Formpunkt und einem vertauschten Paar unter einer
Involution. Die Reduktion der anderen Randlagen auf den zuvor behandelten
monischen Fall oder den Fall mit xy wird unten ausdrücklich begründet.

## 1. Direkter Ausschluss der Randkarte

Setze

\[
 U=x^2,\quad V=y^2,\quad w=xy,\qquad
 B=b^2,\quad C=c^2,\quad E=e^2.
\]

Hier sind a,b,c,e von null verschieden: a=0 oder c=0 erzeugte eine doppelte
Nullstelle, b=0 gleiche Formen; bei e=0 hätten g₃ und g₄ die Nullstelle x=0
gemeinsam.

Die ungeraden Teile der fünften Potenzen sind

\[
 g_1^5{}_{\rm odd}=bwH_1,\quad
 g_2^5{}_{\rm odd}=-bwH_1,\quad
 g_3^5{}_{\rm odd}=cwH_3,\quad
 g_4^5{}_{\rm odd}=wH_4,
\]

mit den Quartikkoeffizienten in der Reihenfolge U⁴,U³V,U²V²,UV³,V⁴:

\[
\begin{aligned}
H_1&=(5,\ 10(B+2),\ B^2+20B+30,\ 10(B+2),\ 5),\\
H_3&=(5,\ 10C,\ C^2,\ 0,\ 0),\\
H_4&=(0,\ 0,\ 1,\ 10E,\ 5E^2).
\end{aligned}
\]

Insbesondere trägt H₄ **keinen zusätzlichen Faktor e**. Die direkte Expansion
von (xy+ey²)⁵ bestätigt diese Normalisierung.

Setze T=(r₁−r₂)b. Die erste und letzte Koeffizientengleichung der reinen
ungeraden Relation lauten

\[
 r_3c=-T,\qquad r_4E^2=-T.
\]

Da r₃c≠0 gilt, ist T≠0. Die Koeffizienten von U³V und UV³ liefern daher

\[
 C=B+2,\qquad E(B+2)=1,
\]

insbesondere CE=1. Der mittlere Koeffizient ist

\[
 B^2+20B+30-C^2-\frac1{E^2}=0.
\]

Mit C=B+2 und CE=1 folgt

\[
 f(B)=B^2-12B-22=0.
\]

Für das Produkt setze

\[
 Q=(U+V)^2-BUV.
\]

Eine direkte Multiplikation ergibt

\[
 \frac{P_{\rm odd}}w=(U+aV)Q(U+ceV).
\]

Dieses Polynom ist nicht null: Jeder der drei Faktoren ist ein von null
verschiedenes Polynom. Wegen r₄≠0 kann der Koeffizient von g₄⁵ in einer
Produktdarstellung durch Addition eines Vielfachen der reinen Relation auf null
gesetzt werden. Somit liegt das obige Quartik im Spann von H₁ und H₃.

Das Quartik ist durch Q teilbar. Deshalb müssen die beiden linearen Reste von
H₁,H₃ modulo Q abhängig sein; andernfalls wäre die einzige durch Q teilbare
Linearkombination die Nullkombination und damit das Produktteil null. Die exakte
Restdeterminante ist

\[
 \det\bigl(\operatorname{rem}_Q(H_1),\operatorname{rem}_Q(H_3)\bigr)
 =-80B^2(B+2C-2).
\]

Wegen B≠0 folgt B+2C−2=0 und nach C=B+2 somit

\[
 g(B)=3B+2=0.
\]

Die beiden notwendigen Gleichungen widersprechen der kurzen rationalen
Identität

\[
 \boxed{\quad
 \frac{(3B-38)(3B+2)-9(B^2-12B-22)}{122}=1.
 \quad}
\]

Damit ist diese Randkarte ohne Gröbnerbasis oder numerische Argumente
vollständig ausgeschlossen. Der Beweis benötigt keine Pivotdeterminante und
keine zusätzliche Offenheitsannahme über die angegebenen Voraussetzungen
hinaus.

## 2. Vollständigkeit der nichtmonischen Fallunterscheidung

Betrachtet wird eine nichttriviale Involution, die einen geraden Formpunkt
fixiert und zwei andere Formpunkte vertauscht. Über dem angegebenen Körper
kann sie durch einen linearen Koordinatenwechsel als x↦−x geschrieben werden.
Eine fixierte quadratische Eigenform ist entweder gerade in x, also eine
Kombination aus x²,y², oder proportional zu xy. Der zweite Fall gehört bereits
zur in R36 behandelten Familie.

Im geraden Fall erzwingt Quadratfreiheit für die fixierte Form beide von null
verschiedenen Quadratkoeffizienten. Sie kann daher zu x²+ay² mit a≠0 normiert
werden.

Für die vertauschte Form q=A x²+B₀xy+D y² müssen A,D beide von null verschieden
sein. Wäre A=0, hätten q und ihr Spiegelbild die Nullstelle y=0 gemeinsam; wäre
D=0, hätten sie x=0 gemeinsam. Mit einer diagonalen Skalierung der Koordinaten
und anschließender Formskalierung wird das Paar deshalb

\[
 x^2+bxy+y^2,\qquad x^2-bxy+y^2,
\]

wobei b≠0 gilt, da sonst beide Formen gleich wären. Die dafür benötigten
Quadratwurzeln existieren über dem algebraisch abgeschlossenen Grundkörper.

Für die beiden verbliebenen Formen gelten nun folgende vollständige Fälle:

1. **Beide x²-Koeffizienten sind von null verschieden.** Beide Formen sind
   einzeln monisch normierbar. Dies ist der vollständig behandelte monische
   Fall; seine einzelnen Pivotgrenzen sind Bestandteil des Hauptbeweises.
2. **Beide x²-Koeffizienten verschwinden.** Beide Formen haben y=0 als
   Nullstelle. Dies widerspricht den zehn verschiedenen Nullstellen.
3. **Genau ein x²-Koeffizient verschwindet.** Nach Vertauschung der beiden
   verbliebenen Formen sei dies g₄. Quadratfreiheit erzwingt einen von null
   verschiedenen xy-Koeffizienten. Nach Skalierung lautet die Form
   \(g_4=xy+ey^2\). Die andere Form ist monisch,
   \(g_3=x^2+cxy+dy^2\).

Im dritten Fall gibt es wiederum eine vollständige Unterteilung:

- **e=0.** Dann ist g₄=xy. Die Form xy ist der fixierte ungerade Formpunkt,
  das bereits normierte vertauschte Paar bleibt erhalten, und die anderen zwei
  Formen haben von null verschiedene x²-Koeffizienten. Diese Konfiguration
  liegt in der in R36 ausgeschlossenen Familie.
- **e≠0 und d≠0.** Nach x↔y und individuellen Skalierungen erhält man
  \[
   g_0'=x^2+a^{-1}y^2,\quad
   g_3'=x^2+(c/d)xy+d^{-1}y^2,\quad
   g_4'=x^2+e^{-1}xy.
  \]
  Das vertauschte Paar bleibt unverändert. Damit sind sämtliche Formen wieder
  monisch; die letzte Form darf im monischen Fall einen verschwindenden
  y²-Koeffizienten haben.
- **e≠0 und d=0.** Dies ist genau die in Abschnitt 1 ausgeschlossene Randkarte.
  Quadratfreiheit erzwingt hier c≠0.

Es gibt keine weitere nichtmonische Lage. Individuelle Formskalierungen erhalten
die Existenz einer reinen Relation mit lauter von null verschiedenen
Koeffizienten und erhalten die Produktmitgliedschaft: Die Spalten werden mit
fünften Potenzen von Einheiten skaliert, das Produkt mit ihrem Produkt.
Invertierbare Koordinatenwechsel erhalten diese Eigenschaften ebenso wie die
Zahl verschiedener Nullstellen.

**Folgerung für die Zusammenführung:** Sobald der Hauptbeweis den vollständigen
monischen Fall einschließlich seiner Pivotgrenzen und den R36-Fall mit xy
herangezogen hat, sind durch die obige Fallunterscheidung alle Konfigurationen
mit einem geraden fixierten Formpunkt und einem vertauschten Paar erfasst.
Dieser Randbeweis beansprucht nicht, die beiden zuvor behandelten Teile erneut
zu beweisen.

## 3. Unabhängige Verifikation

```bash
python3 verify_nonmonic_even_fixed.py
```

Das Skript rekonstruiert die ungeraden Potenzteile direkt aus den fünf Formen,
prüft beide Produktparitäten, die reine Koeffizientenreduktion, die
Restdeterminante, die Einheitsidentität und die verwendeten Skalierungsformeln
beim Achsentausch. Alle Prüfungen über Q liefen erfolgreich. Verwendet werden
keine Gröbnerbasen, endlichen Körper oder numerischen Approximationen.
