# R24-A — Koniken in Ebenen durch isolierte Randgeraden: vollständiger Spurtest

Datum: 5. Dezember 2026. Abgeschlossene Teiliteration, kein Beweis der allgemeinen Hodge-Vermutung; keine wissenschaftliche Priorität behauptet.

## Ausgangslage

R23-Bericht und nächste Aufgabe gelesen. R23-A fordert den Übergang zu glatten Koniken, insbesondere Existenz bei paarweise nichtproportionalen Koordinatenformen und anschließenden Galoistest. Die früheren Hodge-Periodennachweise werden hier nicht erneut zertifiziert.

## 1. Präziser Satz

Sei k in C*, K=C(b), K'=C(s) mit b=s^-5, eta=(k s^5-1)/(5 s^6), F ein algebraischer Abschluss von K'. Y ist die generische Dwork-Quintik sum z_i^5=5 eta prod z_i in P^4 über K', U ihr offenes Torusstück, N/K ist sum y_i=k-b, prod y_i=1/b im fünfdimensionalen Torus. q:U -> N_{K'} ist der endliche Phasentorsor y_i=s z_i^5/(prod z_j), Gruppe H=(mu_5)^3. Alle betrachteten Chowgruppen sind mit rationalen Koeffizienten.

Sei W_rand der geometrische Spann in CH_1(N_F) der Klassen q_*[C intersect U_F], wobei C alle glatten ebenen Koniken durchläuft, deren **aufspannende Ebene** eine der 375 isolierten Koordinatengeraden enthält. Darunter verstehen wir die Permutations- und H-Bilder der Geraden z1+z3=z2+z4=z5=0. (Nicht behauptet wird, dass C diese Gerade als Komponente enthält.) Dann gilt

    (W_rand)^Gal(F/K') = 0.

Darüber hinaus existiert eine explizite dominante Konikfamilie mit zehn geometrischen Mitgliedern je generischem eta und paarweise nichtproportionalen, nichtnull Koordinatenformen. Ihr vollständiger geometrischer Galoisspann hat keine Invarianten über K', für **jedes** k !=0, nicht nur v11. Der Existenztest des R23 für die offene Lage ist daher positiv; eine allgemeine Nichtexistenz solcher Koniken ist falsch. Nicht alle Koniken auf Y sind von diesem Satz erfasst. Der Transfer auf Flächen der Sextik setzt die früheren Quotienten- und Lokalisierungssätze voraus und zusätzlich Glattheit (k/6)^6 !=1. Der Satz über N wird hier eigenständig bewiesen.

## 2. Symmetrie und vollständige Ebenenreduktion

Die Projektion N -> G_m^3 mit Vergessen zweier Koordinaten ist endlich frei vom Grad 2: ihre verbleibende Koordinate erfüllt t²-A t+B=0 mit B invertierbar. Der Zyklus-Push-pull ist 1+tau, tau die Transposition, auch an Doppelwurzeln (Länge 2). CH_1(G_m^3)=0 durch Homotopieinvarianz und Lokalisierung. Somit wirkt jede ungerade Koordinatenpermutation auf CH_1(N_F) mit -1. q ist permutationsäquivariant und H-invariant. Dies ist derselbe kurze Beweis wie R23, hier nur als notwendige Grundlage eingesetzt.

Nach Permutation und Phase darf die Randgerade als z1+z3=z2+z4=z5=0 gewählt werden. Eine sie enthaltende Ebene, die nicht in z5=0 liegt, hat notwendig die Gleichungen z1+z3+a w=z2+z4+c w=0, w=z5. (Die drei linearen Formen spannen den Annihilator der Geraden; jede andere lineare Einschränkung wird auf w proportional.) Eine Ebene in z5=0 ist trivial für q. Schreibe z3=x-a w/2, z1=-x-a w/2, z4=y-c w/2, z2=-y-c w/2. Der restringierte Quintikpolynom F_Y ist w R mit

    R = -5a x^4 -5c y^4 -5eta x² y² + Lx x²w² + Ly y²w² + L0 w^4,
    Lx=-5a³/2 +5eta c²/4, Ly=-5c³/2 +5eta a²/4,
    L0=1-(a^5+c^5+5eta a²c²)/16.

Weil eta !=0 ist R nicht identisch null. Die Klein-Vierergruppe der beiden Transpositionen (13),(24) wirkt durch x -> -x bzw. y -> -y. Eine glatte Konik ist ein irreduzibler quadratischer Faktor von R. Ihre Bahn unter dieser Gruppe hat höchstens zwei Mitglieder: vier verschiedene Faktoren wären vom Gesamtgrad 8. Hat ihr Stabilisator eine ungerade Permutation, ist ihr Bild in CH_1(N_F) null. Andernfalls hat die Bahn genau zwei Mitglieder und der Stabilisator ist die gerade Untergruppe. Der simultane Vorzeichenwechsel (x,y,w)->(-x,-y,w) fixiert den quadratischen Faktor bis Skalar. Eigenwert -1 würde ihn zu w(ux+vy) machen, also reduzibel. Daher hat die Konik die Form A x²+B y²+T w²+D xy. Der Partner hat das Vorzeichen von D umgekehrt, und D !=0. R ist ein nichtnull skalares Vielfaches des Produktes. Diese Argumente enthalten auch alle Degenerationen der Koeffizienten; keine Division durch a,c vor Behandlung ihrer Nullfälle.

## 3. Exakte Klassifikation der nicht durch Symmetrie erledigten Koniken

Ist a=0, so muss A=0 (Koeffizient x^4); der Koeffizient x²w² erzwingt dann c=0, da eta !=0. Analog für c=0. Wenn beide null sind, lautet R=w^4-5eta x²y². Die beiden glatten Koniken sind w² ± sqrt(5eta)xy=0, beide in derselben rationalen Ebene. Das ist die bekannte Familie I0.

Andernfalls A,B !=0; normiere A=1 und schreibe B=r, T=t, D=d. Koeffizientenvergleich ergibt zwingend

    c=a r², d²=2r-eta/a, t=a²/4-eta a r^4/8,
    Ly-r Lx = -5a² (r^5-1)(2ar+eta)/4 = 0.

Ist 2ar+eta=0, verschwindet die Determinante der symmetrischen Konikmatrix t(r-d²/4)=t(2ar+eta)/(4a). Diese Alternative ist also niemals eine glatte Konik. Die andere Alternative r^5=1 wird durch Phase (1,lambda,1,lambda,lambda^-2) mit lambda=r^-2 auf c'=a' normalisiert: c'/a'=r² lambda=1. Diese Phase gehört zu H; sie ändert q_* nicht. Im normierten Fall r=1 (oder erneut durch Koeffizientenvergleich) ergeben sich

    P(a,eta)=64+5eta²a³-40eta a^4+12a^5=0,
    d²=2-eta/a,
    Q_±=x²+y²±d xy + a(2a-eta)w²/8.

Umgekehrt gilt exakt F_Y=-5a w Q_+ Q_- modulo P und d²-2+eta/a. Dies wurde auch unabhängig in den unzentrierten Koordinaten ausmultipliziert. Die Familie ist die bekannte I1 von Walcher, hier vollständig aus der Ebenenbedingung und der Chow-Vorzeichenwirkung hergeleitet, einschließlich Nullfälle. P besitzt fünf verschiedene nichtnull Wurzeln für generisches eta (Irreduzibilität und Charakteristik null, siehe unten). Kein d=0 und keine singuläre Konik generisch: die Bedingungen d²=0 oder 4 verlangen eta/a=2 bzw. -2 und damit durch P konstantes eta. Auch t=a²d²/8 ist nichtnull. Daher existieren zehn verschiedene glatte Koniken in diesem Chart. Alle fünf Koordinatenformen der Ebene z1,z2,z3,z4,z5 sind nichtnull und paarweise nichtproportional, weil a!=0 und x,y,w unabhängig. Auf der glatten, ihre Ebene aufspannenden Konik bleibt das wahr (kein nichtnull lineares Polynom verschwindet auf ihr). Jede geometrische glatte Konik über F ist isomorph zu P^1, ihre fünf Koordinaten sind also binäre quadratische Formen von Rang 3 ohne gemeinsamen Nullpunkt. Dies löst den konkreten R23-Existenztest ohne endlichen Scan. Die Existenz und die Formeln sind bekannte Ergebnisse; nicht als neu ausgegeben.

## 4. Arithmetischer Test: der vollständige I1-Zweig bleibt über C(s) irreduzibel

P ist irreduzibel vom Grad 5 in a über C(eta). Setze z=a/eta. Dann gilt eta^5=-64/[z³(12z²-40z+5)]. Die rechte Seite hat bei z=0 Bewertung -3 und ist kein fünfter Potenz. Über C(z), das die fünften Einheitswurzeln enthält, ist das Kummerpolynom irreduzibel (bei Primzahl 5). Die primitive Gleichung 64+eta^5 z³(12z²-40z+5)=0 ist damit irreduzibel in C[z,eta], und wegen Gauss auch in C(eta)[z]. Der nichtnull Skalierungswechsel liefert die behauptete Irreduzibilität von P. eta(s) hat Grad 6 als rationale Abbildung P^1->P^1. Für ein Wurzelfeld L=C(eta,a) vom Grad 5 und C(s) vom Grad 6 ist der Grad des Kompositums über C(eta) ein Vielfaches beider Grade, höchstens 30, also genau 30. Damit bleibt P über C(s) irreduzibel. Keine ungeprüfte Übertragung generischer Monodromie auf den tatsächlich verwendeten Basiskörper.

Entscheidend ist, ob der zweite Schritt d²=2-eta/a in E=C(s,a) aufspaltet. Wähle eine komplexe Zahl eta0 mit eta0^5=128/3. Dann ist a0=eta0/2 eine einfache Wurzel von P(a,eta0), denn

    P(eta/2,eta)=64-3eta^5/2,
    P_a(eta0/2,eta0)=-25eta0^4/2 !=0.

Die Gleichung P=0 definiert dort lokal eine glatte Funktion a(eta); 2-eta/a hat eine **einfache** Nullstelle, da P(eta/2,eta) in eta eine einfache Nullstelle besitzt (bzw. direkt a'=-1/10, D'=-12/(5eta0)). Nun hat jede eta0!=0 mindestens vier einfache Urbilder unter eta(s), selbst bei den k, für die eta0 ein Verzweigungswert ist: die Gleichung 5eta0 s^6-k s^5+1=0 besitzt Grad 6 und keine Nullstelle s=0; ihr Ableitungspolynom ist 5s^4(6eta0 s-k). Der einzig mögliche mehrfache Punkt ist s=k/(6eta0), dessen zweite Ableitung 30eta0 s^4 nicht null ist. Er kann höchstens doppelt sein. Wähle ein einfaches Urbild s0. Auf der irreduziblen Kurve P(a,eta(s))=0 über C(s) liegt über (s0,a0) ein glatter lokaler Ast mit Parameter s-s0 (P_a !=0). Dort hat 2-eta(s)/a eine einfache Nullstelle. Damit ist es in E kein Quadrat. Folglich hat die Erweiterung E(d)/C(s) Grad 10 und sämtliche zehn Koniken bilden einen einzigen Galoisorbit. Diese Aussage erfasst alle k!=0, einschließlich möglicher Kollisionen der Verzweigungswerte. Für I0 ist sqrt(5eta(s)) ebenfalls keine Funktion in C(s), denn bei den fünf einfachen Nullstellen von k s^5-1 hat eta Bewertung 1. Beide I0-Koniken sind daher konjugiert.

## 5. Chow-Spur verschwindet, auch bei unbekannten Relationen

Auf U ist w eine invertierbare Koordinate im Sinne der Randtrivialisation von O(1); die Einschränkung h=c1(O_Y(1)) verschwindet in CH^1(U), weil eine Koordinatenhyperfläche disjunkt zu U ist. Daher verschwindet der vollständige Ebenenschnitt h² nach Restriktion zu U. Die Gleichung F_Y=-5a w Q_+Q_- (bzw. die I0-Gleichung) zeigt: jede der beiden Konikklassen ist das Negative ihres Partners in CH_1(N_F), nach proper pushforward q (endlich) und Weglassen der Randgeraden. Alternativ ergibt sich dieselbe Relation sofort aus der ungeraden Transposition (13), die d gegen -d austauscht. Keine Gleichsetzung algebraischer Äquivalenz mit rationaler Äquivalenz. Die Galoisorbit-Summe der zehn I1-Klassen ist null, da sie sich in fünf solcher Paare aufteilt. Auch die Summe der beiden I0-Klassen ist null. Permutationen und Phasen sind über C und damit K' definiert; sie erzeugen keine neue nichtnull Orbitspur. Individuell durch ungerade Symmetrie fixierte Koniken waren bereits null.

Der Spann aller hier erfassten Konikklassen ist also ein Quotient einer endlichen Summe von Permutationsmoduln, deren jeweilige konstante Orbitvektoren auf null gehen. (Alle übrigen, möglicherweise positiven dimensionalen Familien in den Ebenen, sind individuell null.) Endliche Galoisgruppe nach Wahl eines gemeinsamen Zerfällungskörpers; Invarianten sind über Q exakt durch Mittelung. Deshalb ist W_rand^Gal=0, **auch wenn zusätzliche unbekannte Chowrelationen zwischen den Klassen existieren**. Für eine über K' definierte Chowklasse, deren geometrische Klasse in W_rand liegt, folgt Verschwinden über K', da der Basiswechsel zum algebraischen Abschluss über Q injektiv ist: endliche Definition einer rationalen Äquivalenz, anschließend Norm. Ebenso über K mittels Grad-5-Basiswechsel. Die geometrischen Klassen selbst werden nicht als null behauptet. Für Bildkurven statt Pushforward-Klassen ist der positive Bildgrad über Q invertierbar. Damit ist der Satz bewiesen.

## 6. Tatsächliche Prüfungen und Grenzen

Ausgeführtes Programm hodge_r24_pruefung.py, SymPy 1.14.0, kontrolliert exakt die sechs Quartikkoeffizienten, die Faktorisierung des Kompatibilitätsausdrucks, die Konikdeterminante, die vollständige normierte Faktoridentität, dieselbe Identität zusätzlich direkt in unzentrierten Koordinaten, die Kummer-Gleichung, Ableitungen und die Kompositions-Verzweigungsformel. Zwei anfängliche Assertions scheiterten nur an syntaktischer Gleichheit faktorisierter und expandierter Ausdrücke; nach Umstellung auf Differenzvereinfachung lief das Programm mit Exitcode 0. Zertifikat und echte Ausgabe beigefügt. Symbolik prüft nicht die geometrische Beweisführung formal. Separater KI-Agent nicht in den aufrufbaren Werkzeugen vorhanden. Eigene Gegenprüfung: Faktorbahn kann nicht vier Elemente haben; Eigenwert -1 erzwingt reduzible Konik; Nullfälle vor Division behandelt; Phasenprodukt =1; keine unerlaubte Linear-Disjunktheitsannahme (Gradargument); mindestens vier einfache Urbilder auch im kritischen k-Fall; Galoisinvarianten eines Quotienten mittels Mittelung; Norm statt unbewiesenen Abstiegs. Eine externe Begutachtung und Neuheitsprüfung der Chow-Folgerung fehlen.

## 7. Geprüfte Quellen und Einordnung

- Johannes Walcher, *On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic*, arXiv:1201.6427v1, https://arxiv.org/html/1201.6427 , §§3.2–3.5, 4, 5.2, insbesondere (3.9)–(3.23), (5.9)–(5.10). Original-HTML gelesen. Die I0-/I1-Existenz und Symmetrie sind bekannt. Walchers verbleibende Hauptkomponente I2 ist nicht durch seine dortige Rechnung als irreduzibel bewiesen. Seine Abel-Jacobi-Aussagen nicht als Chow-Nullbeweise verwendet. Eigene Anwendung: vollständige Eliminierung der Ebenen durch Randgeraden aus dem abgestiegenen Chowspann, einschließlich Galoisbeweis für den zusammengesetzten Parameter eta(s).
- Stacks Project, https://stacks.math.columbia.edu/tag/02RX (Lokalisierung) und https://stacks.math.columbia.edu/tag/02RH (endlicher flacher Push-pull), im Original geprüft; Homotopieinvarianz und elementare Kummer-Theorie. Keine Hodge-Vermutung oder äquivalente offene Aussage als Lemma.

## 8. Genau nächster Test

Untersuche Walchers I2 (3.25)–(3.31) im nicht bereits ausgeschlossenen offenen Chart: Ebene z5=-a1(z1+z2)-a2(z3+z4), z1-z2=-a3(z3-z4), mit Konik in den drei Koordinaten S=z1+z2, T=z3+z4, D=z3-z4 und Gleichung b1 S²+b2 ST+b3 T²+b4 D²=0. Setze das Quintikpolynom exakt ein, teile durch die Konik, berechne den saturierten Koeffizientenidealrest (a1 a2 a3 b2 b4 !=0 und nichtsinguläre Konik); insbesondere prüfe, ob die Vorzeichenwahl a3 -> -a3 durch Galois über dem tatsächlich zusammengesetzten Parameter erzwungen wird, oder ob eine Komponente aufspaltet. Diese Wahl entspricht der ungeraden Transposition (12) und lässt die Konikgleichung in S,T,D unverändert. Ein möglicher Quadratnachweis muss im Funktionenkörper der jeweiligen irreduziblen Komponente erfolgen, nicht bloß über C(eta). Prüfe zusätzlich die mögliche Druckfehlerstelle u=b1-b3 versus u=b1+b3 anhand der symmetrischen Faktoren (3.29)–(3.30). Keine allgemeine Konikklassifikation voraussetzen. Die R19-Obstruktionskubik und der v12-Periodennachweis bleiben alternative offene Arbeitsstränge. Die allgemeine Hodge-Vermutung und die Algebraizität von v11 bleiben offen.
