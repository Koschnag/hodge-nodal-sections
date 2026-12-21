# R19-M — Exakter Hodgepunktnachweis für eine Nicht-Fermat-Sextik

Stand: **5. Dezember 2026**.

Kennzeichnung: R19-M bezeichnet diesen manuellen Lauf. Ein unabhängig zuvor gestarteter automatischer Zweig verwendete ebenfalls R19; er wird hier als R19-A abgeglichen und unverändert unter hodge_auto_r19 erhalten. Seine Ergebnisse werden nicht überschrieben.

## 1. Ergebnis und genaue Bedeutung

Dieser Lauf schließt eine konkrete Lücke des bisherigen Projekts. Für die glatte Dwork-Sextik

\[
X_{\psi_0}:\quad \sum_{i=0}^{5}x_i^6-6\psi_0\prod_{i=0}^{5}x_i=0
\quad\subset\mathbf P^5,\qquad
\psi_0=\frac43e^{i\pi/6},
\]

liefert die ausgeschriebene und intern unabhängig gegengeprüfte Beweiskette eine bestimmte nichtnull rationale primitive Hodgeklasse vom Typ \((2,2)\). In der zuvor geometrisch festgelegten rationalen Betti-Basis lautet sie

\[
\boxed{v_{11}=23\alpha+5\beta_0+7\beta_1-2\beta_2+2\beta_3.}
\]

Ihre geometrische Selbstschnittzahl ist exakt

\[
Q(v_{11},v_{11})=\frac{579}{2}.
\]

Die zentrale Verbesserung gegenüber R18 besteht im **analytischen Beweis der beiden Periodennullstellen**. R18 hatte den Vektor hochpräzise numerisch erkannt und seine Norm exakt bestimmt. Die jetzige Schlusskette benötigt keine numerische Nullerkennung.

**Ein algebraischer Flächenvertreter dieser Klasse wurde nicht konstruiert.** Auch ihre Nichtalgebraizität wurde nicht bewiesen. Damit ist weder die Hodgevermutung für diese spezielle Faser vollständig erledigt noch die allgemeine rationale Hodgevermutung gelöst oder widerlegt. Der offizielle Clay-Status der allgemeinen Vermutung bleibt „Unsolved“. [1]

Die Beweise liegen als gewöhnliche mathematische Texte vor. Andere KI-Arbeitsgänge haben die analytischen und geometrischen Teile unabhängig gegengeprüft; das ist eine interne Kontrolle, keine externe fachliche Begutachtung und keine Formalisierung in Lean oder einem anderen Beweisassistenten. Eine wissenschaftliche Erstentdeckung der hier zusammengesetzten Spezialaussage wird nicht behauptet.

| Aufgabe | Stand nach R19 |
|---|---|
| Skalarer Ramanujanwert bei \(z=-(3/4)^6\) | Schon durch Au bewiesen; vorhandene Forschung wird ausdrücklich verwendet |
| Vollständige benötigte Shiftentwicklung bis Grad vier | Im R19-Text analytisch hergeleitet und intern gegengeprüft |
| Hodge-Eigenschaft des markierten rationalen \(v_{11}\) | Durch Shiftentwicklung, Polarisation und exakte Barnesbrücke nachgewiesen |
| Algebraische Darstellung von \(v_{11}\) | Offen |
| Nichtalgebraizität von \(v_{11}\) | Offen |
| Kandidat \(v_{12}\) bei \(\psi=5/3\) | Seine spezielle Hodge-Eigenschaft bleibt in diesem Projekt unbewiesen |
| Allgemeine rationale Hodgevermutung | Offen |

## 2. Literaturentscheidungen, die Arbeit erspart haben

Die zunächst vorgesehene Fortsetzung betraf den positiven Parameter \(\psi=5/3\), also die Zeile 12 der bekannten Kandidatentabelle. Die gezielte Quellenkontrolle machte jedoch einen unmittelbar nutzbaren Beweis für Zeile 11 sichtbar.

Kam Cheong Au beweist in **Beispiel VII, S. 17–18** von *Wilf–Zeilberger seeds and non-trivial hypergeometric identities* die Identität

\[
\sum_{n\ge0}
\frac{(1/6)_n(1/3)_n(1/2)_n(2/3)_n(5/6)_n}{(n!)^5}
\left(-\frac{3^6}{4^6}\right)^n
(1930n^2+549n+45)=\frac{384}{\pi^2}.
\tag{2.1}
\]

Der Beweis steht bereits in arXiv-Version 4 vom Oktober 2024; die Journalveröffentlichung erfolgte 2025. [2] Guillera stellt in *The WZ method and flawless WZ pairs*, §4.2, eine besonders geeignete WZ-Familie für dieselbe Formel bereit. [3] Deshalb wurde der analytische Schwerpunkt auf diesen Kandidaten verlegt.

Die stärkeren Zielkoeffizienten \(k=5/3\) und \(j=85\) stehen schon bei Almkvist–Guillera. Die Zahlen und der Parameter wurden hier also nicht neu entdeckt. [4] Unsere zusätzliche Arbeit betrifft den exakten Nachweis der für die geometrische Anwendung benötigten vollständigen Entwicklung und ihren Vergleich mit der konkreten rationalen Betti-Markierung.

Eine weitere passende Zutat ist Guilleras klassische verschobene \(1/\pi\)-Identität, Gleichung (18) in *More hypergeometric identities related to Ramanujan-type series*. [5] Sie wurde nicht als pauschaler Beweis aller dort diskutierten Formeln behandelt. Die konkret benötigte Identität wurde zusätzlich durch ein rationales Teleskopzertifikat, eine Kontiguitätsrelation und ein explizites Fourierargument selbständig abgesichert.

Die Literaturdatei dokumentiert außerdem einen Vorzeichenfehler in einem älteren WZ-Paar und die Grenzen von bloß numerisch begründeten Wachstumsannahmen. Der aktuelle Beweis hängt von diesem älteren Paar nicht ab. Für Zeile 12 wurde in den gezielt geprüften Primärquellen weiterhin kein passender vollständiger Beweis gefunden; daraus wird keine Behauptung über die gesamte Weltliteratur abgeleitet.

## 3. Geometrisches Objekt und rationale Markierung

Für die Familie

\[
X_\psi:\ F_\psi=\sum x_i^6-6\psi\prod x_i=0,\qquad\psi^6\ne1,
\]

betrachten wir den primitiven invarianten Teil

\[
V_\psi=H^4_{\rm prim}(X_\psi,\mathbf Q)^G,\qquad
G=\{(\zeta_i)\in\mu_6^6:\prod\zeta_i=1\}/\Delta\mu_6.
\]

Er hat Rang fünf und Hodgezahlen \((1,1,1,1,1)\); die ambiente Klasse \(h^2\) gehört nicht zu diesem primitiven Teil. Die Grundlagen einschließlich des Jacobiringnachweises stehen in den erhaltenen R05–R18-Unterlagen.

Die Basis besteht aus tatsächlichen rationalen topologischen Klassen. Am Fermatpunkt \(\psi=0\) sei \(Z\) der in R05 festgelegte Orbit von 108 Ebenen. Mit der Hyperflächenklasse \(h\) ist

\[
\alpha=\frac{[Z]}{108}-\frac{h^2}{6}.
\]

Die Klassen \(\beta_j=T_{\gamma_j}\alpha\), \(j=0,\ldots,3\), entstehen durch die in R10/R11 festgelegten radial rotierten Konifoldschleifen. Anschließend wird die ganze Basis entlang des radialen Weges von \(0\) nach \(\psi_0\) transportiert. Dieser Weg trifft keine singuläre Faser. Es wird keine beliebige komplexe Frobeniusbasis nachträglich als rational bezeichnet.

Die bestehende geometrische Gram-Matrix ist

\[
\frac1{18}
\begin{pmatrix}
3&-29&-29&-29&-29\\
-29&3&131&419&579\\
-29&131&3&131&419\\
-29&419&131&3&131\\
-29&579&419&131&3
\end{pmatrix}.
\]

Sie liefert unmittelbar \(Q(v_{11},v_{11})=579/2\) und
\(486Q(v_{11},v_{11})=27^2\cdot193\). Die ganzzahligen Koordinaten des Vektors bedeuten keine hier bewiesene Primitivität im gesättigten integralen Kohomologiegitter; gearbeitet wird in der festgelegten rationalen Basis.

Die Faser ist glatt, weil
\(\psi_0^6=-(4/3)^6\ne1\). Sie ist über \(\mathbf C\) zu einem besonders konkreten Modell mit rationalen Koeffizienten isomorph: Durch \(x_5=e^{-i\pi/6}y_5\), \(x_i=y_i\) für \(i<5\), entsteht

\[
\boxed{\sum_{i=0}^{4}y_i^6-y_5^6-8\prod_{i=0}^{5}y_i=0.}
\tag{3.1}
\]

Diese einfache Koordinatenänderung konstruiert noch keine algebraische Fläche.

## 4. Die geschlossene analytische Identität

Mit reellem \(\log t\) definieren wir

\[
H(x,t)=\sum_{n\ge0}(-1)^n
\frac{\Gamma(6(n+x)+1)}{\Gamma(n+x+1)^6}\,t^{n+x},
\quad H_j(t)=[x^j]H(x,t),\quad\theta=t\partial_t.
\]

Für

\[
t_0=8^{-6},\qquad
P(\theta)=\frac{1930\theta^2+549\theta+45}{384}
\]

lautet das nachgewiesene Resultat

\[
\boxed{
\left.P(\theta)H(x,t)\right|_{t=t_0}
=\frac1{\pi^2}-\frac56x^2
+\frac{85}{24}\pi^2x^4+O(x^5).
}
\tag{4.1}
\]

Insbesondere sind die Koeffizienten von \(x\) und \(x^3\) exakt null. Die unverschobene Formel (2.1) liefert nur den konstanten Term; sie allein wäre für den Hodge-Schluss nicht ausreichend.

### 4.1 Verschobene WZ-Teleskopie mit kontrolliertem Randterm

Guilleras Paar wird im Summationsindex \(n\mapsto n+x\) verschoben. Der rationale Begleiter wird vollständig angegeben und durch eine Identität in \(\mathbf Q(n,k)\) geprüft. Das Vorzeichen bleibt \((-1)^n\); ein zusätzlicher, unkontrollierter Faktor \((-1)^x\) wird nicht eingeführt.

Die Teleskopie ergibt, mit dem expliziten Randterm \(b(x,k)\) der Beweisnotiz,

\[
U(x)=\frac{T(x)}{2\sqrt2\pi}
+\frac1{384}\sum_{k\ge0}b(x,k),
\qquad U(x)=\left.PH(x,t)\right|_{t=t_0},
\tag{4.2}
\]

wobei

\[
T(x)=\sum_{n\ge0}(-1)^n8^{-n-x}
\left(\frac{\Gamma(n+x+1/2)}
{\sqrt\pi\,\Gamma(n+x+1)}\right)^3(6(n+x)+1).
\]

Die benötigten Grenzübergänge werden durch eine gemeinsame geometrische Majorante gerechtfertigt. Für \(|x|\le1/16\) und \(k\ge1\) gilt für den nicht alternierenden WZ-Grundterm

\[
\left|\frac{V(n+1+x,k)}{V(n+x,k)}\right|
\le\frac{3375}{4096}<1.
\]

Die übrigen Faktoren wachsen nur polynomial in \(n\), während die Randsumme für \(k\ge1\) lokal gleichmäßig wie \(O(|x|^3/k^2)\) beschränkt ist. Daher sind Teleskopie, Grenzübergang und Taylorableitungen in einer echten komplexen Umgebung von \(x=0\) zulässig. Die Beweisnotiz behandelt auch den Bereich gleichzeitig großer \(n\) und \(k\).

### 4.2 Klassische Shiftformel und kubische Aufhebung

Setze

\[
E(x)=8^{-x}
\left(\frac{\Gamma(x+1/2)}{\sqrt\pi\,\Gamma(x+1)}\right)^3,\qquad
\Phi(x)=\sum_{n\ge0}
\frac{(x+1/2)_n^2}{(x+1)_n(3/2-x)_n}\,2^{-n}.
\]

Die benötigte klassische Identität ist

\[
T(x)=\frac{2\sqrt2}{\pi\cos\pi x}
+\frac{16x^2}{2x-1}E(x)\Phi(x).
\tag{4.3}
\]

Ein rationales Zertifikat beweist die Kontiguitätsrelation

\[
\frac{16x^2}{2x-1}\Phi(x)
+\frac{(2x+1)^2}{4(x+1)}\Phi(x+1)=6x+1.
\]

Sie liefert die benötigte Antiperiodizität. Nach Multiplikation mit \(\cos\pi x\) ergibt sich eine ganze periodische Funktion vom Exponentialtyp höchstens \(\pi\); sämtliche nichtkonstanten Fouriermoden verschwinden. Die Konstante wird am entfernbaren Punkt \(x=1/2\) durch \(\Phi(1/2)=\pi/2\) bestimmt. Eine numerische Interpolation oder eine unbelegte Carlson-Anwendung wird dafür nicht benötigt.

Die entscheidende kubische Aufhebung kann durch elementare Integrale bewiesen werden. Setze

\[
\mathcal A=\sum_{k\ge1}\frac{(1/4)_k(3/4)_k}{(k!)^2k},
\quad C=\int_0^{\pi/4}\log\cos t\,dt,
\quad D=\int_0^{\pi/8}\log\cos t\,dt.
\]

Aus Binomial- und harmonischen Erzeugendenfunktionen folgt

\[
\mathcal A=-\frac8\pi C-\frac{32}\pi D,\qquad
\Phi'(0)=\frac{\pi}{2\sqrt2}
(\mathcal A+3\log2-2).
\]

Der vollständige kubische Koeffizient in (4.2) ist deshalb

\[
-\frac{4\sqrt2}{\pi}\Phi'(0)
+6\log2-4+2\mathcal A=0.
\]

Damit stehen \(u_0=\pi^{-2},u_1=0,u_2=-5/6,u_3=0\) exakt fest. Die Integrale müssen nicht einzeln durch vermutete spezielle \(L\)-Werte erkannt werden.

### 4.3 Die Polarisation erzwingt den letzten Koeffizienten

Für \(\mathbf H=(H_0,\ldots,H_4)^{\mathsf T}\) lautet die konstante symmetrische Form

\[
J=
\begin{pmatrix}
\frac{16}{3}\pi^4&0&-5\pi^2&0&1\\
0&5\pi^2&0&-1&0\\
-5\pi^2&0&1&0&0\\
0&-1&0&0&0\\
1&0&0&0&0
\end{pmatrix}.
\]

Die in R18 hergeleiteten Isotropieidentitäten, der fünfte Picard–Fuchs-Operator und die logarithmische Anfangsnormalisierung liefern

\[
(\theta^2\mathbf H)^{\mathsf T}J(\theta^2\mathbf H)
=\frac1{1-z},\qquad z=-6^6t.
\]

Die Konstante eins folgt aus den führenden Frobenius-Logarithmen; sie wird nicht numerisch angepasst. Daraus ergibt sich am Zielpunkt

\[
(P\mathbf H)^{\mathsf T}J(P\mathbf H)
=\frac{(1930/384)^2}{1+729/4096}=\frac{193}{9}.
\]

Mit den bereits bewiesenen ersten Koeffizienten ist die linke Seite
\(517/36+2u_4/\pi^2\). Somit folgt \(u_4=85\pi^2/24\), und (4.1) ist vollständig.

## 5. Von der Reihenidentität zur rationalen Hodgeklasse

Die markierte Barnesfortsetzung liefert auf dem gewählten Strahl exakt

\[
W_{v_{11}}(\psi)
=-\frac{i}{48\pi^2\psi}R_{11}(t),
\qquad
R_{11}=24H_4-140\pi^2H_2+313\pi^4H_0.
\tag{5.1}
\]

Hier ist \(W_v=Q(v,\omega)/c\) die schon vorher geometrisch normierte Periode, mit einem einzigen festen \(c\ne0\). Die zusätzliche Phase ist festgelegt: Für \(\lambda=(6\psi)^{-6}=-t\) gilt am betrachteten Rand \(\arg\lambda=-\pi\), also
\(G(x,-t)=e^{-i\pi x}H(x,t)\).
Die zugehörige Dreiecksmatrix erhält \(J\); auch dies wird exakt geprüft.

Am Zielpunkt ist nach (4.1)

\[
P\mathbf H=\eta=
(\pi^{-2},0,-5/6,0,85\pi^2/24)^{\mathsf T}.
\]

Die funktional gültigen Orthogonalitäten
\(\mathbf H^{\mathsf T}J(P\mathbf H)=0\) und
\((\theta\mathbf H)^{\mathsf T}J(P\mathbf H)=0\)
geben wegen

\[
J\eta=(313\pi^2/24,0,-35/6,0,\pi^{-2})^{\mathsf T}
\]

die beiden exakten Gleichungen

\[
\boxed{R_{11}(t_0)=0,\qquad(\theta R_{11})(t_0)=0.}
\]

Es wird dabei **keine nur an einem Punkt geltende Gleichung differenziert**. Erst die bereits funktionalen Orthogonalitäten werden am Punkt ausgewertet.

Aus (5.1) und \(dt/d\psi=-6t/\psi\) folgt
\(W_{v_{11}}(\psi_0)=W'_{v_{11}}(\psi_0)=0\).
In dem Rang-fünf-System spannen \(\omega\) und ihre erste Gauß–Manin-Ableitung \(F^3\) auf. Ein rationaler Vektor ist reell; seine Orthogonalität zu \(F^3\) und dessen Konjugierter ist daher genau die mittlere Hodgebedingung. Das beweist

\[
v_{11}\in H^4(X_{\psi_0},\mathbf Q)\cap H^{2,2}(X_{\psi_0}),
\qquad v_{11}\ne0.
\]

## 6. Geometrische Versuche: vollständige Entscheidungen in begrenzten Klassen

Parallel wurde auf \(X_{5/3}\) ein konkreter Flächenansatz untersucht. Die neuen allgemeinen Ausschlüsse gelten auch für \(\psi_0\).

**Erster Ansatz:** Die Einparameterfamilie linearer Räume

\[
L_\kappa:\ [x:y:z:t]\longmapsto
[x:y:z:\kappa x+t:\kappa y+t:\kappa z+t]
\]

hat teilweise zerfallende ebene Konikschnitte. Bei \(\psi=5/3\) und
\(\kappa^3=3\) oder \(1/3\) entstehen drei explizite glatte Koniken. Dennoch ist der gesamte Schnitt \(X_\psi\cap L_\kappa\) für alle
\(\psi\ne0,\psi^6\ne1,\kappa\in\mathbf P^1\) irreduzibel. In den kritischen Lagen verhindert der erste transversale Jet das Heben verschiedener Konikfaktoren zu getrennten Flächenkomponenten. Der degenerierte Fall \(\kappa^6=-1\) wird separat an den Koordinateneckpunkten entschieden.

Das ist ein Beweis für diese ganze Einparameterfamilie, kein Ausschluss sämtlicher linearer \(\mathbf P^3\)-Lagen.

**Zweiter Ansatz:** Die Segre-Dreifalt \(\mathbf P^2\times\mathbf P^1\subset\mathbf P^5\) schneidet \(X_\psi\) in einer Fläche \(Y_\psi\) vom Grad 18. Ein Bewertungsargument zeigt ihre Irreduzibilität. Ihre Klasse ist genau \(3h^2\); ihr primitiver invarianter Anteil ist null.

Diese Fläche besitzt tatsächlich eine endliche Abbildung vom generischen Grad zwölf auf die glatte K3-Fläche

\[
(U^2+V^2)(q_0^3+q_1^3+q_2^3)
-6\psi UVq_0q_1q_2=0
\quad\subset\mathbf P^2\times\mathbf P^1.
\]

Die Abbildung lautet \(q_i=p_i^2,[U:V]=[a^3:b^3]\). Ihr Graph als Korrespondenz zur Vierfalt hat jedoch Kodimension vier und bildet \(H^2\) der K3-Fläche in \(H^6(X_\psi)\) ab. Er konstruiert nicht den benötigten Transfer nach \(H^4(X_\psi)\). Die Existenz einer K3-Fläche allein schließt die Zykluslücke somit nicht.

Auch die Quadratsklasse 19 in der Diskriminante eines Hilfsparameters wurde exakt bestätigt. Eine Übereinstimmung von Zahlkörpern ersetzt keinen geometrischen Korrespondenzbeweis. Diese kontrollierten Negativresultate vermeiden weitere Rechnungen in denselben ausgeschlossenen Ansätzen.

## 7. Was als Nächstes einen echten zusätzlichen Schritt ergeben würde

Der nun bewiesene Hodgepunkt ist das vorrangige geometrische Ziel. Gesucht wird eine Fläche \(S\subset X_{\psi_0}\), deren primitive \(G\)-Mittelung nicht verschwindet. Weil der invariante mittlere Hodgeanteil eindimensional ist, würde eine solche Klasse die rationale Linie von \(v_{11}\) erzeugen.

Für eine Fläche vom Grad \(d\) liefert der bereits hergeleitete exakte Test

\[
e_G[S]-\frac d6h^2\ne0
\quad\Longleftrightarrow\quad
\sum_{g\in G}[S]\cdot g^*[S]>216d^2.
\tag{7.1}
\]

Die Suche soll daher auf neue spezielle Flächen oder eine Korrespondenz im richtigen Grad zielen, anschließend mit überprüfbarer Klassenauswertung. Eine weitere numerische Wiederholung von \(R_{11}=0\) würde diese offene Aufgabe nicht weiterbringen.

Für Zeile 12 bei \(\psi=5/3\) spart die allgemeine Normidentität dennoch Arbeit. Mit
\(P_{12}=(36+504\theta+2128\theta^2)/375\) lautet die Norm \(304/9\).
Sobald die ersten vier Shiftkoeffizienten
\(\pi^{-2},0,-4/3,0\) bewiesen sind, folgt der nächste automatisch als
\(20\pi^2/3\). Eine eigenständige vierte Parameterableitung ist dafür unnötig.

Ein zusätzlicher genauer Ausschluss betrifft direkte eindimensionale rationale Teleskopierer des Sextiksummanden: Für \(z\ne0,1\) und einen nichtnull Polynomfaktor vom Grad kleiner als fünf gibt es keinen solchen Teleskopierer. Das hindert die erfolgreiche WZ-Methode mit Hilfsparameter nicht. Künftige Versuche für Zeile 12 sollten daher einen passenden zweidimensionalen WZ-Ansatz, eine tatsächlich bewiesene Transformation oder eine geometrische Auswertung verwenden.

Ein Gegenbeweis müsste zeigen, dass eine konkrete rationale Hodgeklasse außerhalb des Bildes **aller** rationalen algebraischen Zyklen liegt. Das Scheitern der hier untersuchten Flächenfamilien liefert diesen universellen Ausschluss nicht.

## 8. Abgleich des parallelen Zweigs: konkrete Deformationsobstruktion

Während dieses Laufs wurde ein bereits unabhängig gestarteter automatischer Zweig fertig, der ebenfalls die Nummer R19 verwendete. Er wird als **R19-A** unverändert erhalten; der vorliegende Lauf heißt **R19-M**. Sein geometrisches Argument und sein ursprünglicher Prüfcode wurden vor der Übernahme separat gegengeprüft und reproduziert.

Der automatische Zweig verwendet die bekannten Griffiths-/Macaulay- und Villaflor-Loyola-Grundlagen. [6] Für jede nichtnull invariante primitive mittlere Klasse auf einer glatten Nicht-Fermat-Faser berechnet er die volle infinitesimale Hodge-Bedingung im lokalen 426-dimensionalen Sextik-Modulischnitt: Die Matrix hat exakt Rang **306**, ihr Kern Dimension **120**. Eine Monombasis des Kerns besteht aus den verschiedenen Permutationen des Exponentenmusters \((3,2,1,0,0,0)\).

Außerdem folgt ein begrenzter Klassenausschluss: Die primitive Klasse kann keine Linearkombination von höchstens zwei vollständigen Durchschnittsflächen im projektiven Umgebungsraum sein. Jede solche Fläche hat eine relevante Rangschranke von höchstens 141; zwei zusammen erreichen höchstens 282 statt 306. Das schließt weder Kombinationen vieler solcher Flächen noch die \(G\)-Mittelung einer einzelnen nichtinvarianten Fläche aus.

Der automatische Zweig hatte die rationale Existenz einer solchen Klasse außerhalb Fermat nicht bewiesen. Diese Voraussetzung ist durch den manuellen Nachweis von \(v_{11}\) nun konkret erfüllt. Dadurch ergibt sich eine weitere exakte Verknüpfung.

Schreibe \(M=\prod x_i\) und

\[
A=\left\langle v_{11},\operatorname{Res}\frac{M^2\Omega}{F^3}\right\rangle,\qquad
B=\left\langle v_{11},\operatorname{Res}\frac{M^3\Omega}{F^4}\right\rangle,\qquad
D=\psi_0^3B+\frac{\psi_0^2}{3}A.
\]

Der Fall \(A=0\) ist ausgeschlossen. Die vollständige Fortsetzungsbedingung **bis zur zweiten Ordnung**, auf dem angegebenen Modulischnitt, lautet

\[
\nabla(BC_3+DC_6)=0.
\tag{8.1}
\]

Dabei sind \(C_3,C_6\) explizite kubische Polynome in den 120 Tangentialkoordinaten \(y_a\). \(C_3\) summiert die 240 quadratfreien Produkte \(y_ay_by_c\), deren Exponententripel zusammen \((3,3,3,3,3,3)\) ergeben. \(C_6\) summiert die 40 Produkte, deren Exponentensumme eine Permutation von \((6,6,6,0,0,0)\) ist.

Das im automatischen Zweig noch unbekannte Verhältnis lässt sich jetzt aus der geprüften Polarisationsrechnung bestimmen. Für \(r=R_{11}\) am Zielpunkt gilt

\[
\frac{\theta^3r}{\theta^2r}
=-\frac{549}{1930}+\frac12\frac{z_0}{1-z_0}
=-\frac9{25},\qquad \theta^2r=\frac{512}{5}\pi^2\ne0.
\]

Wegen \(W=\text{const}\cdot\psi^{-1}r\) und
\(W''=72A/c,\ W'''=1296B/c\) ergibt sich

\[
\boxed{
\frac BA=-\frac{16}{75\psi_0},\qquad
\frac DA=\frac{3\psi_0^2}{25},\qquad
\frac DB=-\frac43i.
}
\tag{8.2}
\]

Die konkrete quadratische Bedingung für die bewiesene Hodgeklasse ist also
\(\nabla(C_3-\frac43iC_6)=0\).
Unter der Koordinatenänderung zum rationalen Modell (3.1) wird sie sogar durch eine Kubik mit ganzzahligen Koeffizienten beschrieben:

\[
\boxed{\nabla\!\left(3C_3-4C_6^{\rm ohne\,5}
+4C_6^{\rm mit\,5}\right)=0.}
\tag{8.3}
\]

Die beiden letzten Teilsummen enthalten je 20 Terme; unterschieden wird, ob die Exponentensumme bei der Koordinate mit Index \(5\) null oder sechs ist. Die Transformation berücksichtigt auch den gemeinsamen Faktor der Residuenform. Alle Verhältnisse und die 240/20/20-Termzählung werden exakt kontrolliert.

Damit ist ein bisher bedingter geometrischer Ansatz für eine tatsächlich nachgewiesene rationale Klasse spezialisiert. Es existiert bereits eine explizite Tangentialrichtung, die die erste Ordnung erfüllt, aber nicht bis zur zweiten Ordnung fortgesetzt werden kann. Der natürliche analytische Hodge-Raum ist daher an diesem Punkt nicht glatt; daraus folgt keine entsprechende Behauptung über die Glattheit seines reduzierten Keims.

Die Nullstellenmenge von (8.3) ist noch nicht vollständig klassifiziert. Ihre Gleichungen sind weder ein Beweis der Fortsetzbarkeit in allen höheren Ordnungen noch eine algebraische Zykluskonstruktion. Die konkrete rationale Kubik liefert aber einen klaren weiteren Rechengegenstand, ohne unbekannte Periodenkoeffizienten.

## 9. Prüfung, Dateien und Reproduktion

Der vollständige Analytikbeweis steht in **r19_analytischer_versuch.md**, die markierte Anwendung samt Polarisationslemma in **r19_barnes_11.md**. Die separaten Gegenprüfungen heißen **r19_wz_analytik_audit.md** und **r19_barnes_norm_audit.md**. Der Geometrieversuch und sein Audit sind ebenfalls enthalten.

**hodge_r19_manuell_pruefung.py** führt die Programme dieses manuellen Laufs aus. Sie prüfen rationale WZ- und Kontiguitätsrekurrenzen, 21 zusätzliche exakte Koeffizientenidentitäten, die Polarisationsnorm, den Phasenwechsel, die Barneskoeffizienten und die endlichen geometrischen Identitäten. Der Prüflauf protokolliert Exitcodes, Bibliotheksversionen, Quelltext-Hashes und die getrennte Beweisreichweite in **hodge_r19_manuell_prueflauf.json**.

Die analytischen Grenzübergänge und allgemeinen geometrischen Argumente stehen im ausgeschriebenen Beweis; sie werden nicht allein durch die endlichen Programmkontrollen ersetzt. Der Barneslauf enthält zusätzlich ausdrücklich gekennzeichnete Gleitkommakontrollen, darunter einen Vergleich an einem Punkt mit nichtverschwindender Periode. Diese Rechnungen dienen der Fehlerkontrolle und sind keine Beweise exakter Nullwerte.

Das Gesamtpaket enthält die unveränderte vollständige R18-Reproduktion und damit die erhaltenen älteren Grundlagen. Bereits abgeschlossene Vorgängerrunden werden nicht als neue Ergebnisse umetikettiert.

## Quellen

1. Clay Mathematics Institute, [Hodge Conjecture](https://www.claymath.org/millennium/hodge-conjecture/), offizieller Status, abgerufen am 5. Dezember 2026.
2. Kam Cheong Au, [Wilf–Zeilberger seeds and non-trivial hypergeometric identities](https://arxiv.org/abs/2312.14051), arXiv:2312.14051v4, Beispiel VII, S. 17–18; *Journal of Symbolic Computation* 130 (2025), 102421. [Volltext](https://arxiv.org/pdf/2312.14051), [DOI](https://doi.org/10.1016/j.jsc.2025.102421).
3. Jesús Guillera, [The WZ method and flawless WZ pairs](https://arxiv.org/pdf/2503.00570), §4.2. Die konkrete WZ-Familie wird verwendet; der rationale Begleiter ist zusätzlich exakt rekonstruiert und kontrolliert.
4. Gert Almkvist und Jesús Guillera, [Ramanujan-like series for \(1/\pi^2\) and String Theory](https://arxiv.org/pdf/1009.5202v3), Gleichung (2) und Anhang 1. Quelle der zuvor bekannten Zielwerte.
5. Jesús Guillera, [More hypergeometric identities related to Ramanujan-type series](https://arxiv.org/pdf/1104.1994v4), §2.1, Gleichung (18). Die hier benötigte klassische Identität wird im R19-Text zusätzlich selbständig bewiesen.
6. Roberto Villaflor Loyola, [Periods of complete intersection algebraic cycles](https://arxiv.org/pdf/1812.03964), arXiv:1812.03964v5, Theoreme 1.1–1.2 und Proposition 7.1. Grundlage des abgeglichenen R19-A-Zweigs; die konkreten Rang-, Obstruktions- und Spezialisierungsrechnungen sind in dessen Bericht und den aktuellen Prüfnotizen ausgeschrieben.

Die genaue Einordnung weiterer WZ-Arbeiten und ihrer Grenzen steht in **r19_literatur_entscheidungen.md**. Alle projektspezifischen Aussagen werden durch die genannten eigenen Beweisnotizen und die erhaltenen geometrischen Grundlagen belegt; aus den externen Quellen wird kein allgemeiner Hodgebeweis abgeleitet.
