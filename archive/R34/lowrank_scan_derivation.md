# R34 — Vollständige endliche Formtests und lokale Rangabfallprüfung

Diese Ergänzung untersucht den nach R33-A noch offenen Fünfträgerfall diagnostisch
über vier endlichen Körpern. Sie behauptet keine Nichtexistenz in Charakteristik null.

## 1. Genauer endlicher Chart

Für p=7,11,13,17 werden die Formen

    f1=XY, f2=(X-Y)(X-ell Y), fi=X²+bi XY+di Y² (i=3,4,5)

vollständig durchlaufen, mit ell in Fp ohne 0,1, di!=0, fünf nichtverschwindenden
Diskriminanten und zehn nichtverschwindenden homogenen Resultanten. Die letzten
drei Formen sind ungeordnet; der Formspann hat Rang drei. Nicht jeder geometrische
Konikpunkt ist in diesem rationalen Chart enthalten: f1 und f2 haben hier bereits
Fp-rationale Wurzeln, und die Formparameter sind in Fp.

Das C++-Programm berechnet zunächst den Rang der fünf fünften Potenzen. Weil
f1^5=(XY)^5 nur einen Koeffizienten besitzt, genügt der Rang der vier übrigen
Potenzspalten nach Streichen der mittleren Zeile. Bei Rang drei ist der vollständige
Potenzrang vier, und die eindeutige Relation wird explizit rekonstruiert. Anschließend
wird durch Hinzufügen der Produktspalte geprüft, ob P=Produkt fi im Potenzspann liegt.
Sämtliche abhängigen Fälle werden gespeichert, auch wenn der Produkttest scheitert.

Es werden hier keine tatsächlichen Gewichte für einen vorgegebenen eta durchlaufen.
Insbesondere für p=11 ist die fünfte Potenzabbildung auf Fp* nicht bijektiv.
Die Untersuchung betrifft ausschließlich die Formen, ihren Potenzspann und P.

## 2. Vollständige Ergebnisse

| p | Offene Formkonfigurationen | Potenzrelationen insgesamt | Davon voller Fünfträger | P im Potenzspann | Davon voller Fünfträger |
|---|---:|---:|---:|---:|---:|
| 7 | 13 197 | 44 | 2 | 6 | 0 |
| 11 | 717 241 | 14 | 14 | 0 | 0 |
| 13 | 2 896 591 | 214 | 8 | 10 | 0 |
| 17 | 25 476 067 | 28 | 28 | 0 | 0 |

Alle insgesamt 52 Fünfträgerrepräsentanten scheitern an der zusätzlichen
Produktbedingung. Die 16 Produkt-Treffer besitzen jeweils Vierträgerrelationen.
Die Zahlen zählen normalisierte Parameterrepräsentanten, nicht Äquivalenzklassen.
Es ist keine globale Schlussfolgerung über C zulässig.

Die sechs Treffer bei p=7 stimmen genau mit dem R32-Scan überein. Alle insgesamt
300 gespeicherten Potenzrelationen wurden mit einem getrennten SymPy-Programm
nachgerechnet: 15 offene Bedingungen pro Punkt, Spannrang drei, Potenzrang vier,
direkte Potenzrelation, Trägerzahl und korrekte Entscheidung über die Produktspalte.
Das ist eine unabhängige Kontrolle aller gespeicherten Treffer. Die Vollständigkeit
der Enumeration beruht auf den ausgeschriebenen Schleifen im C++-Programm.

## 3. Lokale Rangabfallgleichungen an den sechs F7-Treffern

Wähle in B einen invertierbaren 3x3-Block A mit drei Zeilen und drei Spalten.
Nach Zeilen- und Spaltenumordnung sei B=(A U; W D). Lokal ist Rang B≤3 genau die
Bedingung D-W A^-1 U=0. Das ergibt 7x2=14 Gleichungen. Multipliziert mit det A
sind diese Gleichungen die 14 an A angehängten 4x4-Minoren.

Die Ableitung an einem Rang-drei-Punkt ist

    det(A) * (dD - dW A^-1 U - W A^-1 dU + W A^-1 dA A^-1 U).

An sämtlichen sechs R32-Punkten hat die so berechnete 14x7-Jacobi-Matrix Rang sieben.
Folglich ist jeder dieser Punkte im Rangabfall-Formschema über F7 lokal ein
reduzierter isolierter Punkt. Das relative Schema über Z_(7) ist dort unramifiziert;
ohne zusätzliche Flachheitsinformation wird daraus kein étaler Char0-Zweig gefolgert.

Der erste Hebungstest auf Z/49 ist ebenfalls konsistent: Werden die Formenparameter
als a+7h geschrieben, lauten die 14 linearen Gleichungen J h = -F(a)/7 modulo 7.
In allen sechs Fällen hat die augmentierte Matrix wieder Rang sieben. Somit gibt es
jeweils eine eindeutige Lösung modulo 49 für die sieben Formparameter. Dieser endliche
Hebungstest beweist keine Hebung in allen Ordnungen und keinen globalen Ausschluss
des Fünfträgerfalls. Die tatsächliche Vierträgerklassifikation ist bereits R33-A.

## 4. Reproduktion

Erforderlich: ein C++17-Compiler sowie Python mit SymPy. Verwendete Befehle:

```bash
g++ -O3 -std=c++17 lowrank_scan.cpp -o lowrank_scan
./lowrank_scan 7 > lowrank_scan_7.json
./lowrank_scan 11 > lowrank_scan_11.json
./lowrank_scan 13 > lowrank_scan_13.json
./lowrank_scan 17 > lowrank_scan_17.json
python verify_lowrank_scan.py
python local_rank_lift.py
```

Die vier C++-Läufe und der vollständige unabhängige Python-Check wurden erfolgreich
ausgeführt. Auch der lokale Rang-/Hebungstest wurde tatsächlich ausgeführt.
JSON-Dateien enthalten die einzelnen Relationen, Matrizen und Zähler.
`r32_f7_rank3_reference.json` ist der unveränderte relevante Datenausschnitt aus R32.
Kein externes Rechenangebot und kein Beweisassistent wurden verwendet.
