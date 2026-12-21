# R12: Gesicherter Zwischenstand zur äquivarianten Defektidentifikation

Diese Nebenrechnung wird zugunsten der beiden konstruktiven Flächenfamilien zurückgestellt. Sie bestimmt nicht das tatsächliche gesamte Pushforward-Bild der acht Defektrichtungen. Die folgenden natürlichen Sequenzen geben jedoch die äquivariante Quelle an.

Sei p:Ŵ→W die Aufblasung der 432 zusätzlichen Knoten Σ, sei Ẑ die glatte strikte Transformierte und L=OŴ(Ẑ). Schreibe A=K_W+2Z und D=coker[H⁰(W,A)→H⁰(Σ,A|Σ)]. Alle Gruppenaktionen auf kohärenter Kohomologie sind als Pullbackaktionen gewählt.

Die in R11 bewiesenen Verschwindungen bleiben nach Aufblasen erhalten: Hᶦ(L⁻¹)=0 für i≤3, Hᶦ(L⁻²)=0 für i≤2 und Hᶦ(Ω¹_Ŵ⊗L⁻¹)=0 für i=1,2,3. Für die letzte Aussage verwendet man die natürliche Sequenz 0→p*Ω¹_W→Ω¹_Ŵ→⊕Ω¹_P³→0 und OŴ(−Ẑ)=p*O_W(−Z)⊗OŴ(2E). Die Ausnahmequotienten sind Ω¹_P³(−2), also azyklisch; auch die höheren direkten Bilder von OŴ(2E) verschwinden. Ferner ist H²(Ω¹_Ŵ)=0 nach der Aufblasungsformel.

Die Einschränkungssequenz liefert H¹(Ω¹_Ŵ|Ẑ)≅H¹(Ω¹_Ŵ) und H²(Ω¹_Ŵ|Ẑ)=0. Aus 0→L⁻²→L⁻¹→OẐ(−Ẑ)→0 folgen H¹(OẐ(−Ẑ))=0 und H²(OẐ(−Ẑ))≅H³(L⁻²). Die Konormalsequenz von Ẑ in Ŵ ergibt deshalb die natürliche, äquivariante kurze exakte Sequenz

\[
0\longrightarrow H^1(\Omega^1_{\widehat W})
\longrightarrow H^1(\Omega^1_{\widehat Z})
\longrightarrow H^3(L^{-2})\longrightarrow0.
\]

Äquivariante Serre-Dualität und K_Ŵ+2Ẑ=p*A−E geben

\[
H^3(L^{-2})\cong H^1(K_{\widehat W}+2\widehat Z)^*
\cong H^1(W,I_\Sigma A)^*\cong D^*.
\]

Hier verschwinden die höheren direkten Bilder von OŴ(−E), und H¹(W,A)=0 wurde in R11 bewiesen. Die erste Kohomologie der Differentiale auf Ŵ ist H¹(Ω¹_W)⊕C[Σ]. Der zweite Summand besteht aus den Ausnahmedivisoren. Da H²(Ẑ) ganz vom Typ (1,1) ist, identifiziert Poincaré-Dualität diese exakte Sequenz mit einer Sequenz für H₄(Ẑ). Auf Homologie verwendet man dazu die kompatible Aktion (g⁻¹)_*. Beim Übergang von Ẑ zum nodalen Z quotiert man genau die unabhängigen Ausnahmeflächenklassen C[Σ] aus. Die kleine Auflösung der sechs festen Vertexknoten verändert H₄ nicht. Somit folgt als komplexe K'-Darstellung

\[
H_4(Y_\lambda,\mathbf C)\cong\mathbf C^2_{\mathrm{triv}}\oplus D^*,
\]

wobei die Aufspaltung nicht kanonisch sein muss; sie existiert wegen der Halbeinfachheit endlicher komplexer Darstellungen. Die natürliche kurze exakte Sequenz genügt für Aussagen über den Charaktersupport.

Zur Linearisierung: Im Chart x₅=1 schreibe die Diagonalparameter als (τ₀,τ₁,τ₂), also ζ₀=τ₀, ζ₁=τ₁τ₂/τ₀, ζ₂=τ₁, ζ₃=τ₂, ζ₄=(τ₁τ₂)⁻², ζ₅=1. Das Quadrikpolynom q=x₀x₁−λx₂x₃ hat Gewicht τ₁τ₂, während das sechste Dworkpolynom invariant und det(ζ)=1 ist. Die kanonische Linearisierung auf der glatten Quadrikstelle wird durch Res(Ω/q) beschrieben und hat daher gegenüber O(−4) den Faktor (τ₁τ₂)⁻¹. Dieser setzt sich auf W fort. Also ist A=O(8ξ) mit dem Zusatzcharakter (0,−1,−1).

Die acht rohen Auswertungssignaturen aus R11 verschieben sich damit zu

\[
\{(2,0,2),(2,2,0),(2,2,4),(2,4,2),
(4,0,4),(4,2,4),(4,4,0),(4,4,2)\}.
\]

Diese Menge ist unter Inversion stabil und enthält den trivialen Charakter nicht. Die Unterscheidung zwischen Pullback- und Pushforwardkonvention ändert deshalb den Support nicht. Die Einschränkungsformel eines G-Charakters a lautet (a₀−a₁,a₁+a₂−2a₄,a₁+a₃−2a₄) modulo 6. Keine Permutation des Musters 001335 trifft die obige Menge oder den trivialen K'-Charakter. Daher kann das primitive Pushforward-Bild dieses speziellen binomialen Quadrikenschnitts keinen Beitrag zum Muster 001335 haben. Die trivialen zwei Richtungen stammen aus W; ihr Bild wurde in R11 als Q·h² bestimmt. Somit trifft dieser Schnitt auch den primitiven G-invarianten Block nicht.

Die Einschränkung erlaubt dagegen Charaktere der Muster 002244, 001245, 001344 und des gemischten Musters 000222. Eine Supportaussage entscheidet weder, welche dieser zulässigen Zielrichtungen tatsächlich getroffen werden, noch den Rang des Pushforwards.

Primärgrundlage: Rams, Defect and Hodge numbers of hypersurfaces, arXiv:math/0702114, Lemmas 2.1–2.4 und die natürlichen Sequenzen im Beweis von Theorem 4.1. Die oben angegebenen Darstellungsidentifikationen sind die eigene äquivariante Auswertung dieser Sequenzen im konkreten glatten Vierfaltmodell, keine bloße Umdeutung einer Zahlenformel.
