# R23-A — Vollständiger Linien-Spurtest und Wiman-Jacobians

Datum: 5. Dezember 2026. **Status:** abgeschlossene mathematische Teiliteration, keine Lösung der allgemeinen Hodge-Vermutung und keine wissenschaftliche Prioritätsbehauptung.

## 0. Ausgangspunkt und Abgrenzung

Sein Bericht und sein nächster Test wurden gelesen. R23-A bearbeitet genau den dort vorgeschlagenen Wiman-Linientest; die analytischen Hodge-Rechnungen der Vorgängerrunden werden nicht neu zertifiziert.

## 1. Präziser Satz

Sei k in C* und, für die Interpretation auf der Sextik, zusätzlich (k/6)^6 != 1. Setze K=C(b), K'=C(s), b=s^(-5), eta=(k s^5-1)/(5 s^6), und

- N/K = {y_1+...+y_5=k-b, y_1...y_5=1/b} im fünfdimensionalen Torus;
- Y/K' = {sum z_j^5=5 eta prod z_j} in P^4, mit offenem Torusstück U;
- q: U -> N_{K'} durch y_j=s z_j^5/(prod z_j), ein endlicher étaler Torsor unter H=(mu_5)^3 vom Grad 125.

Sei F ein algebraischer Abschluss von K'. Für eine geometrische Gerade ell in Y_F setze Z_ell=q_*[ell intersect U_F] in CH_1(N_F)_Q (null, falls der Schnitt leer ist). Sei W der Q-lineare Spann aller Z_ell.

**Satz:** W hat Dimension höchstens 1. Jede ungerade Koordinatenpermutation wirkt auf W mit Vorzeichen minus; eine Galoisautomorphie über K', welche die beiden Wiman-Zweige vertauscht, wirkt ebenso mit minus. Daher gilt W^{Gal(F/K')}=0. Insbesondere verschwindet jeder in CH_1(N_{K'})_Q definierte Zyklus, dessen geometrische Klasse in W liegt. Dasselbe gilt über K nach Grad-5-Basiswechsel. Insbesondere sind ALLE abgestiegenen Kurven aus Bildern von Geraden der generischen Quintik erfasst, nicht nur van-Geemen-Geraden oder bestimmte geschlossene Punkte der Linienparameterkurve.

Diese Aussage beweist nicht W=0 über F. Sie beweist nicht CH_1(N)_Q=0 und betrifft keine anderen Kurventypen. Unter dem bereits in R22-A bewiesenen Isomorphismus CH_2(M_k)_Q -> CH_1(N)_Q (sowie der R20/R21-Quotientenreduktion) folgen die entsprechenden Nullklassen der horizontalen Flächen bereits modulo rationaler Äquivalenz. Dieser letzte Transfer ist von den früheren Beweisen abhängig; der Satz über N wird hier eigenständig hergeleitet.

## 2. Bekannte Linienklassifikation und exakte Komponentenerweiterung

Mustaţă, Einleitung 0.1 und §§6–7, bestimmt den generischen Fano-Raum: 375 isolierte Geraden auf Koordinatenhyperflächen und zwei disjunkte glatte Kurven vom Geschlecht 626. Candelas–de la Ossa–van Geemen–van Straten, §§2–4, identifizieren deren H-Quotienten mit den glatten Geschlecht-6-Wiman-Kurven C_+ und C_- auf dem del-Pezzo-Flächenmodell. H bewahrt jede Komponente, A5 ebenso; eine ungerade Permutation vertauscht die beiden. In ihrer Gleichung (2.8) ist phi²=32/eta^5-3/4. Die beiden Komponenten des Quotienten haben im rationalen (sigma,tau)-Chart Gleichungen G+phi H_poly=0 bzw. G-phi H_poly=0, wobei H_poly das dortige Polynom und nicht die Phasengruppe bezeichnet. Die Plücker-Konstruktion (§4) macht die algebraische Quotientenbeschreibung explizit. Die geometrischen generischen Sätze gelten hier, weil eta(s) eine nichtkonstante rationale Funktion ist, sodass C(s) eine endliche Erweiterung von C(eta) darstellt; der geometrische generische Punkt bleibt generisch.

Einsetzen liefert exakt

    phi² = 32*5^5/[b(k-b)^5] - 3/4
         = [128*5^5*s^30 - 3*(k*s^5-1)^5]/[4*(k*s^5-1)^5].

Bei jeder der fünf einfachen Nullstellen von k*s^5-1 ist die Polordnung genau fünf (Zähler dort nicht null). Also ist phi² KEIN Quadrat in C(s). Bereits in C(b) hat es einen einfachen Pol bei b=0 und einen Pol fünfter Ordnung bei b=k. Der minimale Komponentenzerfällungskörper über K' ist damit genau K'(phi): G und H_poly sind fest, und die nichttriviale Automorphie von K'(phi)/K' vertauscht die zwei verschiedenen geometrisch irreduziblen Wiman-Komponenten. Die beiden Linienkomponenten sind über den expliziten Quotienten jeweils durch ihr Bild eindeutig bestimmt, also werden auch diese vertauscht. Es wird nicht behauptet, dass damit jede einzelne Gerade rational definiert ist. Unabhängige Kontrolle: Mustaţǎs Stein-Faktorisierung hat in der eta-Geraden dieselben sechs Verzweigungspunkte (eta=0 und eta^5=128/3).

**Zusatz: Geschlecht des Komponenten-Doppeldeckels.** Sei P(b)=128*5^5-3*b(k-b)^5. Sein Grad ist sechs, P(0)=P(k)=128*5^5 und P'(b)=-3(k-b)^4(k-6b). Der einzige mögliche mehrfache Nullpunkt ist b=k/6, genau wenn (k/6)^6=128/3; dann ist die Vielfachheit zwei, denn P''(k/6)=18(5k/6)^4 !=0. Sonst sind alle sechs Nullstellen einfach. Die quadratische Erweiterung über C(b) verzweigt somit an 8 bzw. 6 Punkten (einschließlich der zwei Pole), am Punkt unendlich nicht; ihr glattes projektives Modell hat Geschlecht 3 bzw. 2. Der Basiswechsel b=s^-5 ist fünffach, verzweigt nur bei 0 und unendlich. Über b=0 bleibt ein Verzweigungspunkt, über b=k liegen fünf, und über den einfachen Nullstellen jeweils fünf. Daher hat die Erweiterung über C(s) 36 bzw. 26 Verzweigungspunkte und Geschlecht 17 bzw. 12. Für v11 gilt k^6=-8^6, daher Geschlecht 3 bzw. 17. Diese Zahlen sind keine Aussage über die Geschlechter der Wiman-Parameterkurven selbst.

## 3. Vorzeichenwirkung auf der offenen Quotienten-Chowgruppe (direkter Beweis)

Über jedem Erweiterungskörper von K ist die Projektion p:N -> G_m^3, die die letzten zwei Koordinaten vergisst, endlich frei vom Grad 2: Sind die ersten drei y_i fest, haben die letzten beiden die vorgegebene Summe A=k-b-y_1-y_2-y_3 und das invertierbare Produkt B=(b*y_1*y_2*y_3)^(-1). Ihr Ring lautet R[t]/(t²-A t+B); t ist automatisch eine Einheit. Die Involution tau wechselt t mit A-t. Für jeden Primzyklus gilt p^*p_* = 1+tau_*. Dies folgt über dem generischen Punkt seiner Bildvarietät aus der Faktorisierung des quadratischen Polynoms: gespalten, irreduzibel mit Restkörpergrad 2, oder doppelte Wurzel mit Länge 2. Damit gilt die Formel auf Chowgruppen einschließlich des Verzweigungsfalls.

CH_1(G_m^3)=0 durch Lokalisierung aus CH_1(A^3)=0 und Homotopieinvarianz. Somit ist tau_*=-1 auf CH_1(N)_Q. Alle Transpositionen sind gleichartig, jede gerade Permutation wirkt daher als Identität. Diese Aussage betrifft rationale Äquivalenz auf N, nicht nur homologisch triviale Kurven auf Y.

## 4. Entscheidender Wiman-Test: kein Grad-null-Beitrag

Wir arbeiten über F. Sei T eine der beiden glatten Linienparameterkurven, C=T/H ihre Wiman-Kurve. Der universelle Geradenraum V -> T ist das projektive Geradenbündel (flach von relativer Dimension 1) mit eigentlicher Auswertung V -> Y. Das Kompositum

    f_T : CH_0(T)_Q --flat pull--> CH_1(V)_Q --proper push--> CH_1(Y)_Q
                        --restriction to U--> CH_1(U)_Q --q_*--> CH_1(N)_Q

ist ein wohldefinierter Homomorphismus. An einem geometrischen Punkt ist sein Wert Z_ell; er ist H-invariant, da q die Phasenwirkung quotientiert. Für r:T->C, den H-Quotienten, gilt r^*r_* = sum_{h in H} h_* auf Nullzyklen (auch mit Stabilisator-Multiplizitäten). Deshalb

    f_T = f_C o r_*,    f_C=(1/125) f_T o r^*.

Diese Definition vermeidet insbesondere die ungeprüfte Annahme eines universellen Geradenbündels auf C selbst. Weil die Koordinatenpermutationen die Phasengruppe normalisieren, sind alle Abbildungen mit der A5-Wirkung verträglich. Nach §3 ist f_C(a_*D)=f_C(D) für a in A5.

**Genusrechnung.** Die A5-Aktion auf C ist treu. Das folgt z.B. aus der antikanonischen Einbettung des del-Pezzo-Modells in P^5 und der kanonischen Einbettung von C darin (Candelas et al. §§3.2, 3.4, 6.4). Ein projektiver Automorphismus, der eine irreduzible, den P^5 aufspannende Kurve punktweise fixiert, ist die Identität: sein Fixort besteht aus projektivierten Eigenräumen, also müsste C in einem Eigenraum liegen. Die del-Pezzo-Aktion ist treu (etwa Permutationswirkung auf den zehn ausgezeichneten Geraden). Damit ist die Quotientenabbildung a:C->B=C/A5 vom Grad 60. Es gilt Riemann–Hurwitz

    10 = 60(2g(B)-2) + R.

Für g(B)>=2 wäre die rechte Seite mindestens 120. Für g(B)=1 müsste R=10 gelten. Ein einziger verzweigter Bildpunkt mit Stabilisatorordnung e>=2 trägt aber 60(1-1/e)>=30 zu R bei. Also ist g(B)=0; es gibt keine Alternative. Weil die Stabilisatoren in Charakteristik null zyklisch sind, sind die möglichen Ordnungen 2,3,5 (A5). Die exakte Rechnung 30 n_2+40 n_3+48 n_5=130 ergibt einzig (n_2,n_3,n_5)=(3,1,0). Der Quotient ist über F eine P^1. Unabhängige Gegenrechnung über die kanonische Darstellung: Die Charakterwerte des 6-dimensionalen Raums in der Tabelle 4 der Primärquelle auf e,(12)(34),(123),(12345) sind 6,-2,0,1. Die A5-Klassengrößen 1,15,20,24 liefern Invariantendimension (6-30+0+24)/60=0. Die kanonische Linearisierung kann sich von der gegebenen Darstellung auf H^0(K_C) allenfalls um einen Charakter unterscheiden, auf A5 gibt es keinen nichttrivialen Charakter. Auch diese Rechnung ergibt g(B)=0; die Riemann–Hurwitz-Herleitung genügt allein.

Nun ist a^*a_*D=sum_{g in A5} g_*D. Daher 60 f_C(D)=f_C(a^*a_*D). Wenn deg D=0, dann deg(a_*D)=0, also a_*D=0 in CH_0(P^1). Somit f_C(D)=0. Insbesondere hängen die Werte sämtlicher geometrischer Linienpunkte auf T nur von ihrem Grad ab, und alle geometrischen Geraden in derselben Komponente haben denselben Wert u_T in CH_1(N_F)_Q. Die 626-dimensionalen bzw. 6-dimensionalen Jacobischen Varietäten sind nicht als null behauptet: nur ihr Grad-null-Beitrag unter der hier konstruierten Korrespondenz ist null. Hier liegt die entscheidende Erweiterung gegenüber R22-A.

## 5. Komponenten-Vorzeichen, Norm und beliebige Abstiegszyklen

Für die zwei Linienparameterkomponenten T_+,T_- heißen die gemeinsamen Klassen u_+,u_-. Da eine ungerade Koordinatenpermutation T_+ auf T_- abbildet, gilt durch §3 u_-=-u_+. Die isolierten 375 Geraden liegen vollständig in der Koordinatenbegrenzung und haben Z_ell=0. Also W=Q*u_+, möglicherweise null. Nach §2 existiert eine Galoisautomorphie sigma von F/K', die T_+ und T_- vertauscht. Weil q und U über K' definiert sind, gilt sigma(u_+)=u_-=-u_+. In Charakteristik null ist daher W^{Gal(F/K')}=0.

Die Basiswechselabbildung CH_1(N_{K'})_Q -> CH_1(N_F)_Q ist injektiv. Begründung: Eine rationale Äquivalenz über dem algebraischen Abschluss verwendet endlich viele Träger, rationale Funktionen und Koeffizienten; alles steigt zu einer endlichen Erweiterung E/K' ab. Dort verschwindet die Klasse (nach gegebenenfalls Beseitigung der rationalen Nenner). Endlicher flacher Push-pull multipliziert mit [E:K'], was über Q invertierbar ist. Für eine über K' definierte Klasse ist ihr geometrischer Basiswechsel Galois-fest; liegt er in W, ist er folglich null, und die ursprüngliche Klasse ist null.

Insbesondere ist eine über K' definierte Kurve mit geometrischen Komponenten, die Bilder von Geraden sind, erfasst: q ist endlich und die Abbildung einer nichtleeren offenen Geraden auf ihr Bild hat einen positiven ganzzahligen Grad d, daher ist die Klasse des Bildes gleich Z_ell/d über Q. W erfasst diese Klassen unabhängig von möglichen Stabilisatoren oder verschiedenen Bildgraden. Dasselbe gilt für Summen und rationale Linearkombinationen. Über K gilt die Folgerung mittels der Grad-5-Erweiterung K'/K und erneut Push-pull. Der Satz ist bewiesen.

**Relevante Unterscheidung:** Dieser Beweis eliminiert alle abgestiegenen Linienzyklen, nicht alle rationalen Kurven oder alle Kurven auf dem Quintik. Selbst falls W über F nichtnull wäre, verschwindet der Abstieg. Eine endliche Suche war nicht notwendig. Keine Hodgeklasse wurde als Lemma für rationale Äquivalenz verwendet.

## 6. Tatsächlich ausgeführte Kontrollen

`hodge_r23_pruefung.py` (SymPy 1.14.0) prüft in exakter Algebra: Substitution in die Wiman-Relation; Grad und Nichtkürzung des Zählers; Ableitungen von P und Ausnahmefall; Quadratfreiheit für k^6=-8^6 und exakten ggT r-1/6 im Ausnahmefall nach b=k*r; alle 60 geraden Permutationen von fünf Elementen und ihre Ordnungen; vollständige nichtnegative Lösung der Riemann–Hurwitz-Gleichung; die Polynomfaktorisierung aus den Gleichungen (2.6)–(2.9) der Quelle. Eine erste Ausführung scheiterte an syntaktischer Gleichheit zweier algebraisch gleicher faktorisierter SymPy-Ausdrücke; korrigiert zu expand(Differenz)==0. Die korrigierte Ausführung lief mit Exitcode 0. Zertifikat und Ausgaben liegen bei. Keine numerische Nullannahme. Die endlichen Rechnungen prüfen nur die angegebenen Identitäten, nicht die geometrische Beweisführung formal. Der Zusatz zur Verzweigung folgt aus den bewiesenen Bewertungen und Riemann–Hurwitz.

Interne Gegenprüfung: (i) die Galoiswirkung bezieht sich auf den tatsächlichen Körper C(s), nicht auf eine symbolisch unabhängige eta; (ii) Grad-null wird auf Chowgruppen und nicht nur in Betti-Kohomologie eliminiert; (iii) die universelle Familie wird erst auf dem wirklichen Fano-Raum verwendet, danach über Transfer quotientiert; (iv) Transpositionswirkung berücksichtigt doppelte Wurzeln; (v) die Bildgradfrage ist durch Q-Koeffizienten abgesichert; (vi) die Injektion unter algebraischem Abschluss verwendet endliche Definition und Norm, keine unzulässige Galois-Abstiegsbehauptung für alle Chowklassen. Separate KI-Agenten wurden in den verfügbaren Werkzeugen gesucht, waren nicht aufrufbar. Die Gegenprüfungen sind eigene Rechnungen und Argumente, keine unabhängige KI-Begutachtung. Keine formale Beweisassistentenprüfung.

## 7. Geprüfte Quellen

- Candelas, de la Ossa, van Geemen, van Straten, *Lines on the Dwork Pencil of Quintic Threefolds*, ATMP 16 (2012), 1779–1836, §§1.1, 2.1 (insb. (2.6)–(2.9)), 3.2–3.4 (Tabelle 4), 4.2 (Plücker-Überlagerung), 6.4 (kanonische Einbettung): Original-HTML https://arxiv.org/html/1206.4961v1 . Die Linienklassifikation, Quotientenkurven und Permutationswirkung sind bekannte Resultate. Die konkrete Chowkorrespondenz und der Abstiegssatz sind die hier hergeleiteten Folgerungen, nicht aus der Quelle als neuer Satz zitiert.
- Anca Mustaţă, *Degree 1 Curves in the Dwork Pencil and the Mirror Quintic*, Math. Ann. 355 (2013), 97–130, Einleitung 0.1 und §§6–7, https://arxiv.org/html/math/0311252 ; Original-PDF https://arxiv.org/pdf/math/0311252 , erste Seite visuell kontrolliert. Generischer Fano-Raum und Stein-Doppeldeckel. Die im alten Vorabtext an anderer Stelle auftretende Hyperelliptizitätsbeschreibung wird hier nicht übernommen; die Argumente verwenden nur Geschlecht, Quotienten und explizite spätere Wiman-Beschreibung.
- Stacks Project, Lemma 42.19.3, https://stacks.math.columbia.edu/tag/02RX (Lokalisierungsfolge); §42.15, Lemma 42.15.2, https://stacks.math.columbia.edu/tag/02RH (endlicher flacher Push-pull); Standardresultate zu Homotopieinvarianz und Riemann–Hurwitz. Keine offene Hodge-Aussage als Voraussetzung.

## 8. Genau nächster Test

Der Linienansatz ist damit für Abstieg aus dem generischen Quintik abgeschlossen; nicht noch einmal einzelne van-Geemen-Zyklen prüfen. Wechsle zur nächsthöheren Kurvenklasse, geometrisch glatten ebenen Koniken in Y. Konkrete Aufgabe: auf P^1 fünf quadratische binäre Formen Q_1,...,Q_5 von Rang 3 (sie spannen H^0(O(2))) mit keinem gemeinsamen Nullpunkt und der Identität sum Q_j^5 = 5 eta prod Q_j untersuchen. Für ein generisches eta sind die elf Koeffizientenbedingungen vom Grad 10 exakt zu erfüllen. Bestimme zuerst, ob in der offenen Lage ohne identisch verschwindende Q_j und mit paarweise nichtproportionalen Q_j eine algebraische Komponente die eta-Gerade dominiert; verwende saturierte Ideale/Elimination und berücksichtige PGL_2, gemeinsame Skalierung und Phasen. Ein endlicher erfolgloser Versuch beweist keine Nichtexistenz. Bei Existenz: Galois- und A5-Wirkung auf dem Parameterraum und dessen Chowkorrespondenz bestimmen; bei exaktem Ausschluss erst dann zu anderen Koniklagen oder höheren Graden wechseln. Kein Hodge-Existenzbeweis aus einer bloßen CH_1-Nichtnullklasse.
