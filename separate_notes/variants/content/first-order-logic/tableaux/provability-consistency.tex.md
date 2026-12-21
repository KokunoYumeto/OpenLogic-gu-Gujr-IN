# content/first-order-logic/tableaux/provability-consistency.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 7fccf26d181eba6e1ecbd1bac955196b49e7844382b8b53c322130f148e7807a.

## Keep n at the end of the first list, and m in the display. · line 26

~~~tex
  =\{!C_1, \dots, !C_m\} \subseteq \Gamma$ છે કે
~~~

## Keep the extra instruction to rename eigenconstants outside this proof. · line 33

~~~tex
  માટે બંધ !!{tableau}s છે. \iftag{FOL}{કોઈપણ !!{tableau} જોડતાં પહેલાં, તેમાં આઇગનચલ તરીકે વપરાયેલા
અચળોનાં નામ એકરૂપ રીતે એવા નવા અચળોથી બદલો જે સંયુક્ત ધારણાઓમાં અને કટના
સૂત્રમાં આવતા ન હોય. મૂળ ધારણાઓમાં આમાંથી કોઈ આઇગનચલ-અચળ નથી, તેથી તે
યથાવત્ રહે છે; નિયમોના બધા ઉપયોગો અને શાખાઓનું બંધ થવું જળવાય છે.}{}
~~~

## Keep the extra instruction to rename eigenconstants outside this proof.

~~~tex
\iftag{FOL}{કોઈપણ !!{tableau} જોડતાં પહેલાં, તેમાં આઇગનચલ તરીકે વપરાયેલા
અચળોનાં નામ એકરૂપ રીતે એવા નવા અચળોથી બદલો જે સંયુક્ત ધારણાઓમાં અને કટના
સૂત્રમાં આવતા ન હોય. મૂળ ધારણાઓમાં આમાંથી કોઈ આઇગનચલ-અચળ નથી, તેથી તે
યથાવત્ રહે છે; નિયમોના બધા ઉપયોગો અને શાખાઓનું બંધ થવું જળવાય છે.}{}

~~~

## Restore the proof of the converse by removing the first assumption and the results of applying the negation rule to it, then considering how each branch closed. Keep the alternative cut proof separately. · line 64

~~~tex
બીજી બાજુ, ધારો કે પછીના ગણ માટે બંધ !!{tableau} છે. પહેલા ગણની
ધારણાઓથી શરૂ કરો અને $\lnot !A$ પર \Cut{} લગાડો.
$\sFmla{\True}{\lnot !A}$ ધરાવતી શાખામાં આપેલા બંધ !!{tableau}ની બધી
ધારણાઓ ઉપલબ્ધ છે; તેનાં બધાં !!{signed formula}s અને નિયમોના ઉપયોગો
જાળવીને તેની ધારણાઓની નીચેનો ભાગ જોડો. દરેક પરિણામી શાખા બંધ થાય છે.
$\sFmla{\False}{\lnot !A}$ ધરાવતી શાખામાં $\TRule{\False}{\lnot}$
લગાડીને $\sFmla{\True}{!A}$ મેળવો. આ શાખા આરંભિક ધારણા
$\sFmla{\False}{!A}$ સામે બંધ થાય છે. તેથી પહેલા ગણ માટે પણ બંધ
!!{tableau} છે.
~~~

## Use the assumption, the argument of the rule, and n+1 as printed. Preserve the earlier alternative separately. · line 92

~~~tex
  \sFmla{\True}{\lnot !A}થી બદલો અને \sFmla{\True}{\lnot !A}ને
~~~

## Use the assumption, the argument of the rule, and n+1 as printed. Preserve the earlier alternative separately. · line 95

~~~tex
  પંક્તિ~$n+2$ના આધારે સમર્થિત છે. તેથી જૂનો !!{tableau} બંધ હોય તો
~~~

## Follow the right side of the combined tableau through the original case split and final statement on inherited signed formulas. There is no second cut here. · line 132

~~~tex
  જમણી બાજુએ, જ્યાં $\sFmla{\False}{!A}$ ઉપલબ્ધ છે, $\lnot !A$ પર
  \Cut{} લગાડો. તેની $\sFmla{\True}{\lnot !A}$ ધરાવતી શાખામાં બીજા
  !!{tableau}ની બધી ધારણાઓ ઉપલબ્ધ છે. તેનાં બધાં !!{signed formula}s અને
  નિયમોના ઉપયોગો જાળવીને તેની ધારણાઓની નીચેનો ભાગ જોડો; દરેક પરિણામી
  શાખા બંધ થાય છે. $\sFmla{\False}{\lnot !A}$ ધરાવતી શાખામાં
  $\TRule{\False}{\lnot}$ લગાડીને $\sFmla{\True}{!A}$ મેળવો, જે
  $\sFmla{\False}{!A}$ સામે બંધ થાય છે. તેથી મૂળ \Cut{}ની બંને બાજુઓ
  બંધ થાય છે, જે દર્શાવે છે કે $\Gamma$ અસુસંગત છે.
~~~
