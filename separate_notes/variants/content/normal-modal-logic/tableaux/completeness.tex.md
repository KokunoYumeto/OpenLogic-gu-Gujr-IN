# content/normal-modal-logic/tableaux/completeness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 fdfa6b124e9c7483f8310a46c277cf0f67e4cd8171c2a5182614deaea4fee132.

## Retain both B occurrences in the induction argument as in the respective lines 146, 162 and 178. · line 179

~~~tex
      $\mSat/{M(\Delta)}{!C}[\sigma]$; તેથી
~~~

## Retain both B occurrences in the induction argument as in the respective lines 146, 162 and 178. · line 195

~~~tex
      $\mSat/{M(\Delta)}{!C}[\sigma]$; તેથી
~~~

## Retain both B occurrences in the induction argument as in the respective lines 146, 162 and 178. · line 211

~~~tex
      $\mSat/{M(\Delta)}{!C}[\sigma]$; તેથી
~~~

## State exactly which prefixes are used for the last conclusion. · line 41

~~~tex
    \item વપરાયેલો ઉપસર્ગ માગતા મોડલ નિયમોમાં શાખા પર આવતા
~~~

## The conclusion corresponds to each prefix, not just certain ones. · line 42

~~~tex
      દરેક અનુરૂપ ઉપસર્ગ માટેનો નિષ્કર્ષ.
~~~

## The conjunction has no explicit prefix. · line 47

~~~tex
દાખલા તરીકે, પૂર્ણ શાખામાં $\sFmla{\True}{!B \land !C}[\sigma]$
~~~

## The first option for the true disjunction is signed false. · line 50

~~~tex
$\sFmla{\True}{!B \lor !C}[\sigma]$ હોય તો
$\sFmla{\True}{!B}[\sigma]$ અને
$\sFmla{\True}{!C}[\sigma]$માંથી ઓછામાં ઓછું એક હોય.
~~~

## Use the modal symbols at both prefixes, without interpolating a matrix. · line 54

~~~tex
{$\sFmla{\False}{\Box !B}[\sigma]$}
{$\sFmla{\True}{\Diamond !B}[\sigma]$} હોય તો કોઈ એક~$n$
માટે તેમાં \iftag{prvBox}
{$\sFmla{\False}{!B}[\sigma.n]$}
{$\sFmla{\True}{!B}[\sigma.n]$} પણ હોય. અને તેમાં
\iftag{prvBox} {$\sFmla{\True}{\Box !B}[\sigma]$}
{$\sFmla{\False}{\Diamond !B}[\sigma]$} હોય ત્યારે,
$\sigma.n$ શાખા પર વપરાયેલો હોય એવા દરેક~$n$ માટે તેમાં
\iftag{prvBox}
{$\sFmla{\True}{!B}[\sigma.n]$}
{$\sFmla{\False}{!B}[\sigma.n]$} પણ હોય.
~~~

## The proposition concerns every branch. · line 69

~~~tex
  ખુલ્લી શાખા પૂર્ણ છે.
~~~

## Use the original branch and omit the extra finite-stage qualifier. · line 73

~~~tex
  $\Gamma$ માટેના !!a{tableau}માં કોઈ ખુલ્લી શાખા લો. તેના
  દરેક સાન્ત તબક્કે નિયમ લાગુ કરી શકાય એવાં ઉપસર્ગવાળાં
~~~

## Preserve the proof ending about closed branches without inserting a limit tableau. · line 80

~~~tex
  નિયમો ચલાવો. !!{formula}s અને વપરાયેલા ઉપસર્ગો બંને સાન્ત હોવાથી
  આ ફેરી અંતે મૂળ શાખાને વિસ્તરતી સાન્ત સંખ્યામાં શાખાઓ
  મળે છે. દરેક ખુલ્લી શાખા પર પ્રક્રિયા ફરી કરો અને ફેરીઓ
  ચાલુ રાખો. આ તબક્કાઓના સંઘરૂપ સીમા-ટેબ્લોમાં દરેક
  ખુલ્લી શાખા પૂર્ણ છે: શાખા પર આવેલું દરેક સૂત્ર અને દરેક
  વપરાયેલો અનુગામી ઉપસર્ગ કોઈ સાન્ત તબક્કે હાજર હોય છે,
  તેથી પછીની ફેરીમાં તેની બાકી શરત પૂરી થાય છે.
~~~

## No initial prefix or finite subset convention precedes the theorem. · line 89

~~~tex
\olref[rul]{sec} મુજબ બધી પ્રારંભિક ધારણાઓનો ઉપસર્ગ $1$ છે.
આવી ધારણાઓના મનસ્વી ગણ $\Gamma$ માટે બંધ ટેબ્લોનો અર્થ છે
$\Gamma$ના કોઈ સાન્ત ઉપગણમાંથી મળતો બંધ સાન્ત ટેબ્લો;
નવા ઉપસર્ગની શરત ખરેખર હાજર સાન્ત શાખા પર તપાસાય છે.


~~~

## The theorem has no further initial-prefix hypothesis. · line 97

~~~tex
  પ્રારંભિક ધારણાઓનો ઉપસર્ગ~$1$ છે.

~~~

## Apply the proposition as printed. Keep the extra enumeration, König argument and empty case outside the text. · line 101

~~~tex
ઉપરની પ્રતિજ્ઞા સાન્ત ધારણાઓ માટે છે. અહીં ધારણાઓનો ગણ
અનંત પણ હોઈ શકે. એવો !!a{tableau} મેળવવા, ભાષા ગણનીય
હોવાથી ધારણાઓને ક્રમમાં
ગોઠવો. દરેક સાન્ત તબક્કે આગળની ધારણા દરેક ખુલ્લી શાખામાં
ઉમેરો અને ત્યાં સુધી ઊભી થયેલી નિયમ-શરતોને ન્યાયી ક્રમમાં
પૂરી કરો. બંધ !!{tableau} અસ્તિત્વમાં ન હોવાથી કોઈ સાન્ત
તબક્કે બધી શાખાઓ બંધ થઈ શકતી નથી. દરેક તબક્કે શાખાઓની
સંખ્યા સાન્ત હોવાથી, જો પ્રક્રિયા અટકે તો ખુલ્લી પૂર્ણ
શાખા મળે છે. અન્યથા સાન્ત રીતે શાખા પાડતા તબક્કા-વૃક્ષને
કૉનિગની ઉપપ્રતિજ્ઞા લાગુ કરો: દરેક તબક્કે ખુલ્લી શાખા હોવાથી
બધા તબક્કાઓમાંથી પસાર થતા પરસ્પર વિસ્તરતા ખુલ્લા ખંડો
પસંદ કરી શકાય છે. તેમના સંઘમાં કોઈ વિરુદ્ધ ચિહ્નવાળી જોડી
કે અસંતોષ્ય અચળ આવી શકે નહિ, કારણ કે તે કોઈ સાન્ત તબક્કે
આવીને શાખા બંધ કરતી. ન્યાયી ક્રમને કારણે સંઘરૂપ શાખા પૂર્ણ છે.
ધારણાઓનો ગણ ખાલી હોય તો એક-જગતનું કોઈપણ નિદર્શન તેને
સંતોષે છે; તેથી આગળ અખાલી કિસ્સો લો.
આ રીતે $\Gamma$ માટે એવું !!a{tableau} મળે છે જેમાં
~~~

## The induction begins with the propositional variable. Keep the two extra constant cases separate. · line 140

~~~tex
  \item \indcase{!A}{\ltrue}{$\ltrue$ દરેક જગત પર સત્ય છે.
    ખુલ્લી શાખામાં $\sFmla{\False}{\ltrue}[\sigma]$ હોઈ શકે નહિ,
    કારણ કે અચળની બંધતા-શરત તે શાખાને બંધ કરે છે.}
  \item \indcase{!A}{\lfalse}{$\lfalse$ દરેક જગત પર અસત્ય છે.
    ખુલ્લી શાખામાં $\sFmla{\True}{\lfalse}[\sigma]$ હોઈ શકે નહિ,
    કારણ કે અચળની બંધતા-શરત તે શાખાને બંધ કરે છે.}

~~~

## No induction case for a primitive biconditional occurs. · line 213

~~~tex
  \item \indcase{!A}{!B \liff !C}{
    $\sFmla{\True}{\indfrm}[\sigma] \in \Delta$ હોય તો શાખા
    પૂર્ણ હોવાથી તેમાં $\sFmla{\True}{!B}[\sigma]$ અને
    $\sFmla{\True}{!C}[\sigma]$ બંને, અથવા
    $\sFmla{\False}{!B}[\sigma]$ અને
    $\sFmla{\False}{!C}[\sigma]$ બંને હોય. આગમન-ધારણા મુજબ
    $!B$ અને $!C$નાં સત્યમૂલ્યો સરખાં છે, તેથી
    $\mSat{M(\Delta)}{\indfrm}[\sigma]$.

    $\sFmla{\False}{\indfrm}[\sigma] \in \Delta$ હોય તો તેમાં
    $\sFmla{\True}{!B}[\sigma]$ અને
    $\sFmla{\False}{!C}[\sigma]$ બંને, અથવા
    $\sFmla{\False}{!B}[\sigma]$ અને
    $\sFmla{\True}{!C}[\sigma]$ બંને હોય. આગમન-ધારણા મુજબ
    સત્યમૂલ્યો જુદાં છે, તેથી
    $\mSat/{M(\Delta)}{\indfrm}[\sigma]$.}

~~~

## End with satisfaction of the subset without inserting a proof of the identity interpretation. · line 264

~~~tex
$f(\sigma)=\sigma$ રાખો. આ $P(\Delta)$નું
$\mModel{M(\Delta)}$માં અર્થઘટન છે, કારણ કે
$R\sigma(\sigma.n)$ સુલભતા-સંબંધની વ્યાખ્યાથી મળે છે.
હમણાં સાબિત કરેલા બંને ચિહ્નવાળા કિસ્સાઓથી
$\mSat{M(\Delta)}{\Delta}[f]$; અને $\Gamma \subseteq \Delta$
હોવાથી $\mSat{M(\Delta)}{\Gamma}[f]$.
~~~
