# content/proof-theory/cut-elimination/ce-topmost.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 03740d277ec90af149c1f8d51651a3a4b653177ab207f90e199de2e2d829c512.

## Follow the actual displayed tree, including the comma following Gamma · line 222

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1'$}
\Deduce$\Gamma, \Pi \fCenter \Delta', !D, \Lambda, !A$
\AxiomC{}
\RightLabel{$\pi_3'$}
\Deduce$!A, \Gamma, \Pi \fCenter \Delta', !D, \Lambda$
\RightLabel{\CutCS}
\BinaryInf$\Gamma, \Pi \fCenter \Delta', !D, \Lambda$
\RightLabel{$R$}
\UnaryInf$\Gamma \fCenter \Delta', !D, !D$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the conclusion with Gamma prime · line 337

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1$}
\Deduce$\lexists[x][!B(x)], \Gamma' \fCenter \Delta, !A$
\AxiomC{}
\RightLabel{$\pi_3$}
\Deduce$!A, !B(c), \Gamma' \fCenter \Delta$
\RightLabel{$\LeftR{\lexists}$}
\UnaryInf$!A, \lexists[x][!B(x)], \Gamma' \fCenter \Delta$
\RightSubproofLabel{$\pi_2$}
\RightLabel{\CutCS}
\BinaryInf$\lexists[x][!B(x)], \Gamma' \fCenter \Delta$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the unprimed Delta in the premise · line 413

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1''$}
\Deduce$\Gamma \fCenter \Delta', !B \land !C, !C, !A$
\AxiomC{}
\RightLabel{$\pi_4'$}
\Deduce$!A, \Gamma \fCenter \Delta', !B \land !C, !C$
\RightLabel{\CutCS}
\BinaryInf$\Gamma \fCenter \Delta', !B \land !C, !C$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the unprimed Delta in the conclusion · line 444

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_5$}
\Deduce$\Gamma \fCenter \Delta', !B \land !C, !B$
\AxiomC{}
\RightLabel{$\pi_6$}
\Deduce$\Gamma \fCenter \Delta', !B \land !C, !C$
\RightLabel{\RightR{\land}}
\BinaryInf$\Gamma \fCenter \Delta', !B \land !C, !B \land !C$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the original second premise of the cut · line 600

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1'$}
\Deduce$!B, \Gamma \fCenter \Delta, !C$
\AxiomC{}
\RightLabel{$\pi_2''[!B \Sequent {}]$}
\Deduce$!C, !B, \Gamma \fCenter \Delta$
\RightLabel{\CutCS}
\BinaryInf$!B, \Gamma \fCenter \Delta$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the original B in the last conclusion and original second premise · line 752

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_2'$}
\Deduce$\Gamma \fCenter \Delta, !B$
\AxiomC{}
\RightLabel{$\pi_1'$}
\Deduce$!B, \Gamma \fCenter \Delta, !C$
\AxiomC{}
\RightLabel{$\pi_2''[!B \Sequent {}]$}
\Deduce$!C, !B, \Gamma \fCenter \Delta$
\RightLabel{\CutCS}
\BinaryInf$!B, \Gamma \fCenter \Delta$
\RightSubproofLabel{$\pi_1''$}
\RightLabel{\CutCS}
\BinaryInf$\Gamma \fCenter \Delta$
\DisplayProof
\]
~~~

## Keep the stated C to D range and omit the extra description of the axiom variants · line 85

~~~tex
$\cheight{\pi} > 0$ના કિસ્સા C--Eમાં આવે છે.

કિસ્સા A અને Bનાં પહેલા સ્વરૂપો સ્વયંસિદ્ધોને પરમાણ્વીય ઓળખ-સ્વયંસિદ્ધો
માને છે; નીચે આપેલાં વૈકલ્પિક સ્વરૂપો અસત્યતાનાં સ્વયંસિદ્ધોને પણ આવરે છે.
~~~

## Use pi sub 2 again in the second case · line 151

~~~tex
બીજા કિસ્સામાં~$\pi_1$ એ
~~~

## Use the original account of the subformulas without adding a remark on substitutions · line 471

~~~tex
ઉચિત ઉપ-!!{formula}s અથવા તેના પરિમાણિત અંદરના સૂત્રનાં
પ્રતિસ્થાપન-દાખલાઓ પરના એક અથવા વધુ કટમાં ફેરવીએ છીએ;
આ બધાંની ઊંડાઈ નાની હોય છે. આ એ અનુમાનોના સક્રિય
~~~

## Match the source command at this occurrence · line 550

~~~tex
તેનો કટ-ક્રમ $< \cutrank{\pi}$ છે,
~~~

## Keep the reason stated in English without a substitution preparation step · line 683

~~~tex
સ્વચલ નથી. જો $x$,~$!B(x)$માં મુક્ત ન આવતું હોય, તો $t$ને નવું અચળ પસંદ કરો;
તેથી~$!B(t)$ બદલાતું નથી. $\pi_1'$ના~$t$માં આવતા સ્વચલોને નવા
અચળોથી નામબદલો, જેથી અંતિમ સિક્વન્ટ કે ઊંચાઈ બદલાય નહીં.
~~~

## Keep case D in the exercise on left universal · line 722

~~~tex
\olref{lem:cut-adm-G3c}ની સાબિતીના કિસ્સા~Cનો
એ ઉપકિસ્સો ચકાસો જેમાં~$!A$ એ~$\pi_1$ના
છેલ્લા અનુમાનમાં મુખ્ય નથી અને તે અનુમાનનો
અંત~$\LeftR{\lforall}$થી થાય છે.
~~~

## Keep the original comparison of cut heights for the indicated proof · line 772

~~~tex
પરંતુ આગમન-પૂર્વધારણાથી મળેલી ઉપસાબિતી
$\pi_1''$ની !!{height} વધી શકે છે. તેથી નીચેના કટની
કટ-ઊંચાઈ મૂળ~$\pi$ની કટ-ઊંચાઈ કરતાં ઓછી હોવી
જરૂરી નથી.
~~~
