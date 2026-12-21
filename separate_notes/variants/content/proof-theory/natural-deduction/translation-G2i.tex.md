# content/proof-theory/natural-deduction/translation-G2i.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b6e34cffb00b6ff98f42887a1962d9e1c36e1422cf5c3e92e95a7c1362b81625.

## Start with the authors’ antecedents comparison. Keep the introductory G2i restrictions and additional left-disjunction rule separately · line 13

~~~tex
અહીં \Log{G2i} એ \Log{G2c}નું અંતઃપ્રજ્ઞાવાદી રૂપ છે: બધા સિક્વન્ટોની
જમણી બાજુ વધુમાં વધુ એક સૂત્ર હોય છે. વળી તેનો \LeftR{\lor} નિયમ સમાન
ઉત્તરાંગ ધરાવતા આ નિયમથી બદલો
\[
\Axiom$!A,\Gamma_1 \fCenter \Delta$
\Axiom$!B,\Gamma_2 \fCenter \Delta$
\RightLabel{\LeftR{\lor}}
\BinaryInf$!A\lor !B,\Gamma_1,\Gamma_2 \fCenter \Delta$
\DisplayProof
\]
જ્યાં $\Delta$ ખાલી અથવા એકલ છે. બીજા બધા સ્વયંસિદ્ધો અને નિયમો
\Log{G2c}ના છે, એ જ ઉત્તરાંગ-પ્રતિબંધને આધીન.


~~~

## Keep the printed right weakening label below the left weakening item · line 143

~~~tex
    \[
    \AxiomC{}
    \RightLabel{$\pi_1$}
    \Deduce$\Gamma \fCenter \Delta$
    \RightLabel{\LeftR{\Weakening}}
    \UnaryInf$!A, \Gamma \fCenter \Delta$
    \DisplayProof
    \]
~~~

## Copy the original conclusion without adding a context to the implication-elimination tree · line 286

~~~tex
    \[
    \Axiom$x: !A \lif !B \fCenter !A \lif !B$
    \AxiomC{}
    \RightLabel{$\delta_1$}
    \Deduce$\Gamma_1' \fCenter !A$
    \RightLabel{\Elim{\lif}}
    \BinaryInf$x: !A \lif !B, \Gamma_1' \fCenter !B$
    \DisplayProof
    \]
~~~

## Keep the printed singleton alternative without the additional identification · line 57

~~~tex
$\Delta = \{!A\}$ હોય અને $!C \ident !A$,
~~~

## Preserve G2ci in the proof · line 64

~~~tex
  એ~\Log{G2i}+\Cut{}માં
~~~

## Preserve N2c in the induction discussion · line 96

~~~tex
  \Log{N2i}માં એ
~~~

## Use all four printed references to pi sub 1 in the contraction discussion · line 190

~~~tex
    તો મળેલી~$\delta$માંના
    ચિહ્નિત
    !!{formula}s~$y:!A$
    ને~$x:!A$થી બદલો.
    $\delta$ના અંતિમ સિક્વન્ટના
    સંદર્ભમાં~$x$
    આવતો હોવાથી
    $\delta$માં કોઈ
    અનુમાન~$x:!B$
    સ્વરૂપનું
    !!a{formula} નિવૃત્ત
    કરતું નથી એમ
    ધારી શકીએ;
    એટલે~$\delta$ના
    કોઈ સિક્વન્ટના
    ડાબે આવેલું~$x:!B$
~~~

## Translate the stated order of extension by implication introduction · line 230

~~~tex
    $\delta_1$ પછી
    \Intro{\lif}
    લગાવી મળતી
    સાબિતીને~$\delta$
    લઈ શકાય.
~~~

## Restore pi sub 1 in the relabelling step · line 261

~~~tex
    નહિતર~$\delta_1$માંનાં
~~~

## Keep the printed replacement and remove added instructions on contexts and names · line 295

~~~tex
    અને જોડાણની વ્યાખ્યા મુજબ~$\delta_2$ના દરેક અસર પામેલા સંદર્ભમાં
    $x:!B$ને $x:!A \lif !B,\Gamma_1'$થી બદલો. જોડાણ પહેલાં~$\delta_2$ના
    સ્વનિર્ધારક ચલોનું નામબદલો જેથી તેઓ ઉમેરેલી ખુલ્લી ધારણાઓમાં ન આવે.
    ઉમેરાતી નકલોનાં આંતરિક નિવૃત્ત ચિહ્નો અને સ્વનિર્ધારક ચલો નવા કરો,
    પણ તેમના ખુલ્લા ધારણા-ચિહ્નો જાળવો.
~~~

## Keep the original second A in the induction step · line 323

~~~tex
    અને~$\Gamma_2' \Sequent !B$ની
~~~

## Restore pi sub 2 in the analogous conjunction argument · line 326

~~~tex
    $\delta_2$માંનાં
    બધા સૂત્રો તથા
    નિવૃત્તિ-ચિહ્નો ફરી
~~~

## Stop at the end of the authors’ enumeration · line 431

~~~tex

  બાકીના જમણા તાર્કિક નિયમો સંબંધિત પરિચય-નિયમોથી રૂપાંતરિત થાય છે.
  દરેક બાકીના ડાબા નિયમ માટે તેના મુખ્ય સૂત્રની નવી ધારણામાંથી સંબંધિત
  નિવારણ વડે આગમનનાં પરિણામો જોડો: વપરાયેલી સક્રિય ધારણા પર જોડાણ કરો,
  અને ધારણા ન વપરાય તો સાબિતી યથાવત્ રાખો. નિવૃત્તિમાં કોઈ ધારણા ખરેખર નિવૃત્ત ન પણ થાય.
  નાના રૂપાંતરિત સંદર્ભો માટે મૂળ સ્વનિર્ધારક-ચલની શરતો જળવાય છે.
  દરેક જોડાણ પહેલાં આંતરિક સ્વનિર્ધારક ચલોને ઉમેરેલી ધારણાઓથી અલગ નવા
  નામ આપો અને દર્શાવેલી ચિહ્ન-પરિપાટી વાપરો.

~~~
