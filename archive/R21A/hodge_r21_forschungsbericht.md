# R21-A – Projektionssätze, alternierende Chowgruppen und Diskriminantenmodell

Datum: 5. Dezember 2026. R21-A setzt den dort genannten Paarprodukttest fort. Die R19-M-Aussage über v11 wird als Vorbefund übernommen, nicht erneut bewiesen oder auf v12/v13 übertragen.

## 1. Voraussetzungen und Resultate

Über C sei X=X_ψ die glatte Dwork-Sextik Σ x_i^6=6ψ Πx_i in P^5, ψ≠0, ψ^6≠1; k=6ψ. h ist die Hyperplaneklasse, G die effektive Diagonalgruppe (Ordnung 6^4). U ist der offene Koordinatentorus in X und M=M_k={y∈(C*)^6 : Σ y_i=k, Π y_i=1}, y_i=x_i^6/Πx_j. Der Quotient q:U→M ist ein endlicher étaler G-Torsor. Nach der bereits hergeleiteten Lokalisierung aus R20-A gilt

CH²(X)_Q^G / Q h² ≅ CH₂(M)_Q.

Die folgenden Aussagen sind neue Herleitungen in diesem Projekt (wissenschaftliche Priorität nicht behauptet). Alle Beweise sind ausgeschrieben und intern geprüft, nicht formalisiert oder extern begutachtet.

**A.** Sämtliche Flächen des konstanten Paarprodukttyps sind integral im Quotienten M und haben dort Chowklasse null. Allgemeiner: Sei T⊂M eine beliebige irreduzible geschlossene Fläche. Wenn für verschiedene Indizes i,j,l,m eine der Abbildungen

- π_p=(y_i,y_j,y_l y_m),
- π_s=(y_i,y_j,y_l+y_m),
- oder π_t=(y_i,y_j,y_l) (drei verschiedene Indizes)

auf T ein höchstens eindimensionales Bild hat, dann [T]=0 in CH₂(M)_Q. Im Produkttyp wird für einen explizit beschriebenen Zerfallsfall der R20-A-Nullteilsummensatz verwendet; die beiden anderen Typen sind davon unabhängig. Damit müssen bei einem nichtverschwindenden G-invarianten primitiven algebraischen Beitrag alle 90 Produkt-, 90 Summen- und 20 Dreikoordinatenprojektionen zweidimensionale Bilder haben (notwendige, nicht hinreichende Bedingungen). Die Zahlen zählen verschiedene Indexwahlen, nicht unabhängige Bedingungen. Für eine Fläche S⊂X mit S∩U≠∅ gilt derselbe Test an T=q(S∩U).

**B.** Jede Koordinatentransposition wirkt auf CH_j(M) für 0≤j<4 als −1, sogar mit ganzzahligen Koeffizienten. Folglich wirkt σ∈S₆ als sgn(σ). Eine Fläche, die von irgendeiner ungeraden Koordinatenpermutation stabilisiert wird, hat rational Chowklasse null. Ferner besteht eine konkrete Isomorphie

CH²(X)_Q^G / Q h² ≅ CH₂(D_k)_Q,

wobei D_k das affine Diskriminantenmodell

z²=disc_t(t⁶−kt⁵+e₂t⁴−e₃t³+e₄t²−e₅t+1)

über A⁴ mit Koordinaten e₂,e₃,e₄,e₅ ist. Dies ist eine Chow-Reduktion; nicht behauptet wird, dass CH₂(D_k)_Q verschwindet oder dass die Hodgeklasse algebraisch ist.

**C.** Falls T auf y_i=b∈C* liegt und b(k−b)^5≠5^5, ist [T]=0 in CH₂(M)_Q. Bei jedem glatten X sind damit pro Koordinate höchstens sechs bislang nicht entschiedene konstante Werte übrig. Für die v11-Faser k=8 exp(iπ/6) sind es exakt sechs verschiedene kritische Werte b=r exp(iπ/6), wobei r(8−r)^5+3125=0. Für die kritischen Träger wird keine Factorialität oder Picard-Aussage behauptet.

## 2. Beweis des Produktprojektionssatzes A

Wegen Permutationssymmetrie genügen die Indizes (0,1,2,3). Setze x=y₀, y=y₁, b=y₂y₃, v=y₂, w=y₄, P=xy, A=k−x−y, c=1/(Pb). Dann

(y₀,…,y₅)=(x,y,v,b/v,w,c/w),

und die einzige Restgleichung lautet

F(w)=w²−(A−v−b/v)w+c=0.

Alle x,y,b,v sind Einheiten. Die Konstante c ist eine Einheit, daher ist w automatisch invertierbar und die Rücktransformation ist regulär. Dies identifiziert M mit einer endlichen freien Doppelüberlagerung über B×G_m, B=G_m³ mit Koordinaten (x,y,b). Der Morphismus π_p:M→B ist flach, surjektiv und rein relativer Dimension 1. Für jede integrale geschlossene Kurve C⊂B bleibt nach Basiswechsel die freie Rang-2-Algebra über R_C[v,v^-1] erhalten, R_C der Koordinatenring der Kurve. Deren Injektion in die Algebra über K(v), K=C(C), folgt aus der freien Basis 1,w. Eine irreduzible quadratische Gleichung über K(v) impliziert also die Integrität des gesamten Urbildes (auch für singuläre C). Es gibt keine versteckten vertikalen Flächenkomponenten.

**Vollständiger Quadrattest.** Die Diskriminante ist Δ=(A−v−b/v)²−4c. Über dem algebraischen Abschluss von K wähle d mit d²=c≠0. Dann

v²Δ=(v²−(A+2d)v+b)(v²−(A−2d)v+b).

Die beiden monischen Faktoren haben keine gemeinsame Nullstelle: Differenz −4dv, und v=0 ist wegen b≠0 keine Nullstelle. Damit ist das Produkt im rationalen Funktionenkörper genau dann ein Quadrat, wenn jeder Faktor eine doppelte Nullstelle hat. Beide Diskriminanten müssen null sein, also (A±2d)²=4b. Subtraktion gibt 8Ad=0 und daher A=0. Einsetzen liefert c=b. Umgekehrt faktorisiert F(w) bei diesen Voraussetzungen bereits über K(v) als (w+v)(w+b/v). Dies gilt für beliebige Funktionenkörper K der Kurven, nicht bloß für generische numerische Parameter.

Unabhängiger Koeffizientenvergleich: Falls das monische Polynom (v²−Av+b)²−4cv² ein rationales Quadrat ist, ist es auch das Quadrat eines monischen Polynoms v²+Lv+M. Die Koeffizienten von v³,v² erzwingen L=−A, M=b−2c; v und Konstante liefern −4Ac=0 und 4c(b−c)=0. Wegen c≠0 ergibt sich dieselbe Klassifikation ohne Wahl einer Quadratwurzel.

Im integralen Fall ist [π_p^-1(C)]=π_p^*[C]=0 in CH₂(M), sogar integral: CH₁(G_m³)=0, denn G_m³ ist offen in A³ und CH₁(A³)=0 durch Homotopieinvarianz bzw. Surjektivität beim affinen Bündel über einem Punkt. Flacher Pullback erhält rationale Äquivalenz. Im zerfallenden Fall gilt schon A=0 auf C, also y₀+y₁=k und y₂+y₃+y₄+y₅=0 auf dem gesamten Urbild. Die beiden generisch verschiedenen Komponenten mit w=−v bzw. w=−b/v liegen außerdem jeweils auf einer Null-Paarsumme. Nach dem R20-A-Satz hat jede für sich verschwindende rationale Chowklasse in M. Die Verwendung des Vorresultats ist ausdrücklich auf diesen Fall beschränkt. Keine Schlussfolgerung aus dem Verschwinden bloß der Summe der beiden Komponenten.

Sei nun T irreduzible Fläche, deren Bildabschluss C höchstens eindimensional ist. Ein punktförmiges Bild ist unmöglich, da sämtliche Fasern der Projektion rein eindimensional sind. Somit ist C eine integrale Kurve und T eine zweidimensionale irreduzible Komponente von π_p^-1(C). Die zwei behandelten Fälle erfassen T vollständig. □

**Vorgegebener Test R20-A:** Für die konstanten Produkte y₀y₁=a, y₂y₃=b, y₄y₅=(ab)^-1 mit a,b≠0 liegt C={(x,a/x,b): x∈C*}. A=k−x−a/x ist eine nichtnull rationale Funktion (Zähler −x²+kx−a). Somit ist die Fläche immer integral und ihre Klasse null, bei allen komplexen Spezialparametern. Expliziter Hauptdivisortest: Der Träger {y₂y₃=b} ist integral über dem Ring C[x^±1,y^±1,v^±1] nach demselben Quadrattest (A=k−x−y nicht identisch null). Die Fläche ist sein reduzierter integraler Hauptdivisor xy−a=0. Dieser zweite Weg bestätigt die Chow-Nullklasse. Die Toruslokalisierung führt keine zusätzlichen Komponenten ein.

## 3. Beweise der Summen- und Dreikoordinatenprojektionen

Für π_s=(y₀,y₁,y₂+y₃) ist B=G_m²×A¹ mit Koordinaten (x,y,b). Schreibe y₂=v,y₃=b−v, y₄=w, y₅=1/(P v(b−v)w), P=xy. Die Restgleichung ist

w²−A w+1/(P v(b−v))=0, A=k−x−y−b.

Die Basis der freien Doppelüberlagerung ist das offene Stück W={v(b−v)≠0}⊂B×A¹. W→B ist glatt, surjektiv, relativ eindimensional, der anschließende Doppelüberlagerungsschritt ist endlich frei. Für eine integrale Kurve C⊂B mit Funktionenkörper K genügt erneut der Quadrattest über K(v).

- Ist b≠0 in K, hat Δ=A²−4/(P v(b−v)) bei v=0 einen einfachen Pol, daher ist es kein Quadrat.
- Ist b=0 und A≠0, hat v²Δ=A²v²+4/P zwei verschiedene Nullstellen über dem algebraischen Abschluss von K, daher ist es kein Quadrat.
- Ist b=0 und A=0, so ist C wegen ihrer Dimension genau die Kurve b=0, x+y=k in G_m²×A¹. Ihr Funktionenkörper ist C(x), P=x(k−x). Da k≠0, hat 1/P bei x=0 einen einfachen Pol. Δ=4/(P v²) ist damit auch über K(v) kein Quadrat. Hier wäre der Quadrattest nur über dem algebraischen Abschluss von K nicht ausreichend gewesen.

Somit ist jedes Kurvenurbild integral. Die Basischowgruppe CH₁(B)=0 (B offen in A³), deshalb ist [π_s^-1(C)]=0 sogar integral. Der Faserdimensionsschluss wie in §2 zeigt die Aussage für T.

Für π_t=(y₀,y₁,y₂) gilt analog B=G_m³; setze P=y₀y₁y₂ und A=k−y₀−y₁−y₂, y₃=v, y₄=w, y₅=1/(Pvw). Die Gleichung w²−(A−v)w+1/(Pv)=0 ist monisch mit Einheitskonstante über B×G_m. Die Diskriminante (A−v)²−4/(Pv) hat stets einen einfachen Pol bei v=0. Jedes Kurvenurbild ist integral, seine Klasse null. □

Die Rückübertragung für S⊂X erfolgt durch q_*[S∩U]=d[T] mit endlichem Grad d>0, q^*q_*=Σ_g g_*, und die R20-A-Lokalisierung. Es folgt e_G[S]=(deg S/6)h² in CH²(X)_Q. Die 90 Produkt- und 90 Summenabbildungen entstehen durch Wahl eines ersten ungeordneten Paars (15 Möglichkeiten) und eines zweiten disjunkten ungeordneten Paars (6 Möglichkeiten). 20 Dreierindexmengen sind möglich. Eine Änderung der Reihenfolge der ersten Koordinaten ändert die Bilddimension nicht.

## 4. Alternierendes Vorzeichen auf Chowgruppen und globales Diskriminantenmodell (B)

Vergiss y₄ und y₅. Es verbleibt die endliche flache Doppelüberlagerung p:M→G_m⁴, weil y₄ die Gleichung w²−Aw+c=0 erfüllt, A=k−Σ₀³ y_i und c=(Π₀³ y_i)^−1. Die Involution τ=(4 5) tauscht die beiden Wurzeln, auch auf der Verzweigung. Auf jeder prime cycle T gilt

p^*p_*[T]=[T]+τ_*[T].

Beweis am generischen Punkt des Bildes: Im irreduziblen quadratischen Fall hat p_*[T] Grad 2, und die reduzierte Urbildkomponente ist τ-stabil. Im gespaltenen Fall hat jede Komponente Grad 1 und der Pullback ist ihre Summe; sie werden vertauscht. Im Doppelwurzelfall liegt die einzige Komponente mit Grad 1 und generischer Länge 2 vor, und τ fixiert sie. Das umfasst sämtliche Fälle, ohne Étaleness auf dem Verzweigungsort vorauszusetzen. Flat pullback und proper pushforward respektieren rationale Äquivalenz. Für j<4 gilt CH_j(G_m⁴)=0 wie oben. Daher (1+τ_*)=0 auf CH_j(M) für j<4. Durch Umnummerierung gilt dies für jede Transposition, also für alle Permutationen die Vorzeichenwirkung. Über Q verschwinden alle Klassen mit ungeradem Stabilisator. Dieser Beweis betrifft nicht nur die Betti-Kohomologie. Chatzistamatiou verwendet die S_{n+1}-Wirkung bereits für andere Zwecke (insbesondere Nullzyklen und koniveau); keine allgemeine Neuheit der Symmetrieidee behauptet.

**Diskriminantenmodell.** M ist die affine geordnete Wurzelvarietät e₁=k,e₆=1 in A⁶, wobei e_i elementarsymmetrisch sind. Die Bedingung e₆=1 macht alle y_i invertierbar. Der Ring der S₆-Invarianten ist C[e₁,…,e₆]. Der Ring der A₆-Invarianten ist C[e₁,…,e₆]⊕V C[e₁,…,e₆] mit V=Π_{i<j}(y_i−y_j). Denn eine beliebige A₆-invariante Funktion zerlegt sich mittels einer ungeraden Permutation in einen symmetrischen und einen alternierenden Anteil. Der alternierende Anteil ist durch jeden y_i−y_j teilbar (verschwindet auf der Diagonalen), somit durch V; der Quotient ist symmetrisch. Es gilt V²=disc_t(Π(t−y_i)). Die Invariantenbildung ist über C exakt. Das Ideal (e₁−k,e₆−1) wird von Invarianten erzeugt, daher ist sein Schnitt mit dem Invariantenring genau das durch diese beiden Elemente erzeugte Ideal (Reynolds-Mittelung der Koeffizienten). Also ist der affine Quotient M/A₆ gleich dem genannten D_k.

Für einen endlichen Gruppenquotienten r:Y→Y/H gilt CH_j(Y)_Q^H≅CH_j(Y/H)_Q durch r_*, auch ohne Flachheit. Hier ist ein direkter Beweis: Auf rationalen Zyklusgruppen ist der Pushforward nach Einschränkung auf Invarianten eine Isomorphie, da H die irreduziblen Komponenten über jedem Primzyklus transitiv permutiert und der Grad jedes endlichen dominanten Anteils positiv ist. Der Quotient hat geometrische Fasern, die H-Orbits sind; dies impliziert die Transitivität (oder generisch nach algebraischem Abschluss des Restklassenkörpers). Jede rationale Äquivalenz unten, erzeugt durch div_W(f), hebt sich zu einer invarianten rationalen Äquivalenz oben: wähle eine irreduzible Komponente W' über W vom Grad d, ziehe f als rationale Funktion auf W' zurück, dividiere den Divisor durch d und mittlere über H. Nach der Normformel für Hauptdivisoren ist sein Pushforward div_W(f). Damit ist der Pushforward auch auf Chowgruppen injektiv auf Invarianten und surjektiv; die Exaktheit der rationalen Mittelung erlaubt invariante Zyklusrepräsentanten. Kein flacher Pullback des möglicherweise nichtflachen Quotienten wird benutzt.

Da A₆ nach dem ersten Teil auf CH₂(M)_Q trivial wirkt, erhalten wir die behauptete Isomorphie zu CH₂(D_k)_Q. Zusammen mit dem früheren offenen Quotienten ergibt sie B. Die Diskriminante ist nicht identisch null (etwa generischer separabler Sextikpolynom); keine Behauptung über Glattheit von D_k. Auf der v11-Faser kann y_i durch e^{−iπ/6} y_i ersetzt werden, dann Summe 8, Produkt −1. Das zugehörige rationale Modell verwendet das Polynom t⁶−8t⁵+e₂t⁴−e₃t³+e₄t²−e₅t−1. Die explizite Diskriminante in vier Variablen (245 Monome, Gesamtgrad 9) wurde erzeugt und an drei exakten unabhängigen Sylvester-Determinanten kontrolliert. Die Koeffizienten sind in hodge_r21_diskriminante.txt. Diese Datei ist kein Zertifikat über die Chowgruppe.

## 5. Konstante Einzelkoordinaten: glatte Träger erledigt (C)

Setze y₀=b≠0. Der Träger N_b⊂M hat fünf verbleibende invertierbare Koordinaten mit Summe K=k−b und Produkt 1/b. Wähle s∈C* mit s⁵=1/b. Die Torusisogenie aus dem projektiven Koordinatentorus von P⁴

 y_j=s z_j⁵/(Π_{l=1}^5 z_l), j=1,…,5

liefert eine endliche étale Überlagerung vom Grad 125 (Exponentenmatrix 5I₄−J₄, Smith-Normalform 1,5,5,5). Das Urbild ist das Torusstück des projektiven Dwork-Quintiks

Y_b: Σ z_j⁵=(K/s) Π z_j.

Der Urbildhypersurface ist genau der Basiswechsel, da der Nenner invertierbar ist. Eine projektive Singularität von Y_b muss alle z_j≠0 haben: Wenn eine Koordinate null ist, liefert jede nichtnull Koordinate eine nichtnull partielle Ableitung. Im Torus erzwingen die Gradientenbedingungen 5 z_j⁵=(K/s)Π z_j für alle j. Multiplizieren und kürzen ergibt (K/(5s))⁵=1, äquivalent b(k−b)^5=5^5. Umgekehrt existieren bei dieser Gleichung Singularitäten, indem man fünfte Einheitswurzeln mit passendem Produkt wählt. Es gibt dann 125 Toruspunkte modulo projektiver Skalierung. Die Aussage über das Verschwinden der Chowklasse wird ausdrücklich nur für den glatten Fall bewiesen.

Ist Y_b glatt, so ist Pic(Y_b)=Z·h durch schwachen Lefschetz und Exponentialfolge (H²(Y_b,Z)=Z·h, H¹(O)=0). Pic auf dem offenen Torusstück ist null: Divisoren können durch Abschluss erweitert werden, und h ist dort trivialisiert durch eine nirgends verschwindende Koordinatensektion. Die endliche étale Abbildung auf N_b injiziert Pic(N_b)_Q in die Picardgruppe des Urbildes mittels Norm oder push-pull; N_b ist glatt, rein dreidimensional, daher CH₂(N_b)_Q=Pic(N_b)_Q=0. Jeder Flächenpushforward nach M ist null. □

Der kritische Wert ist genau b(k−b)^5=3125. Für k=8e^{iπ/6} und b=re^{iπ/6} folgt r(8−r)^5+3125=0. Das Polynom ist vom Grad 6, ohne Nullstelle bei r=0, und teilerfremd mit seiner Ableitung (8−r)^4(8−6r). Beide mögliche kritische Argumente r=8,4/3 sind keine Nullstellen des ursprünglichen Polynoms. Somit bleiben genau sechs Werte pro Koordinate, deren Träger nicht durch diesen Satz erledigt sind. Aus der Singularität eines Trägers folgt keine nichtnull Chowklasse. Insbesondere wäre die Übertragung des glatten Picard-Arguments auf Weildivisoren des singulären Quintiks eine Lücke, keine zulässige Folgerung.

## 6. Tatsächlich ausgeführte Prüfungen und methodische Grenzen

- Python/SymPy: hodge_r21_pruefung.py wurde tatsächlich ausgeführt. Exakte Tests: Resultante und beide Diskriminanten der Faktoren; separater monischer Koeffizientenvergleich; explizite Zerfallsfaktoren; Pole in den beiden anderen Projektionen; Zahl der Indexwahlen; Smith-Normalform und vollständige Enumeration der 5^4 möglichen Wurzelexponenten mit 125 Kernelpunkten; teilerfremde kritische Polynom-Ableitung; Diskriminante des rationalen Modells und drei Sylvester-Determinantenchecks. Alle Rechnungen exakt, keine Gleitkommaannahme.
- Der erste Programmlauf brach bei einem strukturellen SymPy-Gleichheitsvergleich für die faktorisierten Ableitungen ab. Nach Ersatz durch expandierte Differenzgleichheit lief das komplette Programm mit Exitcode 0. Die erste Fehlermeldung wurde erhalten; keine mathematische Widerlegung durch den ersten Lauf.
- Internes Gegenaudit: (i) Quadratklassifikation alternativ durch Koeffizientenvergleich, nicht nur durch Faktorisierung; (ii) in allen flachen Überlagerungen bleibt die monische Modulbasis nach Kurvenbasiswechsel erhalten; (iii) im Sonderfall b=0,A=0 des Summenprojektionstyps wird der Quadratstatus im tatsächlichen Funktionenkörper, nicht lediglich im algebraischen Abschluss, geprüft; (iv) im Produktzerfall werden beide Komponenten einzeln durch das R20-A-Lemma erledigt; (v) die Chow-Transferformel im verzweigten Fall verwendet die generische Länge 2; (vi) keine flache Pullbackannahme beim A₆-Quotienten; (vii) keine Annahme der Factorialität des nodalen Quintiks. Diese Punkte sind im Beweis selbst enthalten.
- Ein separates parallel aufrufbares KI-Agentenwerkzeug war nicht vorhanden. Keine unabhängige externe Begutachtung, keine formale Verifikation. Rechnerische Kontrollen beweisen nicht allein die allgemeinen Chow-Aussagen; diese folgen aus den ausgeschriebenen Argumenten.
- Der R20-A-Bericht hatte einen falschen Stacks-Tag für die Lokalisierung (0AYB ist die key formula, nicht das Lokalisierungslemma). Die richtige Referenz ist 02RX. Dies ist ein Quellenfehler, kein identifizierter Fehler im verwendeten Lokalisierungsargument.

## 7. Geprüfte Quellen und Einordnung

- A. Chatzistamatiou, *First coniveau notch of the Dwork family and its mirror*, Math. Res. Lett. 16 (2009), 563–575, https://arxiv.org/abs/0804.2472 (Originaltext, Einleitung und dortige Verwendung der symmetrischen Gruppe, geprüft). Der neue Chow-Beweis verwendet nicht die Hodge-Vermutung und nicht den Koniveausatz als Ersatz für die konkrete Rechnung.
- Stacks Project, Lemma 42.19.3, https://stacks.math.columbia.edu/tag/02RX (Lokalisierungsfolge, Originaltext geprüft); Lemma 42.32.1, https://stacks.math.columbia.edu/tag/02TS (Surjektivität des affinen Bündelpullbacks); Lemma 42.20.2–3, https://stacks.math.columbia.edu/tag/02S0 (flacher Pullback und eigentlicher Pushforward erhalten rationale Äquivalenz, mit Divisor-Normformel in Lemma 42.18.1); https://stacks.math.columbia.edu/tag/0AZK (Varietätenfassung). Die Schlussketten in §§2–4 wenden diese Sätze konkret an. Die endliche-Quotienten-Isomorphie ist als klassisches Resultat aus Fulton, *Intersection Theory*, Example 1.7.6 bekannt und wurde hier zusätzlich selbst hergeleitet.
- Schwacher Lefschetz, Exponentialfolge, Künneth und GAGA sind Standardgrundlagen, wie im Vorgänger R20-A verwendet. Das Produktüberlagerungslemma von R20-A wurde in der erhaltenen Originalbeweisdatei gelesen, insbesondere der Fall vier- oder zweigliedriger Nullteilsummen. Keine erneute Reproduktion des Fermat-Hodge-Falls.

## 8. Genau nächster Test

Untersuche die sechs kritischen Träger N_b auf der v11-Faser, zuerst einen von ihnen in der äquivalenten normierten Form des nodalen Dwork-Quintiks Σ z_i⁵=5Πz_i. Prüfe den tatsächlich benötigten **G₅-invarianten** Anteil der Weildivisor-Chowgruppe des projektiven Quintiks modulo Hyperplaneklasse (G₅ effektive Diagonalgruppe, Ordnung 125), nicht die gesamte Klassen­gruppe. Konkrete geplante Herleitung: Bestimme mit dem Defektsatz für nodale Hypersurfaces in P⁴ die äquivariante Defektgruppe über die Auswertung von Grad-5-Polynomen an den 125 Knoten. Prüfe insbesondere den Determinantencharakter der Residuenabbildung und die Transitivität der G₅-Wirkung, sowie ob der invariante Auswertungsrang 1 genügt. Falls dieser Schritt gelingt, zeige die präzise Übertragung auf rationale Weildivisoren und den offenen Quotienten N_b (auch singulär, also nicht Pic=CH₂ annehmen). Falls er scheitert, dokumentiere genau den Defekt und prüfe eine mögliche nichtnull G-Mittelung des zugehörigen Flächenpushforwards. Die Äquivarianz des Defektsatzes und die Konsequenz für Chowgruppen sind in diesem Lauf **nicht bewiesen**. Kein weiterer rein numerischer Periodenscan.

Das Ziel bleibt die allgemeine rationale Hodge-Vermutung. Die Klasse v11 hat weiterhin keinen nachgewiesenen algebraischen Vertreter oder Nachweis der Nichtalgebraizität. Die neuen Aussagen sind notwendige Einschränkungen bzw. eine äquivalente Reduktion der algebraischen Chowfrage, keine allgemeine Lösung. Eine nichtnull Chowgruppe wäre allein ebenfalls keine Garantie einer nichtnull primitiven Betti-Klasse.
