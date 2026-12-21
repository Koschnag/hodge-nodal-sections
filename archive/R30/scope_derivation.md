# R30 — Direkte Prüfung der einfachen Projektionsfaktoren und Beweisreichweite

Diese Notiz ist eine eigenständige interne Gegenprüfung. Sie benutzt die ursprünglichen F0-, F2- und F4-Koeffizientengleichungen von R28/R29. Sie beansprucht keine externe Begutachtung oder wissenschaftliche Priorität. Die Skripte wurden tatsächlich mit exakter SymPy-Arithmetik ausgeführt.

## 1. Diagonale x=y: jeder dominante tatsächliche Ast liegt in R24

Setze x=y=q und arbeite über C(q). Die Bedingung Delta!=0 gilt generisch. Die Eindeutigkeit des binären Systems gibt c1=c4, c2=c3 und A=B. Explizit:

    d=1+q-q²,
    c2=5(p+16q-32)/d,
    c1=-80-q c2,
    A=16+q c1.

Schreibe die vier ursprünglichen F2-Reste als E0,...,E3:

    E0=c1 b+q e1-10 A r+5p,
    E1=c2 b+e1+q e2+5p,
    E2=c2 b+q e1+e2+5pr,
    E3=c1 b+q e2-10 A+5pr.

Es gilt identisch

    (1-q)(E0-E3)-q(E1-E2)=-5 H(r-1),
    H=2A(1-q)+p(1-2q).

Also ist auf jedem tatsächlichen Ast entweder r=1 oder H=0. Im zweiten Fall wird über C(q) zwingend

    p=32(q-1)(2q-1)²/(12q³-13q²-q+1).

Das ursprüngliche F2-System hat dann eine affine Lösung für b,e1,e2 in r. Nach Einsetzen in die beiden F4-Gleichungen liefert die Resultante der ungekürzten Restzähler in r exakt

    40960000 (2q-1)^11 (2q+1)² (4q-3)^4
      (4q²-6q+1)^4 (32q³+8q²-66q+19).

Dieser Ausdruck ist in C(q) nichtnull. Daher existiert kein über die Diagonale dominanter tatsächlicher H=0-Ast, auch wenn man die singuläre F2-Rekonstruktion ausdrücklich zulässt. Somit gilt auf jedem dominanten tatsächlichen Diagonalast r=1 und A=B. Ausnahmepunkte dieser Rechnung sind konstante (x,y)-Bilder; sie werden nicht durch diesen generischen Beweis erledigt, sondern durch R29/R30.

Nun sind a1^5=a2^5 und c=a1 a3/a2=±1. Nach einer fünften Phasenänderung aus H kann a1=a2 gewählt werden; dann a3=±1. Die Ebene schneidet z5=0 in einer isolierten Koordinatengeraden:

- a3=-1: z1+z4=z2+z3=z5=0;
- a3=+1: z1+z3=z2+z4=z5=0.

Die ganze aufspannende Ebene enthält also diese Gerade. Der bereits bewiesene R24-Satz über ALLE glatten Koniken in Ebenen durch isolierte Randgeraden gilt, einschließlich der beiden bekannten Diagonalfamilien aus Walcher (3.35)-(3.37). Man benötigt keine erneute Galoisrechnung für jeden Unterast.

Reproduktion: `diagonal_generic_audit.py`.

## 2. x=3/4: keine generische Lösung im ursprünglichen System

Hier war die alleinige Zuordnung zu einer bekannten Familie nicht ausreichend. Für die exakt definierten notwendigen Eliminationspolynome f,g von R28 gilt über Q(y):

    gcd_p(f,g)=p+4y-4.

Eine tatsächliche Lösung über dem generischen Punkt müsste also p0=4-4y besitzen. Aber Theta(p0)=0. Eine Cramer-Division ist unmöglich. Die eindeutige binäre Rekonstruktion lautet

    c=(-20,-80,-80,80(y-1)),
    A=1, B=16(5y²-5y+1).

Für die ursprüngliche unskalierte F2-Matrix

    L0=[[c1,x,0,-10A],[c2,1,x,0],
        [c3,y,1,5p0],[c4,0,y,5p0]],
    R0=(-5p0,-5p0,0,10B)^t

liefert der explizite Zeilenvektor

    w=(28y²-44y+16,-4y²+24y-12,-17y+9,3y-1)

die exakten Identitäten

    w L0=0,
    w R0=80(3y-1)²(4y-3).

Die rechte Seite ist generisch nichtnull. Daher ist das ursprüngliche lineare System inkonsistent; insbesondere existiert KEIN x=3/4 dominierender tatsächlicher Konikast im untersuchten Chart. Die Rangprüfung ergibt Rang(L0)=3, Rang(L0|R0)=4. Nur y=1/3 oder 3/4 können die notwendige Kompatibilität erfüllen; dies sind konstante Projektionsbilder und somit Teil des R30-Tests. y=1/3 erfüllt zudem 4xy-1=0 und liefert keine glatte Konik.

Die Aussage für y=3/4 folgt durch Paarvertauschung. Explizit: S'=T, T'=S, W'=rW, A'=B, B'=A, r'=1/r, p'=p, x'=y, y'=x, b'=b/r. Das ist bei r!=0 ein invertibler Koordinatenwechsel über dem algebraischen Abschluss. Die r=0-Koniken sind ohnehin durch die ungerade Transposition (12) geometrisch null.

Reproduktion: `factor_three_quarters.py`. Die unabhängige Rechnung des anderen Prüfagents ergab denselben linken Nullvektor und dieselbe Obstruktion.

### Literaturdiskrepanz

Walcher, arXiv:1201.6427, §3.6.5, ordnet seinen Faktor b1=3/4 knapp den S3-Koniken zu. Diese pauschale Identifikation wird für UNSER oben vollständig angegebenes System ausdrücklich nicht als Beweisgrundlage verwendet. Die direkte Originalrechnung zeigt generische Inkonsistenz. Ob diese Diskrepanz aus einer Normierungs-/Eliminationskonvention oder einem Fehler in der knappen veröffentlichten Darstellung stammt, wurde hier nicht entschieden. Der abgesicherte Schluss stützt sich ausschließlich auf das Originalsystem und die exakten Identitäten.

## 3. Abschließbares Korollar für den offenen Walcheransatz

Unter den tatsächlich bestätigten R30-Ergebnissen (kein horizontaler Konstantbildast bei Delta!=0; kein horizontaler b2=0-Ast), zusammen mit R24, R28 und R29, gilt:

Sei k in C*, eta(s)=(ks^5-1)/(5s^6), F ein algebraischer Abschluss von C(s). Sei W der rationale Spann der Quotientenklassen q_*[C intersect U_F], wobei C alle glatten ebenen Koniken des ORIGINALEN Ansatzes

    z5=-a1(z1+z2)-a2(z3+z4),
    z1-z2=-a3(z3-z4),
    b1(z1+z2)^2+b2(z1+z2)(z3+z4)
      +b3(z3+z4)^2+b4(z3-z4)^2=0

mit a1 a2 a3!=0 durchläuft. Dann W^{Gal(F/C(s))}=0.

Begründung: b4!=0 folgt aus Glattheit. Im b2!=0-Chart wird auf b2=1 normiert. Die exakte vollständige R28-Resultante zwingt jedes nichtkonstante Projektionsbild in eine ihrer Kurvenkomponenten. Hauptkomponente: R28-Galois-Spurtest. Hx,Hy,J: R28 generisch keine tatsächlichen Lösungen. Delta=0: R29 keine horizontale Lösung. x=y: §1 und R24. x=3/4 oder y=3/4: §2 keine dominante tatsächliche Lösung. 4xy=1: geometrisch reduzible Konik, außerhalb Glattheit. Alle Sonderpunktbilder: R30-Konstantbildausschluss. b2=0: separater R30-Ausschluss. Damit sind sämtliche möglichen horizontalen Komponenten dieses OFFENEN Ansatzes behandelt. Norm und rationale Mittelung übertragen die Einzelkomponenten-Aussagen auf den gesamten Span. Dieser Schluss ist kein Satz über beliebige Koniken oder Ebenen.

Zusätzlich sind a3=0 (ungerade Transposition fixiert die Ebene), a1=a2=0 (z5=0, leerer Torusschnitt) und geometrisch reduzible/doppelte Koniken (Geradenspann, R23) bereits trivial. Die Fälle genau eines verschwindenden a1 oder a2 sind NICHT durch die Phasenabsorption mit A=a1^-5,B=a2^-5 gedeckt. Eine projektive Erweiterung aller invarianten Ebenen benötigt zusätzlich den Chart, in dem der z5-Koeffizient der invarianten Ebenengleichung null ist; dieser gehört nicht zur ausdrücklich normierten ursprünglichen Darstellung (3.25).

## 4. Konkreter nächster Test

Wegen Paarvertauschung genügt a1=0,a2!=0,a3!=0. Ohne problematische inverse Potenzen setze S=z1+z2,T=z3+z4,W=(z3-z4)^2,r=a3²,alpha=a2^5,tau=eta a2. Dann

    F=S^5+10r S^3W+5r² S W²+(1-16alpha)T^5
       +10T^3W+5TW²+5tau T(S²-rW)(T²-W).

Bei Q=W+uS²+vST+wT² liefert schon der S^5-Koeffizient

    5(ru)²-10ru+1=0.

Also ru=1±2/sqrt(5), nur zwei algebraische Fälle. alpha wird linear aus dem T^5-Koeffizienten rekonstruiert, und eta^5=tau^5/alpha. Genau dieser kleine Randtest ist als nächster abgeschlossener Auftrag sinnvoll. Er wurde hier NICHT vollständig ausgeführt. Danach sollte der Walcher-Zweig bei vollständigem Null-/Vertikalbefund geschlossen und zu einer ausdrücklich nicht erfassten Kurvenklasse oder dem unabhängigen Deformationsansatz gewechselt werden.
