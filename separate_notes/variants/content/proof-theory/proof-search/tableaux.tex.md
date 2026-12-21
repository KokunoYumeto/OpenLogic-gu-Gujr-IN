# content/proof-theory/proof-search/tableaux.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 dd56c5cfd49b882054ad2561193f7ee83c154bec4a382023f0b71f3ffe4e419c.

## Start at the authors’ comparison of tableaux and sequent calculi · line 13

~~~tex
અહીં પણ પ્રકરણની સમાનતા વિનાની ભાષાની મર્યાદા
લાગુ છે. શરૂઆતનાં મુક્ત ચલોને જુદા નવા પ્રાચલોથી
બદલીએ અને $\ltrue$, $\liff$ના ઉપર જણાવેલા
વિસ્તરણો કરીએ.


~~~

## Restore the first unchecked formula and the checkmark test on all relevant branches · line 144

~~~tex
દરેક ખુલ્લા પાન માટે આ કરો: જો તે શાખા પર હજી વિસ્તર્યું ન હોય એવું,
$\sFmla{\True}{\lforall}$ કે $\sFmla{\False}{\lexists}$ સિવાયના સ્વરૂપનું
બિનઆણ્વિક ચિહ્નિત સૂત્ર હોય, તો સૌથી ઉપરનું પસંદ કરીને તેનો શાખા-વિસ્તાર નિયમ
લાગુ કરો. તે શાખા પર થયેલું વિસ્તરણ નોંધો. એવું સૂત્ર ન હોય, તો આ પગલું
છોડીને નીચેના ફરી વાપરી શકાય એવા પરિમાણકો તરફ જાઓ. ચિહ્નિત આવૃત્તિની નીચેની
દરેક ખુલ્લી શાખા પર નિયમ લાગુ થઈ જાય પછી તે આવૃત્તિ પર ખરાની નિશાની કરો. (ઉપરનું ઉદાહરણ આ અલ્ગોરિધમથી
બનાવ્યું છે.)
~~~

## Keep the stated scope of the parenthesis · line 162

~~~tex
બિનઆણ્વિક !!{formula} હોય તો તેના પર કામ કર્યા પછી). વાપરવાનું પદ
~~~

## Keep the added instructions on later terms and saturated branches separate · line 170

~~~tex
આવું પદ હમણાં ન હોય, તો તે સૂત્ર માટે આ પગલું
છોડી દો; પાછળના તબક્કે નવા અચળો કે પદ-કિસ્સા ઉપલબ્ધ થાય ત્યારે
ફરી તપાસો. કોઈ પાન પર કોઈ નિયમ વધુ લાગુ ન પડે
અને તે બંધ ન હોય, તો તે સંતૃપ્ત ખુલ્લી શાખા છે.

~~~

## Name the two signed forms explicitly as in the original · line 177

~~~tex
જેના બધા અન્ય બિનઆણ્વિક !!{formula}s પર ખરાની
નિશાની છે અને ફરી વાપરવાના પરિમાણક-સૂત્રોના
બધા ઉપલબ્ધ પદ-કિસ્સા હાજર છે, અથવા શોધ અનંત પણ સીમિત-શાખાવાળું
~~~

## Give the labeling procedure, principal formula, premises and duplicate removal from the original in place of a separate proof via contraction · line 191

~~~tex
આ સાબિતી-શોધથી બનેલાં બંધ કોષ્ટક-વૃક્ષોને \Log{G3c}ની સાબિતીઓમાં ફેરવવા,
શાખામાં ભેગાં થયેલાં સૂત્રોને સિક્વન્ટના સંદર્ભોમાં રાખો: સત્ય-ચિહ્નિત સૂત્રો
ડાબે અને અસત્ય-ચિહ્નિત સૂત્રો જમણે જાય છે. એક વિસ્તરણથી બનતાં ક્રમશઃ શિરોબિંદુઓને
એક ખંડ માનો. વિસ્તરેલું મુખ્ય સૂત્ર સંદર્ભમાં રાખો, કારણ કે પછી શાખા બંધ કરતી
વખતે હજી તેનો ઉલ્લેખ થઈ શકે છે.

બંધ શાખાઓથી ઉપર તરફ કામ કરો. $\sFmla{\True}{\lfalse}$થી બંધ શાખા ડાબું
અસત્ય-સ્વયંસિદ્ધિ આપે છે. વિરુદ્ધ ચિહ્નોવાળી જોડી
$!A,\Pi\Sequent\Lambda,!A$ આપે છે: $!A$ આણ્વિક હોય તો તે તાદાત્મ્ય-સ્વયંસિદ્ધિ
છે; અન્યથા \olref[seq][ex]{prop:G3c-axioms}ની સામાન્યકૃત તાદાત્મ્યની સાબિતી
વાપરો. દરેક વિસ્તરણ-ખંડ માટે શાખાનો સંદર્ભ જાળવીને સંબંધિત \LeftR{\star}
અથવા \RightR{\star} નિયમ વાપરો. મુખ્ય સૂત્ર જાળવવાથી નિષ્કર્ષમાં વધારાની નકલ
આવે, તો સ્વીકાર્ય સંકોચનથી તે દૂર કરો. સર્વ-ડાબો અને અસ્તિત્વ-જમણો નિયમ પહેલેથી
તેમનાં મુખ્ય સૂત્રો રાખે છે. આમ શરૂઆતના સિક્વન્ટની સાબિતી મળે છે.
ઉપરના ઉદાહરણમાં એ જ નિયમ-ઢાંચો નીચેની સાબિતી આપે છે; પ્રરૂપનાં સૂત્રો આણ્વિક
ન હોય ત્યારે તેના ચાર સૌથી ઉપરના સિક્વન્ટો સામાન્યકૃત તાદાત્મ્ય વાપરે છે:
~~~

## Use the four original axiom leaves in the printed derivation · line 207

~~~tex
\begin{maxwidth}
$
\AxiomC{}
\Deduce$!A \fCenter !A, !B$
\RightLabel{\RightR{\lor}}
\UnaryInf$!A \fCenter !A \lor !B$
\AxiomC{}
\Deduce$!A \fCenter !A, !C$
\RightLabel{\RightR{\lor}}
\UnaryInf$!A \fCenter !A \lor !C$
\RightLabel{\RightR{\land}}
\BinaryInf$!A \fCenter (!A \lor !B) \land (!A \lor !C)$
\AxiomC{}
\Deduce$!B, !C \fCenter !A, !B$
\RightLabel{\RightR{\lor}}
\UnaryInf$!B, !C \fCenter !A \lor !B$
\RightLabel{\LeftR{\land}}
\UnaryInf$!B \land !C \fCenter !A \lor !B$
\AxiomC{}
\Deduce$!B, !C \fCenter !A, !C$
\RightLabel{\RightR{\lor}}
\UnaryInf$!B, !C \fCenter !A \lor !C$
\RightLabel{\LeftR{\land}}
\UnaryInf$!B \land !C \fCenter !A \lor !C$
\RightLabel{\RightR{\land}}
\BinaryInf$!B \land !C \fCenter (!A \lor !B) \land
(!A \lor !C)$
\RightLabel{\LeftR{\lor}}
\BinaryInf$!A \lor (!B \land !C) \fCenter (!A \lor !B) \land
(!A \lor !C)$
\DisplayProof$
\end{maxwidth}
~~~
