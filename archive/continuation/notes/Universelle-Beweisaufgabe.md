# Die allgemeine Beweisaufgabe in mittlerem Grad

6. Dezember 2026. Die Hodge-Vermutung verlangt für jede glatte komplexe projektive Varietät \(X\) und jeden Grad \(2p\), dass jede rationale Klasse vom Typ \((p,p)\) eine rationale Linearkombination von Klassen algebraischer Zyklen ist. Die folgende formale Reduktion beschreibt eine universelle Beweispflicht für den Forschungsloop. Die Dwork-Sextik ist ein einzelner vierdimensionaler Testfall. [Pierre Deligne, offizielle Problemfassung](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf)

**Reduktion.** Es genügt, für alle glatten projektiven Varietäten gerader komplexer Dimension die Algebraizität ihrer rationalen primitiven Hodge-Klassen im mittleren Kohomologiegrad zu zeigen.

**Beweis.** Sei \(n=\dim X\) und \(L\) Multiplikation mit einer sehr amplen Hyperplanenklasse. Nach der rationalen Lefschetzzerlegung ist jede rationale Hodgeklasse eine Summe \(L^i\alpha_i\), wobei die \(\alpha_i\) rationale primitive Hodgeklassen in Graden höchstens \(n\) sind. Die Zerlegung ist mit den Hodgetypen verträglich, da \(L\) Typ \((1,1)\) hat und die primitive Zerlegung direkt und rational ist. Sind die \(\alpha_i\) algebraisch, bleiben ihre Potenzen mit \(L\) algebraisch.

Betrachte daher eine primitive rationale Klasse \(\alpha\in H^{2p}(X,\mathbf Q)\) vom Typ \((p,p)\), setze \(k=n-2p\ge0\), und bezeichne mit \(h\) die Hyperplanenklasse von \(\mathbf P^k\). Auf \(X\times\mathbf P^k\) setze
\[
 T(\alpha)=\sum_{j=0}^k(-1)^j L^j\alpha\boxtimes h^{k-j}.
\]
Der Kohomologiegrad \(2(p+k)\) ist die komplexe Dimension \(n+k\) des Produkts. Alle Terme haben Typ \((p+k,p+k)\). Für die Produktpolarisation \(L+h\) teleskopiert \((L+h)T(\alpha)\) bis auf die Enden \(\alpha\boxtimes h^{k+1}\) und \((-1)^k L^{k+1}\alpha\boxtimes1\). Beide verschwinden, der zweite wegen Primitivität von \(\alpha\). Also ist \(T(\alpha)\) primitiv im mittleren Grad. Unter der ersten Projektion \(\pi\) ist \(\pi_*T(\alpha)=\alpha\), denn nur \(h^k\) integriert sich zu 1. Für \(k=0\) ist dies die Identität. Ist die im Satz vorausgesetzte universelle Mittelklassenbehauptung wahr, ist \(T(\alpha)\) algebraisch und ihr Vorschub ebenfalls. Die Umkehrung ist eine unmittelbare Spezialisierung der Hodge-Vermutung.

**Offene Beweispflicht.** Die Reduktion liefert keine algebraischen Zyklen für beliebige primitive Mittelklassen. Auch die mögliche Konstruktion einer einzigen nichtverschwindenden Fläche auf \(X_{10}\) würde nur dessen untersuchten Summanden klären. Der universelle Forschungszweig muss benennen, welche Konstruktion für jede Varietät funktioniert, warum sie algebraisch ist und warum sie die vorgegebene Klasse trifft. Ein Schritt, der bereits die Algebraizität eines inversen Lefschetzoperators oder einer benötigten Korrespondenz voraussetzt, muss diese zusätzliche Hypothese ausdrücklich ausweisen.

Diese bekannte Art der Lefschetzreduktion wird hier als überprüfbare Ausgangsaufgabe der autonomen Arbeit dokumentiert. Ein allgemeiner Beweis ist weiterhin offen. [Clay Mathematics Institute](https://www.claymath.org/millennium/hodge-conjecture/)
