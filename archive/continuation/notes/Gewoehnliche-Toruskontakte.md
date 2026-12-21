# Welche trinomischen Schnitte mit gewöhnlichen Doppelpunkten ausscheiden

6. Dezember 2026. Sei \(X\subset\mathbf P^5_\mathbf C\) gegeben durch \(\sum x_i^6=10\prod x_i\). Sei \(Y\) sein Schnitt mit einer Hyperebene, deren Gleichung nur die drei Koordinaten \(a,b,c\) verwendet. Die Gleichung bestimmt eine Gerade \(L\subset\mathbf P^2_{a,b,c}\). Wir setzen voraus, dass \(L\) die Fermatkurve \(S=a^6+b^6+c^6=0\) transversal schneidet und dass sämtliche Berührungen im Torus \(abc\ne0\) an den drei Kurven \(S-(25/3)\zeta(abc)^2=0\), \(\zeta^3=1\), Kontaktordnung genau zwei haben.

**Satz.** Für jede algebraische Fläche \(Z\subset Y\) verschwindet die Projektion ihrer Klasse in den \(G\)-invarianten primitiven Teil von \(H^4(X,\mathbf Q)\). Hier ist \(G\) die diagonale produkt-eins Symmetriegruppe der Sextik. Die Aussage gilt für die gesamte beschriebene Familie und schließt insbesondere mehrfache einfache Berührungen an verschiedenen Punkten ein. Der vorherige Nachweis erfasste höchstens zwei Berührpunkte. Expliziter Schnitt mit 36 Knoten

## Die Anzahl der Knotenorbits

Schreibe \(B=abc\). Der frühere Diskriminantennachweis ergibt für einen Berührpunkt im Torus genau 36 gewöhnliche Doppelpunkte von \(Y\). Sie bilden einen freien Orbit der Untergruppe \(K=\{\operatorname{diag}(1,1,\xi_1,\xi_2,\xi_3):\prod\xi_i=1,\ \xi_i^6=1\}\) in den fünf Koordinaten der Hyperebene \(\mathbf P^4\). Die ersten beiden Koordinaten parametrisieren die Basisgerade \(L\simeq\mathbf P^1\). Unterschiedliche \(\zeta\) können denselben Toruspunkt nicht treffen. Am Rand \(B=0\) verhindert die Transversalität zu \(S=0\) weitere Singularitäten. Diskriminante

Für \(B|_L\not\equiv0\) definiert \(f=S/B^2\) nach Kürzung einen Morphismus \(\mathbf P^1\to\mathbf P^1\) vom Grad \(m\le6\). Er ist nicht konstant, weil \(S|_L\) sechs einfache Nullstellen hat und ein Vielfaches von \(B^2\) diese Eigenschaft nicht hat. Die Zahl \(r\) seiner verschiedenen Pole ist höchstens drei. In der Polfaser beträgt der Verzweigungsbeitrag \(m-r\). Jeder der \(s\) Torus-Berührpunkte trägt in einer anderen Faser als der Polfaser mindestens eins bei. Damit ergibt Riemann–Hurwitz in Charakteristik null
\[
 s\le (2m-2)-(m-r)=m+r-2\le7 .
\]
Bei \(B|_L\equiv0\) gibt es keine Toruspunkte. Die Schranke behauptet keine Existenz eines Schnitts mit sieben Kontakten. [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)

## Sieben unabhängige lokale Werte aus globalen Formen

Wähle eine Linearform \(U\) in den zwei Basiskoordinaten, die auf allen \(s\) Berührpunkten ungleich null ist. Für \(s=0\) folgt der Satz bereits aus dem schwachen Lefschetzsatz und Poincaré-Dualität. Für \(s>0\) glätten wir \(F=0\) in \(\mathbf P^4\) durch \(F-\tau U^6=0\). Bei jedem Knoten ist der Gesamtraum glatt. Außerhalb kleiner Umgebungen der Knoten bleibt die Faser für hinreichend kleines \(\tau\) glatt, da die zentrale Faser dort glatt und projektiv ist. In \(U=1\) lautet die Familie in lokalen holomorphen Morsekoordinaten \(q(z)=\sum_{j=1}^4z_j^2=\tau\).

Für jede binäre Septik \(P\) in den Basiskoordinaten ist
\[
 \eta_P=\frac{P\,\Omega}{(F-\tau U^6)^2}
\]
eine globale geschlossene rationale Vierform auf dem Komplement der glatten Faser. Der Grad ist \(7+5-12=0\). \(K\) lässt Zähler und Nenner invariant, denn seine Determinante beträgt eins. Die Kohomologieresiduen dieser Formen lassen sich durch Integration über kleine Röhren um Dreizyklen der Faser auswerten. [Griffiths, § 1, S. 1304](https://publications.ias.edu/sites/default/files/residuecalci.pdf)

Lokal hat die Form den Zähler \(g(z)\,dz_1\wedge\cdots\wedge dz_4\), wobei \(g(0)\) ein festes von null verschiedenes Vielfaches von \((P/U^7)(x)\) ist. Betrachte zunächst ausschließlich lokal die einfache Residuenperiode \(J(t)\) auf der reellen verschwindenden Dreisphäre. Die Substitution \(z=\sqrt{t}\,u\), \(u\in S^3\), gibt \(J(t)=c\,g(0)t+O(t^2)\) mit \(c\ne0\). Die ungeraden Monome integrieren sich zu null. Der konstante Term liefert ein von null verschiedenes Vielfaches der Sphärenfläche, da \(dq=2r\,dr\). Durch holomorphe Fortsetzung gilt die Entwicklung auch für kleine komplexe \(t\). Die Röhrenperiode der Doppelpolform wird über einen kleinen Kreis um \(\tau\) zu \(\oint J(t)(t-\tau)^{-2}dt=2\pi iJ'(\tau)\), bis auf die gemeinsame Orientierungswahl. Sie hat also den Grenzwert \(C_x(P/U^7)(x)\) mit \(C_x\ne0\). Diese Rechnung erfordert keine globale einfache Polform mit Zählergrad sieben.

Auf \(L\simeq\mathbf P^1\) gestatten Septiken beliebige Werte von \(P/U^7\) an bis zu acht verschiedenen Punkten. Man interpoliert im affinen Chart \(U=1\) und homogenisiert auf Grad sieben. Wegen \(s\le7\) besitzt die Periodenmatrix für je einen Repräsentanten der \(s\) freien Orbits im Grenzwert eine invertierbare Diagonalmatrix. Die Matrix bleibt für kleine positive \(\tau\) invertierbar. Der \(K\)-invariante Teil der direkten Summe lokaler \(H^3\) hat genau eine Dimension pro freiem Knotenorbit. Durch Transport einer Orientierung innerhalb jedes Orbits sind seine Elemente durch Werte an den Repräsentanten bestimmt. Somit surjiziert \(H^3(Y_\tau,\mathbf C)^K\) auf diesen lokalen Raum.

Die natürliche Spezialisierungsfolge führt vom globalen \(H^3(Y_\tau)\) über die lokalen \(H^3\) nach \(H^4(Y)\), weiter nach \(H^4(Y_\tau)\) und dann nach null. Invariantenbildung ist hier durch Mittelung exakt. Die eben bewiesene Surjektivität und \(H^4(Y_\tau,\mathbf C)=\mathbf C h^2\) ergeben \(\dim H^4(Y,\mathbf C)^K=1\). Über \(\mathbf Q\) hat auch die invariante Homologie \(H_4(Y,\mathbf Q)^K\) Dimension eins. Die darin enthaltene Hyperplaneschnittfläche hat nichtverschwindende Klasse, wie ihr Grad zeigt. Beim Vorschieben nach \(X\) geht sie in \(h^2\) über. Für jedes \(Z\) ist der \(K\)-Mittelwert seiner Klasse deshalb nach Vorschub ein Vielfaches von \(h^2\). Da \(K\subset G\), folgt die Behauptung über die primitive Projektion. [Spezialisierungsfolge für isolierte Singularitäten](https://www.numdam.org/item/10.5802/aif.3486.pdf) · [Kaloghiros, Beweis von Lemma 2.17](https://arxiv.org/pdf/0707.1852)

Offen bleiben insbesondere höhere Kontaktordnungen, Schnitte mit Berührung an der Fermatkurve, andere Träger der gesuchten Klasse und die allgemeine Hodge-Vermutung. Die Flächen in den singulären Schnitten können weitere, nichtinvariante Komponenten besitzen.
