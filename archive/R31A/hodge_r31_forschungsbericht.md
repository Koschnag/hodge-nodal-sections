# R31-A — Vollständiger Randabschluss a₁=0 im normierten Walcher-Ansatz

Datum: 5. Dezember 2026. Keine erneute Zertifizierung aller historischen Sätze.

## 1. Satz (in dieser Runde hergeleitet und exakt geprüft)

Sei Y_eta die Dwork-Quintik sum(z_i^5)-5 eta prod(z_i)=0 über einem algebraisch abgeschlossenen Körper der Charakteristik null, der C enthält. Betrachte die Ebenen des ursprünglichen Walcher-Ansatzes (3.25) mit a₁=0, a₂a₃ != 0:

    z5 = -a₂(z3+z4), z1-z2 = -a₃(z3-z4).

Eine unter der Doppeltransposition (12)(34) invariante glatte Konik in dieser Ebene hat die Form Q=Z²+uS²+vST+wT²=0, mit S=z1+z2, T=z3+z4, Z=z3-z4. (Die alternative anti-invariante quadratische Gleichung wäre Z mal eine lineare Form und damit reduzibel. Auch ein invarianter quadratischer Ausdruck ohne Z² ist reduzibel.)

**Genau dann kann es eine solche glatte Konik in diesem Randchart geben, wenn X=eta^5 eine Nullstelle des folgenden Polynoms ist:**

    P(X)=180249344 X^4 - 88422411088 X^3
         + 3246872530979 X^2 - 11502201690 X + 360855.

Das Polynom ist quadratfrei und hat keine Nullstelle 0 oder 1 (letzteres auch durch direkte Einsetzung). Insbesondere existiert keine solche Konik über einem algebraischen Abschluss einer Funktionenkörperbasis mit nichtkonstantem eta; für a₂=0, a₁a₃ !=0 folgt die gleiche Aussage durch Paarvertauschung. Der Befund ist eine exakte Klassifikation möglicher Parameter in diesem Chart, kein endlicher Suchlauf. Kein Galois-Spurargument ist für diese Fälle erforderlich.

## 2. Koordinaten und Koeffizienten

Setze r=a₃², alpha=a₂^5, tau=eta a₂. Die ursprünglichen Koordinaten sind ((S-a₃Z)/2,(S+a₃Z)/2,(T+Z)/2,(T-Z)/2,-a₂T). Nach Multiplikation mit 16 erhält man genau

    F=S^5+10r S³Z²+5r² SZ⁴+(1-16alpha)T^5+10T³Z²+5TZ⁴
       +5tau T(S²-rZ²)(T²-Z²).

Modulo Q ersetze Z² durch -q, q=uS²+vST+wT². Die sechs Restkoeffizienten (geordnet S^5,...,T^5) müssen verschwinden, da Q irreduzibel und monisch in Z ist. Sie lauten:

    C0=5r²u²-10ru+1
    C1/5=2r²uv+r tau u²-2rv+tau u+u²
    C2/5=2r²uw+r²v²+2r tau uv-2rw+tau v+2uv
    C3/5=2r²vw+2r tau uw+r tau u+r tau v²+tau w+tau+2uw-2u+v²
    C4/5=r²w²+2r tau vw+r tau v+2vw-2v
    C5=-16alpha+5r tau w²+5r tau w+5w²-10w+1.

## 3. Exakte Dimensionsreduktion

Schreibe c=ru=1±2/sqrt(5), h=1/r (nichtnull), u=ch, v=Lh³, w=Eh⁵, tau=Jh, H=h⁵. Es genügen Rechnungen über Q(sqrt(5)) mit c=1+2/sqrt(5), denn die andere Wahl ist die konjugierte Rechnung. C1,C2 lösen sich ohne weitere Ausnahmedivision:

    J=-(2(c-1)L+c²)/(c(c+1)),
    E=-(L²+J(2c+1)L+2cL)/(2(c-1)).

Alle Nenner sind nichtnull. L=0 erzwingt E=0 und somit eine singuläre Konik (4uw-v²=0); es genügt L != 0. Die letzten zwei mittleren Koeffizienten sind, nach Division durch 5h beziehungsweise 5Lh³, genau

    F1 H + F0=0,    G1 H + G0=0,
    F1=2LE+J((2c+1)E+L²)+2cE+L²,   F0=J(c+1)-2c,
    G1=E²/L+2JE+2E,                 G0=J-2.

E²/L ist ein Polynom, weil E durch L teilbar ist. F0 und G0 können nie gleichzeitig null sein: G0=0 impliziert J=2 und damit F0=2. Die Elimination von H liefert

    D=F1 G0-G1 F0
     = L(-4025/2+900sqrt(5)) (L-1-9sqrt(5)/20)
       * (L²+(41sqrt(5)/80+21/16)L-83/320-37sqrt(5)/320).

Die Gleichheit ist durch Koeffizientenvergleich im exakten Zahlkörper geprüft. Der konstante Faktor ist nichtnull. Jede nichtnull Lösung L bestimmt H eindeutig, weil wenigstens einer von F1,G1 bei jeder tatsächlichen Lösung nichtnull sein muss. Damit ist schon die vollständige Vertikalität bewiesen. Keine Ausnahmekomponente in H kann übersehen werden.

## 4. Vollständige Rekonstruktion des endlichen Parameterorts

Der lineare Faktor L=1+9sqrt(5)/20 ergibt H=7424-3328sqrt(5) und 4cE-L²=0; er liefert keine glatte Konik. Die Konjugierte liefert ebenfalls keine glatte Konik.

Für die beiden Wurzeln des quadratischen Faktors K(L) gilt im Quotientenring Q(sqrt(5))[L]/(K):

    H=(5376-2432sqrt(5)) L -24776sqrt(5)/55 +9272/11,
    4cE-L²=(-27/8-5sqrt(5)/4)L+51sqrt(5)/320+23/64,
    alpha=(-1603/484+971sqrt(5)/605)L+(493+401sqrt(5))/1760,
    eta^5=((-1286855+581849sqrt(5))/1012)L
           +44995sqrt(5)/8096+18259/736.

Die Formel für alpha ist C5=0 mit w=EH und r tau=J. eta^5=tau^5/alpha=J^5 H/alpha. Die Rechnungen benutzen exakte Inversion modulo K; H, 4cE-L², alpha, J sind Einheiten modulo K. Ein direkter Check zeigt beide linearen Gleichungen in H. Der Normresultant von K(L) und X-eta^5(L) unter sqrt(5) -> -sqrt(5), nach primitiver Ganzzahlnormierung, ist das oben angegebene P(X). Exakt geprüft: gcd(P,P')=1. Das P hat vier verschiedene komplexe Wurzeln; aus den zwei Wurzeln von K und zwei konjugierten Fällen kommen alle vier, da das eliminierende Polynom Grad vier und quadratfrei ist.

Auch die Rückrichtung ist gewährleistet: Zu einer dieser Wurzeln und einem beliebigen eta mit eta^5=X wähle eine fünfte Wurzel h von H (h !=0). Rekonstruiere u,v,w,tau wie oben, setze a₂=tau/eta, a₃ eine Quadratwurzel von 1/h. Dann a₂^5=alpha, alle sechs Restkoeffizienten verschwinden, und 4uw-v²=h⁶(4cE-L²) !=0. Die Konik ist glatt und liegt auf Y_eta. Dies beweist die behauptete exakte Parameterklassifikation, ohne Existenz allein aus einer Resultante zu folgern.

## 5. Verhältnis zu den bisherigen Resultaten

Der konkrete Basiswechsel eta(s)=(k s^5-1)/(5s^6), k!=0, ist nichtkonstant. Auch über einem algebraischen Abschluss von C(s) ist P(eta(s)^5) nichtnull. Die neu behandelte Randklasse ist dort leer. Zusammen mit dem ausdrücklich übernommenen R30-Korollar (a₁a₂a₃ !=0), und den in R30 bezeichneten harmlosen Randfällen a₃=0, a₁=a₂=0, ist der **genau normierte** ursprüngliche Walcher-Ansatz (3.25)–(3.26) damit als Quelle nichtverschwindender abgestiegener Quotienten-Chowbeiträge ausgeschöpft. Das ist bedingt durch die früheren Chow-/Galois-Sätze; die neue Randklassifikation selbst ist davon unabhängig. Weitere projektive Ebenencharts, beliebige Koniken, nichtplanare Kurven, und die gesamte Chowgruppe sind nicht erfasst. Insbesondere keine Nichtalgebraizität von v11 und kein Beweis oder Gegenbeweis der allgemeinen Hodge-Vermutung.

## 6. Tatsächlich ausgeführte Prüfungen und Quellen

- verify_boundary.py: ursprüngliche Koordinaten und Restbildung; exakter Zahlkörpervergleich der skalierten Gleichungen und des Faktors D; Quotientenringrekonstruktion beider Faktoren; Einheiten und Normresultante, Quadratfreiheit. Alle Assertions bestanden. boundary_certificate.json und boundary_run.txt dokumentieren die Ergebnisse.
- explore.py: ergänzende, anders parametrisierte Rechnung ohne die L,H-Skalierung, Resultante in d=rv über Q(sqrt(5))[h], Grad 21, mit nichtnull Leitkoeffizienten für jedes h!=0. Bestätigt die Vertikalität separat, keine externe oder agentenbasierte Unabhängigkeit. independent_resultant_run.txt enthält die Ausgabe.
- Primärquelle: J. Walcher, On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic, arXiv:1201.6427, §3.5, (3.25)–(3.27), https://arxiv.org/pdf/1201.6427. Originaltext auf Seite 16 (Nullzählung) gelesen; die PDF-Screenshotabfrage war technisch nicht verfügbar. Die Ausgangsgleichungen wurden zusätzlich direkt aus den Quintikkoordinaten entwickelt, nicht aus Walchers eliminierter Resultante übernommen.
- Keine verfügbaren separaten KI-Agenten in dieser Ausführung; keine externe Begutachtung oder Lean-/Coq-Verifikation. Keine Behauptung wissenschaftlicher Priorität. Kein Hodge- oder Tate-Lemma verwendet.

## 7. Genau nächster Test — begründeter Wechsel zu nichtplanaren Kubiken

Der normierte Walcher-Konikzweig ist nun ausgeschöpft; nicht erneut dieselben Resultanten rechnen. Nächste ausdrücklich nicht erfasste Klasse: glatte rationale Raumkubiken (twisted cubics) auf Y_eta, invariant unter (12)(34), mit nichttrivialer induzierter Involution auf P¹. Wähle homogene Parameter [p:q], so dass die Involution q -> -q ist. Für eine Einbettung durch kubische Formen mit einer linearen Liftwahl kann man (gegebenenfalls nach Vertauschung p,q) die Pluskoordinaten S=z1+z2, T=z3+z4, z5 als Linearkombinationen von p³,pq² und die Minuskoordinaten D=z1-z2, Z=z3-z4 als Linearkombinationen von p²q,q³ ansetzen. Die 5x4-Koeffizientenmatrix muss Rang 4 haben. Der nächste konkrete Test: die acht Koeffizienten des grad-15-Quintikauszugs in p,q exakt bilden, die Rang-4-Bedingung durch 2x2-Minoren in den beiden Paritätsblöcken sichern, einen nichtverschwindenden Minor-Chart normieren und prüfen, ob der resultierende Lösungsort über nichtkonstantem eta dominiert. Das ist eine neue Klasse, kein bereits bewiesener Ausschluss. Eine eventuell auftretende Familie braucht anschließend einen eigenständigen Chow-Spurtest.
