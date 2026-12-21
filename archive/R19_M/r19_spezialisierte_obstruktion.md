# R19: Exakte Spezialisierung der quadratischen Hodge-Bedingung an Kandidat 11

## Ergebnis

Für die inzwischen analytisch nachgewiesene rationale Hodgeklasse

\[
v_{11}=23\alpha+5\beta_0+7\beta_1-2\beta_2+2\beta_3,
\qquad \psi_0=\frac43e^{i\pi/6},
\]

wird das im unabhängigen automatischen R19-Zweig noch unbekannte
Koeffizientenverhältnis der vollständigen quadratischen Fortsetzungsbedingung
exakt bestimmt:

\[
\boxed{\frac BA=-\frac{16}{75\psi_0},\qquad
\frac DA=\frac{3\psi_0^2}{25},\qquad
\frac DB=-\frac43i.}\tag{1}
\]

Es handelt sich um die Residuenpaarungen

\[
A=Q\!\left(v_{11},\operatorname{Res}\frac{M^2\Omega}{F^3}\right),
\qquad
B=Q\!\left(v_{11},\operatorname{Res}\frac{M^3\Omega}{F^4}\right),
\qquad D=\psi_0^3B+\frac{\psi_0^2}{3}A,
\]

für \(F=\sum_{j=0}^5x_j^6-6\psi_0M\), \(M=\prod x_j\). Alle drei Zahlen sind
nichtnull. Die volle quadratische Fortsetzungsbedingung auf dem
120-dimensionalen Tangentialraum aus dem automatischen R19-Zweig ist somit

\[
\boxed{\nabla\!\left(C_3-\frac43iC_6\right)=0.}\tag{2}
\]

Durch einen expliziten Koordinatenwechsel wird dieselbe Bedingung sogar auf
einem über \(\mathbb Q\) definierten Sextikmodell durch eine kubische Form mit
ganzzahligen Koeffizienten beschrieben:

\[
X_{\mathbb Q}:\quad \sum_{j=0}^4Y_j^6-Y_5^6-8\prod_{j=0}^5Y_j=0,
\]

\[
\boxed{\nabla\mathcal C=0,\qquad
\mathcal C=3C_3-4C_6^{\mathrm{ohne}\,5}+4C_6^{\mathrm{mit}\,5}.}\tag{3}
\]

Die drei Summanden enthalten 240, 20 und 20 quadratfreie kubische Monome in
120 Deformationsvariablen. Das Zusatzprogramm stellt alle 280 Monome exakt als
JSON bereit; damit ist die spezialisierte Gleichung unmittelbar für weitere
Eliminationsrechnungen verfügbar.

Diese Rechnung verknüpft zwei unabhängig entstandene R19-Zweige. Sie beweist
keine Fortsetzbarkeit in höherer Ordnung und konstruiert keinen algebraischen
Zyklus.

## 1. Verwendete, getrennt geprüfte Eingaben

1. `r19_analytischer_versuch.md` beweist die verschobene Reihenidentität für
   Kandidat 11, insbesondere die Koeffizienten 0 bis 3.
2. `r19_barnes_11.md` beweist die Normidentität, den vierten Koeffizienten und die
   markierte Barnes-Brücke. Dort wird auch \(v_{11}\) als rationale
   \((2,2)\)-Klasse nachgewiesen.
3. `hodge_auto_r19/reproduktion/hodge_r19_forschungsbericht.md`, §§4–5,
   bestimmt die vollständige quadratische Fortsetzungsbedingung für eine
   nichtnull invariante primitive Klasse. In der dortigen Notation lautet sie
   \(\nabla(BC_3+DC_6)=0\), und die Polreduktion liefert
   \(D=\psi^3B+\psi^2A/3\).

Hier wird das Verhältnis dieser Residuen mittels der bewiesenen Periodenwerte
bestimmt. Das auto-R19-Symbol \(\alpha\) für eine beliebige Klasse wird dabei
durch \(v_{11}\) ersetzt; es darf nicht mit dem ersten Basisvektor der
Betti-Markierung verwechselt werden.

## 2. Die Residuenfaktoren 72 und 1296

In der R05/R10/R11-Normierung ist

\[
\omega_\psi=\operatorname{Res}\frac{\Omega}{F_\psi},\qquad
W(\psi)=\frac{Q(v_{11},\omega_\psi)}c,
\]

mit einem einzigen von \(\psi\) unabhängigen Vergleichsfaktor \(c\ne0\).
Die Klasse wird flach transportiert. Da
\(\partial_\psi F_\psi=-6M\), folgen unter Gauss–Manin-Ableitung

\[
\nabla_\psi\omega_\psi
 =6\operatorname{Res}\frac{M\Omega}{F_\psi^2},
\]

\[
\nabla_\psi^2\omega_\psi
 =72\operatorname{Res}\frac{M^2\Omega}{F_\psi^3},
\qquad
\nabla_\psi^3\omega_\psi
 =1296\operatorname{Res}\frac{M^3\Omega}{F_\psi^4}.
\]

Es gibt hier keinen zusätzlichen Faktor aus einer variablen Normierung der
holomorphen Form. Deshalb gilt genau

\[
W''(\psi_0)=\frac{72A}{c},\qquad
W'''(\psi_0)=\frac{1296B}{c},\qquad
\frac BA=\frac1{18}\frac{W'''(\psi_0)}{W''(\psi_0)}.\tag{4}
\]

## 3. Das Verhältnis der zweiten und dritten Eulerableitung

Verwende die reelle Reihenvariable \(t\) aus `r19_barnes_11.md` und setze

\[
z=-6^6t=\psi^{-6},\qquad \theta=t\partial_t,\qquad
r(t)=24H_4(t)-140\pi^2H_2(t)+313\pi^4H_0(t).
\]

Sei \(\mathbf H=(H_0,\ldots,H_4)^t\), und sei \(J\) die dort nachgewiesene
konstante Periodenform. Mit

\[
\eta=\left(\pi^{-2},0,-\frac56,0,\frac{85}{24}\pi^2\right)^t
\]

gilt als Funktionsidentität

\[
r(t)=24\pi^2\mathbf H(t)^tJ\eta.\tag{5}
\]

Die punktweise Identität der bewiesenen WZ-Auswertung lautet

\[
\eta=P\mathbf H(t_0),\qquad
P=a+b\theta+d\theta^2,
\quad
(a,b,d)=\frac1{384}(45,549,1930).
\]

Hier bleibt \(\eta\) beim Differenzieren von (5) **konstant**; die punktweise
Identität \(P\mathbf H(t_0)=\eta\) wird nicht als Funktionsidentität
differenziert.

Schreibe

\[
E_{ij}=(\theta^i\mathbf H)^tJ(\theta^j\mathbf H),
\qquad K=E_{22}=\frac1{1-z}.
\]

Die bewiesenen bilinearen Nullidentitäten und ihre Ableitungen geben

\[
E_{20}=E_{21}=E_{30}=0,
\qquad E_{31}=-K,
\qquad E_{32}=\frac12\theta K.
\]

Damit folgt am betrachteten Punkt

\[
\theta^2r=24\pi^2dK\ne0,
\qquad
\theta^3r=24\pi^2\left(-bK+\frac d2\theta K\right),
\]

und folglich

\[
\frac{\theta^3r}{\theta^2r}
 =-\frac{549}{1930}+\frac12\frac{z}{1-z}.
\]

Bei \(z_0=-729/4096\) ist dies

\[
\boxed{\frac{\theta^3r(t_0)}{\theta^2r(t_0)}=-\frac9{25}.}\tag{6}
\]

Zusätzlich ergeben sich die absoluten Werte

\[
\theta^2r(t_0)=\frac{512}{5}\pi^2,
\qquad
\theta^3r(t_0)=-\frac{4608}{125}\pi^2.\tag{7}
\]

## 4. Umrechnung in gewöhnliche ψ-Ableitungen

Die exakt normierte Barnes-Brücke ist

\[
W(\psi)=C\psi^{-1}r(t),\qquad C=-\frac{i}{48\pi^2},
\qquad \frac{dt}{d\psi}=-\frac{6t}{\psi}.
\]

Direktes dreimaliges Differenzieren liefert

\[
W''=C\psi^{-3}(2r+18\theta r+36\theta^2r),
\]

\[
W'''=C\psi^{-4}(-6r-66\theta r-216\theta^2r-216\theta^3r).
\]

Die bereits bewiesene Hodgebedingung lautet \(r(t_0)=\theta r(t_0)=0\).
Zusammen mit (6) folgt

\[
\frac{W'''(\psi_0)}{W''(\psi_0)}
 =-\frac6{\psi_0}\left(1-\frac9{25}\right)
 =-\frac{96}{25\psi_0}.\tag{8}
\]

Aus (4) erhält man \(B/A=-16/(75\psi_0)\). Die Polreduktionsidentität des
automatischen R19-Zweigs ergibt danach

\[
\frac DA
=\psi_0^3\frac BA+\frac{\psi_0^2}{3}
=\frac{3\psi_0^2}{25},
\]

\[
\frac DB=-\frac9{16}\psi_0^3
=-\frac9{16}\frac{64i}{27}=-\frac43i.
\]

Dies beweist (1). Als zusätzliche Normierungskontrolle liefern (7) und die
Barnes-Konstante sogar

\[
\boxed{W''(\psi_0)=-\frac{162}{5},\qquad
\frac Ac=-\frac9{20},\qquad
\frac Bc=\frac{12}{125\psi_0},\qquad
\frac Dc=-\frac{27\psi_0^2}{500}.}\tag{9}
\]

Diese Werte werden ausschließlich aus den exakten Identitäten berechnet.

## 5. Spezialisierung des vollständigen quadratischen Systems

Der Tangentialraum \(K\) besitzt die Basis der 120 Monome mit Exponententupeln,
die Permutationen von \((3,2,1,0,0,0)\) sind. Für jedes solche Tupel \(a\) sei
\(t_a\) die Deformationskoordinate. Für drei verschiedene Basismonomiale sind
genau die folgenden invarianten Produkte möglich:

- Exponentensumme \((3,3,3,3,3,3)\): 240 ungeordnete Tripel; ihre
  quadratfreien Koordinatenprodukte bilden \(C_3\).
- Exponentensumme eine Permutation von \((6,6,6,0,0,0)\): 40 ungeordnete
  Tripel; ihre Koordinatenprodukte bilden \(C_6\).

Der automatische Zweig zeigt für jeden Basisvektor \(q\in K\)

\[
Q\!\left(v_{11},\operatorname{Res}\frac{x^q(\sum t_ax^a)^2\Omega}{F^4}\right)
=2\partial_{t_q}(BC_3+DC_6).
\]

Da \(B\ne0\), ist dieses System nach (1) äquivalent zu (2). Es ist die volle
Bedingung für die Existenz eines **zweiten Jets** auf dem gewählten lokalen
Modulischnitt. Die Lösungsmenge ist nicht ohne weitere Argumente der reduzierte
Tangentialkegel oder der tatsächliche lokale Hodge-Lokus.

## 6. Ein rationales Modell und eine ganzzahlige Obstruktionskubik

Setze

\[
\tau=e^{-i\pi/6}=\frac{\sqrt3-i}{2},\qquad
x_j=Y_j\ (j<5),\quad x_5=\tau Y_5.
\]

Weil \(\tau^6=-1\) und \(\psi_0\tau=4/3\), wird \(F\) exakt zu

\[
F_{\mathbb Q}=\sum_{j=0}^4Y_j^6-Y_5^6-8\prod_{j=0}^5Y_j.
\]

Dies ist eine glatte Sextik über \(\mathbb Q\), denn sie ist über
\(\mathbb Q(\zeta_{12})\) zur glatten Faser \(X_{\psi_0}\) isomorph. Der
Pullback von \(v_{11}\) ist als Betti-Klasse weiterhin rational und vom Typ
\((2,2)\); aus diesem Satz wird keine Galois-Invarianz eines Zyklus gefolgert.

Ein alter Deformationssummand \(t_ax^a\) wird zu \(t_a\tau^{a_5}Y^a\).
Die neuen Deformationskoordinaten sind also

\[
s_a=\tau^{a_5}t_a,
\qquad t_a=\tau^{-a_5}s_a.\tag{10}
\]

Jedes Monom von \(C_3\) hat bei der Koordinate mit Index \(5\) die Gesamtexponentensumme
3. Daher gilt

\[
C_3(t)=\tau^{-3}C_3(s)=iC_3(s).
\]

Für \(C_6\) ist diese Summe entweder 0 oder 6. Trenne deshalb in
\(C_6^{\mathrm{ohne}\,5}\) und \(C_6^{\mathrm{mit}\,5}\). Wegen
\(\tau^{-6}=-1\) erhält man

\[
C_6(t)=C_6^{\mathrm{ohne}\,5}(s)-C_6^{\mathrm{mit}\,5}(s).
\]

Für jeden dreielementigen Koordinatenträger gibt es genau zwei der C6-Tripel,
die beiden zyklischen Permutationsklassen von \((3,2,1)\). Zehn Träger enthalten
5 und zehn nicht; damit haben beide Teilformen genau 20 Monome.

Einsetzen in die alte Obstruktionskubik gibt

\[
BC_3(t)+DC_6(t)
=\frac{iB}{3}\left(3C_3(s)-4C_6^{\mathrm{ohne}\,5}(s)
                             +4C_6^{\mathrm{mit}\,5}(s)\right).
\tag{11}
\]

Der diagonale Koordinatenwechsel (10) ist invertierbar, daher transformieren
sich die Gradienten durch eine invertierbare diagonale Matrix. Dies beweist die
Äquivalenz der Nullstellenbedingungen.

### Kontrolle auch auf Ebene der Residuen

Der Wechsel multipliziert \(\Omega\) mit \(\tau\), und \(M\) mit \(\tau\).
Für die entsprechenden Residuenwerte auf dem rationalen Modell folgt daher

\[
A_{\mathbb Q}=\tau^{-3}A=iA,\qquad
B_{\mathbb Q}=\tau^{-4}B,
\]

\[
D_{\mathbb Q}^{\mathrm{ohne}\,5}=\tau^{-1}D,
\qquad D_{\mathbb Q}^{\mathrm{mit}\,5}=-\tau^{-1}D.
\]

Deshalb sind die normalisierten Koeffizienten tatsächlich rational:

\[
\frac{B_{\mathbb Q}}{A_{\mathbb Q}}=-\frac4{25},\qquad
\frac{D_{\mathbb Q}^{\mathrm{ohne}\,5}}{A_{\mathbb Q}}=\frac{16}{75},\qquad
\frac{D_{\mathbb Q}^{\mathrm{mit}\,5}}{A_{\mathbb Q}}=-\frac{16}{75}.
\]

Die neue Obstruktionskubik ist also genau
\(-4A_{\mathbb Q}\mathcal C/75\). Der zusätzliche Omega-Faktor wurde somit
mitgeführt; er verändert die Nullstellenbedingung nicht. Damit ist (3) bewiesen.

## 7. Reproduzierbare Zertifikate und genaue Reichweite

`r19_spezialisierte_obstruktion.py` prüft mit SymPy exakt:

- die drei Residuen-Ableitungsfaktoren;
- sämtliche rationalen Werte in (6)–(9);
- die drei allgemeinen ψ-Ableitungspolynome der Barnes-Brücke;
- alle Phasen des rationalen Modells und die Residuenverhältnisse dort;
- durch vollständige Enumeration aller ungeordneten Tripel mit Wiederholung
  aus den 120 Monomen die Anzahlen 240, 20, 20 und das Fehlen anderer
  invarianter Tripel oder wiederholter Faktoren.

Das Programm schreibt ein kleines Ergebniszertifikat und zusätzlich
`r19_obstruktion_kubik.json`. Letztere Datei enthält die feste Variablenreihenfolge
und alle 280 Monome von \(\mathcal C\) mit Koeffizienten 3, −4 oder 4.

Die Folgerung ist eine explizite Spezialisierung der vollständigen zweiten
Hodge-Bedingung. Sie entscheidet weder die Dimension der Gradienten-Nullstellenmenge
noch die Fortsetzbarkeit in höherer Ordnung. Insbesondere beweist eine
quadratische Obstruktion keine Nichtalgebraizität der Hodgeklasse.
