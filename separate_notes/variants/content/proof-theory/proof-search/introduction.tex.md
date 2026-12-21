# content/proof-theory/proof-search/introduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 94285522f904f9945904381111e19ebc104e5de49d2061a8096f5b98a277c860.

## Begin with the first paragraph on the axioms and rules. Keep the expansion conventions and equality discussion separate · line 13

~~~tex
\begin{explain}
આ પ્રકરણમાં દર્શાવેલાં \Log{G3c} અને \Log{Tc}નાં નિયમો
સમાનતા વિનાની પ્રથમ-ક્રમની ભાષા માટે છે. અહીં
$\ltrue$ને $\lnot\lfalse$ અને $!A\liff !B$ને
$(!A\lif !B)\land(!B\lif !A)$ના સંક્ષેપ તરીકે વાંચીએ.
અગાઉની સામાન્ય ભાષામાં આ ચિહ્નો આદિમ હોઈ શકે છે;
નીચેની શોધ અથવા તેનાં જટિલતા-માપ લાગુ કરતાં પહેલાં આ વિસ્તરણ
પુનરાવર્તી રીતે કરીએ. આ વિસ્તરણ સત્ય જાળવે છે; તેથી પ્રતિનિદર્શો મૂળ
નિવેશને પણ અસત્ય બનાવે છે.
સમાનતાના સ્વતંત્ર નિયમો વિના આ તંત્રની પૂર્ણતાને
સમાનતા ધરાવતી ભાષા સુધી લંબાવવી નહીં: દાખલા તરીકે,
$\Sequent \eq[c][c]$ પ્રામાણ્ય ધરાવે છે, પણ અહીંના
નિયમોથી આણ્વિક શોધ સફળ થતી નથી.
\end{explain}


~~~

## Restore classical first-order logic in the validity test · line 405

~~~tex
આ પ્રકરણમાં સમાનતા વિનાનાં પ્રથમ-ક્રમનાં વાક્યોના સાન્ત સિક્વન્ટો લઈએ છીએ.
આવા $\Gamma \Sequent \Delta$
~~~
