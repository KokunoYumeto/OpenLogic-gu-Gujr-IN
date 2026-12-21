# content/second-order-logic/metatheory/undecidability-and-axiomatizability.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 10e77aec7cef695b36031e263652e4dc246943ba9c485963abac4f93efc6b2e0.

## No added effectiveness qualification on the system · line 26

~~~tex
દ્વિતીય-ક્રમ તર્કશાસ્ત્ર માટે અસરકારક રીતે આપેલું એવું કોઈ યથાર્થ અને
~~~

## Use the same satisfaction claim as the source · line 35

~~~tex
!A$, એટલે દરેક અંકગણિતીય સંરચના~$\Struct{M}$ માટે
$\Sat{M}{!P \lif !A}$. 
~~~

## Preserve the substitutions and quantification without the extra renaming step · line 40

~~~tex
મૂકીએ. નવા ચલો $!P$ અને $!A$માં પહેલેથી આવતા ચલો સાથે અથડાતા
નથી; જરૂર પડે તો તેમના બદ્ધ ચલોને પહેલાં નવા નામ આપીએ.
પછી આ બધા નવા ચલો પર સર્વવાચી પરિમાણીકરણ કરતાં મળતું શુદ્ધ
દ્વિતીય-ક્રમ !!{sentence}
$\lforall[z][\lforall[u][\lforall[u'][\lforall[u''][\lforall[L][(!P' \lif !A')]]]]]$
વિચારો. આ વાક્ય સર્વત્ર સત્ય ત્યારે અને માત્ર ત્યારે જ જ્યારે મૂળ વાક્ય
~~~

## The original enumerates sentences and concludes with Tarski, with no added coding construction · line 49

~~~tex
અસરકારક સાબિતી-તંત્ર હોત, તો બધા અંકગણિતીય વાક્યો $!A$ અને
બધી સાબિતીઓના જોડાં તબક્કાવાર પરિગણીએ. સાબિતીનું તારણ ઉપર
$!A$માંથી અસરકારક રીતે બનાવેલા શુદ્ધ વાક્ય જેટલું હોય ત્યારે
$!A$ને બહાર આપીએ. આમ બધા અને માત્ર $\Struct N$માં સાચાં
અંકગણિતીય વાક્યોની સંગણકીય પરિગણના મળે છે. તે અનંત ગણ હોવાથી
આમાંથી સંપૂર્ણ સંગણનીય વિધેય
$f\colon\Nat\to\Nat$ મળે છે જેનાં મૂલ્યો એ વાક્યોના ગડેલ-કોડ છે.
આ વિધેય~$\Th{Q}$માં કોઈ પ્રથમ-ક્રમ સૂત્ર~$!B_f(x,y)$ વડે
નિરૂપણક્ષમ છે. દરેક સર્વત્ર સત્ય સંખ્યાના જોડા માટે તેનું
$\Struct N$માંનું સત્યમૂલ્ય ચોક્કસ $f(x)=y$નું સત્યમૂલ્ય છે:
યોગ્ય જોડી માટે $Q$થી સાબિતી મળે છે, અને અયોગ્ય જોડી માટે
તેનો નિષેધ $Q$થી સાબિત થાય છે; $\Struct N$ એ $Q$નું નિદર્શ છે.
તેથી $\lexists[x][!B_f(x,y)]$ એ~$\Struct N$માં સાચાં પ્રથમ-ક્રમ
વાક્યોના ગડેલ-કોડનો ગણ વ્યાખ્યાયિત કરે, જે ટાર્સ્કીના પ્રમેયનો
વિરોધ કરે છે.
~~~
