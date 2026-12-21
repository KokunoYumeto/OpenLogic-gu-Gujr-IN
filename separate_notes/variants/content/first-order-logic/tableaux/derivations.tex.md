# content/first-order-logic/tableaux/derivations.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 c6c1f75f7393647f9a6dc46aea4583ca4078b4dfc217e04ebeb748853cb3b812.

## Define the finite tree by the two stated requirements. The extra construction by completed steps and cases for cut and identity are separate. · line 25

~~~tex
આ ધારણાઓની અરિક્ત શાખાથી પસંદ કરેલી શાખાઓ પર નિયમોના સાન્ત સંખ્યામાં
સંપૂર્ણ ઉપયોગો કરીને મળતું સાન્ત વૃક્ષ છે. શાખા પાડતો નિયમ બંને પરિણામી
શાખાઓ ઉમેરે છે; શાખા ન પાડતો નિયમ તેનાં બધાં ફલિતવાક્યો ઉમેરે છે.
ખાસ કરીને, નીચેની શરતો સંતોષાય છે:
\begin{enumerate}
\item વૃક્ષનાં સૌથી ઉપરનાં $n$ !!{signed formula}s એકબીજાની નીચે
  $\sFmla{S_i}{!A_i}$ છે.
\item વૃક્ષમાં જે દરેક !!{signed formula} ધારણાઓમાંથી એક નથી, તે તેની
  ઉપરની શાખામાંનાં જરૂરી !!{signed formula}s વાપરીને અનુમાન-નિયમના યોગ્ય
  ઉપયોગથી મળે છે (\Cut{}\iftag{FOL}{ અથવા તાદાત્મ્યના સ્વવાચકતા-નિયમ માટે
  એક પણ નહિ, અને તાદાત્મ્યના પ્રતિસ્થાપન-નિયમ માટે બે}{ માટે એક પણ નહિ}).
~~~

## Keep the two opposite signs as the closure criterion. No extra cases for truth constants. · line 38

~~~tex
$\sFmla{\True}{!A}$ અને~$\sFmla{\False}{!A}$ બંને હોય\iftag{prvTrue}{, અથવા
$\sFmla{\False}{\ltrue}$ હોય}{}\iftag{prvFalse}{, અથવા
$\sFmla{\True}{\lfalse}$ હોય}{}; અન્યથા તે
~~~

## Keep the example about every set of assumptions and the necessary condition using a pair, without added restrictions on size. · line 48

~~~tex
  ધારણાઓનો દરેક સાન્ત અરિક્ત ગણ પોતે જ !!a{tableau} છે, પરંતુ સામાન્ય રીતે
  તે બંધ નહીં હોય. (તે ત્યારે અને ત્યારે જ બંધ છે જ્યારે ધારણાઓમાં ઉપર
  દર્શાવેલી બંધ થવાની સ્થિતિઓમાંથી કોઈ એક પહેલેથી હોય.)
~~~

## The rule acts on a signed formula. The authors then refer to an occurrence of A. · line 54

~~~tex
  પહેલો ટેબ્લો ખુલ્લો હોય કે બંધ. જે~$\sFmla{S}{!A}$ના આવર્તનને નિયમ લાગુ કરીએ તે
~~~

## Keep the observation that the rule applies to only one of the additional signed formulas. The diagram itself is unchanged. · line 82

~~~tex
  !!{tableau}માં વધારાનાં !!{signed formula}s છે, અને
  $\sFmla{\True}{\lnot !A}$ને $\TRule{\True}{\lnot}$ નિયમ લાગુ કરી શકાય છે. તેનાથી નીચેનો બંધ !!{tableau} મળે છે:
~~~
