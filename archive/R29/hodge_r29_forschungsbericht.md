# R29-M — Vollständiger Ausschluss des singulären Rekonstruktionsastes über dem veränderlichen Quintikparameter

**Datum: 5. Dezember 2026.** Fortsetzung von R28-A. Exakte eigene Herleitung innerhalb des dokumentierten Spezialansatzes; kein Anspruch auf wissenschaftliche Priorität. Zwei parallele mathematische Gegenprüfungen und ein gesonderter Primärliteraturabgleich wurden tatsächlich durchgeführt. Keine formale Lean-/Coq-Verifikation oder externe fachliche Begutachtung.

## 1. Ergebnis und Bedeutung

**Satz.** Betrachte das unten vollständig angegebene Faktorisierungssystem \(\mathcal F=QC\) im normierten Walcher-Chart \(b_2=1\). Unter

\[
AB\ne0,\qquad \Delta=x^2y^2-3xy+1=0
\]

gibt es nur endlich viele mögliche Tripel \((A,B,p)\). Insbesondere liegt

\[
\boxed{\eta^5=\frac{p^5}{A^2B^2}}
\]

in einer festen endlichen Menge algebraischer Zahlen. Das durch diese Parameterrelation ergänzte \(\Delta=0\)-Teilsystem hat daher **keine Lösung über dem geometrisch generischen Quintikparameter** \(\eta\), also über \(\overline{\mathbf C(\eta)}\) mit transzendentem \(\eta\), und keine Komponente über einem nichtkonstanten Basiswechsel \(\eta=\eta(s)\).

Die Aussage erfasst ausdrücklich beide geometrischen Komponenten von \(\Delta=0\), die zwei außergewöhnlichen Projektionspunkte mit freiem \(p\), jede weitere singuläre lineare Rekonstruktion und mögliche positive Faserdimensionen in den übrigen Variablen. Für den Beweis müssen diese positiven Fasern nicht einzeln klassifiziert werden: Ihr möglicher Quintikparameter ist bereits konstant.

Eine grobe, aus den vollständigen Faktorisierungen ablesbare Schranke ist **höchstens 426 mögliche Tripel \((A,B,p)\)** und deshalb **höchstens 2130 mögliche Werte von \(\eta\)**. Dies sind Obergrenzen für notwendige Kandidaten. Es wird nicht behauptet, dass all diese Kandidaten tatsächlich Koniken liefern oder dass die Schranken scharf sind.

Für die bisherige Sextik-Konstruktion gilt

\[
\eta(s)=\frac{ks^5-1}{5s^6}.
\]

Diese rationale Funktion ist nichtkonstant. Der bisher offene singuläre Rekonstruktionsast kann deshalb keine horizontale Konikfamilie für diese Konstruktion liefern. Hier ist ein vollständiger Sonderfall der gewählten Suche entschieden. Die allgemeine rationale Hodge-Vermutung und die algebraische Darstellung der früher betrachteten Klasse \(v_{11}\) bleiben offen. Frühere Aussagen über diesen Hodgepunkt werden in dieser Runde nicht erneut zertifiziert; der neue Satz ist von ihnen unabhängig.

## 2. Ausgangsstand und Literatur

Der konkrete nächste Test von R28-A war die Behandlung von \(\Delta=0\) unmittelbar im ursprünglichen System. Genau dieser Test wird hier abgeschlossen.

Primärquelle des Konikansatzes ist Johannes Walcher, *On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic*, arXiv:1201.6427v1, [Volltext](https://arxiv.org/pdf/1201.6427), §3.5, (3.25)–(3.31), und §3.6. Direkt nach (3.29) erklärt der Autor, dass Faktoren wegen singulär gewordener früherer Gleichungen entfernt wurden. Eine separate vollständige Untersuchung unseres \(\Delta\)-Teilsystems wird dort nicht ausgeschrieben. Der Literaturabgleich begründet somit den eigenen direkten Test; er begründet keinen Neuheitsanspruch.

Der in der Quelle vor (3.29) stehende Ausdruck \(u=b_1-b_3\) ist mit (3.30) nicht vereinbar; für diese Formel muss \(u=b_1+b_3\) gelten. Die vorliegende Rechnung arbeitet direkt mit \(x,y\) und ist von dieser Druckstelle unabhängig.

## 3. Das ursprüngliche Gleichungssystem

Alle Variablen liegen zunächst über \(\mathbf C\). Mit Ebenenkoordinaten \(S,T,Z\) sei

\[
\begin{aligned}
\mathcal F={}&A(S^5+10rS^3Z^2+5r^2SZ^4)
+B(T^5+10T^3Z^2+5TZ^4)\\
&-16(S+T)^5+5p(S+T)(S^2-rZ^2)(T^2-Z^2),\\
Q={}&xS^2+ST+yT^2+bZ^2,\\
C={}&c_1S^3+c_2S^2T+c_3ST^2+c_4T^3+Z^2(e_1S+e_2T).
\end{aligned}
\]

Gesucht sind Faktorisierungen \(\mathcal F=QC\). Der Buchstabe \(b\) bezeichnet hier den Konikkoeffizienten, nicht die Basisvariable einer früheren Quotientenprojektion. Im ursprünglichen geometrischen Ansatz sind

\[
A=a_1^{-5},\quad B=a_2^{-5},\quad
r=(a_1a_3/a_2)^2,\quad p=\eta/(a_1^2a_2^2).
\]

Daraus folgt die oben verwendete Identität \(\eta^5=p^5/(A^2B^2)\).

Der Koeffizientenvergleich bei \(Z^0\) gibt

\[
M\begin{pmatrix}c_1\\c_2\\c_3\\c_4\end{pmatrix}
=\begin{pmatrix}-80\\-160+5p\\-160+5p\\-80\end{pmatrix},
\quad
M=\begin{pmatrix}
1&x&0&0\\y&1&x&0\\0&y&1&x\\0&0&y&1
\end{pmatrix},
\]

zusammen mit \(A=16+xc_1\), \(B=16+yc_4\). Es gilt \(\det M=\Delta\).

Der \(Z^2\)-Teil lautet, ohne Skalierung von \(e_1,e_2\),

\[
L\begin{pmatrix}b\\e_1\\e_2\\r\end{pmatrix}
=R,
\quad L=\begin{pmatrix}
c_1&x&0&-10A\\
c_2&1&x&0\\
c_3&y&1&5p\\
c_4&0&y&5p
\end{pmatrix},
\quad R=\begin{pmatrix}-5p\\-5p\\0\\10B\end{pmatrix}.
\]

Die zwei restlichen Bedingungen bei \(Z^4\) sind

\[
be_1=5Ar^2+5pr,\qquad be_2=5B+5pr.
\]

Alle Prüfprogramme leiten diese Gleichungen nochmals unmittelbar aus dem Koeffizientenvergleich von \(\mathcal F-QC\) her.

## 4. Vollständige Fallunterscheidung bei \(\Delta=0\)

Setze \(t=xy\). Dann

\[
t^2-3t+1=0,\qquad t\ne0,\qquad x\ne0,\qquad y=t/x.
\]

Der obere linke \(3\times3\)-Minor von \(M\) ist \(1-2t\ne0\). Die Matrix hat somit überall auf \(\Delta=0\) Rang genau drei.

Ein direkt geprüfter linker Nullvektor ist

\[
(-y^3,\ y^2,\ xy^2-y,\ 1-2xy),
\]

dessen Produkt mit \(M\) gleich \((0,0,0,\Delta)\) ist. Die Kompatibilität der rechten Seite ist daher äquivalent zu

\[
\boxed{(x+t-1)\bigl(px+16(x-1)(x-t)\bigr)=0.}
\]

Alternativ wählt man \(c=c_2\), löst die erste, zweite und vierte Zeile und setzt in die dritte ein. Der verbleibende Rest ist genau

\[
-\frac5{x^2}(x+t-1)\bigl(px+16(x-1)(x-t)\bigr).
\]

Damit gibt es genau zwei zu behandelnde Fälle:

1. \(x+t-1\ne0\): Hier ist \(p=-16(x-1)(x-t)/x\).
2. \(x+t-1=0\): Hier ist \(x=y=q=1-t\), \(q^2+q-1=0\), und \(p\) bleibt im binären System frei.

Insbesondere darf der zweite Fall nicht durch Division übergangen werden. Die Matrix bleibt dort vom Rang drei.

## 5. Notwendige Gleichungen ohne Division durch die zweite Determinante

Setze \(\theta=\det L\). Für \(i=b,1,2,r\) sei \(n_i\) die Cramer-Determinante, bei der die entsprechende Spalte von \(L\) durch \(R\) ersetzt wird. Für jede tatsächliche Lösung gilt durch Multiplikation mit der adjungierten Matrix

\[
(n_b,n_1,n_2,n_r)=\theta(b,e_1,e_2,r).
\]

Daraus folgen die notwendigen Gleichungen

\[
\begin{aligned}
f&=n_bn_1-5An_r^2-5pn_r\theta=0,\\
g&=n_bn_2-5B\theta^2-5pn_r\theta=0.
\end{aligned}
\]

Es wird **nicht durch \(\theta\) dividiert**. Die Bedingungen gelten auch bei \(\theta=0\), unabhängig vom Rang der zweiten Rekonstruktion. Sie werden ausschließlich als notwendige Bedingungen benutzt. Das genügt zum Endlichkeitsbeweis.

## 6. Erster Fall: endlicher Projektionsort und überall nichtverschwindender Leitkoeffizient

Für \(x+t-1\ne0\) ist der vollständige binäre Lösungsraum durch \(x,c\) parametrisiert:

\[
\begin{gathered}
p=-16(x-1)(x-t)/x,\qquad c_1=-80-xc,\quad c_2=c,\\
c_3=\bigl((t-1)c+80(t-x-1)\bigr)/x,\qquad
c_4=-80-(t/x)c_3,\\
A=16+xc_1,\qquad B=16+(t/x)c_4.
\end{gathered}
\]

Einsetzen in \(L,f,g\) liefert Laurentpolynome in \(x\) und Polynome vom Grad fünf in \(c\), über \(\mathbf Q[t]/(t^2-3t+1)\). Der entscheidende Leitkoeffizient ist

\[
\boxed{[c^5]f=-\frac{7500t^5}{x^2}\ne0.}
\]

Dieser Koeffizient wurde unabhängig ein zweites Mal unmittelbar aus den führenden Cramer-Termen hergeleitet. Er hängt sogar vor Einsetzen der Formel für \(p\) nicht von \(p\) ab. Ein besonderer Wert \(x\ne0\) kann daher niemals dazu führen, dass \(f\) als ganzes Polynom in \(c\) verschwindet.

### 6.1 Kleines unabhängiges Nichtnullzertifikat

Modulo \(11\), bei \(t=5,x=2,y=8,p=2\), ergeben die direkt neu aufgebauten ursprünglichen Gleichungen

\[
\begin{aligned}
f&=-5c^5+5c^4+5c^3-c^2+c+3,\\
g&=c^5-3c^4-c^3-c^2-2c+2.
\end{aligned}
\]

Beide Grade bleiben fünf. Es gilt

\[
\gcd(f,g)=1,\qquad \operatorname{Res}_c(f,g)=6\pmod {11}.
\]

Das separate Audit-Zertifikat enthält zusätzlich explizite Bézout-Polynome \(U,V\) mit \(Uf+Vg=1\). Alle benutzten Nenner sind an dieser Spezialisierung invertierbar. Wäre die Resultante über dem Zahlkörper identisch null, wäre ihre zulässige Reduktion ebenfalls null. Dieser Nichtnullzeuge beweist deshalb, dass die Resultante als Funktion von \(x\) nicht identisch verschwindet. Die Aussage gilt durch die beiden Einbettungen des Zahlkörpers auf beiden komplexen \(\Delta\)-Komponenten.

### 6.2 Vollständige exakte Resultante als zusätzliche Kontrolle

Die ganz ausmultiplizierten Polynome

\[
P=x^6f/2500,\qquad H=-x^7g/2500
\]

liegen im Polynomring des Zahlkörpers. Die Skalierungen sind auf \(x\ne0\) Einheiten. Ihre Resultante in \(c\) wurde vollständig exakt berechnet. Sie hat Grad 92 in \(x\). Nach Normierung auf Leitkoeffizient eins gilt

\[
\begin{aligned}
\operatorname{monic}\operatorname{Res}_c(P,H)
={}&x^{13}(x-1)^4(x-t)^4(x-(t-1))^7\\
&\cdot(x-3/4)(x-4t/3)H_{10}(x)^4H_{22}(x),
\end{aligned}
\]

wobei \(H_{10}\) und \(H_{22}\) monische Polynome der angegebenen Grade sind. Sämtliche Koeffizienten, der ursprüngliche Resultantenleitkoeffizient und die direkte Rückmultiplikation sind im Zertifikat enthalten. Der Beweis benötigt keine Irreduzibilität dieser Faktoren.

Es bleiben höchstens \(5+10+22=37\) verschiedene nichtnull Werte von \(x\) je \(t\). Wegen des überall nichtverschwindenden Quintik-Leitkoeffizienten gibt es je \(x\) höchstens fünf Werte von \(c\). Somit entstehen höchstens 185 Paare \((x,c)\) je \(t\), folglich nur endlich viele Tripel \((A,B,p)\).

Für die qualitative Endlichkeit genügt bereits das kleine Zertifikat aus §6.1 zusammen mit dem Leitkoeffizienten. Die vollständige Resultante liefert die zusätzliche Obergrenze und einen unabhängigen exakten Rechenweg.

## 7. Zweiter Fall: die zwei Punkte mit freiem Parameter

Nun sei

\[
x=y=q,\qquad q^2+q-1=0.
\]

Setze

\[
u=-\frac{5p+80q}{2},\qquad
w=\frac52p(q+1)-80q-40.
\]

Der vollständige binäre Lösungsraum lautet

\[
\begin{aligned}
c_1&=u+v,&c_2&=w-(q+1)v,\\
c_3&=w+(q+1)v,&c_4&=u-v,\\
A&=-\tfrac52pq+qv+40q-24,&
B&=-\tfrac52pq-qv+40q-24.
\end{aligned}
\]

Vollständigkeit: Der symmetrische Block hat Determinante \(2q\ne0\); der antisymmetrische Kern ist eindimensional und wird von \((1,-(q+1),q+1,-1)\) erzeugt.

Aus derselben, ungeteilten Cramer-Konstruktion entstehen \(f,g\). Exakt gilt

\[
f+g=625F(p,v^2),\qquad f-g=1250vG(p,v^2).
\]

Die beiden vollständigen Polynome \(F,G\) sind im eigenständigen Ausnahmebeweis und im JSON-Zertifikat angegeben. Wichtig ist

\[
[z^2]G(p,z)=12(2q-1)\ne0,
\]

also ein **von \(p\) unabhängiger** quadratischer Leitkoeffizient.

Definiere

\[
\begin{aligned}
K_1&=p-352/31+(608/31)q,\\
K_2&=p-16/3+8q,\\
C_3&=p^3+\frac{-250353+502110q}{2081}p^2
+\frac{11750208-19143200q}{2081}p
+\frac{-156024576+252488960q}{2081},\\
L_1&=p-256/31+(400/31)q,\\
C_2&=p^2+\frac{-22976+14624q}{739}p
+\frac{170752-265984q}{739}.
\end{aligned}
\]

Die zwei exakt geprüften Eliminationsidentitäten sind

\[
\boxed{\operatorname{Res}_z(F,G)
=(26002401792-42072847872q)p^2K_1^4K_2C_3}
\]

und

\[
\boxed{F(p,0)=(46980q-29475)L_1K_2^2C_2.}
\]

Beide Vorfaktoren sind in beiden Einbettungen des Zahlkörpers nichtnull. Daher:

- Bei \(v=0\) lässt die zweite Identität höchstens vier verschiedene Werte von \(p\) zu.
- Bei \(v\ne0\) verschwindet die erste Resultante; sie lässt höchstens sechs verschiedene Werte von \(p\) zu. Für jeden davon hat \(G\) weiterhin Grad zwei in \(z=v^2\). Somit bleiben höchstens vier Werte von \(v\) pro \(p\).

Insgesamt bleiben höchstens \(4+6\cdot4=28\) Paare \((p,v)\) je \(q\), also endlich viele \((A,B,p)\). Auch hier sind alle Fälle mit \(\theta=0\) mit enthalten.

## 8. Globaler Schluss und positive Sonderfasern

Die beiden Fälle aus §4 erschöpfen \(\Delta=0\). Zusammen liefern sie höchstens

\[
2\cdot185+2\cdot28=426
\]

notwendige Tripel \((A,B,p)\). Für \(AB\ne0\) bestimmt jedes davon einen einzigen Wert von \(\eta^5\), also höchstens fünf Werte von \(\eta\). Die Obergrenze 2130 folgt.

Eine eventuelle freie Variation von \(b,r,e_1,e_2\) bei einem solchen Tripel ändert \(\eta^5\) nicht. Damit ist der in R28-A ausdrücklich offene Fall einer positiven Faser über konstantem Projektionsbild für **diesen gesamten \(\Delta\)-Ast** erledigt. Weder ein neuer Determinantennenner noch die Annahme generischer Eindeutigkeit wird dafür benötigt.

Über einer Funktionenkörperbasis mit nichtkonstantem \(\eta(s)\) ist \(\eta(s)^5\) nicht konstant. Es kann deshalb nicht zu der festen endlichen Menge gehören. Das gilt auch nach endlicher algebraischer Erweiterung des Funktionenkörpers: Die Identität mit einer komplexen Konstanten würde bereits im ursprünglichen Funktionenkörper gelten. Somit ist eine horizontale \(\Delta=0\)-Komponente ausgeschlossen. □

Der Satz bleibt gültig, wenn man zusätzlich \(r\ne0\) und die Glattheit der Konik verlangt. Diese Einschränkungen waren für die notwendige Endlichkeit nicht einmal erforderlich. Auf \(\Delta=0\) reduziert sich die Glattheit von \(Q\) auf \(b\ne0\), da \(4t-1\ne0\).

## 9. Tatsächlich ausgeführte Prüfungen und Korrekturen

Die drei endgültigen Prüfprogramme wurden ausgeführt und bestanden:

1. `generic_verify.py`: direkter Koeffizientenvergleich; Rekonstruktion; beide quintischen Leitkoeffizienten; vollständige Grad-92-Resultante über \(\mathbf Q(\sqrt5)\); vollständige Faktorisierung und Rückmultiplikation.
2. `exceptional_verify.py`: ursprüngliche Gleichungen an den zwei Ausnahmeprojektionspunkten; ungeteilte Cramer-Relationen; gerade/ungerade Zerlegung; vollständige Resultantenidentität und \(v=0\)-Identität; konstante Nichtnull-Leitkoeffizienten.
3. `independent_audit.py`: unabhängig aufgebaute Matrizen und Koeffizienten; linker Nullvektor; vollständige Fallunterscheidung; unabhängiger Leitkoeffizient; endlicher Körpertest samt Bézout-Zeuge.

Die unabhängige mathematische Gegenprüfung hat außerdem den logischen Endlichkeitsschluss und die Behandlung positiver Fasern geprüft. Ein weiterer Agent las die Primärliteratur. Alle Agenten nutzten dieselbe zugrunde liegende Modellfamilie; dies ist keine unabhängige externe Begutachtung. Es wurde ausschließlich exakt gerechnet, ohne Gleitkomma-Nullerkennung.

Eine zwischenzeitliche Audit-Nachricht übertrug die dritte Komponente des Nullvektors falsch als \(y(2t-1)\). Das hätte die freie \(p\)-Faser fälschlich ausgeschlossen. Der Fehler wurde durch direkten Vergleich aufgedeckt und vor Verwendung korrigiert: Richtig ist \(y(t-1)\). Das endgültige Skript multipliziert den Nullvektor unmittelbar mit \(M\), und der freie Fall wird vollständig in §7 behandelt. Ein weiterer vorläufiger Fehler betraf ausschließlich die JSON-Ausgabe eines SymPy-Ganzzahltyps; der vollständige Prüflauf wurde nach der Korrektur wiederholt.

Die Originalität gegenüber der gesamten Literatur bleibt ungeprüft. Keine Hodge-, Tate- oder andere offene Vermutung wird als Lemma verwendet. Aus dem Ausschluss dieser Konikfamilien folgt keine Nichtalgebraizität einer Hodgeklasse.

## 10. Genau nächster Test

Der bisher offene \(\Delta=0\)-Fall ist für eine nichtkonstante Quintikbasis abgeschlossen. **Als Nächstes sind konstante Projektionsbilder \((x,y)\) mit \(\Delta\ne0\) im Chart \(b_2=1\) zu untersuchen.**

Bei festem \((x,y)\) und \(\Delta\ne0\) sind \(A,B,c_i\) bereits Funktionen von \(p\). Wenn auch \(p\) nur endlich viele Werte annimmt, ist \(\eta^5\) wieder konstant. Eine noch mögliche horizontale Komponente erfordert daher, dass beide notwendigen R28-Polynome \(f(x,y,p),g(x,y,p)\) **identisch als Polynome in \(p\)** verschwinden.

Der präzise nächste Rechentest ist das Ideal sämtlicher \(p\)-Koeffizienten dieser beiden Polynome in \(\mathbf Q[x,y]\), mit getrennter Behandlung der offenen Bedingung \(\Delta(4xy-1)\ne0\). Die gefundenen Projektionsorte — Punkte oder Komponenten — müssen anschließend im ursprünglichen linearen und quadratischen System rekonstruiert werden. Dabei sind \(AB\ne0\), für glatte Koniken \(b\ne0\) und im ursprünglichen offenen Ebenenansatz \(r\ne0\) beizubehalten. Insbesondere darf \(\theta=0\) weiterhin nicht pauschal entfernt werden. Danach folgt der bisher ausgelassene Chart \(b_2=0\).

Die bereits abgeschlossenen Hauptkomponenten- und \(\Delta=0\)-Rechnungen nicht ohne konkreten Fehlerverdacht wiederholen.

## 11. Reproduktion und Quellen

Im Reproduktionspaket sind die drei eigenständigen Programme, ihre vollständigen JSON-Zertifikate, die tatsächlichen Prüfausgaben, der ausführliche Ausnahmebeweis und dieser Bericht enthalten. Die Programme benötigen nur Python und SymPy. Die Quellen der Polynome sind im Code angegeben; weder Pickles noch Dateien früherer Runden werden zum Nachrechnen benötigt.

- Johannes Walcher, arXiv:1201.6427v1, [Originalarbeit](https://arxiv.org/pdf/1201.6427), §3.5–3.6: Konikansatz und Einordnung der verkürzten Resultante.
- Frühere Projektberichte R20–R28: Quotientenbeschreibung und Anwendung des Quintikparameters auf die Dwork-Sextik; diese Übertragung wird hier als vorhandener Projektstand bezeichnet, nicht Walcher zugeschrieben.
- [Clay Mathematics Institute: Hodge Conjecture](https://www.claymath.org/millennium/hodge-conjecture/): Die allgemeine Vermutung wird weiterhin als ungelöst geführt; am 5. Dezember 2026 abgeglichen.

**Forschungsstand nach dieser Runde:** Ein weiterer vollständig abgegrenzter Sonderast ist entschieden. Eine allgemeine Lösung der Hodge-Vermutung wurde nicht gefunden.
