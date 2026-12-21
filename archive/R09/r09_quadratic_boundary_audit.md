# R09: vollständige Singularitätenprüfung des quadratischen Büschels

Unabhängige exakte Rechnung, 4. Dezember 2026. Sei

\[
F_\psi=\sum_{i=0}^{5}x_i^6-6\psi\prod_{i=0}^{5}x_i,
\qquad q_\lambda=x_0x_1-\lambda x_2x_3,
\qquad Y_\lambda=V(F_\psi,q_\lambda)\subset\mathbf P^5,
\]

wobei \(\lambda\psi\ne0\) und \(t=\psi^6\ne1\). Setze \(L=\lambda^6\).

## Ergebnis

Die Singularitäten sind genau die folgenden Punkte, und **jeder einzelne ist ein gewöhnlicher Doppelpunkt**:

1. Sechs feste Punkte auf der Vertexgeraden \(x_0=x_1=x_2=x_3=0\), gegeben durch \(x_4^6+x_5^6=0\).
2. Genau 36 weitere Punkte, falls \(\lambda^6=1\), sämtlich auf \(x_4=x_5=0\) mit allen ersten vier Koordinaten ungleich null.
3. Toruspunkte genau für

   \[
   D(L,t)=\bigl(L^2+(6-16t)L+1\bigr)^2-16L(L+1)^2=0.
   \]

   Pro Lösung \((a,b)\) der unten angegebenen Gleichungen gibt es genau 216 Toruspunkte. Für \(t\ne1/4\) sind dies 216 Punkte auf jeder der 24 entsprechenden \(\lambda\)-Fasern. Für \(t=1/4\) gibt es sechs Fasern mit \(\lambda^6=-1\) und je 432 Toruspunkten, sowie zwölf weitere Fasern mit je 216 Toruspunkten.

Die Fälle 2 und 3 sind für die zugelassenen \(\psi\) disjunkt. Somit haben die Fasern insgesamt 6, 42, 222 beziehungsweise 438 Knoten; der letzte Wert tritt nur für \(t=1/4,\ L=-1\) auf. Es gibt keine weiteren Singularitäten am Koordinatenrand.

## Vollständige Randklassifikation

Die Quadrik \(Q_\lambda=V(q_\lambda)\) ist außerhalb ihrer Vertexgeraden glatt. Dort ist ein Punkt von \(Y_\lambda\) genau dann singulär, wenn

\[
\nabla F_\psi=\mu\nabla q_\lambda
\]

für ein \(\mu\in\mathbf C\) gilt.

**Vertex.** Die Gleichung von \(X_\psi\) auf der Vertexgeraden lautet \(x_4^6+x_5^6=0\) und hat sechs verschiedene Lösungen. Im Chart \(x_5=1\) ist an jeder davon \(\partial F_\psi/\partial x_4\ne0\). Nach Elimination von \(x_4\) sind \(x_0,x_1,x_2,x_3\) lokale Koordinaten auf \(X_\psi\), und die Gleichung von \(Y_\lambda\) lautet exakt

\[
x_0x_1-\lambda x_2x_3=0.
\]

Diese quadratische Form hat Rang vier; die sechs Punkte sind ODP.

**Mindestens eine der ersten vier Koordinaten ist null, aber der Punkt liegt nicht auf der Vertexgeraden.** Aus \(q_\lambda=0\) folgt, dass in jedem der Paare \((x_0,x_1)\) und \((x_2,x_3)\) mindestens eine Koordinate null ist. Daher verschwinden sämtliche ersten Ableitungen des Produktterms \(\prod_i x_i\). Aus der Gradientengleichung in den letzten beiden Koordinaten folgt \(x_4=x_5=0\). Eine nichtverschwindende Koordinate unter den ersten vier hat einen verschwindenden Partner: Die zugehörige Ableitung von \(q_\lambda\) ist null, jene von \(F_\psi\) ist jedoch \(6x_i^5\ne0\). Widerspruch. Dieser Fall liefert keine Singularitäten.

**Die ersten vier Koordinaten sind ungleich null, genau eine der letzten beiden ist null.** Die Ableitung von \(F_\psi\) nach dieser Nullkoordinate ist \(-6\psi\) mal dem Produkt der anderen fünf Koordinaten, also ungleich null. Die entsprechende Ableitung von \(q_\lambda\) ist null. Wieder ist Singularität ausgeschlossen.

**Die ersten vier Koordinaten sind ungleich null und \(x_4=x_5=0\).** Die Gradientengleichung, jeweils mit der entsprechenden Koordinate multipliziert, ergibt

\[
x_0^6=x_1^6=a,\qquad x_2^6=x_3^6=-a.
\]

Die sechste Potenz der Quadrikgleichung erzwingt \(L=1\). Umgekehrt wähle für \(L=1\) den Chart \(x_0=1\). Dann sind

\[
x_2^6=x_3^6=-1,\qquad x_1=\lambda x_2x_3,
\]

genau die gesuchten Punkte: 6 mal 6, also 36.

Zur Prüfung ihrer Nichtentartung setze \(x_2=\rho e^u,\ x_3=\sigma e^v\), mit \(\rho^6=\sigma^6=-1\), und eliminiere \(x_1=\lambda x_2x_3\). Weil \(L=1\), wird die lokale Gleichung

\[
(1+x_2^6)(1+x_3^6)+x_4^6+x_5^6
-6\psi\lambda x_2^2x_3^2x_4x_5=0.
\]

Ihr quadratischer Anteil ist

\[
36uv-6\psi\lambda\rho^2\sigma^2x_4x_5.
\]

Er ist nichtentartet. Die 36 Randpunkte sind somit ODP. Die Fallunterscheidung erschöpft den gesamten Koordinatenrand.

## Toruspunkte, Diskriminante und Anzahl

Normiere \(x_5=1\) und schreibe \(M=\prod_i x_i\). Die Gradientengleichung ist im Torus äquivalent zu

\[
\psi M=1,\qquad x_4^6=1,\qquad
x_0^6=x_1^6=a,\quad x_2^6=x_3^6=b,
\]

\[
a+b=2,\qquad a^2=Lb^2,\qquad t(ab)^2=1.
\]

Mit \(r=a/b\) folgt

\[
a=\frac{2r}{1+r},\quad b=\frac{2}{1+r},\quad
(1+r)^4-16tr^2=0,\quad L=r^2.
\]

Dabei sind \(r=0,-1\) ausgeschlossen. Elimination von \(r\) gibt exakt \(D(L,t)\). Die vier \(r\)-Wurzeln sind für \(t\ne0,1\) verschieden, denn die Diskriminante ihres Polynoms ist \(2^{20}t^3(t-1)\). Zwei verschiedene Wurzeln können denselben Wert \(r^2\) nur dann haben, wenn sie \(r\) und \(-r\) sind. Subtraktion der beiden Polynomgleichungen ergibt \(8r(r^2+1)=0\); folglich geschieht dies genau bei \(t=1/4,\ r=\pm i,\ L=-1\). Hier gilt

\[
D(L,1/4)=(L+1)^2(L^2-14L+1).
\]

Jede nichtverschwindende \(L\)-Wurzel hat sechs verschiedene \(\lambda\)-Wurzeln. Für festes \((a,b)\) können \(x_0^6=a,\ x_2^6=b,\ x_3^6=b\) unabhängig gewählt werden. Anschließend sind

\[
x_1=\lambda x_2x_3/x_0,\qquad
x_4=(\psi\lambda x_2^2x_3^2)^{-1}
\]

eindeutig bestimmt. Die übrigen sechsten Potenzen stimmen aufgrund der obigen Gleichungen. Dies liefert genau \(6^3=216\) Punkte. Die beiden \((a,b)\)-Lösungen bei \(L=-1,t=1/4\) sind verschieden und ergeben disjunkte Punktmengen.

Schließlich ist

\[
D(1,t)=256t(t-1)\ne0.
\]

Die Torussingulärfasern fallen also nie mit den zusätzlichen Randfasern \(L=1\) zusammen.

## Nichtentartung sämtlicher Torusknoten

Eliminiere \(x_1=\lambda x_2x_3/x_0\) im Chart \(x_5=1\). Logarithmische lokale Koordinaten \((u,v,w,z)\) für \((x_0,x_2,x_3,x_4)\), zentriert an einem der obigen Punkte, bringen \(F_\psi|_{Q_\lambda}\) in die Form

\[
a e^{6u}+a e^{-6u+6v+6w}
+b e^{6v}+b e^{6w}+e^{6z}+1
-6e^{2v+2w+z}.
\]

Wegen \(a+b=2\) lautet ihre Hesse-Matrix

\[
H=\begin{pmatrix}
72a&-36a&-36a&0\\
-36a&48&36a-24&-12\\
-36a&36a-24&48&-12\\
0&-12&-12&30
\end{pmatrix}.
\]

Eine direkte exakte Determinantenrechnung liefert

\[
\det H=1\,119\,744\,a(2-a)=2^9 3^7ab\ne0.
\]

Insbesondere erzeugt die doppelte \(L\)-Wurzel bei \(t=1/4\) **keine entarteten lokalen Singularitäten**: Es treffen lediglich zwei disjunkte Gruppen von je 216 ODP auf derselben Parameterfaser zusammen.

## Reichweite

Diese Rechnung klassifiziert die Singularitäten der angegebenen Fasern für endliche, von null verschiedene \(\lambda\). Sie behandelt nicht die zusätzlichen Grenzfasern \(\lambda=0,\infty\) und beweist keinen Leray- oder Lokalisierungsschritt. Insbesondere besitzen sämtliche betrachteten Fasern bereits sechs feste Singularitäten; ein Argument mit einer glatten offenen Faserfamilie benötigt zuerst eine geeignete Auflösung und die zugehörige Kontrolle der Kohomologie und Gruppenwirkung.
