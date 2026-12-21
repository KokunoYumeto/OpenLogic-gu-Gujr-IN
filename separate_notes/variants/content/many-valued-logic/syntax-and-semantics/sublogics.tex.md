# content/many-valued-logic/syntax-and-semantics/sublogics.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 bcb49a2524d1ad1ac7643e57306bf8b08d050bb91f284afc7d83f8ec29817b94.

## Remove the added fragment restriction at the proposition. · line 37

~~~tex
  ત્યારે ઉપરના ચાર સંયોજકો અને વિધાનચલોથી બનેલા કોઈ પણ સૂત્ર માટે,
  તે સૂત્રના દરેક વિધાનચલને શાસ્ત્રીય મૂલ્ય આપતું~$V$માંનું
  કોઈ પણ મૂલ્યાંકન $\pAssign v$, જેના માટે
~~~

## The proof is by induction. · line 45

~~~tex
  $!A$ પર અનુમાનથી.
~~~

## Keep the inductive hypothesis in this calculation. · line 53

~~~tex
    & = \tf{\lnot}[\Log L](\pValue v[\LogCL](!B)) && \text{અનુમાનની પૂર્વધારણાથી}\\
~~~

## Keep the inductive hypothesis in this calculation. · line 62

~~~tex
  & = \tf{\land}[\Log L](\pValue v[\LogCL](!B),\pValue v[\LogCL](!C)) && \text{અનુમાનની પૂર્વધારણાથી}\\
~~~

## Keep the statement without an extra common fragment. · line 75

~~~tex
  $\True \in V^+$ અને $\False \notin V^+$ હોય, તો ઉપરના
  સામાન્ય સૂત્ર-ખંડ પર ${\Entails[\Log L]} \subseteq {\Entails[\LogCL]}$;
~~~

## The corollary states every tautology. · line 79

~~~tex
  $\Log L$ની આ ખંડમાં આવેલી દરેક પુનરુક્તિ શાસ્ત્રીય પુનરુક્તિ પણ છે.
~~~

## Use the printed entailment notation for the valuation. · line 93

~~~tex
  $\pSat{v}{\Gamma}[\Log L]$ અને
  $\pSat/{v}{!B}[\Log L]$; એટલે કે,
~~~
