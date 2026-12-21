# R19: Unabhängiger Audit der ergänzenden Geometrie

## Urteil und exakte Reichweite

Geprüft wurden `r19_zyklen_versuch.md`, das gesamte zugehörige Skript und das gespeicherte Zertifikat. **Es wurde keine mathematische Lücke in den drei hervorgehobenen Aussagen gefunden.** Die universellen Aussagen beruhen auf den geschriebenen Argumenten; das Skript bestätigt die expliziten Polynomidentitäten und Resultanten, beweist diese universellen Aussagen aber nicht allein.

Der wichtigste Vorbehalt ist sprachlich: Bewiesen ist die Irreduzibilität aller Schnitte **innerhalb der ausdrücklich definierten Einparameterfamilie** \(L_\kappa\), \(\kappa\in\mathbf P^1\), und ihrer durch Automorphismen erhaltenen Bilder. Es ist kein Satz über sämtliche \(\mathbf P^3\subset\mathbf P^5\). In der vorliegenden Notiz wird diese Einschränkung korrekt genannt; sie muss im Hauptbericht erhalten bleiben.

Alle allgemeinen Aussagen benötigen \(\psi\ne0\) und \(\psi^6\ne1\). Sie gelten damit insbesondere für \(\psi=5/3\), ebenso für die nun analytisch behandelte Zeile 11. Ein allgemeiner Ausschluss algebraischer Flächen oder ein Gegenbeispiel zur Hodge-Vermutung folgt daraus nicht.

## 1. Irreduzibilität der angegebenen P³-Schnitte

Die Parametrisierung und die beiden Koeffizienten \(F_0,F_1\) stimmen. Die Fallunterscheidung ist vollständig:

* **\(1+\kappa^6\ne0\), regulärer Ebenenschnitt.** Das Gradientenargument zeigt korrekt, dass \(x^6+y^6+z^6-\lambda x^2y^2z^2\) bei \(\lambda^3\ne27\) glatt ist. Ein glatter ebener projektiver Divisor ist irreduzibel. Bei einer homogenen Faktorisierung des gesamten Sextikpolynoms bleiben beide Faktoren nach \(t=0\) nichtnull und gleichgradig; ein positiver homogener Grad kann dabei nicht zu einem konstanten Faktor werden. Der Schluss auf Irreduzibilität ist daher zulässig.
* **\(\lambda^3=27\).** Die drei Koniken sind verschieden und glatt. Die Quadratabbildung ist an ihren paarweisen Schnittpunkten unverzweigt; jedes Paar hat vier Punkte ohne Nullkoordinaten, und es gibt keinen dreifachen Schnittpunkt. Nach Normierung gelten \(x^6=y^6=z^6=1\) und \(P^2=\eta^{-1}\), wodurch die angegebene Formel für \(F_1\) exakt folgt. Ihr Vorfaktor kann unter den Hypothesen nicht verschwinden. Für jedes Konikenpaar ist mindestens einer der vier Werte \(1/x\pm1/y\pm1/z\) nichtnull. Jede nichttriviale Aufteilung der drei Koniken würde dagegen an allen Schnittpunkten eines getrennten Paares \(F_1=0\) erzwingen. Der Widerspruch schließt sämtliche Faktorgrade ein, nicht nur einen Quadrikfaktor.
* **\(1+\kappa^6=0\).** Die beiden spezialisierten Faktoren müssen Monome sein. Die drei nichtnull Jetwerte an den Koordinatenecken zwingen die Exponententripel genau zu \((0,0,0)\) oder \((2,2,2)\); einer der homogenen Faktoren wäre konstant. Auch dieser degenerierte Ebenenschnitt ist damit vollständig behandelt.
* **\(\kappa=\infty\).** Der Grenzraum hat \(x_0=x_1=x_2\) und wird durch Blocktausch auf \(L_0\) abgebildet. Der Schluss folgt aus der Symmetrie der Sextik.

Die so bewiesene Irreduzibilität eines Polynoms über \(\mathbf C\) liefert Reduziertheit. Die Klasse des Schnittes ist durch die beiden linearen Gleichungen \(h^2\); sein primitiver gemittelter Anteil ist null. Über andere P³-Lagen ist damit nichts entschieden.

## 2. Kummerargument für die Segre-Fläche

Die Aussagen über Bewertungen sind korrekt, wenn — wie üblich — auf einer affinen Karte am generischen Punkt der betreffenden Primdivisoren gearbeitet wird. Dort sind die homogenen Ausdrücke echte rationale Funktionen; Änderungen der Trivialisierung beeinflussen die Quadrat- beziehungsweise Kubusfrage nicht.

Für die quadratische Gleichung in \(v=r^3\) ist die Diskriminante bis auf Quadrate

\[
D=-(S-3\psi P^2)(S+3\psi P^2).
\]

Beide Sextikdivisoren sind glatt und irreduzibel: Das bereits bewiesene Glattheitskriterium lässt Singularitäten nur bei \(\psi^3=1\) beziehungsweise \(\psi^3=-1\) zu. Bei \(\psi\ne0\) sind die beiden Divisoren verschieden. Ihre Bewertungen in \(D\) sind jeweils eins, also ist \(D\) kein Quadrat und die Erweiterung \(E/K\) hat Grad zwei.

Am generischen Punkt von \(S=0\) ist \(P\) eine Einheit und \(S\) ein Uniformisierer. Für \(\beta=S\alpha\) hat

\[
\beta^2-6\psi P^2\beta+S^2=0
\]

zwei verschiedene Restklassenwurzeln. Nach Henselisierung sind die beiden Zweige unverzweigt. Auf dem Zweig bei null ist \(\beta-6\psi P^2\) eine Einheit; die Gleichung erzwingt \(v(\beta)=2\). Auf dem anderen Zweig gilt \(v(\beta)=0\). Folglich hat \(\alpha\) die Bewertungen \(1\) und \(-1\). Damit ist \(\alpha\) kein Kubus in \(E\). Ein kubisches Polynom ist genau dann reduzibel, wenn es eine Wurzel besitzt; also ist \(T^3-\alpha\) irreduzibel. Der Grad des gesamten Funktionenkörpers ist sechs.

Der globale Schluss ist ebenfalls korrekt. Die Koeffizienten besitzen keinen gemeinsamen Primdivisor. Vertikale Fasern von Dimension eins können nur über der endlichen Menge \(S=P=0\) auftreten und sind keine Flächenkomponenten. Als Cartierdivisor auf der glatten Segre-Dreifalt ist die Fläche Cohen–Macaulay, damit ohne eingebettete Komponenten. Zusammen mit generischer Reduziertheit folgt die Reduziertheit überall. Somit ist \(Y_\psi\) integral.

## 3. Glattheit und K3-Eigenschaft des (3,2)-Modells

Schreibe auf der Karte \(V=1\)

\[
f=(1+u^2)S_3(q)-6\psi uP_3(q),
\quad S_3=\sum q_i^3,\quad P_3=q_0q_1q_2.
\]

Die im Originaltext knapp behandelten Randfälle lassen sich vollständig prüfen:

* Bei \(UV=0\) liefert die glatte Fermatkubik eine nichtnull Ableitung in den \(q\)-Richtungen.
* Bei \(1+u^2=0\) gilt \(P_3=0\). Ist genau eine \(q\)-Koordinate null, ist die Ableitung nach dieser Koordinate nichtnull. Sind zwei null, ist \(S_3\ne0\), und \(\partial f/\partial u=2uS_3\ne0\).
* Im übrigen Bereich kann eine Singularität in den \(q\)-Richtungen nur an einer singulären Hessekubik auftreten. Hier sind alle \(q_i\ne0\), und mit \(\mu=2\psi u/(1+u^2)\) gilt \(\mu^3=1\). Die Basisableitung vereinfacht sich zu

\[
\frac{\partial f}{\partial u}
=\frac{6\psi P_3(u^2-1)}{1+u^2}.
\]

Ihr Verschwinden erzwingt \(u^2=1\), zusammen mit \(\mu^3=1\) also \(\psi^6=1\). Dieser Fall ist ausgeschlossen.

Adjunktion liefert das triviale kanonische Bündel. Aus

\[
0\longrightarrow\mathcal O(-3,-2)\longrightarrow\mathcal O
\longrightarrow\mathcal O_{K_\psi}\longrightarrow0
\]

und Künneth folgen \(H^0(\mathcal O_{K_\psi})=\mathbf C\) und \(H^1(\mathcal O_{K_\psi})=0\): Die relevanten Gruppen \(H^1,H^2\) von \(\mathcal O(-3,-2)\) auf \(\mathbf P^2\times\mathbf P^1\) verschwinden. Die glatte Fläche ist somit zusammenhängend und eine K3-Fläche.

Die Potenzabbildung ist endlich. Über dem dichten offenen Torus besitzt sie genau \(4\cdot3=12\) verschiedene Urbilder. Da die Gleichung von \(Y_\psi\) genau das Urbild der K3-Gleichung ist, ist der behauptete generische Covergrad zwölf korrekt.

## 4. Klassen und Grenze der Korrespondenz

Die Segre-Dreifalt hat Klasse \(3H^2\) in \(\mathbf P^5\). Ihr properer Schnitt mit der Sextik besitzt deshalb Klasse \(3h^2\), Grad 18 und primitiven gemittelten Anteil null. Die Irreduzibilität verhindert eine Aufteilung dieser Gesamtklasse in die erhofften separaten Flächenkomponenten.

Der Graph von \(Y_\psi\to K_\psi\) und \(Y_\psi\hookrightarrow X_\psi\) hat Kodimension vier in \(K_\psi\times X_\psi\). Seine Wirkung ist daher
\(H^i(K_\psi)\to H^{i+4}(X_\psi)\).
Insbesondere gelangt \(H^2(K_\psi)\) nach \(H^6(X_\psi)\); auf \(H^0\) entsteht die Klasse \([Y_\psi]=3h^2\). Hier fehlt kein Faktor zwölf: Die Projektion des Graphen nach \(X_\psi\) ist die Einbettung von \(Y_\psi\), nicht die zwölfblättrige Abbildung nach \(K_\psi\).

**Abschließende Reichweite:** Ein konkreter geometrischer Ansatz ist für alle angegebenen Parameter entschieden. Andere P³-Lagen, andere determinantal definierte Flächen, eine Korrespondenz anderer Dimension und die Algebraizität der separat nachgewiesenen Hodgeklasse bleiben offen. Die Diskriminanten-Quadratklasse 19 ist korrekt, rechtfertigt aber keine motivische oder Asai-Identifizierung.
