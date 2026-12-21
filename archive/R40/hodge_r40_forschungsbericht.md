# Mathe Forschung — R40: Ausschluss zweier Koeffizientenpaare

**Datum:** 6. Dezember 2026. **Aufgabe:** Exakte abgeschlossene Iteration der offenen R38/R39-Sättigung für die allgemeine Fünfträgerkonfiguration. Kein allgemeiner Hodge-Beweis, keine behauptete wissenschaftliche Priorität.

## 1. Übernommener Stand und genaue offene Pflicht

Ihre Normalform lautet

```
f0 = x*y
f1 = (x-y)*(x-ell*y) = x²-(1+ell)xy+ell*y²
fi = x²+bi*xy+di*y², i=2,3,4.
```

Für einen zulässigen Treffer werden fünf nichtproportionale Formen, zehn verschiedene Nullstellen, Formenrang 3, Potenzrang 4, eine eindeutige reine Relation mit **fünf nichtnull Koeffizienten** und die Produktzugehörigkeit benötigt. Das bloße Nullsetzen des Pivots oder einer Involutionsinvariante ist **kein** zulässiger Ausschluss. R39 hat bereits alle Muster mit drei gleichen gemischten Koeffizienten b_i durch unabhängige fünfte Potenzen ausgeschlossen. **Neuer Teilfall R40:** zwei disjunkte Paare gleicher gemischter Koeffizienten (2+2).

## 2. Neuer vollständig bewiesener Satz

Sei K ein Körper der Charakteristik null und sei r >= 4 eine ganze Zahl. Für

```
q1 = x² + b xy + u y²,  q2 = x² + b xy + v y²,
q3 = x² + c xy + s y²,  q4 = x² + c xy + t y²,
```

gelte `b != c`, `u != v`, `s != t`. Dann sind die **fünf homogenen Formen**

```
(xy)^r, q1^r, q2^r, q3^r, q4^r
```

linear unabhängig über K. Insbesondere gibt es für r=5 in diesem Teilfall nicht einmal eine reine Potenzrelation, geschweige denn eine volle Fünfträgerrelation mit zusätzlich erfüllter Produktbedingung. Die Voraussetzungen einer glatten Konik oder einer Chow-Folge werden nicht benutzt.

### Elementarer, vollständiger Beweis

Betrachte die vier Koeffizientenzeilen zu `x^(2r-j)y^j`, `j=0,1,2,3`. Für `q=x²+Bxy+Dy²` lautet die Koeffizientenspalte exakt

```
v(B,D) = (1,
          r*B,
          binom(r,2)*B²+r*D,
          binom(r,3)*B³+r*(r-1)*B*D)^T.
```

Wende auf die vier Spalten von `M=[v(b,u),v(b,v),v(c,s),v(c,t)]` die determinantenerhaltenden Differenzen `C2 <- C2-C1`, `C4 <- C4-C3` an. Die Differenzspalten werden

```
(v-u) (0,0,r,r(r-1)b)^T,
(t-s) (0,0,r,r(r-1)c)^T.
```

Vertausche danach Spalten 2 und 3 einmal (Vorzeichen -1). Die entstehende Block-Dreiecksmatrix besitzt die beiden 2×2-Diagonalblöcke

```
[ 1   1 ]             [ r(v-u)       r(t-s)       ]
[ rb  rc ]     und     [ r(r-1)b(v-u) r(r-1)c(t-s)]
```

mit den Determinanten `r(c-b)` und `r²(r-1)(c-b)(v-u)(t-s)`. Mithin gilt **ohne irgendeine Division**

```
det M = -r³(r-1)(b-c)²(u-v)(s-t) != 0.       (★)
```

Vier Potenzen sind auf diesen vier Zeilen linear unabhängig. Für `r>=4` hat `(xy)^r=x^r y^r` in sämtlichen vier Zeilen `j=0,1,2,3` Koeffizient null. Eine Relation aller fünf Potenzen müsste nach Projektion auf die vier Zeilen zunächst sämtliche vier Koeffizienten von q1^r,...,q4^r zum Verschwinden bringen; anschließend verschwindet auch der Koeffizient von `(xy)^r`. QED.

**Schranke r>=4 wichtig:** Bei r=3 ist die Zeile j=3 die einzige nichtverschwindende Zeile von `(xy)^3`; der Schluss aus (★) wäre dort unzulässig. Unser Hodge-Spezialfall r=5 erfüllt sie.

## 3. Konsequenz für das offene allgemeine System

Setze `b1=-(1+ell)` und die übrigen gemischten Koeffizienten `b2,b3,b4`. R39 schließt die Multiplizitätsmuster `4` und `3+1` aus. R40 schließt neu `2+2` aus, denn die vier monischen Formen sind aufgrund der zehn disjunkten Wurzeln paarweise verschieden und bei zwei gleichen b-Werten innerhalb eines Paares müssen die d-Werte verschieden sein.

Damit bleiben auf der reinen Potenzrelationsvarietät nur noch die **beiden** Muster:

1. `1+1+1+1`: alle vier gemischten Koeffizienten paarweise verschieden;
2. `2+1+1`: genau eine Gleichheit unter den sechs Koeffizientenpaaren, alle anderen verschieden.

Das ist eine **Stratifizierung**, keine allgemeine Leere der Varietät. Insbesondere darf man NICHT einfach `prod_{i<j}(bi-bj)` als neuen Nichtnullfaktor in `S50` aufnehmen, denn die sechs einzelnen Gleichheits-Hyperflächen (Muster `2+1+1`) sind nicht ausgeschlossen. Präziser nächster Test: (i) die sechs einzelnen Paar-Teilideale `I7 + (bi-bj)` jeweils mit ihrer ursprünglichen zulässigen offenen Menge exakt entscheiden und (ii) auf der Restkarte mit sechs nichtverschwindenden Differenzen die Sättigung bzw. ein exaktes Gegenbeispiel angehen. Dabei alle 50 originalen offenen Faktoren erhalten.

## 4. Eigenständigkeit gegenüber den bisherigen 30 Involutionsbedingungen

Für die exakt rationale R38-Parameterwahl

```
(ell,b2,d2,b3,d3,b4,d4) = (2,-3,7,1,2,1,4)
```

sind die gemischten Koeffizienten `(b1,b2,b3,b4)=(-3,-3,1,1)` und die beiden d-Werte innerhalb jedes Paares verschieden. Es sind **alle 46 nachgerechneten geometrischen Nichtnulltests** erfüllt: ursprünglicher Pivot (`-500`), 5 Diskriminanten, 10 homogene Resultanten, 30 Involutionsinvarianten. Der tatsächliche Rang der fünf fünften Potenzen ist 5; die exakte Determinante der vier monischen Spalten in den Zeilen 0,1,2,3 ist `-80000`.

Der Beispielpunkt ist ausdrücklich **kein** zulässiger Konikfund (er besitzt keine Potenzrelation). Er zeigt, dass die jetzt erkannte Ausschlussstruktur nicht schon aus den erwähnten 46 Nichtnulltests folgt. Fünf Relationskoeffizienten sind deshalb nicht als nichtnull geprüft worden, weil sie auf diesem Rang-5-Punkt keine gesuchte volle Relation bilden.

## 5. Tatsächlich ausgeführte Berechnungen und eigenständige Gegenprüfung

`r40_zwei_paare_pruefung.py` berechnet (★) in rationaler symbolischer Arithmetik mit SymPy für symbolische Potenz r (nach Einsetzen der elementaren Binomialformeln). **Getrennt davon** wertet eine direkte vierpermutationsbasierte ganzzahlige Determinantenroutine die tatsächlichen ausmultiplizierten Potenzen aus und prüft (★) für r = 4,5,6,7,8,11. Dritter Prüfschritt: Original-JSON aus R38 mit 46 unverändert geparsten offenen Faktoren wird bei obiger rationaler Belegung ausgewertet, einschließlich des tatsächlich aus 11 Zeilen rekonstruierten Potenzrangs 5. Tatsächlicher Skriptlauf: Exitcode 0; die 6 Zahlenkontrollen sind redundant zum algebraischen Beweis und ersetzen ihn nicht.

Ausgabe: `r40_pruefergebnisse.json` und `r40_prueflauf.log`. Die verbale Herleitung von (★) und das alternative explizite ganzzahlige Testverfahren sind die beiden unabhängigen internen Kontrollen.

## 6. Primärquellen und Barrieren

- Bruce Reznick, *Linearly dependent powers of binary quadratic forms*, Pacific Journal of Mathematics 303 (2019), 729–755, DOI 10.2140/pjm.2019.303.729, Primärnachweis: https://arxiv.org/abs/1903.11569. Behandelt die allgemeine Abhängigkeit von Quadrikpotenzen einschließlich Ausnahmefamilien; **kein Transfer** einer Viererklassifikation auf den vollen Fünfträger, keine Originalitätsbehauptung für (★).
- Anca Mustaţă, *Singular plane sections and the conics in the Fermat quintic threefold*, Pure and Applied Mathematics Quarterly 18 (2022), 1689–1721, DOI 10.4310/PAMQ.2022.v18.n4.a12, https://arxiv.org/abs/2111.01588. Kontext des Konikansatzes; die neue Determinante selbst ist unabhängig davon bewiesen.
- R38 (kanonische Version 25) und R39-Teilfall: Vorbedingungen und offene 14-Gleichungen-Sättigung, mit tatsächlichem Originalsystem in `next_general_system.json`. Die vollständige frühere Historie liegt in der separat erhaltenen Forschungsstanddatei und der nummerierten Fortsetzung.

**Ergebnisgrenze:** Weder `I7:S50^infinity=(1)` noch die Existenz eines zulässigen Charakteristik-null-Punkts, noch die Algebraizität von `v11` oder die allgemeine Hodge-Vermutung wurden entschieden. Ein Ausschluss dieses Konikansatzes allein wäre ohnehin kein Hodge-Gegenbeweis. Keine Prozentangaben oder Erfolgsprognosen.
