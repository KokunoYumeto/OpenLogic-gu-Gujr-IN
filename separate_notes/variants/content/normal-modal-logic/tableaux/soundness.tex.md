# content/normal-modal-logic/tableaux/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 1f11e611f581f03410751cbbad4e8ec262f9e91148ae20a6a19eb6e4a5d4356d.

## Keep the theorem without the added initial prefix condition. · line 90

~~~tex
  અહીં પ્રારંભિક ધારણાઓનો ઉપસર્ગ~$1$ છે, જેમ
  નિયમોના વિભાગમાં નક્કી કર્યું છે.

~~~

## The proof does not introduce additional constant cases or a prefix closure lemma. · line 99

~~~tex
બંધતાની વધારાની અચળ-શરતો પણ અસંતોષ્ય છે:
કોઈ જગત પર $\lfalse$ સત્ય કે $\ltrue$ અસત્ય હોઈ શકે નહિ.
વળી, દરેક શાખા પરનો ઉપસર્ગ-ગણ અખાલી પ્રારંભિક ખંડો હેઠળ
બંધ છે. શરૂઆતમાં માત્ર~$1$ આવે છે; વિધાનસંબંધી નિયમો
ઉપસર્ગ બદલતા નથી અને મોડલ નિયમો પહેલેથી આવેલા~$\sigma$નો
અનુગામી~$\sigma.n$ જ ઉમેરે છે. તેથી નવો~$\sigma.n$
ઉમેરતી વખતે તેનો કોઈ અનુગામી પહેલેથી હાજર નથી. નવા
ઉપસર્ગનું અર્થઘટન પસંદ કરતાં નીચે એક જ નવી સુલભતા-શરત
ચકાસવી પડે છે.


~~~

## Leave the false disjunction exercise without an added prefix. · line 154

~~~tex
\item $\sFmla{\False}{!B \lor !C}[\sigma] \in \Gamma$ને
~~~

## The original proof ends with its exercises, without added cases for the biconditional. · line 269

~~~tex
દ્વિઅનુબંધના નવા નિયમોમાં પણ સંતોષ્ય શાખાનો ઓછામાં ઓછો
એક વિસ્તરણ સંતોષ્ય રહે છે. $!B \liff !C$ સત્ય હોય ત્યારે
$!B$ અને $!C$ બંને સત્ય અથવા બંને અસત્ય હોય છે; તે મુજબ
બંને સત્ય ચિહ્નવાળી કે બંને અસત્ય ચિહ્નવાળી શાખા પસંદ કરો.
દ્વિઅનુબંધ અસત્ય હોય ત્યારે બંને ઘટકોનાં સત્યમૂલ્યો જુદાં
હોય છે; તે મુજબ સત્ય-અસત્ય કે અસત્ય-સત્ય શાખા પસંદ કરો.
દરેક કિસ્સામાં મૂળ નિદર્શન અને અર્થઘટન~$f$ જ કામ કરે છે.

~~~

## Keep the switch before the enumeration and classify the first group by the number of premises. · line 132

~~~tex
પહેલાં શાખા ન વહેંચતા સંભવિત અનુમાનો ધ્યાનમાં લઈએ.
~~~

## The second group has two premises in the authors’ wording. · line 248

~~~tex
હવે બે શાખા આપતા સંભવિત અનુમાનો ધ્યાનમાં લઈએ.
~~~

## The first new signed formula has A as printed, independently of the following B. · line 186

~~~tex
      formula}~$\sFmla{\False}{!B}[\sigma.n]$ મળે છે, જ્યાં
~~~

## The first new signed formula has A as printed, independently of the following B. · line 213

~~~tex
      formula}~$\sFmla{\True}{!B}[\sigma.n]$ મળે છે, જ્યાં
~~~

## Use the proof relation in the last line even though the theorem concludes with semantic entailment. · line 300

~~~tex
  $\Gamma \Entails !A$.
~~~
