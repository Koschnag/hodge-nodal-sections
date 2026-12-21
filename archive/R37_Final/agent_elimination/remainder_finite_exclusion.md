# R37: Restdivisibilität und exakter Ausschluss der endlichen Sonderzweige

## Voraussetzungen und Beitrag zum Gesamtbeweis

Wir untersuchen in Charakteristik null die Formen

\[
 g_0=x^2+ay^2,\quad g_{1,2}=x^2\pm bxy+y^2,\quad
 g_3=x^2+cxy+dy^2,\quad g_4=x^2+exy+hy^2.
\]

Es gelten die R37-Annahmen: zehn verschiedene Nullstellen, eine reine Relation
\(\sum r_i g_i^5=0\) mit allen \(r_i\ne0\), Produktmitgliedschaft
\(P=\prod g_i\in\langle g_i^5\rangle\), sowie die offene Pivotbedingung

\[
 \Delta_6=500bc(a-2b^2-1)(b^2-c^2-2d+2)\ne0.
\]

Setze \(U=x^2,V=y^2,w=xy,B=b^2,C=c^2,E=e^2\). Insbesondere sind
\(B,C,a\ne0\), \(A=a-2B-1\ne0\) und
\(\gamma_d=B-C-2d+2\ne0\).

Dieser Teil liefert:

1. Ein allgemeines, sehr kleines notwendiges Restdeterminanten-Kriterium für
   jedes nicht verschwindende ungerade Produktteil.
2. Den vollständigen Ausschluss der Fälle \((d,h)=(1,-1)\),
   \(d=1,h=\pm i\) und \(d=-1,h=\pm i\) auf der offenen Karte; vertauschte Fälle
   sind eingeschlossen.
3. Ein direktes rationales Einheitszertifikat für den letzten Fall.

Die Fälle h=d und der verbleibende nichtendliche Zweig werden in den anderen
Teilen von R37 behandelt. Das folgende Kriterium allein behauptet keinen
Ausschluss der gesamten Sechsparameterfamilie.

## 1. Ungerade Quartiken und Restdeterminante

Die ungerade Komponente einer fünften Potenz ist

\[
 (U+qV+sw)^5_{\rm odd}=sw\,H(q,s^2),
\]

mit

\[
 H(q,t)=5(U+qV)^4+10t(U+qV)^2UV+t^2U^2V^2.
\]

In der Basis \(U^4,U^3V,U^2V^2,UV^3,V^4\) besitzt H die Koeffizienten

\[
 (5,\ 10(t+2q),\ t^2+20tq+30q^2,\ 10q^2(t+2q),\ 5q^4).
\]

Die ungeraden Teile von \(g_1^5,g_2^5\) sind entgegengesetzt. Die ersten zwei
Koeffizienten zeigen, dass H(1,B) und H(d,C) wegen \(\gamma_d\ne0\) unabhängig
sind. Wäre e=0, würde die ungerade reine Relation daher \(r_3=0\) erzwingen.
Also gilt e≠0. Genauer geben dieselben zwei Koeffizienten

\[
 r_3=-r_4\frac ec\frac{B-E-2h+2}{B-C-2d+2}.
\]

Daraus folgt auch \(\gamma_h=B-E-2h+2\ne0\). Die Rolle von g₃ und g₄ kann
also vertauscht werden, ohne diese offene Pivotkarte zu verlassen.

Da \(r_4\ne0\), kann der Koeffizient von \(g_4^5\) in einer Produktdarstellung
auf null gesetzt werden. Folglich liegt

\[
 P_{\rm odd}/w=(U+aV)Q\bigl((c+e)U+(ch+ed)V\bigr)
 \quad\text{mit}\quad Q=(U+V)^2-BUV
\]

im Spann von H(1,B),H(d,C).

Wenn dieses ungerade Produktteil nicht null ist, enthält dieser zweidimensionale
Spann ein nicht nulles durch Q teilbares Quartik. Daher müssen die beiden
Reste von H(1,B) und H(d,C) modulo Q linear abhängig sein.

Nach V=1 und U=z sind die Reste Polynome vom Grad höchstens eins in z. Ihre
2×2-Koeffizientendeterminante ist genau

\[
 \boxed{\ 80B^2(d^2-1)T_d\ },\qquad
 T_d=B(d^2+1)+2C-2(d-1)^2.
\]

Diese Identität wird im Verifikationsskript unmittelbar durch Polynomdivision
und Determinantenentwicklung geprüft. Weil B≠0, folgt

\[
 P_{\rm odd}\ne0\quad\Longrightarrow\quad d^2=1\ \text{oder}\ T_d=0.
\]

Nach Vertauschung von g₃,g₄ gilt ebenso

\[
 P_{\rm odd}\ne0\quad\Longrightarrow\quad h^2=1\ \text{oder}\
 T_h=B(h^2+1)+2E-2(h-1)^2=0.
\]

Insbesondere garantiert c+e≠0 ein nicht verschwindendes ungerades Produktteil.
Auch c+e=0 mit h≠d gibt ein solches Teil, da dann c(h−d)≠0 gilt.

## 2. Endlichkeit bei d²=1

Für d²=1 sind H(1,B),H(d,C) unter U↔V invariant. Aus der vollen ungeraden
Relation und e≠0 folgt, dass H(h,E) ebenfalls invariant ist. Seine äußeren und
vorletzten Koeffizienten liefern

\[
 h^4=1,\qquad (h^2-1)(E+2h)=0.
\]

Es bleiben h=±1 sowie h=±i mit E=−2h. Die Fälle h=d behandelt der separate
Paritätsbeweis. Hier werden sämtliche anderen Möglichkeiten abgeschlossen.

## 3. Gemischter Fall d=1,h=−1

Setze L=c+e und K=e−c. Die Endkoeffizienten des ungeraden Produktteils sind L
und aK. Seine Invarianz unter U↔V gibt

\[
 aK=L.
\]

Aus a,c,e≠0 folgt K≠0 und a≠±1. Damit

\[
 c=e\frac{a-1}{a+1},\qquad
 C=E\frac{(a-1)^2}{(a+1)^2}.
\]

Für die gerade Komponente einer fünften Potenz verwenden wir

\[
 \mathcal E(q,t)=(U+qV)^5+10t(U+qV)^3UV+5t^2(U+qV)U^2V^2.
\]

Die geraden Teile von g₁,g₂,g₃ sind symmetrisch unter U↔V; der von g₄ ist
antisymmetrisch. Der antisymmetrische Teil der vollen reinen Relation enthält
also allein r₀(U+aV)⁵ und r₄\(\mathcal E(-1,E)\). Da r₄≠0, gilt a⁵≠1.
Mit \(\Phi=1+a+a^2+a^3+a^4\ne0\) folgen die zwei Gleichungen

\[
 F=\Phi(2E-1)-a(1+a+a^2)=0,\qquad
 G=\Phi(E^2-6E+2)-2a^2=0.
\]

Die Elimination ist durch die direkte Identität

\[
 4\Phi G-F(2\Phi E+N-12\Phi)
 =-(a+1)^6(3a^2-2a+3),\qquad
 N=\Phi+a(1+a+a^2),
\]

belegt. Folglich gilt q=3a²−2a+3=0. Reduktion von F modulo q ergibt
\((4a-6)(E-8)/27\); q und 4a−6 haben keine gemeinsame Nullstelle. Daher E=8.
Die Relation zwischen C und E ergibt C=−4.

Der notwendige ungerade Rangminor wird nun

\[
 \det[H(1,B),H(1,-4),H(-1,8)]_{\{0,1,2\}}
 =400(B+4)(B+20).
\]

Wegen \(\gamma_d=B-C=B+4\ne0\) folgt B=−20.

Die Produktmitgliedschaft liefert andererseits

\[
 J=B(B+3C)(E-C)-4C(11B+C)=0.
\]

Auch diese Gleichung hat ein direktes Determinantenzertifikat. Für

\[
 P_1=K+(a+2-B)L,\qquad
 P_2=(a+2-B)K+(1+a(2-B))L
\]

setze

\[
 D=\det\begin{pmatrix}
 5&5&L\\
 10(B+2)&10(C+2)&P_1\\
 B^2+20B+30&C^2+20C+30&P_2
 \end{pmatrix}.
\]

Nach a=L/K gilt exakt \(KD=5(C-B)J\). D muss null sein, und C−B≠0.
Bei B=−20,C=−4,E=8 wird J jedoch **4096**. Widerspruch.

Der Fall d=−1,h=1 folgt durch die oben zulässige Vertauschung von g₃,g₄.

## 4. Fall d=1,h=±i

Schreibe j=h, also j²=−1, E=−2j. Der gerade Teil von g₄ hat die Koeffizienten

\[
 (1,-15j,30,30j,-15,j).
\]

Sein antisymmetrischer Teil ist in den ersten drei Koeffizienten proportional
zu (1,15,30), mit von null verschiedenem Faktor 1−j. Er kann in der reinen
Relation nur durch den antisymmetrischen Teil von (U+aV)⁵ aufgehoben werden.
Daher

\[
 a-a^4=3(1-a^5),\qquad a^2-a^3=3(1-a^5).
\]

a=1 ist wegen r₄≠0 ausgeschlossen. Division durch a−1 gibt die Polynome

\[
 f=3a^4+2a^3+2a^2+2a+3,\qquad
 g=3a^4+3a^3+2a^2+3a+3.
\]

Für sie gilt die explizite Identität

\[
 \left(\frac{a^3}4+\frac{a^2}4+\frac{11a}{12}+1\right)f+
 \left(-\frac{a^3}4-\frac{a^2}6-\frac{11a}{12}-\frac23\right)g=1.
\]

Damit ist der Fall über jedem algebraisch abgeschlossenen Körper der
Charakteristik null ausgeschlossen.

## 5. Fall d=−1,h=±i: direktes rationales Einheitszertifikat

Erneut sei j=h und j²=−1. Da E=−2j, gilt e=±(1−j). Durch x↦−x können wir
zusammen mit b,c auch das Vorzeichen von e wechseln. Deshalb genügt

\[
 e=1-j,\qquad c=(1-j)\frac{a+1}{ja-1}.
\]

Die zweite Formel folgt aus der ungeraden Produktinvarianz
\(a(jc-e)=c+e\). Der Nenner ja−1 kann nicht null sein: Dann wäre a=−j und
\(e(a+1)=(1-j)^2=-2j\ne0\), im Widerspruch zur gleichen Gleichung.

Nach dieser Substitution genügen vier notwendige Polynome in Q(j)[a,B]:

1. Der Rangminor auf den Zeilen 0,1,2 der drei ungeraden Quartiken
   H(1,B),H(−1,C),H(j,−2j).
2. Derselbe Rangminor mit dem ungeraden Produktteil als dritter Spalte.
3. Der Rangminor der symmetrischen geraden Teile von g₀⁵,g₁⁵,g₄⁵.
4. Ein gerader Rest nach Rekonstruktion der reinen Relation, und zwar der
   Koeffizient von UV⁴.

Für den letzten Punkt kann die reine ungerade Relation wegen der offenen
Bedingungen so skaliert werden, dass

\[
 r_3=(1-j)(B+2),\qquad r_4=c(C-B-4).
\]

Der zu rekonstruierende gerade Vektor ist daher

\[
 T=-(1-j)(B+2)\mathcal E(-1,C)-c(C-B-4)\mathcal E(j,-2j).
\]

Seine Darstellung in (U+aV)⁵ und \(\mathcal E(1,B)\) wird auf den ersten beiden
Koeffizienten mittels Adjugierter rekonstruiert. Jede Darstellung auf allen
Koeffizienten muss den verwendeten Rest null machen. Dabei werden außer dem
bereits nachgewiesenen Nenner ja−1 nur von null verschiedene Konstanten
gekürzt.

`finite_i_system.py` konstruiert diese vier Polynome direkt aus den genannten
Vektoren und Determinanten. `finite_i_unit_certificate.json` enthält fünf
explizite Multiplikatoren mit der Identität

\[
 \boxed{\quad 1=A_1F_1+A_2F_2+A_3F_3+A_4F_4+A_5(j^2+1)\quad}
\]

**im Polynomring Q[a,B,j]**. Sie haben zusammen 579 Terme; ihr höchster
Gesamtgrad ist 19. Damit sind beide Einbettungen j=±i erfasst. Es wird keine
Behauptung aus einer endlichen Charakteristik übertragen.

## Reproduktion und Prüfstatus

```bash
python3 verify_finite_and_remainder.py
```

Das Skript prüft die Restdeterminante, die kleinen Identitäten der Abschnitte
3 und 4 sowie die vollständige Einheitsidentität aus Abschnitt 5. Für Letztere
rekonstruiert es zuerst die vier notwendigen Ausgangspolynome. Es verwendet
nur exakte Polynomrechnung; **kein Gröbnerbasisaufruf** ist Teil der Verifikation.
Alle Prüfungen liefen erfolgreich. Die Ergebnisdatei
`finite_remainder_verification_summary.json` hält den Zertifikatshash fest.

Die Zertifikatsgenerierung verwendet protokollierte Buchberger-Kombinationen
über Q(i) und führt das Ergebnis anschließend zu einer direkten rationalen
Identität mit j²+1 zurück. Der Berechnungsweg ist in
`generate_finite_i_certificate.py` reproduzierbar. Die gespeicherte Identität
kann unabhängig von diesem Erzeugungsverfahren geprüft werden.

Dieses Dokument schließt die bezeichneten Sonderzweige auf der offenen Karte.
Die Gesamtdeckung und der Ausschluss des restlichen T_d=T_h=0-Zweigs gehören
zum zusammengeführten Forschungsbericht. Es enthält keine globale Hodge-Lösung
und keinen Nachweis eines algebraischen Repräsentanten der Zielklasse.
