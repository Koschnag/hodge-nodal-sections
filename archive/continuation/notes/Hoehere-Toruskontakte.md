# Die trinomischen Schnitte bei transversaler Fermatkurve

6. Dezember 2026. Sei \(X=\{\sum_{i=0}^5x_i^6=10\prod_{i=0}^5x_i\}\subset\mathbf P^5_\mathbf C\). Eine Hyperebene mit Gleichung \(L(a,b,c)=0\) in drei der Koordinaten bestimmt zugleich eine Basisgerade \(\ell\simeq\mathbf P^1\subset\mathbf P^2_{a,b,c}\). Setze \(S=a^6+b^6+c^6,\ B=abc\) und \(Y=X\cap\{L=0\}\).

**Satz.** Schneidet \(\ell\) die Fermatkurve \(S=0\) transversal, dann hat jede algebraische Fläche \(Z\subset Y\) verschwindende Projektion auf \(H^4_{\rm prim}(X,\mathbf Q)^G\), wobei \(G\) die diagonale produkt-eins Symmetriegruppe bezeichnet. Die torischen Berührungen dürfen beliebige Ordnung haben. Der frühere Beweis mit sieben einfachen Basiswerten behandelt gewöhnliche Doppelpunkte. Hier müssen auch Ableitungen an einem Berührpunkt und die lokale Monodromie berücksichtigt werden. Nodaler Fall · Elimination der Singularitäten

## Lokale Modelle und das globale Budget

Die Singularitäten über dem Torus \(B\ne0\) liegen über den Berührungen an den drei Kurven \(S-(25/3)\zeta B^2=0,\ \zeta^3=1\). Jeder der verschiedenen Basispunkte \(b_i\) trägt einen freien Orbit von 36 Singularitäten für die Gruppe \(K\) der produkt-eins Phasen der drei übrigen Koordinaten. Über \(B=0\) gibt es bei der geforderten Transversalität keine Singularitäten. Die Fälle \(B|_\ell\equiv0\) und glatter Schnitt sind damit bereits erledigt.

Sei \(m_i\ge2\) die Schnittmultiplizität am Berührpunkt. Nach Kürzung hat \(S/B^2\) auf \(\ell\) Grad \(m\le6\), ist wegen der sechs einfachen Nullstellen von \(S|_\ell\) nicht konstant und hat \(r\le3\) verschiedene Pole. Jeder betrachtete Punkt verbraucht \(m_i-1\) vom gesamten Verzweigungsgrad \(2m-2\). Die Polfaser verbraucht \(m-r\). Daher
\[
              \sum_i(m_i-1)\le m+r-2\le7 .
\]
Die Zahl \(m_i\) ist höchstens sechs. [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)

Wähle die lineare Basisform \(U\) ungleich null an sämtlichen \(b_i\). Die Glättung \(F-\tau U^6\) ist in der Karte \(U=1\) die Familie \(F=\tau\). Die Hesse-Matrix in den drei freien Logarithmusvariablen ist invertierbar. Der Morse-Satz mit Parameter behält die Basiskoordinate bei und spaltet drei Quadrate ab. Der verbliebene eindimensionale Funktionskeim hat Nullstellenordnung \(m_i\); seine Einheit besitzt lokal eine holomorphe \(m_i\)-te Wurzel. Nach Umparametrisierung nur der Basis erhält man
\[
        q=x_1^2+x_2^2+x_3^2+y^{m_i}.
\]
So entspricht die Verschwindungsordnung einer binären Form in der Basis ihrer Verschwindungsordnung in \(y\). Kompaktheit und die isolierten kritischen Punkte geben glatte nahe Fasern für genügend kleines \(\tau\ne0\). Hesse-Matrix und Aufspaltung

## Welcher Teil der lokalen Kohomologie eine zusätzliche Klasse liefern kann

Am Modell mit \(m_i=d\) ist die lokale Monodromie durch \(T(x,y)=(-x,e^{2\pi i/d}y)\) repräsentiert. Ihre Eigenwerte auf der verschwindenden mittleren Homologie sind \(-e^{2\pi i j/d}\), \(1\le j<d\), jeweils einfach. Dies folgt aus Phams Modulbeschreibung oder dem Thom–Sebastiani-Satz. Für \(y^d\) trägt die reduzierte Homologie der \(d\) Wurzeln die nichttrivialen Charaktere der zyklischen Permutation. Jede der drei Quadratsuspensionen multipliziert den Eigenwert mit \(-1\). Die Monodromie hat endliche Ordnung und ist über \(\mathbf C\) diagonalisierbar. Die Fixraumdimension ist eins für gerades \(d\) und null für ungerades \(d\). [Pham, Teil I, § 2](https://www.numdam.org/item/BSMF_1965__93__333_0/)

In der Spezialisierungsfolge
\[
 H^3(Y_\tau)\xrightarrow{\rho}V=\bigoplus_q H^3(M_{q,\tau})
 \xrightarrow{\partial}H^4(Y)\longrightarrow H^4(Y_\tau)\longrightarrow0
\]
ist \(\partial(T-1)=0\), weil die zentrale Faser triviale Monodromie hat. Hier steht \(M_{q,\tau}\) für die lokale Milnorfaser. Somit liegt bereits der gesamte Nichtfixraum von \(V\) in \(\ker\partial=\operatorname{im}\rho\). Nach Mittelung unter \(K\) gilt das auch für dessen \(K\)-invarianten Anteil. Zu zeigen bleibt die Surjektivität der auf den monodromiefesten Teil projizierten Restriktion auf je eine lokale Linie pro geradem Kontaktorbit. [Spezialisierungsfolge für isolierte Singularitäten](https://www.numdam.org/item/10.5802/aif.3486.pdf)

## Eine nichtverschwindende Periode für jeden geraden Kontaktorbit

Sei \(d\) gerade und \(j=d/2\). Wir verwenden global ausschließlich die geschlossenen, \(K\)-invarianten Formen \(P\Omega/(F-\tau U^6)^2\) mit binärem Zählergrad sieben. Wähle den Zähler so, dass seine ersten \(j-1\) Taylor-Koeffizienten an \(b_i\) verschwinden. Dann lautet der führende Term seines lokalen Volumenzählers \(c\,y^{j-1}\,dx_1dx_2dx_3dy\). \(c\) ist ein nichtverschwindendes Vielfaches des Taylor-Koeffizienten der Ordnung \(j-1\). Alle anderen Terme haben strikt höheres Gewicht für die Gewichte \(1/2,1/2,1/2,1/d\). Das folgt daraus, dass der eindimensionale Basisparameter nur von \(y\) abhängt und der Koordinatenwechsel eine invertierbare Jacobi-Determinante besitzt.

Für \(\tau>0\) betrachte eine lokale geschlossene Dreikette. Über dem radialen Weg von \(y=0\) nach \(\tau^{1/d}\) führe die reelle Zweisphäre \(\sum x_i^2=\tau-y^d\) mit. Ziehe die entsprechende Kette über dem Weg von \(0\) nach \(\xi\tau^{1/d}\), \(\xi=e^{2\pi i/d}\), ab. An den äußeren Enden kollabieren die Sphären. Die beiden Zweisphären am inneren Endpunkt treten mit entgegengesetzten Orientierungen auf und heben einander auf.

Die lokale einfache Residuenperiode des führenden Terms ist bis auf eine feste nichtverschwindende Konstante
\[
 c(1-\xi^j)\tau^{\,1/2+j/d}
      \int_0^1 u^{j-1}(1-u^d)^{1/2}\,du .
\]
Tatsächlich skaliert auf der Fasersphäre die Gelfand–Leray-Form in drei quadratischen Variablen mit \((\tau-y^d)^{1/2}\). Die beiden Wege unterscheiden sich im Faktor \(\xi^j\) von \(y^{j-1}dy\). Das Integral ist positiv und \(1-\xi^j=2\). Der Potenzexponent beträgt genau eins. Der führende Term ist invariant unter \(T\), denn der Faktor auf der Vierform ist \((-1)^3\xi^j=1\). Die Mittelung der Kette über die endliche lokale Monodromie bewahrt daher ihren nichtverschwindenden führenden Periodenwert.

Für holomorphe Zähler folgt aus der konvergenten Taylorreihe nach der gewichteten Substitution eine konvergente Puiseuxentwicklung. Alle höheren Gewichte ergeben höhere Exponenten als eins. Die Röhrenperiode der globalen Doppelpolform wird lokal per Cauchy zur Ableitung dieser einfachen Periode, bis auf \(2\pi i\). Die vollständig gemittelte Periode hat nur ganzzahlige Exponenten. Die Ableitung besitzt daher den Grenzwert eines nichtverschwindenden Vielfachen von \(c\), mit Fehler \(O(\tau)\). Ist auch der Koeffizient der Ordnung \(j-1\) null, verschwindet dieser Grenzwert. [Griffiths, Residuen und Röhrenintegration](https://publications.ias.edu/sites/default/files/residuecalci.pdf)

Die Zahl der gleichzeitig vorgeschriebenen Taylor-Koeffizienten beträgt
\[
 \sum_{m_i\ \mathrm{gerade}}m_i/2\ \le\ \sum_i(m_i-1)\ \le\ 7 .
\]
Hermite-Interpolation auf der affinen Basis \(U=1\) erlaubt daher, den jeweils letzten benötigten Koeffizienten an einem geraden Kontakt unabhängig zu setzen und alle anderen vorgegebenen Koeffizienten null zu wählen. Dies folgt auch aus dem chinesischen Restsatz für die teilerfremden Potenzen der verschiedenen linearen Punktideale. Homogenisierung liefert Septiken. Für jeden freien Orbit wählen wir einen Repräsentanten und transportieren den gemittelten Zyklus durch \(K\). Die resultierende Periodenmatrix auf den Fixlinien hat invertiblen diagonalen Grenzwert. Der Rang bleibt für alle genügend kleinen positiven \(\tau\) maximal. Dadurch ist die projizierte Restriktion \(H^3(Y_\tau)^K\to(V^K)^{T=1}\) surjektiv. Zusammen mit \(\partial(T-1)=0\) folgt \(\partial|_{V^K}=0\).

Nun ist \(\dim H^4(Y,\mathbf C)^K=1\), denn \(H^4(Y_\tau,\mathbf C)=\mathbf C h^2\). Die duale invariante Homologie wird rational von der Hyperplaneschnittfläche erzeugt. Wie im nodalen Fall geht die \(K\)-gemittelte Klasse von \(Z\) in \(\mathbf Qh^2\) über. Die anschließende \(G\)-Mittelung und primitive Projektion ergeben null.

**Rechnerische Kontrolle.** Das beigefügte Python-Skript prüft die Eigenwert-eins-Multiplizität für \(d=2,\ldots,6\) sowie alle 42 ungeordneten Multiplizitätsmuster mit Gesamtverzweigung höchstens sieben. Für jedes Muster prüft es den Rang einer Hermite-Matrix an konkret gewählten rationalen Testpunkten. Die Aussage für beliebige verschiedene Punkte folgt aus der Interpolation im Beweis. Dies ist ein Ausschlusssatz für Flächen auf der gewählten Sextik. Der Fall der Fermattangenz und die Konstruktion einer gesuchten algebraischen Klasse bleiben offen.
