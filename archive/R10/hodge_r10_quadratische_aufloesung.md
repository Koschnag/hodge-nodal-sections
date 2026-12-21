# R10 — Quadratische Schnitte der Dwork-Sextik: exakte Charakterkohomologie und negativer Trägertest

Datum: 4. Dezember 2026. R10 bearbeitet den priorisierten quadratischen Trägertest. Keine allgemeine Lösung der Hodge-Vermutung. Die folgenden Resultate sind eigene Ableitungen aus bekannten Sätzen, intern mathematisch geprüft und durch zwei unterschiedliche exakte Rechenwege kontrolliert, nicht extern begutachtet.

## 1. Hauptresultat

Für \(X_\psi=\{\sum_{i=0}^5x_i^6-6\psi\prod_i x_i=0\}\subset\mathbb P^5\), \(\psi^6\ne1\), setze
\(Y_{\psi,\lambda}=X_\psi\cap\{x_0x_1=\lambda x_2x_3\}\), \(\lambda\in\mathbb C^*\). Betrachtet werden genau die Parameter, bei denen die einzige Singularitätsmenge von Y aus den sechs festen gewöhnlichen Doppelpunkten auf der Scheitelgeraden \(x_0=x_1=x_2=x_3=0\) besteht. Nach R09 gilt dies für jedes zulässige ψ für alle bis auf endlich viele λ; ψ=0, λ⁶≠1 ist ebenfalls zugelassen. Es sei
\[K=\{(\zeta_i)\in\mu_6^6:\prod\zeta_i=1,\ \zeta_0\zeta_1=\zeta_2\zeta_3\}/\mu_6.\]

**Satz R10.** Eine projektive K-äquivariante kleine Auflösung \(Z\to Y\) besitzt
\[b_0=b_6=1,\quad b_1=b_5=0,\quad b_2=b_4=2,\quad b_3=1290.\]
H² und H⁴ sind triviale K-Darstellungen. Jeder der 216 komplexen K-Charaktere kommt in H³ vor (Multiplizität 2 bis 10; Verteilung unten). Insbesondere gibt es **keinen fehlenden Charakter**, mit dem das R08-Lokalisierungsargument auf die quadratische Familie übertragen werden könnte.

Ferner gilt exakt
\[\operatorname{im}\bigl(H_4(Y,\mathbb Q)\longrightarrow H_4(X_\psi,\mathbb Q)\bigr)=\mathbb Q\,\mathrm{PD}(h^2).\]
Alle allgemeinen quadratischen Schnitte tragen somit nur die Hyperflächenrichtung, keine primitiven Klassen. Das trifft auch auf jede Koordinatenpermutation zu. Besondere Schnitte mit zusätzlichen Singularitäten sind ausdrücklich nicht ausgeschlossen. Weder Nichtalgebraizität der 450 Klassen noch eine allgemeine Hodge-Aussage wird daraus abgeleitet.

## 2. Kleine Auflösung und äquivariante Deformation

Der Rang-vier-Quadrikkegel Qλ hat Gleichung x0x1=λx2x3 und Scheitelgerade L. Eine seiner beiden kleinen Auflösungen erhält man durch die Inzidenzbedingungen
\[t x_0=s x_2,\qquad s x_1=\lambda t x_3,\qquad [s:t]\in\mathbb P^1.\]
Für festes [s:t] ist die Faser ein linearer P³ mit Koordinaten [u:v:w:z] und Parametrisierung
\[(x_0,x_1,x_2,x_3,x_4,x_5)=(su,\lambda tv,tu,sv,w,z).\]
Der Inzidenzraum ist ein P³-Bündel über P¹, das Projektivbündel der Summanden O(-1)⊕O(-1)⊕O⊕O (in der Konvention der Geraden). Außerhalb L ist die Abbildung isomorph, über L ist die Faser P¹. Die Urbild-Dreifalt Z von Y wird im Bündel durch den Pullback der Sextik definiert, in der Darstellung oben durch
\[(s^6+t^6)u^6+(s^6+\lambda^6t^6)v^6+w^6+z^6-6\psi\lambda s^2t^2u^2v^2wz=0.\]
An jedem Punkt über L, der zu Y gehört, ist einer der Ableitungen der Sextik in einer affinen Koordinate w/z bzw. z/w ungleich null: w⁶+z⁶=0 und w,z≠0. Daher ist Z dort glatt. Außerhalb L ist Z glatt genau dort, wo Y glatt ist. Unter den Voraussetzungen ist Z eine glatte projektive Dreifalt, und die sechs Ausnahmefasern sind P¹. Es gibt keine zusätzlichen Ausnahmeflächen. Der Beschränkung der diagonalen Wirkung auf K entspricht [s:t]↦[ζ0 s:ζ2 t], was beide Inzidenzbedingungen erhält.

Bei Variation von (ψ,λ) in C×C* ist der Inzidenzraum ein glattes relatives Projektivbündel (die lineare Koordinatentransformation durch λ ist invertierbar). Das glatte Gebiet U der relativen Sextik Z ist Zariski-offen (eigentliche Abbildung, Faser-Singularitätsort abgeschlossen), nichtleer, da (ψ=0,λ⁶≠1) glatt ist; es ist wegzusammenhängend als nichtleere Zariski-offene Teilmenge eines irreduziblen komplexen glatten Parameterraums. Die Gleichungen zeigen relative Glattheit an jedem glatten Faserpunkt. Ehresmann und die global definierte K-Wirkung liefern Konstanz sämtlicher K-Charaktervielfachheiten über U. Für diesen Test braucht man keine Auflösung des gesamten λ-Büschelbasisortes und keine Analyse der Grenzfasern 0,∞: bereits die notwendige Abwesenheit eines K-Charakters in der einzelnen allgemeinen Faser scheitert. Eine umfassende Büschelaufklärung wird nicht behauptet.

## 3. Kohomologie bei ψ=0

Fixiere λ⁶≠1. Der Morphismus g:Z→P¹ aus der Inzidenz ist eigentlich, mit Gleichung
\[A u^6+B v^6+w^6+z^6=0,\quad A=s^6+t^6,\quad B=s^6+\lambda^6t^6.\]
A und B haben je sechs verschiedene Nullstellen, disjunkt; beide sind ungleich null bei [0:1],[1:0]. Die glatten Fasern sind isomorph zur Fermat-Sextikfläche S; ihre H¹ und H³ sind null. Bei A=0 bzw. B=0 ist die Faser der projektive Kegel über einer glatten Fermat-Sextikkurve C (mit den jeweils anderen drei Koordinaten); diese hat genus 10. Seine Auflösung ist ein P¹-Bündel über C, mit einem kontrahierten Abschnitt C. Aus der relativen Kohomologie des Paares (Auflösung, Abschnitt) folgen H¹=0, H²=Q, H³≅H¹(C)(-1), H⁴=Q, H⁰=Q. Der H²-Generator ist die Hyperflächenklasse (nicht null, schränkt sich auf C mit Grad 6 ein, wenn C als Hyperflächenbasis im Kegel gewählt wird). Äquivarianz der Kegelformel folgt aus der natürlichen Projektionsabbildung auf C und der invarianten relativen Divisorklasse.

Somit R¹g_*Q=0; R⁰g_*Q=Q. Für die glatte offene Basis ist der lokale Monodromieoperator um eine Nullstelle von A die Multiplikation u↦ζ6^{±1}u, durch Wahl einer sechsten Wurzel von A zur Fermat-Trivialisierung. Shiodas Charakterformel sagt, dass H²_prim der Fermatfläche genau die Exponententupel (u,v,w,z) in {1,...,5}⁴ mit Summe 0 modulo 6 enthält, jeweils einmal. Keiner dieser Charaktere ist invariant unter Multiplikation von u mit ζ6. Deshalb ist die globale Invarianz in H² der glatten Faser genau Qh. Für R²g_*Q über der ganzen Basis entsteht kein weiterer Abschnitt mit Träger an den zwölf besonderen Punkten: Jeder dortige H²-Stalk ist eindimensional und von der globalen Hyperflächenklasse erzeugt, deren nahe Restriktion nicht null ist. Dies folgt auch unmittelbar durch die Morphismen der konstanten Garbe Q→R²g_*Q, gegeben durch die relative Hyperflächenklasse, auf den Stalks bei den besonderen Punkten. Daher H⁰(P¹,R²g_*Q)=Qh. Leray für totalen Grad 1 und 2 ergibt H¹(Z)=0 und die exakte Folge
\[0\to H^2(\mathbb P^1,\mathbb Q)\to H^2(Z,\mathbb Q)\to H^0(\mathbb P^1,R^2g_*\mathbb Q)\to0.\]
Keine Differentiale: R¹=0, Basis hat reelle Dimension zwei. Die zwei Generatoren sind die Klassen der Faserdivisoren g^*O(1) und der Pullback von O_{P5}(1); beide K-invariant. Dualität liefert H⁴=Q² trivial und H⁵=0. Z ist zusammenhängend (zusammenhängende Fasern über zusammenhängender Basis). Daher H⁰=H⁶=Q. Diese Aussagen übertragen sich über U. Die zwei genannten Divisorklassen bleiben über U eine Basis, da sie aus globalen Linienbündeln stammen.

## 4. Vollständige K-Charakterrechnung

Wähle die Projektivkarte ζ5=1 und ζ=e^{2πi/6}. Jeder K-Element entspricht genau einem Tripel (a,b,c) in (Z/6)^3 mit Koordinatenexponenten
\[(a,b+c-a,b,c,-2(b+c),0).\]
Sei H=ker(a-b) der Kern der Wirkung auf [s:t], Ordnung 36. K/H≅μ6. Ein K-Charakter r=(r1,r2,r3) schränkt sich auf H mit Signatur h=(r1+r2,r3) ein. Wir berechnen den virtuellen K-Modul \(E(Z)=\sum_j(-1)^jH^j(Z,\mathbb C)\). Alle Rechnungen sind in Z/6.

- Auf der Basis außer den zwölf Kegelparametern und 0,∞ ist die K/H-Wirkung frei, der Quotient C* minus zwei Punkte hat kompakt getragene Eulercharakteristik -2. Der virtuelle Beitrag ist -2 Ind_H^K E(S). Dies gilt auch mit nichttrivialer Monodromie, da die kompakt getragene Eulercharakteristik einer lokalen Garbe auf einem endlichen CW-Raum nur von ihrem Rang abhängt; äquivariant auf den freien Basiszellen ergibt sich die induzierte Darstellung. Auf H wirken die Faserkoordinaten u,v,w,z mit Exponenten (b,c,-2(b+c),0).
- Bei [0:1] wirken sie mit (b,b+c-a,-2(b+c),0), bei [1:0] mit (a,c,-2(b+c),0); dort addiert man die zwei K-Module E(S) mit diesen Aktionen.
- Jede der beiden Gruppen von sechs Kegelfasern ist ein K/H-Orbit; der Beitrag ist jeweils Ind_H^K(3·1−H¹(C)) mit Faserkoordinaten (v,w,z) bzw. (u,w,z).

Explizit setze Sexp={ (u,v,w,z) in {1,...,5}^4 : u+v+w+z≡0 }, Cexp analog mit drei Einträgen. |Sexp|=105, |Cexp|=20. Definiere die Zähler
\[m(h)=\#\{(u,v,w,z)\in Sexp:(u-2w,v-2w)=h\},\]
\[m_0(r)=\#\{Sexp:(-v,u+v-2w,v-2w)=r\},\quad m_\infty(r)=\#\{Sexp:(u,-2w,v-2w)=r\},\]
\[n_A(h)=\#\{(v,w,z)\in Cexp:(-2w,v-2w)=h\},\quad n_B(h)=\#\{(u,w,z)\in Cexp:(u-2w,-2w)=h\}.\]
Durch Frobenius-Reziprozität und Auslöschung der induzierten trivialen Beiträge folgt für jeden K-Charakter
\[e(r)=-2m(h)+m_0(r)+m_\infty(r)-n_A(h)-n_B(h)+6\,\delta_{r,0}.\]
Die vollständige exakte Enumeration in hodge_r10_characters.py liefert:

| e(r) | Anzahl Charaktere |
|---:|---:|
| -10 | 9 |
| -8 | 28 |
| -7 | 16 |
| -6 | 96 |
| -5 | 32 |
| -4 | 26 |
| -2 | 9 |

Summe e(r)=-1284, e(0)=-2. Aus Abschnitt 3 folgt dim H³_r=6δ_{r,0}−e(r), also für den trivialen Charakter 8, für alle anderen −e(r). Jeder Charakter kommt vor, Betti-Zahl 1290. Insbesondere trifft der erforderliche Abwesenheitstest **für kein einziges r** zu, und damit auch nicht für die Einschränkung eines beliebigen G-Charakters der Muster 001335 und 002244, unabhängig von der Wahl der Koordinaten.

## 5. Zweiter exakter Rechenweg über Fixpunkte

Die Zählerformel wurde unabhängig von ihrer Exponenteninterpretation durch die topologische Lefschetz-Fixpunktformel kontrolliert. Für ein endliches Automorphismus g einer kompakten triangulierbaren komplex-algebraischen Varietät ist der alternierende Kohomologietrace die Eulercharakteristik des Fixorts (etwa durch äquivariante Triangulierung und baryzentrische Unterteilung). Auf einer Fermat-Sextik in P^{m−1} beträgt die Eulercharakteristik m+((−5)^m−1)/6 (Chernklassenformel; für m=1 ist die Varietät leer). Für eine Diagonalwirkung erhält man den Fixort als disjunkte Vereinigung der Fermat-Hypersurfaces in den projektiven Eigenunterräumen: einfach die Größen der Gruppen gleicher Phasen zählen. Bei einem Kegel erhält man 1+Euler(Fixkurve), weil der Scheitel fest ist und das Komplement ein affines Linienbündel über der Kurve ist; über jedem fixierten Basispunkt hat der Fixort in der affinen Faser Eulercharakteristik 1 (entweder gesamte Faser oder ein Fixpunkt).

Wenn a≠b, liegt der gesamte Fixort von g über 0,∞; addiere die beiden Fermatflächen-Fixort-Eulerzahlen mit den dortigen Phasen. Wenn a=b, wirkt g auf der ganzen Basis trivial; addiere −10 mal die Fixort-Eulerzahl der glatten Fermatfläche sowie je 6 mal die der zwei Kegelarten. Die relative Fixort-Eulercharakteristik ist auf den glatten Fasern konstant, da diese unter diagonalen Skalierungen äquivariant isomorph sind. Der Faktor −10 ist χ(P¹ minus zwölf Punkte). Damit ist der Trace für jedes der 216 Gruppenelemente explizit bestimmt. Fourier-Transformation mit ζ6^2=ζ6−1 in Z[ζ6] liefert alle e(r). Die Rechnung stimmt für **216/216** Charaktere exakt mit der ersten Methode überein. Kein Float, kein numerischer Nullstellennachweis. Zusätzliche Kontrolle: χ(Z)=−10·108+12·(−17)=−1284.

## 6. Bild der allgemeinen Schnitt-Homologie in X

Sei p:Z→Y die kleine Auflösung. Wegen H³(P¹)=0 für jede Ausnahmefaser ist H₄(Z,Q)→H₄(Y,Q) surjektiv (relative Homologie bzw. Diskriminantenquadrat der Kontraktion). H₄(Z,Q) ist nach Dualität von zwei Divisorenklassen erzeugt: Pullback einer Hyperfläche in P5 und g-Faser. Der erste Divisor hat Pushforward auf X gleich 2 h², weil Y eine quadratische Hyperfläche in X ist. Der zweite Divisor bildet auf die Sextikfläche in der durch [s:t] bestimmten linearen P³ ab, isomorph außerhalb des Scheitels; sein Zyklusbild ist h² als vollständiger linearer Schnitt von zwei Hyperflächen auf X. Dies gilt für eine allgemeine g-Faser und unabhängig von ψ. Also im(H₄(Y)→H₄(X))=Q·PD(h²). Die Aussage ist wesentlich stärker als nur die Algebraizität der vorhandenen H₄-Klassen. Sie zeigt, dass allgemeine quadratische Fasern keinerlei primitive H₄-Richtung liefern. Die 450 restlichen durchgehend reinen Richtungen werden dadurch nicht erklärt; nodale Spezialfasern könnten einen Defekt besitzen.

## 7. Prüfung und offene Schritte

Quellen: Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. 245 (1979), 175–184, DOI 10.1007/BF01428804; Originaleinleitung indexiert unter https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0245/PPN235181684_0245.pdf (direktes Öffnen scheiterte), Theorem I in der expliziten Formulierung von Duque Franco–Villaflor Loyola, *On fake linear cycles inside Fermat varieties*, Algebra & Number Theory 17 (2023), S. 1850, Theorem 2.1, https://georgyduque.github.io/pdf/Paperfake.pdf — Originalseite als Bild geprüft. Benutzt werden nur die Charakterbeschreibung, nicht eine offene Algebraizitätsbehauptung. Übrige Beweise: elementare Inzidenzauflösung, Leray, Poincaré-Dualität, relative Homologie, Ehresmann, endliche äquivariante Eulercharakteristik und topologische Lefschetzformel (letztere auch durch äquivariante Triangulierung). Kein allgemeiner HC-Transfer.

Tatsächlich ausgeführt: `python hodge_r10_characters.py` (Exitcode 0), vollständige Ausgabe `hodge_r10_output.txt`. Zwei verschiedene exakte Rechenwege (Fermat-Charaktere/Induktion und Fixloci/Fourier) stimmen überein. Keine separaten KI-Prüfagenten im verfügbaren Werkzeugsatz; unabhängige Rechenwege sind keine unabhängigen mathematischen Gutachten. Keine formale Verifikation oder externe Begutachtung. R08 und R09 wurden nicht erneut vollständig auditiert; die R10-Aussage hängt nicht von deren 720-Dimensionen-Beweis ab. Für die Generizitätsaussage wird die R09-Singularitätenklassifikation benutzt, die konkrete offene Parametermenge ist unabhängig durch Glattheit der Inzidenzfasern definiert.

**Nächster Test R11:** Nicht den fehlgeschlagenen Abwesenheitstest mit weiteren Permutationen wiederholen. Untersuche eine spezielle quadratische Faser mit ψ⁶≠0,1,1/4 und einfacher Wurzel von D(λ⁶,ψ⁶) aus R09. Die obige kleine Auflösung behebt die sechs festen Knoten, lässt die 216 Torusknoten übrig. Bestimme deren Defektmodul mittels äquivarianter Spezialisierungssequenz und einer begründeten adjungierten Auswertung auf dem glatten P³-Bündel (nicht ungeprüft die Hypersurface-in-P⁴-Formel übertragen). Prüfe sodann gezielt Pushforward auf die Muster 001335 und 002244, oder, falls die Defektrechnung keine zusätzlichen Richtungen ergibt, wechsle zur kubischen Trägerklasse bzw. zur variablen Periodenroute. Es ist möglich, dass ein positiver Defekt zwar algebraische H₄-Klassen liefert, deren Pushforward aber null ist; dies separat beweisen. Keine Behauptung, dass dieser Test die allgemeine HC lösen wird.
