# content/proof-theory/propositions-as-types/reduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e6444d5c48decc1da0ac4b19779ca3a9caae5fe25dab4d2ce1bccdfe584e5d4d.

## Keep the exact operands, indices and reduction arrow in the text · line 115

~~~tex
\begin{gather*}
  \dcase{\inj[!A_{3-i}]{i}{M}}{x_1}{N_1}{x_2}{N_2} \redone[\beta] \Subst{N_i}{M}{x_i}
\end{gather*}
~~~

## Keep the exact operands, indices and reduction arrow in the text · line 152

~~~tex
\begin{gather*}
  (\lambd[\typeof{x}{!A}][N]M)
  \redone[\beta] \Subst{N}{M}{x}
\end{gather*}
~~~

## Keep the order and bracing of the injection arguments · line 73

~~~tex
$\proj{i}{N}$, $\inj[!A]{i}{N}$,
~~~

## Give the source statement without adding a condition on the major premise · line 13

~~~tex
સ્વાભાવિક નિગમનની !!{derivation}sમાં !!{introduction} નિયમનું નિષ્કર્ષ
તરત અનુરૂપ !!{elimination} નિયમના મુખ્ય આધારવિધાન તરીકે વપરાય,
તો તે આડમાર્ગ છે જેને ``ઘટાડી'' શકાય છે.
~~~

## The original continues to disjunction, without two new paragraphs about relations · line 76

~~~tex
ઉમેરાય છે.

$\redone[\beta]$ એ ત્રણ મુખ્ય બીટા સંકોચનોનું સુસંગત સંવરણ દર્શાવે છે:
અમૂર્ત પદને લાગુ કરવું, જોડીનું પ્રક્ષેપણ અને દાખલના પદનું કિસ્સાવાર
વિશ્લેષણ. અસત્ય-રચક $\abort{!A}{N}$ને મૂળ સ્થાને બીટા સંકોચન નથી.

સાદો સંબંધ $\redone$ વિધાનતર્કીય \Log{N2i}નાં સાબિતી-રૂપાંતરોમાંથી મળતો
મોટો સંબંધ દર્શાવશે, જેમાં ક્રમચય અને અસત્યતા-રૂપાંતરો પણ છે. તેથી દરેક
બીટા પગલું $\redone$નું પગલું છે, પણ તેનું વિપરીત જરૂરી નથી. બધાં
પ્રતિસ્થાપનો અને રૂપાંતરો ગ્રહણમુક્ત છે; જરૂર મુજબ બદ્ધ ચલોના નામ બદલાય છે.
~~~

## Restore delta as the name of the proof · line 203

~~~tex
આખી વિકલ્પ-પરિચયની સાબિતી, $\delta_1$ અને $\delta_2$નાં
~~~

## Keep the added discussion of elimination contexts and two new equations separate · line 213

~~~tex
વિકલ્પ-લોપના આ ક્રમપરિવર્તનને સામાન્ય રીતે
નિરાકરણ-આવરણ~$E[-]$ વડે લખી શકાય. તે
$[-]Q$, $\proj{i}{[-]}$,
$\dcase{[-]}{u}{P}{v}{Q}$ અથવા $\abort{!B}{[-]}$
સ્વરૂપનું એક આવરણ છે, અને બધાં પદો યોગ્ય
પ્રકારિત હોવાં જોઈએ. શાખાના બદ્ધ ચલોને
આવરણના મુક્ત ચલોથી જુદાં રાખીને
\[
E[\dcase{M}{x}{N}{y}{P}]\redone
\dcase{M}{x}{E[N]}{y}{E[P]}.
\]
અસત્યમાંથી મેળવેલા પદ પર બીજું નિરાકરણ આવે,
તો એ જ અસત્યના આધારથી સીધું અંતિમ પરિણામ લઈએ:
\[
E[\abort{!A}{M}]\redone\abort{!B}{M},
\]
જ્યાં આવરણનું પરિણામ~$!B$ પ્રકારનું છે.


~~~

## Retain the authors’ stated relation · line 235

~~~tex
જણાવેલો દરેક પદ-રૂપાંતર સંબંધ ઉપપદોને બદલવા હેઠળ બંધ છે. $N$ એ~$M$નું ઉપપદ હોય
~~~

## Retain the repeated M_2 · line 240

~~~tex
$M = M_1 \redone M_2 \redone M_3 \redone \dots \redone M_k = M'$
~~~

## Restore the source definitions without the extra distinction · line 245

~~~tex
શૂન્ય કે વધુ બીટા પગલાં માટે $\red[\beta]$ લખીએ. કોઈ $\redone[\beta]$
પગલું લાગુ ન પડે તો પદ \emph{બીટા-સામાન્ય} છે. કોઈ સંપૂર્ણ
સાબિતી-રૂપાંતર લાગુ ન પડે તો સાબિતી, અથવા તેનું અનુરૂપ પદ,
\emph{સંપૂર્ણ સામાન્ય} છે; પદો માટે તેનો અર્થ કોઈ $\redone$ પગલું નથી.
ક્રમચય કે અસત્યતા-રૂપાંતરો હોય ત્યારે આ બંને અર્થો જુદા પડે છે.
~~~
