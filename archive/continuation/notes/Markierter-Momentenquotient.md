# Exakter Momentenquotient mit derselben markierten Henselstelle – Endfassung

6. Dezember2026. Positiver algebraischer Reduktionsschritt zur in [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) markierten Kegelschnittkomponente. Diese Endfassung präzisiert den Grundring und die Wahlzahl gegenüber Notiz 8575. Unabhängige QS D bestätigt den Identitätsbeweis, den lokalen markierten Keim und die nachfolgend abgegrenzten Rechentests. Die endliche Kongruenzprüfung, die Hensel-Eindeutigkeit und der bislang erfolglose globale Gröbnerlauf werden getrennt.

## 1. Sechs Gleichungen statt der ursprünglichen sieben

Die universellen polynomialen Identitäten und das algebraische Modell werden über Z[1/30] formuliert, insbesondere über Q oder Z17. Die nachfolgenden Hensel-Aussagen betreffen Z17. Zusätzlich werden die jeweils genannten algebraischen Faktoren invertiert. Im balancierten Chart seien w=b²=1/a, T=D²=w*d² und

q=(1+bs+s²,1-bs+s²,E+Ds+cs²,E-Ds+cs²,G+fs²,I+hs²).

Damit E=w*e,G=w*g,I=w*i. Auf GI!=0 setze
P=GI, r=f/G, t=h/I, u=r+t, v=r*t, Delta=u²-4v.
Der zweite Wurzelnamen t in diesem Abschnitt ist eine Hilfsvariable, nicht der Kurvenparameter.

Schreibe x=s² und definiere

K(x)=10P*((1+x)²-wx)*((E+cx)²-Tx)*(1+ux+vx²)
-2*((1+x)^6+15wx(1+x)^4+15w²x²(1+x)²+w³x³)
-2*((E+cx)^6+15Tx(E+cx)^4+15T²x²(E+cx)²+T³x³).

Setze M_j=[x^j]K(x)/binom(6,j), j=0,...,6. Das neue algebraische Kurvenmodell hat Parameter w und sechs Variablen (E,c,T,P,u,v). Seine sechs Gleichungen sind

M_(j+2)-u*M_(j+1)+v*M_j=0, j=0,...,4,
u*M0*M1-v*M0²-M1²=P^6*(u²-4v).

Die Nenner teilen Produkte aus2,3,5 und sind über Z17 Einheiten. saturation-equations.json enthält alle vollständig expandierten, nennerbereinigten Gleichungen und alle sieben M_j; marked_saturation.py ist ihr reproduzierbarer Generator.

## 2. Universeller Identitätsbeweis und exakte Rückrichtung

Für ursprüngliche Quadriken seien X=G^6,Y=I^6. Dann ist
M_j=X*r^j+Y*t^j.
Diese Momente erfüllen identisch die fünf Rekurrenzen, weil r,t die Wurzeln von Z²-uZ+v sind. Außerdem gilt identisch
u*M0*M1-v*M0²-M1²=X*Y*(r-t)²
=P^6*Delta.
Der Generator prüft beide Identitäten über dem rationalen Polynomring, nicht nur modular.

Umgekehrt nehme einen Punkt des reduzierten Modells mit P*Delta*T!=0 und w!=0. Wähle die beiden verschiedenen Wurzeln r,t von Z²-uZ+v und setze

X=(M1-t*M0)/(r-t),
Y=(r*M0-M1)/(r-t).

Die sechste Gleichung gibt XY=P^6, daher X,Y!=0. Wähle G mit G^6=X, setze I=P/G sowie f=rG,h=tI. Dann I^6=Y. Aus der Rekurrenz und den ersten zwei Momenten folgt induktiv M_j=X*r^j+Y*t^j für alle j=0,...,6. Damit verschwinden exakt alle sieben Koeffizienten von F(q).

Im ursprünglichen Chart rekonstruiert man
a=1/w, e=E/w, g=G/w, i=I/w, c=c und d²=T/w.
Die Vorwärtsabbildung lautet
E=w*e, T=w*d², P=w²*g*i,
u=f/(w*g)+h/(w*i), v=f*h/(w²*g*i).

Über dem bereits festgelegten Grundring Z[1/30], also mit invertierbaren2,3 und5, ist diese Rekonstruktion auf P*Delta*T*w!=0 eine endliche étale Überlagerung: zwei Wahlen für r/t, sechs für G und zwei für d. Über algebraisch abgeschlossenem Grundkörper sind es genau24 verschiedene Urbilder. Die Zahl24 zählt ursprüngliche Koeffiziententupel (r/t:2, G:6, d:2). Nach Festlegung einer Wurzel b von b²=w gilt dieselbe Zahl für balancierte Tupel. Wird b selbst als zusätzliche freie Wahl mitgezählt, entstehen48 balancierte Tupel. Die Deckinvolution (b,D)->(-b,-D) identifiziert je zwei davon zum selben ursprünglichen Tupel, weil d=D/b unverändert bleibt. Eine bestimmte markierte geometrische Komponente kann nur einen Teil der24 ursprünglichen Urbilder enthalten; ihr globaler Überlagerungsgrad wird hier NICHT bestimmt.

## 3. Dieselbe exakt spezifizierte Markierung

Die ursprüngliche Markierung [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md) ist bei a=9 modulo17
(a,e,d,c,g,f,i,h)=(9,2,2,1,12,3,15,6).
Wähle b=1/3 und w=1/9. Ihre reduzierte Restklasse ist

(w,E,c,T,P,u,v)=(2,4,1,8,6,5,3) modulo17.

Die nach Nennerbereinigung tatsächlich berechnete 6×6-Jacobi-Determinante nach (E,c,T,P,u,v) ist5 modulo17. Die Restklasse ist also ein einfacher Punkt der Faser w=1/9. Die Rückrichtung wird durch die Wurzelauswahl
r=15, t=7, G=7, D=12 modulo17
festgelegt; äquivalent ist d=2 im ursprünglichen Chart. Delta=13,T=8,P=6 sind Einheiten. Die Ableitungen der drei Wurzelgleichungen sind Einheiten:
r-t!=0, 6G^5!=0, 2d!=0 modulo17.

Der Originalbeleg [Notiz 8262](Asymmetrische-Kegelschnittflaeche-auf-X10.md)/Notiz 8261 hat bei festem a=9 eine invertierbare ursprüngliche 7×7-Jacobi-Matrix (Determinante15 modulo17). Deshalb gilt:

- Die ursprüngliche Restklasse hat genau eine Z17-Hensellösung bei a=9.
- Die reduzierte Restklasse hat genau eine Z17-Hensellösung bei w=1/9.
- Die universellen Vorwärtsidentitäten schicken die erste Lösung auf eine Lösung der zweiten Restklasse; Eindeutigkeit identifiziert sie exakt.
- Die universelle Rückrichtung und die drei eindeutig hebbaren Wurzelauswahlen schicken die zweite Lösung auf eine ursprüngliche Lösung in derselben Restklasse; ursprüngliche Eindeutigkeit identifiziert sie exakt.

Dies beweist die Übereinstimmung der vollständigen gewählten17-adischen Stellen, nicht nur modulo17^4. Beide Stellen sind algebraisch über Q, weil sie in nulldimensionalen étalen offenen Teilen der jeweiligen rational definierten Fasern liegen.

Dasselbe Argument funktioniert formal mit Parameter w-1/9. Der Wechsel a=1/w ist dort étale, und die Wurzeln heben eindeutig. Daher stimmen nach der gewählten endlichen étalen Rückrichtung die vollständigen formalen Kurvenkeime überein. Damit ist der eindeutig glatte lokale markierte Keim im reduzierten Modell identifiziert; die festgelegte Rücküberlagerung identifiziert ihn mit dem ursprünglichen markierten Keim von B. Eine globale Primkomponente wurde dadurch weder als Primideal isoliert noch global faktorisiert. Insbesondere wird kein globaler Komponenten-Isomorphismus behauptet.

## 4. Tatsächlich ausgeführter endlicher Kontrolltest

marked_quotient_roundtrip.py hebt bei exakt w=1/9 die sechs reduzierten Gleichungen bis17^4. Die Resultate in Reihenfolge (E,c,T,P,u,v) sind

mod289: (106,120,161,57,277,37),
mod4913: (1551,2432,3918,3236,2878,3505),
mod83521: (31029,31910,23570,27801,12704,57548).

Die unabhängige Vorwärtsauswertung der bereits zertifizierten Originalwerte ergibt denselben Vektor. Die inverse Wurzelhebung rekonstruiert exakt

(9,28698,11273,31910,66227,20522,18188,23823) modulo83521.

Alle sechs reduzierten Gleichungen und alle sieben rekonstruierten Momentenidentitäten sind null modulo83521. Das ist ein endlicher Rechentest. Die Aussagen über die unendliche Henselstelle und den algebraischen Komponentenkeim beruhen zusätzlich auf Abschnitt2–3.

## 5. Tatsächlicher Sättigungsversuch und seine Grenze

Im reduzierten vollständigen Familienmodell wurde die Sättigung auf dem markierten offenen Teil

P*T*Delta*(E-c)*(E+c) !=0

durch die Rabinowitsch-Gleichung z*P*T*Delta*(E-c)*(E+c)-1=0 angesetzt. Der Faktor hat am markierten Punkt Wert10 modulo17. E-c entspricht (e-ac)/a. Der zusätzliche Faktor E+c entspricht (e+ac)/a und ist ebenfalls eine Einheit an der Markierung; auch diese Beschränkung bewahrt B als dichte offene Komponente.

Der konkrete Gröbnerlauf arbeitet über F17(w), also vor jeder w=0-Spezialisierung. Er invertiert w bereits im Grundkörper. Das ist ein modularer generischer Familienfilter, kein berechneter Char0-Primfaktor und keine vollständige Sättigung/Flachgrenzrechnung an w=0. Ein eventueller späterer Übergang zur Unendlichkeitsfaser muss nach Kontraktion in den polynomialen Familienring und erforderlicher w-Sättigung erfolgen; bloßes Einsetzen von w=0 in rationale generische Gröbnerkoeffizienten wäre unzulässig.

Der tatsächlich gestartete Lauf erreichte das gesetzte180-Sekunden-GB-Budget ohne vollständige Basis. Kein weiterer identischer Gröbnerlauf wurde gestartet. Der mathematische positive Ertrag ist das exakte kleinere Modell mit bewahrter und rekonstruierter markierter Stelle; die globale Primzerlegung und die Verbindung seiner markierten Komponente mit dem Unendlichkeitsrand bleiben offen.
