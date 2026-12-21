# Mathematische Arbeitsberichte

Die Berichte halten fest, welche Vermutungen in den einzelnen Runden untersucht wurden. Ein späterer Bericht kann eine frühere Aussage korrigieren oder ihre Voraussetzungen präzisieren. Die Texte entstanden mit KI-Unterstützung. Ein interner Gegencheck ist keine externe Begutachtung.

Für die Knotenschnitte empfiehlt sich der Einstieg über die [vier Manuskripte](../README.md#manuscripts). [R13](R13/hodge_r13_forschungsbericht.md) enthält die ältere Rechnung zum Rang 1.170. [R19 M](R19_M/hodge_r19_manuell_forschungsbericht.md) behandelt einen anderen Parameter als die Rechnung für $X_{10}$. [R41](R41/hodge_r41_forschungsbericht.md) zeigt an einem rationalen Beispiel, weshalb die ersten fünf Koeffizientenzeilen für den Konikansatz nicht genügen.

Weitere Arbeiten zu markierten Kegelschnitten, Perioden, Polfällen und elliptischen Kurven sind im [Fortsetzungsarchiv](continuation/README.md) mit eigenen Prüfbefehlen dokumentiert.

## Hinweise zur Reproduktion

Die Tabelle verlinkt den Bericht und den Ordner mit den zugehörigen Rechnungen. Wo mehrere Fassungen existieren, nennt die Tabelle die Zweige getrennt. Die Runde R00 bezeichnet die einleitende Prüfung. Die historischen Dateinamen weichen teils von der späteren Nummerierung ab.

Die Prüfprogramme im Archiv können Ergebnisdateien im eigenen Verzeichnis neu schreiben. Verwende eine Arbeitskopie und führe Python ohne Optimierung aus, damit die `assert`-Prüfungen aktiv bleiben. Für die Beispiele gelten die [Python-Abhängigkeiten](../requirements.txt). Einzelne ältere Experimente enthalten zusätzlich C++-Quelltext.

```sh
cd archive/R41
python3 r41_ein_paar_jet_pruefung.py
```

Der [ergänzende Prüfcode](supplement/) umfasst die späteren Rechnungen zu Perioden, Kurven, Gittern und Annullatoren. Einige Skripte schätzen Perioden numerisch. Kleine numerische Residuen belegen keine exakte Identität.

Diese Ausgabe enthält die mathematischen Texte, Programme und Zertifikate. Hinweise in älteren Berichten auf Laufprotokolle, ursprüngliche Prüfsummen oder frühere Verzeichnisnamen beziehen sich auf die damaligen Arbeitsfassungen. Die Pfade in R35 und R39 wurden relativ gesetzt. Der Treiber in R19 M prüft die mathematischen Ergebnisse ohne die früheren Paketprüfsummen.

## Zyklen und Deformationen

| Ordner | Bericht |
| --- | --- |
| [R00](R00/) | [Ausgangsfrage, Beispiele und Grenzen des Beweisversuchs](R00/hodge_pruefbericht.md) |
| [R01](R01/) | [Transfer bei beschränktem Zyklusgrad](R01/R01.md) |
| [R02](R02/) | [Semiregularität und Glättung auf einer Vierfalt](R02/R02.md) |
| [R03](R03/) | [Scrollflächen und relative Obstruktionen](R03/R03.md) |
| [R04](R04/) | [Plücker-Argument für die zusätzliche Scroll-Richtung](R04/hodge_r04_pluecker_beweis.md) |

## Dwork-Sextik und Perioden

| Ordner | Bericht |
| --- | --- |
| [R05](R05/) | [Dwork-Sextik, Periodenbasis und Betti-Bahnen](R05/hodge_r05_dwork_beweis.md) · [Zweiter Ansatz](R05/hodge_r05_forschungsiteration.md) |
| [R06](R06/) | [Rationaler Split und modularer Ausschluss](R06/hodge_r06_modularer_ausschluss.md) |
| [R07](R07/) | [Binomiale Hyperflächenschnitte](R07/hodge_r07_binomialer_traeger.md) |
| [R08](R08/) | [Lokalisierung und 720 primitive Klassen](R08/hodge_r08_buendelbeweis.md) |
| [R09](R09/) | [Charakterzerlegung und singuläre Fasern](R09/hodge_r09_forschungsbericht.md) |
| [R10](R10/) | [Quadratische Schnitte und Charakterkohomologie](R10/hodge_r10_quadratische_aufloesung.md) |
| [R11](R11/) | [Quadratische Schnitte, Defekt und Perioden](R11/hodge_r11_forschungsbericht.md) |
| [R12](R12/) | [90 weitere Richtungen aus vollständigen Durchschnitten](R12/hodge_r12_forschungsbericht.md) |
| [R13](R13/) | [Konstruktion der 1.170 reinen Richtungen](R13/hodge_r13_forschungsbericht.md) |
| [R14](R14/) | [Motivische Reduktion und Jets für die Dwork-Familie](R14/hodge_r14_forschungsbericht.md) |
| [R15](R15/) | [Normschranken und Galoiszählung](R15/hodge_r15_forschungsbericht.md) |
| [R16](R16/) | [Periodenkurve und Ebenenausschluss](R16/hodge_r16_forschungsbericht.md) |
| [R17](R17/) | [Rationale Periodenpunkte und spezielle Flächenschnitte](R17/hodge_r17_forschungsbericht.md) |
| [R18](R18/) | [Barnes-Formeln, Betti-Kandidaten und Geometrie](R18/hodge_r18_forschungsbericht.md) |
| [R19](R19/) | [Infinitesimale und quadratische Bedingungen](R19/hodge_r19_forschungsbericht.md) |
| [R19 M](R19_M/) | [Barnes-Argument für einen Hodgepunkt und offene Algebraizität](R19_M/hodge_r19_manuell_forschungsbericht.md) |

## Träger und Quotienten

| Ordner | Bericht |
| --- | --- |
| [R20A](R20A/) | [Chow-theoretische Träger](R20A/hodge_r20a_forschungsbericht.md) |
| [R21A](R21A/) | [Projektionssätze und Diskriminantenmodell](R21A/hodge_r21_forschungsbericht.md) |
| [R22A](R22A/) | [Nodale Träger und van-Geemen-Spuren](R22A/hodge_r22_forschungsbericht.md) |
| [R23A](R23A/) | [Linien und Wiman-Jacobians](R23A/hodge_r23_forschungsbericht.md) |
| [R24A](R24A/) | [Koniken in Ebenen durch Randgeraden](R24A/hodge_r24_forschungsbericht.md) |

## Koniken und Rangbedingungen

| Ordner | Bericht |
| --- | --- |
| [R25A](R25A/) | [Lokale Verzweigung bei Walchers Koniken](R25A/hodge_r25_forschungsbericht.md) |
| [R26A](R26A/) | [Randbewertungen und Galois-Spuren](R26A/hodge_r26_forschungsbericht.md) |
| [R27A](R27A/) | [Irreduzibilität und Fasergrad](R27A/hodge_r27_forschungsbericht.md) |
| [R28A](R28A/) | [Resultanten und Scheinäste](R28A/hodge_r28_forschungsbericht.md) |
| [R29](R29/) | [Singulärer Rekonstruktionsast](R29/hodge_r29_forschungsbericht.md) |
| [R30](R30/) | [Konstante Projektionen und offene Karte](R30/hodge_r30_forschungsbericht.md) |
| [R31](R31/) | [Rand der Koniken mit Permutationssymmetrie](R31/hodge_r31_forschungsbericht.md) |
| [R31A](R31A/) | [Alternative Rechnung am Rand der Walcher-Karte](R31A/hodge_r31_forschungsbericht.md) |
| [R32](R32/) | [Lokale Deformation und monomiale Symmetrien](R32/hodge_r32_forschungsbericht.md) |
| [R33A](R33A/) | [Rangabfall bei vier Trägern](R33A/hodge_r33_forschungsbericht.md) |
| [R34](R34/) | [Rangabfall und Formenstabilisatoren](R34/hodge_r34_forschungsbericht.md) |
| [R35](R35/) | [Irreduzibilität der Residualkubik](R35/hodge_r35_forschungsbericht.md) |
| [R36](R36/) | [Ausschluss der Fünfparameterfamilie](R36/hodge_r36_forschungsbericht.md) |
| [R37](R37/) | [Sekantenlemma im Sechsparameteransatz](R37/hodge_r37_forschungsbericht.md) |
| [R37 Final](R37_Final/) | [Partielle Involution und 30 Nichtnullbedingungen](R37_Final/hodge_r37_abschlussbericht.md) |
| [R38](R38/) | [Wronskian und Abdeckung durch eine Standardkarte](R38/hodge_r38_forschungsbericht.md) |
| [R39](R39/) | [Ausschluss von drei gleichen gemischten Koeffizienten](R39/hodge_r39_forschungsbericht.md) |
| [R40](R40/) | [Ausschluss von zwei Paaren](R40/hodge_r40_forschungsbericht.md) |
| [R41](R41/) | [Vierjet-Bedingungen und Gegenbeispiel zur Hinlänglichkeit](R41/hodge_r41_forschungsbericht.md) |
