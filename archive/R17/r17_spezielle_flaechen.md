# R17 — Irreduzibilität aller durch Koordinatengruppen definierten P³-Schnitte

## 1. Ergebnis, Ziel und genaue Beschränkung

Gesucht war eine spezielle nichtlineare Flächenkomponente einer glatten Dwork-Sextik

\[
X_\psi=\left\{\sum_{i=0}^5x_i^6-6\psi\prod_{i=0}^5x_i=0\right\}
\subset\mathbf P^5,\qquad \psi\ne0,\quad\psi^6\ne1,
\]

deren primitive \(G\)-Mittelung nicht verschwindet. Die Untersuchung schließt einen ganzen Ansatz ab, liefert aber keine solche neue Komponente.

**Definition der untersuchten linearen Räume.** Eine lineare Einbettung \(L\simeq\mathbf P^3\subset\mathbf P^5\) gehört zu dieser Klasse, wenn es vier unabhängige Linearformen \(u,v,w,t\) auf ihrem vierdimensionalen Parameterraum gibt, sodass jede der sechs eingeschränkten Koordinaten \(x_i|_L\) entweder null oder ein nichtnull skalares Vielfaches genau einer dieser vier Formen ist. Jede der vier Richtungen muss mindestens einmal auftreten. Die Definition ist invariant unter einem Basiswechsel im Parameterraum. Insbesondere sind sämtliche Koordinatenpermutationen und sämtliche komplexen Proportionalitätskonstanten zugelassen.

Der Fall von sechs nichtnull Koordinaten besitzt genau die Multiplizitätstypen \((2,2,1,1)\) und \((3,1,1,1)\). Es gibt 45 beziehungsweise 20 solche Gruppierungen der sechs Koordinaten. Jede liefert eine Familie mit zwei freien nichtnull Proportionalitätsverhältnissen. Die Nullkoordinatenränder bestehen zusätzlich aus 60 einparametrigen Gruppierungen und 15 Koordinatenräumen. Das ist eine konkret beschriebene, stark eingeschränkte Teilmenge des achtdimensionalen Grassmannraums aller linearen \(\mathbf P^3\) in \(\mathbf P^5\).

Diese Klasse enthält beispielsweise alle Räume

\[
x_1=a x_0,\quad x_3=b x_2
\]

und

\[
x_1=a x_0,\quad x_2=b x_0
\]

samt ihren Grenzfällen mit Nullkoordinaten.

**Satz.** Für jedes endliche \(\psi\ne0\) und jeden so definierten Raum \(L\) ist \(X_\psi\cap L\) eine reduzierte irreduzible sextische Fläche. Insbesondere besitzt sie keine quadratische, kubische oder andere echte Flächenkomponente.

Der Irreduzibilitätssatz benötigt keine Glattheit von \(X_\psi\). Für eine glatte Faser folgt zusätzlich

\[
[X_\psi\cap L]=h^2,\qquad
e_G[X_\psi\cap L]-\frac{\deg(X_\psi\cap L)}6h^2=0.
\]

**Keine Ausweitung des Quantors:** Beliebige lineare \(\mathbf P^3\)-Schnitte mit sechs allgemein positionierten Koordinatenformen sind hier nicht klassifiziert. Insbesondere werden nicht sämtliche quadratischen Flächen auf \(X_\psi\) ausgeschlossen. Kubische Scrolls, die eine \(\mathbf P^4\) aufspannen, liegen ebenfalls außerhalb dieses Satzes.

## 2. Zwei elementare Irreduzibilitätskriterien

### 2.1 Endliche Singularmenge eines Flächenhypersurfaces

Ist ein nichtkonstantes homogenes Polynom \(F\) in vier Variablen reduzibel, so hat seine projektive Nullfläche eine mindestens eindimensionale Singularmenge.

Falls \(F\) verschiedene nichtkonstante Faktoren \(P,Q\) besitzt, liegt die Schnittmenge \(V(P,Q)\subset\mathbf P^3\) in der Singularmenge von \(V(F)\). Zwei projektive Hyperflächen in \(\mathbf P^3\) schneiden sich in Dimension mindestens eins. Hat \(F\) dagegen einen mehrfachen irreduziblen Faktor, so verschwindet sein Gradient auf der gesamten entsprechenden Flächenkomponente. Daher genügt eine endliche Singularmenge, um reduzierte Irreduzibilität zu beweisen.

Dieses Kriterium wird nur in den Fällen benutzt, in denen sämtliche Diagonalkoeffizienten nichtnull sind. Bei degenerierten Koeffizienten kann die Singularmenge tatsächlich eine Gerade enthalten; dort wird das nächste Kriterium eingesetzt.

### 2.2 Eine Bewertung verhindert Quadrate und Kuben

Im rationalen Funktionenkörper \(K=\mathbf C(v,w,t)\) ist ein Element mit \(w\)-adischer Bewertung \(-1\) weder Quadrat noch Kubus. Die Bewertung einer \(m\)-ten Potenz ist durch \(m\) teilbar.

Ein quadratisches Polynom \(U^2-r\) ist über \(K\) genau dann reduzibel, wenn \(r\) ein Quadrat ist. Bei \(U^3-r\) würde jede Reduzibilität einen linearen Faktor und damit einen Kubikwurzelwert in \(K\) liefern. Also sind beide Polynome bei Bewertung \(-1\) irreduzibel. Ist das ursprüngliche Polynom über \(\mathbf C[v,w,t]\) primitiv, überträgt das Gauß-Lemma diese Irreduzibilität auf den ganzen Polynomring.

## 3. Vollständige Reduktion der Parameterklasse

Angenommen, zunächst seien alle sechs eingeschränkten Koordinaten nichtnull. Gruppierung nach den vier Proportionalitätsrichtungen ergibt eine Partition von sechs in vier positive Teile. Bis auf Reihenfolge bleiben ausschließlich

\[
6=2+2+1+1,\qquad 6=3+1+1+1.
\]

Skaliere die vier Basisformen so, dass die Koeffizienten der Singleton-Gruppen eins sind. Die Sextikrestriktion besitzt dann eine der Formen

\[
F_{22}=A u^6+B v^6+w^6+t^6-Cu^2v^2wt,
\qquad C\ne0,
\tag{1}
\]

oder

\[
F_{31}=A u^6+v^6+w^6+t^6-Cu^3vwt,
\qquad C\ne0.
\tag{2}
\]

Die Koeffizienten \(A,B\) können verschwinden: Sie sind Summen sechster Potenzen der Proportionalitätsskalare. Dagegen ist \(C\ne0\), weil \(\psi\ne0\) und alle sechs Skalare nichtnull sind. Die nachfolgenden Argumente lassen \(A,B\) beliebig komplex zu und erfassen damit insbesondere jede geometrisch auftretende Beziehung zwischen diesen Koeffizienten und \(\psi\).

## 4. Typ (2,2,1,1): keine Zerlegung für irgendwelche A und B

### 4.1 Beide Diagonalkoeffizienten sind nichtnull

Seien \(A B\ne0\). Ein singulärer Punkt von (1) kann keine Nullkoordinate haben. Denn sobald eine Koordinate null ist, verschwinden in allen anderen partiellen Ableitungen die Produktterme; die nichtnull Diagonalkoeffizienten zwingen dann auch alle anderen Koordinaten zu null.

An einem singulären Punkt im Torus setze

\[
q=C u^2v^2wt.
\]

Die vier partiellen Ableitungen, jeweils mit ihrer Koordinate multipliziert, ergeben

\[
6Au^6=2q,\quad
6Bv^6=2q,\quad
6w^6=q,\quad
6t^6=q.
\]

Nach Normierung \(t=1\) gilt deshalb

\[
q=6,\qquad u^6=\frac2A,\qquad
v^6=\frac2B,\qquad w^6=1,
\qquad C u^2v^2w=6.
\tag{3}
\]

Die ersten drei Potenzgleichungen besitzen nur \(6^3=216\) Lösungen. Somit ist die Singularmenge endlich und das Polynom irreduzibel.

Die genaue Bedingung für das Auftreten singulärer Punkte folgt aus der sechsten Potenz der letzten Gleichung:

\[
\boxed{C^6=2916 A^2B^2.}
\tag{4}
\]

Ist diese Bedingung erfüllt, gibt es genau 36 singuläre Punkte. Die Phasenwirkung auf (3) ist

\[
(\varepsilon_1,\varepsilon_2,\varepsilon_3)\longmapsto
\varepsilon_1^2\varepsilon_2^2\varepsilon_3
\quad\text{auf }\mu_6^3.
\]

Sie ist surjektiv nach \(\mu_6\), also hat jede Faser \(216/6=36\) Elemente. Andernfalls ist die Schnittfläche glatt.

### 4.2 Mindestens ein Diagonalkoeffizient verschwindet

Sei \(A=0\); der Fall \(B=0\) folgt durch Vertauschung. Betrachte (1) als Polynom in \(u\) über \(\mathbf C[v,w,t]\):

\[
F_{22}=Bv^6+w^6+t^6-Cv^2wt\,u^2.
\]

Die Koeffizienten sind teilerfremd. Keines der Elemente \(v,w,t\) teilt \(Bv^6+w^6+t^6\), unabhängig davon, ob \(B=0\) ist. Das Polynom ist daher primitiv.

Über \(K=\mathbf C(v,w,t)\) lautet die Wurzelbedingung

\[
u^2=\frac{Bv^6+w^6+t^6}{Cv^2wt}.
\]

Die rechte Seite hat am Primdivisor \(w=0\) Bewertung \(-1\), denn der Zähler hat dort den nichtnull Rest \(Bv^6+t^6\). Sie ist kein Quadrat in \(K\). Kriterium 2.2 und Gauß beweisen die Irreduzibilität.

Dies erfasst ausdrücklich auch \(A=B=0\). In diesem Fall ist die Gerade \(w=t=0\) singulär; ein ausschließlich auf endliche Singularmengen gestützter Beweis hätte hier eine Lücke. Der Bewertungsbeweis schließt den Fall dennoch vollständig.

## 5. Typ (3,1,1,1): ebenfalls keine Zerlegung

Für \(A\ne0\) kann ein singulärer Punkt von (2) wiederum keine Nullkoordinate besitzen. Mit \(q=C u^3vwt\) und \(t=1\) folgt

\[
u^6=\frac3A,\qquad v^6=w^6=1,\qquad C u^3vw=6.
\tag{5}
\]

Also gibt es höchstens 216 singuläre Punkte, und Kriterium 2.1 beweist Irreduzibilität. Genauer lautet die Diskriminantenbedingung

\[
\boxed{C^6=1728 A^3,}
\tag{6}
\]

und die surjektive Phasenabbildung

\[
(\varepsilon_1,\varepsilon_2,\varepsilon_3)\longmapsto
\varepsilon_1^3\varepsilon_2\varepsilon_3
\]

liefert dann genau 36 Punkte.

Bei \(A=0\) schreibe (2) als primitives kubisches Polynom in \(u\):

\[
u^3=\frac{v^6+w^6+t^6}{Cvwt}.
\]

Die rechte Seite hat am Divisor \(v=0\) Bewertung \(-1\) und ist kein Kubus. Kriterium 2.2 und Gauß liefern erneut Irreduzibilität.

## 6. Nullkoordinaten und sämtliche Grenzfälle der Klasse

Sind eine oder mehrere eingeschränkte Koordinaten null, verschwindet der Produktterm. Wegen Rang vier müssen mindestens vier Koordinaten nichtnull bleiben.

Bei genau vier nichtnull Koordinaten tritt jede der vier Richtungen einmal auf. Sämtliche vier Diagonalkoeffizienten sind nichtnull. Bei genau fünf nichtnull Koordinaten sind die Gruppen \((2,1,1,1)\); nur der Koeffizient der Zweiergruppe kann auslöschen. Es bleiben mindestens drei nichtnull sechste Potenzen unabhängiger Variablen.

Eine solche diagonale Sextikfläche hat entweder keine Singularität oder genau den Punkt der fehlenden vierten Variablen. Ihre Singularmenge ist endlich. Kriterium 2.1 beweist auch in diesen Grenzfällen reduzierte Irreduzibilität.

Damit sind alle Räume der in Abschnitt 1 definierten Klasse behandelt.

## 7. Die möglichen 36 Singularitäten sind gewöhnliche Doppelpunkte

Dieser Zusatz wird für die Irreduzibilität nicht benötigt, verhindert aber eine falsche Interpretation der Diskriminantenfälle.

Schreibe \(m=(2,2,1,1)\) beziehungsweise \(m=(3,1,1,1)\). An einem torischen kritischen Punkt ist die Hesseform in logarithmischen Koordinaten, nach Einschränkung auf \(t=1\),

\[
q\left(6\operatorname{diag}(m_1,m_2,m_3)
-(m_i m_j)_{1\le i,j\le3}\right).
\]

Ihre Determinante beträgt

\[
144q^3\quad\text{beziehungsweise}\quad108q^3,
\]

also niemals null. Alle 36 Punkte sind gewöhnliche Doppelpunkte. Eine singuläre Schnittfläche bleibt trotzdem irreduzibel; ihre Singularitäten erzeugen keine zusätzlichen Flächenkomponenten.

Solche Fälle treten auch in einer glatten Dwork-Vierfalt auf. Zum Beispiel sei

\[
x_1=x_0,\qquad x_3=2x_2.
\]

Dann sind \(A=2\), \(B=65\), \(C=12\psi\). Bei

\[
\psi^3=\frac{65}{16}
\quad\Longrightarrow\quad
\psi^6=\frac{4225}{256}\ne1
\]

hat dieser Schnitt genau 36 gewöhnliche Doppelpunkte, während die ambientale Dworkfaser glatt ist. Der Schnitt bleibt eine irreduzible sextische Fläche der Klasse \(h^2\). Dieses Beispiel liefert deshalb keine neue primitive invariante Flächenklasse.

## 8. Konsequenz für die Hodge-Suche

Jede irreduzible zweidimensionale abgeschlossene Teilvarietät von \(X_\psi\cap L\) ist die ganze Schnittfläche, weil diese selbst irreduzibel und zweidimensional ist. Daher existieren in einem solchen \(L\) keine quadratischen oder kubischen Flächen auf \(X_\psi\). Insbesondere sind Faktorisierungen der Sextikrestriktion in Typen \((2,4)\), \((3,3)\), \((2,2,2)\) und sämtliche sonstigen echten Aufteilungen ausgeschlossen.

Für glattes \(X_\psi\) ist der vollständige Schnitt durch zwei Hyperflächen vom Grad eins die Klasse \(h^2\). Seine primitive Projektion, und daher seine primitive \(G\)-Mittelung, ist null. Die Konstruktion liefert somit auch bei den besonderen 36-knotigen Schnitten keine neue Klasse des offenen invarianten Rang-fünf-Systems.

Der nächste geometrische Ansatz muss mindestens eine dieser Einschränkungen verlassen: allgemeinere lineare \(\mathbf P^3\)-Lagen mit nicht gruppierten Koordinatenformen, Flächen mit größerem linearem Spannraum oder spezielle Komponenten höhergradiger Schnitte. Diese Arbeit liefert weder einen vollständigen Ausschluss aller Quadriken noch einen neu konstruierten invarianten Zyklus.

## 9. Exakte Kontrolle

r17_spezielle_flaechen.py kontrolliert mit rationaler Symbolrechnung:

- die vollständigen vierteiligen Multiplizitätstypen bei vier bis sechs nichtnull Formen;
- die vier gradientenbasierten Potenzrelationen für beide Sextiktypen;
- beide exakten Diskriminantenbedingungen;
- die Phasenfasergrößen 36;
- die Nichtnullreste und Teilerfremdheit im Bewertungsargument;
- die nichtentarteten logarithmischen Hesseformen;
- das angegebene Beispiel in einer glatten Dworkfaser.

Die allgemeinen Irreduzibilitätsaussagen folgen aus den ausgeschriebenen Argumenten. Endliche Rechnungen werden nicht als Ersatz für den geometrischen Quantor oder als formale Verifikation ausgegeben. Kein Neuheitsanspruch gegenüber der Literatur wird erhoben. Der Anschluss an die bisherige Hodge-Suche verwendet die vollständig dokumentierte Betti-Markierung und das Familienlemma aus R16, nicht die allgemeine Hodge-Vermutung.
