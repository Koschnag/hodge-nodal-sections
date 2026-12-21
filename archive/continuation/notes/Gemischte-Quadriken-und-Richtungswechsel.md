# Zwei Versuche mit gemischten Quadriken und die Entscheidung zum Richtungswechsel

## Eliminierte Quadriken

Setze \(q_1=x_0x_1-a x_2x_3,\quad q_2=x_0x_2-bx_3x_4-dx_5^2\). Auf dem Torus \(x_3=1\) erhält man
\[
 (x_0,\dots,x_5)=(s,at/s,t,1,(st-du^2)/b,u).
\]
Wir haben versucht, den Schnitt \(F_{10}=q_1=q_2=0\) in Flächenkomponenten zu spalten. Für die sechs unten aufgeführten Parameter ist sein offener Teil geometrisch irreduzibel. Damit gibt es hier keine besondere Toruskomponente mit \(D>0\). Dies ist ein gezieltes Ergebnis für sechs Tupel.

Der geklärte Zähler \(f=s^6b^6F_{10}\) hat als Polynom in \(u\) Grad zwölf, Leitkoeffizient \(s^6d^6\), und bei \(s=0\) den Wert \(b^6a^6t^6\). Deshalb hat er über \(\mathbf F_{11}[s,t]\) Inhalt eins für alle sechs Tupel. Für jedes Tupel gibt die Tabelle zuerst eine Spezialisierung \((s,t)\), für die \(f\) über \(\mathbf F_{11}\) irreduzibel vom Grad zwölf ist. Ein positiver \(u\)-Grad jedes hypothetischen primitiven Faktors bleibt bei dieser Spezialisierung erhalten, da das Produkt seiner Leitkoeffizienten dort ungleich null ist. Dies beweist die Irreduzibilität des dreivariablen Polynoms über \(\mathbf F_{11}\). Die nächste Spalte gibt einen glatten rationalen Punkt auf demselben Polynom über \(\mathbf F_{11}\) und die letzte seine \(u\)-Ableitung an.

| \((a,b,d)\) | Irreduzible Spezialisierung | Glatter Punkt \((s,t,u)\) | \(\partial_u f\) modulo 11 |
|---|---|---|---|
| (1,1,1) | (2,10) | (1,1,9) | 4 |
| (1,2,1) | (2,7) | (1,2,2) | 6 |
| (2,1,1) | (1,4) | (1,3,4) | 6 |
| (1,1,2) | (1,4) | (1,1,5) | 10 |
| (2,3,1) | (1,9) | (1,1,3) | 7 |
| (3,2,1) | (2,1) | (1,2,8) | 7 |

Wäre das irreduzible Polynom über dem algebraischen Abschluss zerlegbar, dann permutierte Frobenius die geometrischen Komponenten transitiv. Ein rationaler Punkt auf einer davon läge auf allen und wäre singulär. Der glatte Punkt beweist somit absolute Irreduzibilität. Nach Homogenisieren hat die Reduktion denselben Gesamtgrad 18 wie in Charakteristik null (der Term \(s^6d^6u^{12}\) bleibt erhalten). Die Menge der Produkte zweier Formen fixierter positiver Grade ist projektiv abgeschlossen; äquivalent kann man eine angenommene Faktorisierung nach einer endlichen Erweiterung mit primitiven Koeffizienten an einer Stelle über 11 reduzieren. Absolute Irreduzibilität geht daher in diesem Fall von der Reduktion auf Charakteristik null über. Der gesamte Schnittzyklus zweier Quadriken auf \(X_{10}\) hat Klasse \(4h^2\), sobald der Schnitt rein von Kodimension zwei ist. Auf dem Rand liegt jede Flächenkomponente in einer Fermatdreifaltigkeit \(x_i=0\), mit verschwindendem \(e\)-Bild. Für diese konkreten Quadriken enthält der Rand keine dreidimensionale Komponente: Eine solche wäre eine ganze irreduzible Fermatdreifaltigkeit \(x_i=0\), auf der bereits \(q_1\) nicht identisch verschwindet. Die einzigartige Hauptkomponente hat daher ebenfalls \(e=0\). Ausgeführtes Suchprogramm

## Unabhängiger Ansatz über zwei Kegelschnitte

Die Quadriken \(\sum u_i^2=\sum v_i^2=0\) wurden mittels verschiedener invertierbarer \(2\times2\)-Matrizen in den drei Koordinatenpaaren gemischt. Beispielsweise ergaben sich \(x_0^2+(x_1-x_4)^2+x_2^2=0\) und \(x_3^2+x_4^2+(x_5-2x_2)^2=0\). Die Parametrisierung der beiden Nullkegel liefert ein Polynom vom Grad zwölf in vier Variablen. In fünf asymmetrischen Testfällen blieb es bei \(k=10\) und \(k=15/2\) über \(\mathbf Q\) irreduzibel; der ungemischte Kontrollfall zerfiel bei beiden Werten in zwei Faktoren vom Grad sechs. Die Rückmultiplikation wurde exakt ausgeführt. Diese fünf rationalen Faktorisierungen allein entscheiden die geometrische Irreduzibilität über \(\mathbf C\) nicht. Bei der Prüfung der Decktransformation korrigiert Version 2 einen Vergleich zwischen verschiedenen Koeffizientendomänen. Matrixliste, Quelltext und Rohresultate

## Verworfenes Kriterium und offene Existenzaufgabe

Eine weitere Rechnung schlug drei geordnete Paare mit Summen \(a,a,k-2a\) und Diskriminanten \(u,v,uv\) vor. Die Bedingungen lauten \(((k-2a)^2-uv)(a^2-u)(a^2-v)=64\). Bei \(k=10\) liefert \(a=3,u=8,v=10\) einen konkreten Punkt. Die Identität \(\Delta_1\Delta_2\Delta_3=(uv)^2\) gilt jedoch schon mit variablem \(k\). Für die fehlende spezielle Komponente gibt dieser Punkt keinen Nachweis. Das Alternieren von Gleichungen oder die bloße Verschiedenheit zweier Flächen als Mengen berechnet keine alternierende Kohomologieklasse.

Die beiden gezielten Quadrikversuche werden nicht als Parameterlisten fortgeschrieben. Auf der konstruktiven Seite liegen nun der globale offene Fano-Ansatz aus Notiz 8184 und der Detektor aus Notiz 8152 vor. Im Fano-Modell ist die offene Aufgabe die Identifikation eines bei \(k=10\) besonderen geometrischen Bestandteils samt Bildzyklus. Ein anderer sinnvoller Suchraum sind niedriggradige Matrixfaktorisierungen mit tatsächlich verschiedenen Flächenkomponenten, bei denen ein Vergleich benachbarter Fasern bereits in den Ansatz eingeht. Die beiden Beweisverpflichtungen bleiben die Konstruktion und der unabhängige positive Schnittnachweis. Fano-Ansatz · Schnittzahl
