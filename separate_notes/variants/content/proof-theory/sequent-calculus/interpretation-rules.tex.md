# content/proof-theory/sequent-calculus/interpretation-rules.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 4c1ec107fa099dc3175526a876f9c12e0bfa3b658a0e2b8150e013ec84cb7d80.

## No assignment is named at this point · line 14

~~~tex
$\Gamma \Sequent \Delta$ કોઈ !!a{structure}~$\Struct{M}$માં એક નિશ્ચિત ચલ-નિયુક્તિ હેઠળ સત્ય છે,
~~~

## Translate the two sentences without a new distinction for quantifiers · line 31

~~~tex
આ સ્વરૂપ~\Log{G3c}ના વિધાનાત્મક નિયમો દરેક નિશ્ચિત અર્થઘટનમાં
સત્યતા જાળવે છે તે સુનિશ્ચિત કરે છે, અને તેથી તેઓ યથાર્થ છે.
પરિમાણક નિયમો તેમની આઇગનચલની શરતોનો ઉપયોગ કરીને માન્યતા જાળવે છે.
સત્યતાની શરતોનું આ વિઘટન પૂર્ણતા સાબિત કરવા પણ વપરાય છે.
~~~

## Preserve the printed scope of each connective and quantifier · line 79

~~~tex
\Log{G3c}માં અચળ ન હોય તેવા દરેક આદિમ સંયોજક અને દરેક પરિમાણકના
બરાબર બે નિયમ છે: એક ડાબો અને એક જમણો. અસત્યતા માટે તેના બદલે
તેનું સ્વયંસિદ્ધ છે.
~~~

## Keep the particular description of G1i · line 94

~~~tex
અંતઃપ્રજ્ઞાવાદી સ્વરૂપ~\Log{G1i} એ~\Log{G1c}ને અનુરૂપ છે,
અને તેમાં બધા ઉત્તરાંગો વધુમાં વધુ એક !!{formula} ધરાવે છે.
~~~

## Preserve the right and left qualifications as printed · line 102

~~~tex
જમણે સત્ય !!{formula} અથવા ડાબે અસત્ય !!{formula} હોય,
~~~

## The original gives the example without this qualifier · line 111

~~~tex
વિધેય અણુ~$!A$ માટે દાખલા તરીકે $\ \Sequent !A \lor \lnot !A$ને
~~~

## Preserve the stated implication case with its reason and initial sequent · line 136

~~~tex
દાખલા તરીકે $!A$ અને $!B$ જુદાં આણ્વિક સૂત્રો લો.
\Log{G1c}માં $!A \Sequent !B \lif !A$ની
બંધારણીય નિયમો વિનાની !!a{proof} શોધીએ,
તો તેનો અંત \RightR{\lif}થી જ થવો પડે
(કારણ કે આ સ્થિતિમાં ફક્ત $!B \lif !A$ મુખ્ય સૂત્ર હોઈ શકે).
તે માટે આધાર તરીકે $!B, !A \Sequent !A$ જોઈએ.
આ આધાર સ્વયંસિદ્ધ પણ નથી અને કોઈ તાર્કિક નિયમનો નિષ્કર્ષ પણ નથી.
\LeftR{\Weakening} વડે આપણને નીચેની સાબિતી મળે છે:
~~~
