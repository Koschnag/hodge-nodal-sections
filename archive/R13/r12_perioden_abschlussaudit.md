# R13 — Begrenzter Schlussaudit der Periodenaussagen

4. Dezember 2026. Geprüft wurde `r12_perioden_rationalitaet.md` samt Bezug auf die geometrisch markierte R11-Basis. Der historische Dateipräfix bleibt erhalten.

**Ergebnis:** Für die drei angefragten Aussagen wurde keine mathematische Korrektur gefunden. Der Beweis gilt auf dem offenen reellen Intervall \(0<\psi<1\) im primitiven invarianten Rang-5-Unterlokalsystem \(V\). Die folgenden Abgrenzungen gehören ausdrücklich zur Aussage.

## 1. Vorzeichen und Basisindizes

Die feste rationale Basis ist
\[
(\alpha,\beta_0,\beta_1,\beta_2,\beta_3).
\]
Es gilt mit genau einem festen gemeinsamen Skalar
\[
P=f_2,\quad B=B_0,\quad N=B_3=B_0(-\psi).
\]
Insbesondere bezeichnet \(N\) die Periode von \(\beta_3\), nicht die von \(\beta_2\). Die normierte Hodge-Linie hat die Koordinaten
\[
(A,C,0,0,1).
\]
Hier ist \(C\) der Koeffizient von \(\beta_0\).

Die Vorzeichen stimmen:
\[
W_2=PB'-P'B>0,\quad r'=W_2/P^2>0,
\]
\[
W_3=P^3(r's''-r''s'),\qquad W_3(0)=16d_0d_1>0,
\]
\[
C=-s_r,\quad A=rs_r-s,\quad C'<0,\quad A'=-rC'.
\]
Der gemeinsame Skalar darf komplex sein; weil er konstant ist und alle fünf Perioden gemeinsam skaliert, ändert er weder die rationalen Betti-Koeffizienten noch die gemeinsamen Nullstellenbedingungen.

## 2. Globale Eindeutigkeit für jede feste rationale Klasse

Das Argument für \(W_3\ne0\) ist gültig: Die drei Perioden sind reell, also liefert eine singuläre Jetmatrix eine nichtnull **reelle** Klasse \(v\) mit \(f_v=f_v'=f_v''=0\). Die ersten beiden Gleichungen machen \(v\) zur Hodgeklasse. Die dritte widerspricht der nichtverschwindenden mittleren Higgs-Komponente und der nichtdegenerierten Paarung auf der eindimensionalen \((2,2)\)-Linie. Diese Klasse ist wegen der wirklichen rationalen Betti-Basis auch nichtnull; eine beliebige analytische Lösungsbasis wird nicht unterstellt.

Nach Division durch \(P>0\) und der regulären Koordinatenänderung \(r\) lautet jede Dreierraumperiode
\[
g(r)=a+br+d\,s(r),\qquad s_{rr}>0.
\]
Für \(d\ne0\) hat \(g''\) überall dasselbe strikte Vorzeichen. Der Rolle-Satz mit Vielfachheiten schließt drei Nullstellen mit Vielfachheiten aus. Insbesondere können zwei doppelte Nullstellen nicht vorkommen. Für \(d=0\) ist \(g\) affin.

Der Übergang zum gesamten Rang-5-Raum ist vollständig: An jedem \(\psi\in(0,1)\) erzwingt die invertierbare R11-Imaginärteilmatrix aus \(f=f'=0\), dass die Koeffizienten von \(\beta_1,\beta_2\) beide null sind. Das gilt auch für eine Klasse, die zunächst mit beliebigen fünf rationalen Koeffizienten gegeben wurde. Die Koeffizienten sind unter der festen Markierung konstant. Außerhalb des Dreierraums gibt es somit keinen Hodgepunkt; innerhalb besitzt jede feste nichtnull Klasse höchstens einen.

**Einschränkung:** Dies ist die Eindeutigkeit für eine fest transportierte Klasse auf diesem Intervall. Verschiedene rationale Klassen können verschiedene Punkte haben; andere komplexe Parameter oder andere Monodromiemarkierungen werden nicht gemeinsam ausgeschlossen.

## 3. Der rechte Endpunkt der C-Bijektion

Der linke Grenzwert folgt mit richtigem Vorzeichen aus
\[
C=-1-(d_1/d_0)\psi+O(\psi^2).
\]
Zusammen mit \(C'<0\) gilt daher \(C<-1\).

Für den rechten Grenzwert ist der zusätzliche quantitative Schritt in der Hauptnotiz notwendig und ausreichend. Er enthält keine Ableitung einer nur punktweise gegebenen asymptotischen Gleichung:

- Die Konvergenz von \(H_m,H_m'\) bis \(t=1\) folgt aus \(c_{m,n}=O(n^{-5/2})\); für die Ableitungsreihen ist die Majorante \(O(n^{-3/2})\) summierbar.
- Der genaue Quotient lautet \(d_1/d_3=\frac16[\Gamma(1/3)/\Gamma(2/3)]^6\). Die ausgeschriebene strikte Jensen-Ungleichung liefert \(d_1/d_3>6\).
- Die exakte Majorante liefert \(H_3+6tH_3'\le1339/315\). Der Abstand zu sechs ist \(551/315>0\).
- Die Quotientenmonotonie ist richtig orientiert: Die Koeffizientenquotienten wachsen mit \(m\), daher fällt \(H_1/H_2\).

Somit hat \(v=(d_1f_1+d_3f_3)/P\) einen endlichen Ableitungsgrenzwert mit
\[
v'(1^-)<-\frac{551}{315}\frac{d_3}{H_2(1)}<0.
\]
Die bereits differenziert bewiesene R09-Faltungsasymptotik ergibt \(r'\to0^+\). Mit \(s=r-4v\) folgt
\[
s'(1^-)=-4v'(1^-)>0,\qquad C=-s'/r'\to-\infty.
\]
Die strikte Ableitungsungleichung und beide Grenzwerte beweisen tatsächlich die Bijektion
\[
C:(0,1)\longrightarrow(-\infty,-1).
\]

**Einschränkung:** Zu jedem rationalen \(b<-1\) gibt es genau einen Parameter mit \(C=b\). Dies beweist noch nicht \(A\in\mathbf Q\) an diesem Parameter. Die Bijektion allein liefert also keinen rationalen Hodgepunkt.

## 4. Der globale Ausschluss bis Koordinatenhöhe 22

Der Grenzübergang für \(A+C\) ist korrekt. Da \(s_r=-C>1\) steigt und \(s\) einen endlichen rechten Grenzwert besitzt,
\[
0<(1-r)s_r(r)\le\int_r^1s_r(u)\,du\longrightarrow0.
\]
Daher geht \(A+C\) gegen \(K=-N(1)/P(1)\). Außerdem
\[
(A+C)'=(1-r)C'<0.
\]
Aus \(D(1)=0\), \(E(1)=O(1)\) und \(d_2=16/3\) folgt
\[
A+C>K
=\frac{61}{3}
+4\frac{d_0f_0(1)+d_4f_4(1)}{P(1)}
>\frac{61}{3}.
\]

Sei eine rationale Hodge-Linie durch primitive ganzzahlige Koordinaten dargestellt. R11 entfernt \(\beta_1,\beta_2\), und \(W_2>0\) entfernt den Fall \(d=0\). Nach gemeinsamer Vorzeichenwahl ist deshalb
\[
v=a\alpha+b\beta_0+d\beta_3,\qquad d\ge1.
\]
Da \(A=a/d\), \(C=b/d\), ergeben die beiden strikten Ungleichungen
\[
b\le-d-1,\qquad
a+b\ge\lfloor61d/3\rfloor+1.
\]
Also
\[
a\ge\lfloor61d/3\rfloor+d+2\ge23.
\]
Die Abrundung behandelt auch \(3\mid d\) korrekt: Die strikte Ungleichung verlangt dann genau den zusätzlichen Einserschritt.

Damit ist jede rationale Hodge-Linie mit
\[
\max(|a|,|b|,|b_1|,|b_2|,|d|)\le22
\]
in der gesamten genannten Rang-5-Basis ausgeschlossen. Das gemeinsame Vorzeichen ändert diese Höhe nicht.

**Unverzichtbare Abgrenzungen:**

- Die Höhe ist eine projektive Koordinatenhöhe in der angegebenen rationalen Basis. Die Basis wird nicht als Basis des integralen Kohomologiegitters ausgegeben.
- Es ist kein Grad- oder Schnittzahlaussschluss für algebraische Flächen.
- Es wird der primitive invariante Raum \(V\) behandelt. Die ambientale Klasse \(h^2\) und die anderen Charakterblöcke sind nicht eingeschlossen.
- Die Endpunkte gehören nicht zum Intervall. Bei \(\psi=0\) ist gerade \(\alpha\) eine Hodgeklasse mit kleinen Koordinaten; dies widerspricht dem offenen Intervallsatz nicht.
- Eine Rotation gibt entsprechende Aussagen in der rotierten geometrischen Basis. Die Zahl 22 wird nicht ohne Basiswechselkontrolle als globale Aussage in einer unveränderten Basis über die ganze komplexe Parameterebene übertragen.

## 5. Durchgeführte Kontrolle

Die betreffenden Abschnitte von `r12_perioden_rationalitaet.md`, `r10_periods_viererausschluss.md` und `hodge_r05_dwork_beweis.md` wurden erneut in ihren logischen Abhängigkeiten geprüft. `python r12_perioden_rationalitaet.py` wurde nochmals ausgeführt und endete mit Exitcode null. Es waren keine Änderungen an den drei mathematischen Schlussaussagen nötig.

Redaktioneller Hinweis: Der Titel der älteren Arbeitsnotiz nennt noch R12. Im gemeinsamen Bericht sind diese manuellen Ergänzungen gemäß aktueller Rundenzählung als R13 einzuordnen; der Dateipräfix darf bestehen bleiben.
