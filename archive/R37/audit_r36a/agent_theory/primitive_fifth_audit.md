# R36 — Unabhängiger Audit des primitiven Fünferwurzelfalls

Datum: 5. Dezember 2026. Dieser Audit erzeugt die notwendigen Gleichungen
direkt über Koeffizientendifferenzen unter S(x,y)=(y,x), unabhängig von der
R35-Matrixrekonstruktion. Alle Voraussetzungen sind diejenigen des aktuellen
partiellen Spiegelansatzes; die Randabdeckung steht separat in
`boundary_patch_completeness.md`.

## 1. Antireziproke Koeffizienten

Für g=x²+cxy+r y² mit r^5=1 seien A_j die Koeffizienten der Differenz
g^5-S(g^5) bei x^(10-j)y^j. Mit C=c² gelten

    A1=5c(1-r^4),
    A2=5(r+2C)(1-r^3),
    A3=10c(C+2r)(1-r²),
    A4=5(2r²+6Cr+C²)(1-r).

Die ersten drei Formen f0,f1,f2 sind S-invariant. Die volle Potenzrelation
macht deshalb die beiden antireziproken Spalten zu f3 und f4 proportional.
Die antireziproke Produktspalte muss im selben eindimensionalen Spann liegen.

Schreibe s=h, K=c(1-s)+e(1-r), B=b². Ihre ersten vier Koeffizienten sind

    (1-rs, K, (2-B)(1-rs), (1-B)K).

Im hier betrachteten Ast sind r,s fünfte Einheitswurzeln ungleich eins;
dass s^5=1 folgt bereits aus den äußersten Koeffizienten der vollen Relation.
Es sind c,e!=0: c=0 erzwingt aus A1 und vollem Träger e=0; dann ergibt der
ungerade Teil der ursprünglichen Relation zuerst a1=a2 und danach a0=0.
Das widerspricht dem vollen Träger. Symmetrisch scheidet e=0 aus.

Bei s=r erzwingt die Proportionalität der A1- und A3-Koeffizienten e²=c².
Der Wert e=c wiederholt eine Form, und e=-c gehört nicht zum gegenwärtigen
Ast c+e!=0. Also scheidet s=r aus.

Bei s=r^-1 ist 1-rs=0, während A1!=0. Die Produktdifferenz muss folglich
ganz verschwinden, also K=0 und e=c/r. Dann tauscht S die letzten beiden
Formlinien und fixiert die ersten drei. Der bereits vollständig bewiesene
R34/R35-Stabilisatorsatz schließt diesen Fall unter den ursprünglichen
Voraussetzungen aus. Diese Anwendung betrifft genau die Formlinien,
nicht bloß die ungepaarte Wurzelmenge.

Die beiden verbleibenden Möglichkeiten s=r² beziehungsweise s=r³ gehen
durch Vertauschung der letzten beiden Formen ineinander über. Es genügt
s=r², wobei r weiterhin jede primitive fünfte Einheitswurzel durchlaufen darf.

## 2. Der Fall s=r², unmittelbar aus der Proportionalität

Setze q=e/c und C=c²!=0. Das Verhältnis der ersten zwei
Produktdifferenzkoeffizienten zu A1,A2 liefert

    C[(1-s)+q(1-r)](1-r^4)=(1-rs)(r+2C)(1-r^3).

Modulo Phi5(r)=r^4+r³+r²+r+1 ist daher

    q=1+r-2r³+(1+2r+2r²+r³)/C.

Die Proportionalität der ersten und zweiten beziehungsweise ersten und
dritten Potenzdifferenzkoeffizienten liefert

    F2=(s+2q²C)(1-s³)(1-r^4)
       -q(r+2C)(1-r³)(1-s^4)=0,
    F3=(q²C+2s)(1-s²)(1-r^4)
       -(C+2r)(1-r²)(1-s^4)=0.

Nach Einsetzen des q und Multiplikation mit dem nichtnull C ergeben sich
in Q[r]/(Phi5)[C] die beiden quadratischen Polynome

    G2=10r C²+(6r³+18r²+6r)C+3r³-4r-4,
    G3=(6r³+6r²-12)C²+(-10r²-30r-10)C-4r³-7r²-4r.

Ihre Resultante in C ist exakt

    Res_C(G2,G3)=-100(13r²+19r+13).

Sie ist nichtnull, weil Phi5 irreduzibel vom Grad vier ist und das
angegebene rationale Polynom vom Grad zwei nicht identisch null ist.
Als zusätzliche exakte Zeugen erhält man

    Norm_Q(r)/Q(Res)=302500000000,
    Res^-1 mod Phi5=-(19r³+6r²+6r+19)/5500.

Somit haben G2 und G3 keine gemeinsame Nullstelle; der primitive
Fünferwurzelfall s=r² ist ausgeschlossen. Die Rechnung ist keine
endliche Suche über Parameterwerte.

## 3. Abgleich mit der anderen Eliminationsrechnung

Die vom parallelen Eliminationsagenten angegebenen beiden Polynome g2,g3
erfüllen genau

    G2=(r³-1)g2 mod Phi5,
    G3=(r³-1)g3 mod Phi5.

Der Faktor r³-1 ist nichtnull und invertierbar. Dessen Norm ist fünf;
die verschiedenen Resultantennormen unterscheiden sich daher um 5^4=625.
Die dortige Norm 484000000 und die hier unabhängig erhaltene Norm
302500000000 sind vollständig konsistent, kein Widerspruch.

## Tatsächliche Prüfung

`verify_primitive_fifth_audit.py` expandiert die Potenzen und das Produkt
direkt, rekonstruiert q und G2,G3, berechnet Resultante, Norm und
Multiplikationsinverse und kontrolliert den Abgleich der beiden
Polynompaare. Ausschließlich exakte Rational-/Polynomrechnung.
Der Satz benutzt keine Hodge-Aussage. Für den s=r^-1-Zweig ist der
bereits bewiesene Stabilisatorsatz als ausdrückliche Abhängigkeit benannt.
