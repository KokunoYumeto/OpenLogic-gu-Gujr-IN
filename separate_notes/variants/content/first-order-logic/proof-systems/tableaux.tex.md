# content/first-order-logic/proof-systems/tableaux.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ea0eb889a0b666b750bb1da16fe905d278c15d4c52c03f11c29fb8094ca0dfe6.

## First example of a branching rule · line 39

~~~tex
$\TRule{\False}{\land}$
~~~

## Tableau labels on the last two lines · line 57

~~~tex
        [\sFmla{\True}{\formula{A}}, just = {\TRule{\True}{\land}[2]}
          [\sFmla{\True}{\formula{B}}, just = {\TRule{\True}{\land}[2]}, close]
~~~

## Definition and origin of the next signed formula · line 24

~~~tex
થાય છે અને શાખા પર અનુમાનના નિયમોના સંપૂર્ણ ઉપયોગથી આગળ વધે છે;
તે માટે તે શાખા પર પહેલેથી રહેલાં જરૂરી !!{signed formula}s વપરાય છે
(\Cut{}\iftag{FOL}{ અથવા તાદાત્મ્યના સ્વવાચકતા-નિયમ માટે એક પણ નહિ,
અને તાદાત્મ્યના પ્રતિસ્થાપન-નિયમ માટે બે}{ માટે એક પણ નહિ}).
~~~

## Subformulas and paired rules · line 33

~~~tex
વિધાનાત્મક સંયોજક ધરાવતા સંકુલ !!{signed formula} પર લગાડેલો નિયમ એવાં !!{signed formula}s
ઉમેરે છે જેમનાં સૂત્રો તેનાં સીધાં ઉપ-!!{formula}s હોય. \iftag{FOL}{પરિમાણક-નિયમો સંબંધિત ઉપસૂત્રોના પદ-પ્રતિસ્થાપિત દૃષ્ટાંતો ઉમેરે છે.}{} નિયમો જોડમાં આવે છે—બે
~~~

## Quantification after the set of assumptions · line 69

~~~tex
માટે બંધ !!{tableau} હોય અને દરેક $i=1,\dots,n$ માટે
$!B_i\in\Gamma$ હોય, તો ગણ $\Gamma$ !!{tableau} કલનમાં અસુસંગત છે.
~~~

## Objects satisfying the given sentences · line 79

~~~tex
\iftag{FOL}{!!{structure}s}{!!{valuation}s}
~~~

## Structure in the last paragraph · line 83

~~~tex
\iftag{FOL}{!!{structure}}{!!{valuation}}
~~~
