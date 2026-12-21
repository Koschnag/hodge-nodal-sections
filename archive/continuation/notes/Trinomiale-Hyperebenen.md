# Drei Koordinaten · Die Diskriminante der Hyperplanenschnitte

6. Dezember 2026. **Der Schnitt der Dwork-Sextik \(X_{10}\) mit \(x_0+x_1+x_2=0\) ist eine glatte Dreifaltigkeit.** Jede darin enthaltene Fläche hat in \(H^4(X_{10},\mathbf Q)\) eine Klasse in \(\mathbf Qh^2\). Allgemeiner lässt sich für ein beliebiges \(L(x_0,x_1,x_2)=0\) die Menge der singulären Schnitte durch vier konkrete ebene Sextiken beschreiben. Dies führt die Suche nach dem Ausschluss der Schnitte mit zwei Koordinaten fort.

## Elimination und Rand

Schreibe \(x=(a,b,c)=(x_0,x_1,x_2)\), \(y=(d,e,f)=(x_3,x_4,x_5)\), \(B=abc\), \(w=def\), \(S=a^6+b^6+c^6\). Die drei freien Ableitungen an einem singulären Punkt des Hyperplanenschnitts ergeben \(6y_i^6=10Bw\).

Falls \(Bw\ne0\), folgt durch Multiplizieren der drei Gleichungen \(w^6=(5/3)^3 B^3w^3\). Somit
\[
 w=(5/3)\zeta B,\qquad y_i^6=(25/9)\zeta B^2,\qquad \zeta^3=1.
\]
Nach Einsetzen in die Sextik ist \(C_\zeta(x)=S-(25/3)\zeta B^2=0\). Bei diesen Lösungen stimmen die drei ersten Ableitungen der ursprünglichen Sextik mit denen von \(C_\zeta\) überein, denn \(10w\partial B=(50/3)\zeta B\partial B\). Die restliche Singularitätsbedingung ist also Tangenz der Geraden \(L=0\) an \(C_\zeta=0\).

Umgekehrt heben sich aus einem Torus-Berührpunkt die vorgeschriebenen sechsten Potenzen zu drei Koordinaten mit genau dem verlangten Produkt. Die sechste Potenz des vorgeschriebenen Produkts ist das Produkt der drei vorgeschriebenen sechsten Potenzen. Nach Fixieren eines Vertreters für \(x\) sind zwei Phasen frei, die dritte folgt aus dem Produkt. Das gibt 36 Hebungen. Falls \(Bw=0\), geben die freien Ableitungen \(d=e=f=0\). Dann bleibt genau Tangenz an die Fermatkurve \(C_{\rm F}:S=0\). An einem Punkt \(B=0\) stimmen die Werte und Gradienten von \(C_\zeta\) und \(C_{\rm F}\) überein.

Die vier Kurven sind glatt. Bei \(S-\lambda B^2\) kann eine Torus-Singularität nur für \(\lambda^3=27\) auftreten, wie das Produkt der drei Ableitungsgleichungen zeigt. Für \(\lambda=(25/3)\zeta\) ist dies ausgeschlossen. Am Rand bleibt eine nichtverschwindende Ableitung eines reinen Potenzterms. Damit ist die Diskriminante **als Punktmenge** in der dualen projektiven Ebene genau die Vereinigung der vier dualen Kurven \(C_{\rm F}^\vee\) und \(C_\zeta^\vee\). Die Aussage betrifft keine Schemamultiplizitäten.

## Exakter Test der Geraden \(a+b+c=0\)

Setze \(a=t,\ b=1,\ c=-t-1\). Für die Fermatkurve erhält man \(S(t)=t^6+1+(t+1)^6\) und \(\gcd(S,S')=1\). Für die drei weiteren Kurven setze \(F(t,z)=3S(t)-25z t^2(t+1)^2\). Das Resultant von \(F\) und \(\partial_tF\) hat bis auf einen von null verschiedenen rationalen Faktor die Form
\[
 (25z-9)^4(50z-99)^3 .
\]
Es ist teilerfremd zu \(z^3-1\). Den Punkt im Unendlichen decken die nichtverschwindenden Leitkoeffizienten 2 bzw. 6 ab. Die Gerade trifft alle vier Kurven transversal. Nach dem vorigen Abschnitt ist der Hyperplanenschnitt glatt. Schwacher Lefschetz und Vorschieben der Divisorenklassen liefern die Behauptung über die Flächen.

Mit PARI/GP 2.17.2 ausgeführte Rechnung:

~~~gp
S=x^6+1+(x+1)^6; B=x*(x+1);
F=3*S-25*z*B^2; R=polresultant(F,deriv(F,x),x);
print([poldegree(S),gcd(S,deriv(S,x))]);
print(factor(R));
print([subst(R,z,1),lift(Mod(R,z^2+z+1)),gcd(R,z^3-1)]);
~~~

Die letzte Ausgabe ist \([79939818749952,\ 20057406786000000z-595676703570048,\ 1]\).

Der nächste geometrische Ansatzpunkt sind die tatsächlich tangentialen Geraden, insbesondere gemeinsame Tangenten und Tangenten mit mehreren Berührpunkten. Noch offen ist, ob eine darauf getragene Fläche den im Projekt hergeleiteten positiven signierten Selbstschnitt besitzt. Schnittkriterium
