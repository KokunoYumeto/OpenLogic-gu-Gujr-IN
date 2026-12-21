# content/proof-theory/normalization/reductions.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 830b462db46c722d05f47f80251443dc699ceff6b2fa5e224a9d6d36a8bde0a3.

## Keep the introduction inference in the opening statement · line 22

~~~tex
અનુમાન અથવા~\FalseInt{}નું નિષ્કર્ષ
~~~

## Retain the original transition to the normalization proof · line 26

~~~tex
છે. પહેલાં પરિચયનો કિસ્સો લઈએ. સામાન્યીકરણની
~~~

## Translate substitution and the unchanged assumptions in the authors’ terms, without added renaming conventions · line 87

~~~tex
$\Subst{\delta_2}{\delta_3}{!B^x}$ એટલે~$\delta_2$માં દર્શાવેલો પરિચય
નિવૃત્ત કરે તે દરેક ખુલ્લી ધારણા~$!B^x$ને આખી !!{proof}~$\delta_3$થી
બદલતાં મળતી !!{proof}. પહેલાં સ્વીકારતી સાબિતીના નિવૃત્ત ધારણા-ચિહ્નોનું
નામબદલો જેથી~$\delta_3$ના ખુલ્લા ચિહ્નો પકડાઈ ન જાય; તેના સ્વનિર્ધારક
ચલોને પણ એ ખુલ્લી ધારણાઓથી અલગ નવા નામ આપો. ઉમેરેલી નકલોમાં આંતરિક બદ્ધ
ચિહ્નો અને સ્વનિર્ધારક ચલો સ્વતંત્ર રીતે નવા કરો, પણ ખુલ્લા ધારણા-ચિહ્નો
જાળવો. નવી !!{proof}નું નિષ્કર્ષ~$\delta_1$ જેવું છે અને તેની ખુલ્લી
ધારણાઓ પહેલેથી~$\delta_1$માં આવેલી જ છે. તેમનો ગણ નાનો થઈ શકે છે:
દર્શાવેલો પરિચય કોઈ ધારણા નિવૃત્ત ન કરે તો~$\delta_3$ની કોઈ નકલ ઉમેરાતી
નથી. આ નામબદલણથી બાકી નિવૃત્તિ-અનુમાનો ચોક્કસ તેમની ઇચ્છિત ધારણાઓ જ
નિવૃત્ત કરે છે; ખાસ કરીને, ઉમેરેલી સાબિતીની ધારણાઓ માત્ર ચિહ્નના ફરી
વપરાશને કારણે આકસ્મિક રીતે નિવૃત્ત થતી નથી.
~~~

## Restore the named subproofs and the reasoning about length one · line 100

~~~tex
$\delta_2$ કે~$\delta_3$ની સંપૂર્ણ અંદર અને જોડાણની સીમાઓથી અલગ આવેલા
કટની બચેલી નકલની કક્ષા અને લંબાઈ મૂળ જેવી છે. $\delta_1$ની સંપૂર્ણ બહારના
કટો યથાવત્ છે. પરંતુ નકલો વધારી કે કાઢી શકાય છે, અને જોડાણની સીમાઓને
મળતા ખંડો બદલાઈ શકે છે. તેથી પસંદ કરેલો મહત્તમ કટ દૂર કરવાથી જરૂરી ઘટાડો
મળે છે તે નીચેની નકલ અને સીમાની તપાસ પછી જ ફલિત થાય છે.
~~~

## Translate the rightmost maximal cut requirement in place of a different proof traversal · line 124

~~~tex
  ક્રમપરિવર્તનનો જ પસંદગી-ક્રમ વાપરો: મહત્તમ કટોમાંથી જેનું પહેલું
  સ્થાન પશ્ચક્રમમાં સૌથી વહેલું આવે તે પસંદ કરો; દરેક નિવારણમાં મુખ્ય
  આધારવિધાનની ઉપ-!!{proof} પહેલાં ગૌણ આધારવિધાનોની ઉપ-!!{proof}s જુઓ.
  આ અનુબંધના ઉદાહરણમાં આખી~$\delta_3$ પસંદ કરેલા પરિચયના નિષ્કર્ષ પહેલાં
  જોવામાં આવે છે. સામાન્ય રીતે ઘટાડામાં નકલ કરાતી દરેક ઉપ-!!{proof} તે
  નિષ્કર્ષની ઉપર હોય છે અથવા પહેલાં જોવાતા ગૌણ આધારવિધાનમાં હોય છે. તેથી
  નકલ કરાતી કોઈ ઉપ-!!{proof}માં મહત્તમ કટ શરૂ થતો નથી, ભલે તે બહાર પૂરો
  થાય. આથી તમામ નિયમ-સ્વરૂપો માટે મહત્તમ કટની નકલ અટકે છે; હવે જોવાના
  નવા સીમા-કટોની કક્ષા ઓછી છે.
~~~

## Keep exactly the three possibilities at the graft · line 142

~~~tex
  \Elim{\lexists}
  !!a{introduction} અથવા \FalseInt
~~~

## Keep only the introduction case at this point · line 156

~~~tex
  !!a{introduction}
  અનુમાન અથવા~\FalseInt{}નું નિષ્કર્ષ
~~~

## End the paragraph at the authors’ exercise remark · line 215

~~~tex
તરીકે મૂક્યાં છે.) દર્શાવેલા પરિમાણક-પ્રતિસ્થાપન પહેલાં બધા આંતરિક
સ્વનિર્ધારક ચલોને બંધ સાક્ષી-પદ~$t$થી અલગ નવા નામ આપો. ઉપરની પકડ ટાળતી
જોડાણ-પરિપાટીઓ મળેલી સાબિતીઓ અને દરેક ઉમેરેલી નકલને લાગુ કરો.
~~~

## Restore the two unlabeled unary steps in this demonstration · line 391

~~~tex
\[
\bottomAlignProof
\AxiomC{}
\RightLabel{$\delta_2$}
\DeduceC{$\lfalse$}
\RightLabel{\FalseInt}
\UnaryInfC{$!B \lif !C$}
\AxiomC{}
\RightLabel{$\delta_3$}
\DeduceC{$!B$}
\RightLabel{\Elim{\lif}}
\BinaryInfC{$!C$}
\DisplayProof
\quad\text{ના સ્થાને}\quad
\bottomAlignProof
\AxiomC{}
\RightLabel{$\delta_2$}
\DeduceC{$\lfalse$}
\RightLabel{\FalseInt}
\UnaryInfC{$!C$}
\DisplayProof
\]
~~~

## Retain both x labels and the original elimination rule in the later example · line 421

~~~tex
\[
\bottomAlignProof
\AxiomC{}
\RightLabel{$\delta_2$}
\DeduceC{$\lfalse$}
\RightLabel{\FalseInt}
\UnaryInfC{$!B \lor !C$}
\AxiomC{$\Discharge{!B}{x}$}
\RightLabel{$\delta_3$}
\DeduceC{$!D$}
\AxiomC{$\Discharge{!C}{y}$}
\RightLabel{$\delta_4$}
\DeduceC{$!D$}
\DischargeRule{\Elim{\lor}}{x\,y}
\TrinaryInfC{$!D$}
\DisplayProof
\quad\text{ના સ્થાને}\quad
\bottomAlignProof
\AxiomC{}
\RightLabel{$\delta_2$}
\DeduceC{$\lfalse$}
\RightLabel{\FalseInt}
\UnaryInfC{$!D$}
\DisplayProof
\]
~~~
