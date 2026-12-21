# Unabhängige Gegenprüfung: Ausschluss von Ebenen mit zusätzlicher Fermat-Linie

Datum: 5. Dezember 2026. Keine Aussage über die allgemeine Hodge-Vermutung; keine wissenschaftliche Priorität behauptet.

## Präzise Aussage

Sei F ein algebraisch abgeschlossener Körper der Charakteristik null. Seien f_0,...,f_4 binäre Quadriken, deren zehn projektive Nullstellen verschieden sind und die einen dreidimensionalen Raum aufspannen. Nach unabhängiger Skalierung sei

    Sum_i f_i^5 = 0.

Setze V=span(f_i^5), P=Produkt_i f_i und nehme P in V an. Dann enthält die von der glatten Konik C=[f_0:...:f_4] aufgespannte Ebene Lambda **keine Gerade der Fermatquintik** X: Sum_i x_i^5=0.

Damit ist der zur Konik residuale ebene kubische Faktor geometrisch irreduzibel. Diese Aussage erfordert nicht einmal ausdrücklich dim V=4, ist also unter den im Auftrag verlangten Voraussetzungen insbesondere anwendbar.

## Verwendeter bekannter Primärsatz und seine Grenze

Anca Mustata, *Singular plane sections and the conics in the Fermat quintic threefold*, arXiv:2111.01588 v2, Corollary 7.1, PDF-Seite 22, klassifiziert Ebenen, die sowohl eine glatte Konik als auch eine Gerade auf X enthalten: Sie liegen in den Automorphismenbahnen von Examples 2.1 und 2.2 (PDF-Seiten 4–5). Die Automorphismen sind Koordinatenpermutationen und fünfte Einheitswurzelphasen. Diese erhalten Wurzeldisjunktheit und die Eigenschaft P in V.

Quelle: https://arxiv.org/pdf/2111.01588

Der unmittelbar anschließende Absatz erklärt ausdrücklich, dass die gesamte Lösungsmenge nicht systematisch klassifiziert wird. Corollary 7.1 ist somit **kein vollständiger Klassifikationssatz für alle Koniken**. Bruce Reznick, arXiv:1903.11569, Theorem 1.7 betrifft vier Formen; §5.3 (PDF-Seite 24) weist auf zusätzliche Schwierigkeiten für mehr als vier Formen hin. Aus keiner dieser Quellen folgt direkt der Ausschluss des gesamten Fünfträgerastes.

Für allgemeines F folgt der gebrauchte komplexe Primärsatz durch Einbettung des endlich erzeugten Koeffizientenkörpers in C und algebraischen Abschluss/Nullstellensatz; alle Existenz-, Gleichheits- und Offenheitsbedingungen sowie die Normalformtransformation sind algebraisch über Qbar. Man kann den folgenden Beweis alternativ zunächst nur über C verwenden, was für das komplexe Hodge-Ziel genügt.

## Vollständige eigene Herleitung des Ausschlusses

**Example 2.1:** Die Ebenengleichung c x_3 = b x_4 erzwingt auf C proportionale Koordinatenformen oder eine identisch verschwindende Koordinate, sofern (b,c)!=(0,0). Für b=c=0 gilt a!=0; die andere Ebenengleichung c(x_0+x_1+x_2)=a x_4 erzwingt dann x_4=0. Beides widerspricht den zehn disjunkten einfachen Nullstellen. Dies betrifft jede Konik der jeweiligen Ebene, nicht nur den in Example 2.1 herausgestellten Faktor. Dieser Fall scheidet aus.

**Example 2.2:** Nach Permutation/Phasen und Wahl linearer Ebenenkoordinaten s,t,z haben die fünf Koordinaten die Form

    f_0=s+t, f_1=s-t, f_2=k s+z, f_3=k s-z, f_4=m s,

wobei k m != 0 gilt. Hier ist ausdrücklich zu begründen, warum nicht nur die angezeigten Beispielkoniken, sondern **jede** glatte Konik in einer solchen Ebene erfasst wird, da Corollary 7.1 Ebenen klassifiziert:

Die Ebenen in Example 2.2 haben die Gleichungen

    a^2(x_0+x_1)=b^2(x_2+x_3),   b x_4=c(x_0+x_1),
    a^10+b^10-4b^5c^5=0.

Die Offenheitsbedingungen erzwingen a b c !=0. Für a=0,b!=0 wären x_2,x_3 proportional; für b=0 erzwingt die Parameterkurve a=0 und daher c!=0, sodass x_0+x_1=0 gilt; für c=0,b!=0 ist x_4=0. Auch ein Grenzwert einer Ebene am Basispunkt a=b=0,c!=0 erfüllt weiterhin x_0+x_1=0, da die zweite Ebenengleichung dort nicht verschwindet. Solche Grenzen sind somit ebenfalls ausgeschlossen.

Auf dem verbleibenden Bereich setzen wir k=a^2/b^2 und m=2c/b. Die Parameterkurve wird

    m^5=8(1+k^5).

Wähle rho mit rho^2=-k. Die vollständige Einschränkung des Fermatpolynoms auf die Ebene faktorisiert exakt als

    F|Lambda = 10 s Q_+ Q_-,
    Q_+ = t^2+s^2+rho(z^2+k^2s^2),
    Q_- = t^2+s^2-rho(z^2+k^2s^2).

Wegen rho!=0 sind Q_+ und Q_- nicht proportional. Ihre t^2- und z^2-Koeffizienten sind von null verschieden. Falls einer ihrer s^2-Koeffizienten 1+rho*k^2 beziehungsweise 1-rho*k^2 verschwindet, folgt k^5=-1 und damit m^5=0, im Widerspruch zur Offenheitsbedingung. Also sind Q_+ und Q_- auf diesem gesamten Bereich **beide glatt, irreduzibel und verschieden**. In der eindeutigen Faktorisierung von F[s,t,z] muss jede irreduzible Konikgleichung, die F|Lambda teilt, zu Q_+ oder Q_- proportional sein. Es gibt dort somit keine weitere glatte Konik; Zusammenfallen oder Zerfallen der beiden Faktoren ist unter den Offenheitsbedingungen ausgeschlossen.

Jede zulässige Konik in einer Example-2.2-Ebene lässt sich deshalb schreiben als

    z^2=A s^2+B t^2.

Ihre Glattheit erzwingt A B != 0. Die drei Ebenenkoordinaten sind unabhängig. Der homogene Koordinatenring der Konik ist R=F[s,t,z]/(z^2-A s^2-B t^2). Gleichheit binärer Formen auf der Parametrisierung ist gleichbedeutend mit Gleichheit in R; die Konik ist glatt und ihre Parametrisierung ein Isomorphismus von P1 auf C.

Reduktion der Fermatgleichung modulo der Konik ergibt

    Sum f_i^5 = E0 s^5 + 20 E2 s^3 t^2 + 10 E4 s t^4,
    E4=1+k B^2,
    E2=1+k B(k^2+A),
    E0=2+2k^5+20k^3 A+10k A^2+m^5.

Die drei Monome sind in R unabhängig. Also E4=E2=E0=0. Aus E4 folgt k B^2=-1 und insbesondere kB!=0; daraus und E2 folgt A=B-k^2.

Die beiden Involutionen t -> -t und z -> -z wirken auf R. Das Produkt P ist invariant unter beiden. Der antiinvariante Anteil von f_0^5,f_1^5 ist f_0^5-f_1^5, ein von null verschiedenes Polynom (t^5-Koeffizient 2). Der antiinvariante Anteil von f_2^5,f_3^5 ist f_2^5-f_3^5; nach Reduktion ist sein z t^4-Koeffizient 2 B^2 !=0. Die zwei Anteile gehören verschiedenen Charakterräumen an und können sich nicht gegenseitig aufheben. Deshalb ist

    V^(Z2 x Z2) = span(U, Vpair, m^5 s^5),
    U=f_0^5+f_1^5=2s^5+20s^3t^2+10st^4,
    Vpair=f_2^5+f_3^5.

Wegen U+Vpair+m^5s^5=0 und m!=0 ist dieser Raum genau span(U,s^5). Das ist eine zweidimensionale Aussage, denn U hat den von null verschiedenen st^4-Koeffizienten 10.

Andererseits

    P=m s(s^2-t^2)((k^2-A)s^2-Bt^2).

Damit P in span(U,s^5) liegen kann, müssen die Koeffizienten von s^3t^2 und st^4 das Verhältnis 2 haben. Diese notwendige und hinreichende Bedingung für die beiden betreffenden Koeffizienten ist

    k^2-A+3B=0.

Mit A=B-k^2 ergibt sich B=-k^2 und A=-2k^2. Nun gibt E4 die Gleichung k^5=-1. Einsetzen in E0 liefert m^5=0. Das widerspricht m!=0. Der gesamte zulässige Example-2.2-Fall ist ausgeschlossen.

**Residualkubik:** Die Ebene Lambda ist nicht ganz in der glatten Fermatquintik enthalten. Allgemein kann eine glatte Hypersurface in P4 vom Grad >=2 keine Ebene enthalten: Aus F=x_3 G+x_4 H würden die beiden positiven-Grad-Formen G|Lambda,H|Lambda auf P2 eine gemeinsame Nullstelle besitzen, die eine Singularität wäre. Hier ist F|Lambda also ein nichtnull Vielfaches Q*R_3 der irreduziblen Konikgleichung. Wäre R_3 über F reducibel, so hätte R_3 als Kubik einen linearen Faktor, also enthielte Lambda eine Gerade von X. Dies wurde ausgeschlossen. Also ist R_3 irreduzibel. Insbesondere enthält F|Lambda auch keinen Faktor Q^2 (denn dann wäre R_3=Q*L).

## Tatsächlich ausgeführte exakte Prüfung

`line_plane_exclusion.py` prüft zusätzlich die vollständige Ebenenfaktorisierung modulo rho^2+k und m^5-8(1+k^5), reduziert Fermatpolynom und Produkt im Konikring und kontrolliert alle Koeffizientenidentitäten sowie beide Nichtverschwindenszeugnisse. Über QQ wird für (E4,E2,E0,k^2-A+3B) mit lexikographischer Variablenordnung (A,B,m,k) die reduzierte Groebnerbasis

    [A+2k^2, B+k^2, m^5, k^5+1]

berechnet. Mit der zusätzlichen Gleichung m*n-1 ergibt sich die Einheitsbasis [1]. Dies ist eine exakte Idealrechnung, keine endliche Punktsuche. Sie prüft den algebraischen Normalformteil, nicht den externen Klassifikationssatz oder dessen Reichweite.

## Weiterhin offen / genau nächster Test

Es bleibt der volle Fünfträgerast, dessen zugehörige Fermat-Ebene einen irreduziblen residualen Kubikfaktor besitzt. Konkret: in der allgemeinen Fünfquadriken-Konfiguration die beiden Teilbarkeiten Sum f_i^5=Q R_3 und Sum lambda_i f_i^5-P=Q S_3 in Ebenenkoordinaten unter Irreduzibilität von R_3 und sämtlichen ursprünglichen Offenheitsbedingungen prüfen. Der Ausschluss der linearen Residualkomponente ist vollständig; er gibt weder die Nichtexistenz der verbleibenden Konfigurationen noch einen Chow-Spursatz.
