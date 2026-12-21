# R14 — Schlussaudit: Jetraum, abzählbare Ausnahme und Hodge-Vermutung

4. Dezember 2026. Unabhängiger begrenzter Logikaudit von `r14_generic_monodromy.md` und `hodge_r14_jetpruefung.py`. Schwerpunkt: Der Übergang
\[
D+\overline D=V_{\mathrm{mix},0,\mathbf C}
\]
zur höchstens abzählbaren Ausnahmemenge und zur rationalen Hodge-Vermutung für sehr allgemeine Fasern. Es wurden keine weiteren numerischen Periodenexperimente vorgenommen.

**Ergebnis:** In diesem Schluss wurde keine mathematische Lücke gefunden. Der Satz ist korrekt unter dem in R13 bewiesenen algebraischen Erzeugungssatz für \(W_{\mathrm{pur}}\) und den ausdrücklich angegebenen Griffiths-/Fermatgrundlagen. Die tatsächliche Monodromieprüfung aus Abschnitt 7 ist eine zusätzliche Absicherung; der hier geprüfte Jetbeweis benötigt sie nicht.

## 1. Was der Jetcode tatsächlich zertifiziert

Die Indizes stimmen: \(a_i\in\{1,\ldots,5\}\), \(\sum a_i=6q\), Hodgegrad \((5-q,q-1)\). Die 427 Saatvektoren mit \(q\le2\) liegen in \(F^3\). Es werden also die vollständigen relevanten \(F^3\)-Richtungen verwendet; die nur für den invarianten Rang-5-Block geltenden zwei Periodenbedingungen werden nicht unzulässig auf die ganze primitive Kohomologie übertragen.

Für einen Jet der Ordnung \(k\) lautet der Zählerexponent \(e_i=a_i-1+k\). Im Bereich \(0\le k\le5\) gilt \(e_i\le9\), sodass pro Koordinate höchstens eine Reduktion nötig ist. Die Griffiths-Reduktion hat genau den Faktor
\[
\frac{e_i-5}{6(p-1)}.
\]
Bei \(e_i=5\) ist der Jet null; bei \(e_i\ge6\) ist der Faktor positiv. Die geschlossene Formel
\[
6^{k-r}\frac{(q+k-r-1)!}{(q-1)!}
\prod_{a_i+k>6}(a_i+k-6)
\]
stimmt mit der sukzessiven Kürzung von \(6^k(q)_k\) überein. Das Programm benutzt hierfür rationale Brüche; negative Exponenten von sechs führen nicht zu einer Gleitkommarechnung.

Die beiden Reduktionsreihenfolgen, die geschlossene Formel und der Charaktertest kontrollieren die vorgesehenen konkreten Risiken. Die Nichtnullheit einer vollständig reduzierten Fermatmonomklasse beruht auf der Fermat-Jacobiringbasis. Verschiedene volle Fermatcharaktere sind unabhängig; der Code zählt deshalb tatsächliche unabhängige Ziellinien und nicht bloß verschiedene Erzeuger.

Die komplexe Konjugation wird nur auf Linienebene benötigt. Sie sendet den vollen Fermatcharakter \(a\) auf \(6\mathbf1-a\), mit einem möglicherweise unbekannten, aber nichtnull Vergleichsskalar. Der Code setzt dessen Wert nicht gleich eins und behauptet keine rationalen Koordinaten einzelner Fermatresiduen.

## 2. Der zentrale reelle Schluss

Angenommen, eine nichtnull reelle flache Sektion \(v\) von \(V_{\mathrm{mix}}\) wäre auf einem nichtleeren offenen Gebiet überall Hodge. Dann
\[
Q(v,F^3)=0.
\]
Für Gewicht vier entfernt diese Orthogonalität die Hodgekomponenten \((0,4),(1,3)\); die Realität von \(v\) entfernt zugleich deren konjugierte Komponenten. Es bleibt genau \((2,2)\).

Die betreffenden Periodengleichungen sind holomorph. Nach flacher Fortsetzung auf die zusammenhängende universelle Überlagerung setzt der Identitätssatz ihr Verschwinden bis zu einem Lift des Fermatpunktes fort. Für diesen Schritt genügt insbesondere, dass die ausdrücklich benutzten Residuenformen holomorphe \(F^3\)-Sektionen sind; es muss nicht zusätzlich bewiesen werden, dass genau diese gewählten Formen an jeder anderen Faser eine Basis bilden.

Aus der Flachheit erhält man
\[
Q(v_0,D)=0.
\]
Da die Bettiklasse \(v_0\) reell und \(Q\) eine reelle bilineare Form ist,
\[
Q(v_0,\overline D)=\overline{Q(v_0,D)}=0.
\]
Die Verwendung der Realität an dieser Stelle ist wesentlich und im Beweis korrekt. Für einen beliebigen komplexen Vektor würde der Schluss nicht gelten.

Die reine und gemischte Charaktermenge sind unter Inversion stabil. Weil \(Q\) nur inverse Charaktere paart, ist ihre Zerlegung orthogonal. Die primitive Polarisation ist nichtentartet; daher ist ihre Einschränkung auf \(V_{\mathrm{mix}}\) nichtentartet. Folglich erzwingt
\(D+\overline D=V_{\mathrm{mix},0,\mathbf C}\) tatsächlich \(v_0=0\), ein Widerspruch.

Es ist also bewiesen, dass **jede einzelne nichtnull reelle flache gemischte Sektion auf keinem offenen Gebiet überall Hodge ist**. Das ist genau die für den nächsten Schritt benötigte Aussage.

## 3. Warum daraus eine höchstens abzählbare Ausnahme folgt

Die Basis \(B=\mathbf C\setminus\mu_6\) besitzt eine abzählbare Überdeckung durch einfach zusammenhängende analytische Koordinatengebiete. Auf jedem Gebiet ist das rationale lokale System trivial; sein Raum rationaler konstanter Vektoren ist als endliche rationale Vektorraummenge abzählbar.

Für jeden festen rationalen Vektor mit nichtnull gemischter Komponente ist sein Hodgeort eine analytische Teilmenge: In einem lokalen holomorphen Rahmen von \(F^3\) wird er durch endlich viele holomorphe Paarungen definiert. Er kann nach §2 nicht das ganze zusammenhängende Gebiet sein. Eine echte analytische Teilmenge einer Riemannschen Fläche ist diskret. Weil das Gebiet zweitabzählbar ist, ist diese diskrete Menge abzählbar.

Die Vereinigung über alle rationalen Vektoren und alle Gebiete bleibt abzählbar. Unterschiedliche Markierungen auf überlappenden Gebieten erzeugen höchstens Mehrfachzählungen, keinen fehlenden Kandidaten.

Für eine Klasse in der ganzen vierten Kohomologie ist zunächst ihre primitive gemischte Projektion zu nehmen. Diese Projektion ist rational, flach und Hodge-kompatibel, denn sie kommt aus der rationalen \(G\)-Zerlegung. Die ambientale Komponente und \(W_{\mathrm{pur}}\) sind bereits überall Hodge. Eine auf offenem Gebiet Hodge bleibende Gesamtklasse mit nichtnull gemischter Komponente würde daher die in §2 ausgeschlossene Sektion liefern. Der Schluss gilt somit für alle rationalen Klassen, nicht nur für solche, die anfangs schon in \(V_{\mathrm{mix}}\) liegen.

Außerhalb der so konstruierten Menge \(E\) gilt deshalb exakt
\[
H^4(X_\psi,\mathbf Q)\cap H^{2,2}(X_\psi)
=\mathbf Qh^2\oplus W_{\mathrm{pur},\psi}.
\]
Die rationale Dimension ist 1171. Dies darf nicht mit der komplexen Hodgezahl \(h^{2,2}=1752\) verwechselt werden; die übrigen mittleren Richtungen enthalten dort keine nichtnull rationalen Vektoren.

Auf der komplexen Basiskurve ist jede einzelne Punktmenge eine echte Zariski-abgeschlossene Teilmenge. Eine höchstens abzählbare Punktmenge ist daher genau die für die Formulierung „sehr allgemein“ zulässige Art von Ausnahme. Hierfür ist weder CDK noch ein Definitionskörpersatz erforderlich.

## 4. Die übrigen Kodimensionen

Die sehr allgemeine rationale Hodge-Vermutung in Kodimension zwei folgt aus dem geprüften R13-Erzeugungssatz für den gesamten rationalen Raum \(W_{\mathrm{pur}}\), zusammen mit der algebraischen Klasse \(h^2\).

Für eine glatte komplexe Vierfaltigkeit \(X_\psi\subset\mathbf P^5\) liefert schwacher Lefschetz
\[
H^0(X_\psi,\mathbf Q)=\mathbf Q,\qquad
H^2(X_\psi,\mathbf Q)=\mathbf Qh.
\]
Poincaré-Dualität liefert \(\dim H^6=\dim H^8=1\). Um an dieser Stelle keine unbegründete Übertragung von Algebraizität allein durch Dualität zu verwenden, ergänzt man ausdrücklich
\[
\int_{X_\psi}h^4=\deg X_\psi=6\ne0.
\]
Damit sind \(h^3\ne0\) und \(h^4\ne0\); sie erzeugen also die beiden eindimensionalen Gruppen. Sie sind Klassen algebraischer linearer Schnitte. Folglich sind in den Kodimensionen \(0,1,3,4\) alle rationalen Hodgeklassen algebraisch, und derselbe Ausnahmesatz für Kodimension zwei genügt für **alle Kodimensionen von \(X_\psi\)**.

Damit wird keine Aussage über alle Potenzen \(X_\psi^m\) oder andere projektive Varietäten behauptet.

## 5. Geltungsgrenzen für den Hauptbericht

- \(E\) ist höchstens abzählbar. Es wurde weder Endlichkeit noch Diskretheit der gesamten Vereinigung \(E\) bewiesen; sie könnte dicht sein.
- Die einzelnen Punkte von \(E\) sind nicht als über \(\overline{\mathbf Q}\) algebraisch bewiesen. „Jeder transzendente Parameter“ wäre deshalb eine zu starke Schlussfolgerung.
- Der Satz liefert keinen Zariski-offenen Bereich, auf dem alle Fasern erledigt sind, und keinen expliziten vollständigen Test für die Zugehörigkeit zu \(E\).
- Ausnahmefasern können zusätzliche rationale Hodgeklassen besitzen. Deren Algebraizität wird hier nicht behandelt.
- Der Abschluss hängt wesentlich am konkreten R13-Satz, dass **der gesamte** reine rationale Rang-1170-Teil algebraisch erzeugt ist. Bloße Reinheit oder endliche Monodromie hätten diesen Schritt nicht ersetzt.

Diese Grenzen sind in `r14_generic_monodromy.md` bereits richtig angelegt. Eine sachliche Korrektur des behaupteten sehr allgemeinen Dwork-Satzes ist nach diesem Audit nicht nötig. Als redaktionelle Präzisierung empfiehlt sich lediglich, die Nichtnullheit von \(h^3,h^4\) durch \(\int h^4=6\) im Hauptbeweis ausdrücklich hinzuzufügen.
