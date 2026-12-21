# Eine explizite Geradenfamilie und überstrichene Flächen auf der Dwork-Sextik

6. Dezember 2026. Auf \(X_{10}=\{\sum x_i^6=10\prod x_i\}\) existieren nichtlineare Flächen, die von Geraden überstrichen werden. Im Folgenden werden Geraden über einem ausdrücklich angegebenen algebraischen Erweiterungskörper konstruiert. Für ein festes geordnetes Kreuzverhältnis erhält man **41 472 verschiedene komplexe Geraden, deren sechs Koordinaten auf der Geraden an sechs verschiedenen Punkten verschwinden**. Andere Nullstellenkonfigurationen sind in dieser Zahl nicht enthalten. Die Projektorprüfung der Flächenklassen steht aus.

## Eine Linie direkt aus einem algebraischen Parameter

Sei \(t\) eine beliebige der acht Nullstellen von
\[
 1575t^8-7860t^7+2764828t^6-5042380t^5+7926906t^4
 -5042380t^3+2764828t^2-7860t+1575=0 .
\]
Wähle \(s\) mit \(8s^2=-3t^2+26t-3\) und die beiden geordneten Nullstellen \(a,b\) von \(z^2-sz+t=0\). Setze
\[
 D(z)=z(z^2-1)(z^2-sz+t),\qquad \mathcal R=(0,1,-1,a,b),
\]
\[
 N(z)=-(z^3-sz^2+(t-1)z+s)/6
       -s(z^2-sz+t-1)/15+(1-t)(z-s)/20+s/15 .
\]
Für \(r\in\mathcal R\) setze \(c_r=N(r)/D'(r)\), zusätzlich \(c_\infty=-s(5t+1)/60\). Alle Gewichte sind ungleich null und ihr Produkt ist \(10^{-6}\), wie unten nachgewiesen wird. Wähle sechste Wurzeln \(\lambda_r^6=c_r\), \(\lambda_\infty^6=c_\infty\) mit \(10\prod\lambda=1\). Dies ist möglich, weil das Produkt beliebiger Wurzeln nur um eine sechste Einheitswurzel vom verlangten Produkt abweicht. Die Gleichungen
\[
 [X:Y]\ \longmapsto\
 [\,\lambda_0 X:\lambda_1(X-Y):\lambda_{-1}(X+Y):
       \lambda_a(X-aY):\lambda_b(X-bY):\lambda_\infty Y\,]
\]
geben eine Gerade auf \(X_{10}\). Alle Parameter entstehen durch diese polynomialen Gleichungen und Wurzelziehungen über \(\mathbf Q\).

## Beweis der Identität

Schreibe \(P=Y\prod_{r\in\mathcal R}(X-rY)\). Die Koeffizienten von \(X^{6-j}Y^j\) in \(P\) sind \(0,1,-s,t-1,s,-t,0\). Gesucht ist
\[
 P=\sum_{r\in\mathcal R}c_r(X-rY)^6+c_\infty Y^6 .
\]
Die ersten fünf Koeffizienten schreiben für \(M_j=\sum c_r r^j\) die Werte \(0,-1/6,-s/15,(1-t)/20,s/15\) vor. Lagrange-Interpolation mit \(D(z)/((z-r)D'(r))\) gibt genau das oben aufgeführte \(N(r)/D'(r)\). Die Rekursion aus \(D(r)=0\) ergibt \(M_5=t/6\) genau dann, wenn \(8s^2+3t^2-26t+3=0\). Unter dieser Bedingung erhält man \(M_6=s(5t+1)/60\). Der Wert für \(c_\infty\) liefert den letzten Koeffizienten.

Für das Produkt der Gewichte gilt exakt
\[
 q(t)=c_\infty\frac{\operatorname{Res}_z(D,N)}
                        {\operatorname{Res}_z(D,D')}
 =-\frac{(t-1)^2(t+5)(5t+1)(3t^2-26t+3)(21t^2+10t+21)}
 {4665600000\,t^2(11t^2-10t+11)^2}.
\]
Der primitive Zähler von \(10^6q(t)-1\) ist bis auf das Vorzeichen das oben gedruckte Polynom. PARI/GP 2.17.2 prüfte die Resultanten exakt. Das Polynom ist über \(\mathbf Q\) irreduzibel, separabel und hat keine gemeinsame Nullstelle mit dem Nenner, dem Quadrat der Diskriminante von \(D\) nach Einsetzen der Konikrelation oder \(3t^2-26t+3\). Somit sind alle fünf endlichen Knoten verschieden und \(s\ne0\). Aus der Identität für \(P\) und \(10\prod\lambda=1\) folgt die Originalgleichung der Sextik auf der gesamten Geraden. Ausgeführte PARI-Rechnung

## Zahl der Geraden und positiver Flächenkandidat

Acht verschiedene \(t\), jeweils zwei \(s\) und zwei Reihenfolgen von \(a,b\), ergeben 32 geordnete Nullstellenkonfigurationen bei den ersten vier vorgegebenen Werten \((0,1,-1,\infty)\) in der gewählten Koordinatenreihenfolge. Für jede Konfiguration gibt es \(6^5\) Wurzelwahlen mit dem vorgeschriebenen Produkt. Die gemeinsame projektive Skalierung durch \(\mu_6\) identifiziert je sechs davon. Weitere Identifikationen sind ausgeschlossen: Eine Reparametrisierung derselben Geraden muss die markierten Nullstellen jeder einzelnen der sechs festen Koordinaten erhalten. Bereits drei fest normierte verschiedene Punkte legen die Reparametrisierung eindeutig fest. Die Zahl der Geraden in diesem offenen, markierten Schnitt ist daher \(32\cdot6^4=41472\).

Der Raum aller Geraden in \(\mathbf P^5\) ist die acht­dimensionale Grassmannsche \(\operatorname{Gr}(2,6)\). Die Einschränkung eines sextischen Polynoms auf eine Gerade hat sieben Koeffizienten. Lokal ist das Schema der in \(X_{10}\) enthaltenen Geraden daher durch sieben Gleichungen in Dimension acht ausgeschnitten. Durch jede der konstruierten Geraden geht nach dem Höhensatz eine mindestens eindimensionale Komponente. Man wählt darauf eine irreduzible projektive Kurve, gegebenenfalls durch allgemeine Schnitte durch den betrachteten Punkt, und schließt die universelle Geradenfamilie darüber ab. Ihr Bild auf \(X_{10}\) hat Dimension zwei: Ein irreduzibles eindimensionales Bild könnte nicht unendlich viele verschiedene projektive Geraden enthalten. Dies liefert einen wirklichen algebraischen Flächenzyklus.

Es gibt auch eine lokale konstruktive Variation. Ersetze den fest vorgegebenen Knoten \(-1\) durch eine Variable \(\nu\). Solange alle Knoten verschieden sind, hängen die interpolierten Gewichte regulär von ihnen ab. Bei \(\nu=-1\) ist die Ableitung der Konik nach \(s\) ungleich null. Nach Eliminieren von \(s\) ist die zweite Gleichung wegen der einfachen Nullstelle des Polynoms achten Grades ebenfalls transversal. Somit lassen sich \(s,t\) lokal analytisch mit \(\nu\) fortsetzen. Die so durchlaufene Geradenfamilie liegt auf einer algebraischen Komponente der expliziten Gleichungen. Ob sich diese Komponente bei \(k=10\) von einer für benachbarte \(k\) fortsetzbaren Gesamtkomponente abspaltet und welche Schnittzahl ihr Signaturanteil hat, bleibt offen.

## Unabhängige Kontrolle am Originalpolynom

Über \(\mathbf F_{11}\) fand eine zweite Rechnung mit linearer Algebra die Knoten \(0,1,10,8,2,\infty\) und die Skalare \(7,8,8,8,9,8\) in genau dieser Reihenfolge. Das Skript setzte alle zwölf projektiven Punkte der Geraden in die ursprüngliche Sextik ein. Die Existenz und die Zahl über \(\mathbf C\) beruhen auf der exakten Konstruktion oben. Unabhängiges Prüfskript
