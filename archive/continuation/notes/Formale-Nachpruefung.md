# Formale Nachprüfung von Hesse-Matrix und Frobeniusfaktor

6. Dezember 2026. Es prüfte Lean 4.31.0 die Determinantenidentität und die bedingte Faktorisierung über den ganzen Zahlen. Es kompilierte Coq 8.20.1 die entsprechenden Sätze über den reellen Zahlen sowie den Beweis, dass die Matrix bei \(h\ne0\) einen trivialen Kern hat. Eine zweite Kernelprüfung mit coqchk endete erfolgreich.

Für \(H=36hI_3-6hJ_3\) ergibt die ausgeschriebene \(3\times3\)-Determinante \(\det(H-tI)=(36h-t)^2(18h-t)\). Für die Frobeniusrechnung nehmen die formalen Sätze die zwei Spuridentitäten \(B=s^2+(A+s)^2-2c=s^2+(A-s)^2\) als Hypothesen an. Daraus folgt \(c=2sA\) und die vollständige Polynomfaktorisierung aus dem Lokalfaktor-Bericht. Die arithmetischen Hypothesen sind dort separat hergeleitet und an Primzahlen getestet. Arithmetischer Beleg · Geometrische Anwendung

| Werkzeug | Tatsächlicher Lauf |
| --- | --- |
| Lean 4.31.0 | Beide Sätze akzeptiert. Die ausgegebenen Standardaxiome sind propext, Classical.choice und Quot.sound. |
| Coq 8.20.1 | Drei Sätze mit Qed abgeschlossen. Die Reals-Bibliothek verwendet ClassicalDedekindReals.sig_forall_dec und funktionale Extensionalität. coqchk -silent HodgeFormal mit Exitcode 0. |
| Z3 4.15.4, und Z3 4.13.3 | Beide liefern in derselben Reihenfolge unsat, sat, sat. Für \(h\ne0\) gibt es keinen nichttrivialen reellen Kernvektor. Bei \(h=0\) und für die absichtlich rang-eins gewählte Kontrollmatrix mit \(h=1\) gibt es einen. |

Die Quellen stehen im Verzeichnis [exhibits](../exhibits/). Die Coq-Datei heißt HodgeFormal.v. Die Befehle lauten lean HodgeFormal.lean, coqc -q HodgeFormal.v, coqchk -silent HodgeFormal und z3 HodgeHesse.smt2. Die geprüfte Coq-Objektdatei hatte im ausgeführten Build SHA-256 a140d9e209695c99317a7605f31933b68f7d9ccf78dd1f226725b4657d419972. Der mathematische Umfang der maschinellen Prüfung sind diese algebraischen Identitäten und die Kernbedingung. Die Globalgeometrie und die allgemeine Hodge-Vermutung erfordern eigene Beweise.
