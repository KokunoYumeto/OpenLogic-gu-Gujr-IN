# content/model-theory/lindstrom/lindstrom-proof.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 171fce838c88eb151d154d332e7d7b080294e4ac462da72d40a224b6446c5442.

## The statement and proof use L on both sides of the equality. · line 20

~~~tex
$!D$ છે કે $\Mod(L){!E} = \Mod(F){!D}$.
~~~

## The statement and proof use L on both sides of the equality. · line 38

~~~tex
$\Mod(L){!E} = \Mod(F){!D}$નો નિષ્કર્ષ હવે મળે છે. ખરેખર, જો
~~~

## Keep the two printed L subscripts in the conclusion. · line 39

~~~tex
$\Struct{N} \models !D$, તો કોઈ $\Struct{M} \models_L !E$ માટે
~~~

## Keep the two printed L subscripts in the conclusion. · line 43

~~~tex
\models !D_\Struct{N}$ હોવાથી $\Struct{N} \models !D$ પણ.
~~~

## The bound is on the rank of E in this line. · line 30

~~~tex
સાચાં અને $\QuantRank{!A} \le n$ ધરાવતાં બધાં પ્રથમ-ક્રમ
~~~

## Preserve E and the parenthesis. The qualification on disjunction follows later. · line 31

~~~tex
!!{sentence}s~$!A$નું સંયોજન ગણો (તાર્કિક સમકક્ષતા સુધી આ સંયોજન
~~~

## The theorem specifies two properties without an extra normality condition. · line 47

~~~tex
  \ollabel{thm:lindstrom} ધારો કે $\tuple{L, \models_L}$ એ સઘનતા અને
  લેવેનહાઇમ--સ્કોલેમ ગુણધર્મો ધરાવતું સામાન્ય તર્કશાસ્ત્ર છે. ત્યારે
~~~

## Use the name M again and keep the original transition between constructions. · line 80

~~~tex
એ જ જોડીવાળી ઉપશ્રેણી વાપરીને $\Struct{N}_n$, $\Struct{N}$ અને
$\Struct{N}^*$ને એ જ રીતે વ્યાખ્યાયિત કરો. અગાઉની સાબિતીની જેમ ઘટકો,
શ્રેણીઓ અને સૂચકોના પ્રકારો માટે અલગ ઓળખવાળી અસંયુક્ત પ્રતિઓ લો.
ઘટક-સંરચનાઓ અનુરૂપ સંકેતસમૂહોના ન્યૂનરૂપોની ઉપસંરચનાઓ છે અને તેમની
તુલના કરતી વખતે મૂળ નામો પાછાં મૂકાય છે.
હવે $\Struct{A}$ને એવી !!{structure} ગણો જેના !!{domain}માં
~~~

## Do not add disjoint renamed copies of the language. · line 88

~~~tex
!!{language} બંને બાજુની $\Lang{L}$ની અસંયુક્ત પુનઃનામિત પ્રતિઓથી
બને છે, જેમાં !!{domain}s $\Domain{M}$, $\Domain{N}$,
~~~

## Use the authors’ ternary relation and original index on I. · line 100

~~~tex
!!{structure}~$\Struct{A}$માં એવો ચતુઃસ્થાની સંબંધ $J$ પણ છે કે
$J(n,r,\mathbf{a},\mathbf{b})$ ત્યારે અને માત્ર ત્યારે જ્યારે
$0\le r\le n$ અને $I_r^{(n)}(\mathbf{a},\mathbf{b})$.
અહીં $I_r^{(n)}$ એ નિશ્ચિત જોડી $\Struct{M_n},\Struct{N_n}$ માટેનો
પરિમાણક-ક્રમ~$r$નો આગળ-પાછળ સંબંધ છે; $n$ જોડી પસંદ કરે છે અને $r$
ક્રમ પસંદ કરે છે.
~~~

## Translate the conditions in D, keeping the unindexed satisfaction signs and the given biconditional. · line 109

~~~tex
વિકિર્ણ સુરેખ ક્રમ છે, $\Struct{M}_n \models_L !E$ અને
$\Struct{N}_n \not\models_L !E$. વધુમાં, દરેક સૂચક $n$ માટે $J(n,n,\emptyseq,\emptyseq)$
સાચું છે; દરેક $J(n,r,\mathbf{a},\mathbf{b})$ પોતાની જોડીના
વ્યાપકક્ષેત્રોમાં સમલંબાઈની શ્રેણીઓ વચ્ચે આણ્વિક સૂત્રોને જાળવે છે;
અને $r>0$ હોય ત્યારે આગળ અને પાછળના દરેક વિસ્તરણને એ જ જોડીમાં
$J(n,r-1,\mathbf{a}a,\mathbf{b}b)$થી સાક્ષી મળે છે.
શ્રેણીઓનું જોડાણ અને જોડીના વ્યાપકક્ષેત્રો દર્શાવતા સંકેતો આ સાન્ત
શરતો વ્યક્ત કરે છે.
~~~

## Keep the single compactness step and substructures in the text. The new constant and scheme were an expansion. · line 118

~~~tex
એક નવું અચળ $c$ ઉમેરો અને દરેક પ્રમાણભૂત $m\in\Nat$ માટે
$!B_m(c)$ને એવું પ્રથમ-ક્રમ !!{sentence} ગણો જે કહે છે કે ક્રમમાં
$c$ પહેલાં ઓછામાં ઓછા $m$ ઘટકો છે. ગણ
\[
  \{!D\} \cup \Setabs{!B_m(c)}{m\in\Nat}
\]
નો દરેક સાન્ત ઉપગણ $\Struct{A}$માં $c$નું અર્થઘટન પૂરતી મોટી પ્રાકૃતિક
સંખ્યા તરીકે કરીને સંતોષી શકાય છે. સઘનતા ગુણધર્મથી સમગ્ર ગણને સંતોષતું
નિદર્શ $\Struct{A}^*$ મળે છે. જો $n^*=\Assign{c}{A^*}$, તો દરેક
પ્રમાણભૂત $m$ માટે $n^*$ પહેલાં ઓછામાં ઓછા $m$ ઘટકો છે; તેથી $n^*$
અપ્રમાણભૂત ઘટક છે.
ખાસ કરીને, $\Struct{A^*}$માં એવાં ઘટક ન્યૂનરૂપો
~~~

## Keep the index in the authors’ relation. · line 136

~~~tex
ત્યારે જ્યારે $J(n^*,n^*-k,\mathbf{a},\mathbf{b})$, જ્યાં $k$ એ
~~~

## Conclude with the cited theorem without the extra account of extensions. · line 140

~~~tex
શ્રેણીઓનાં નકશાઓમાં અચળોનાં અનુરૂપ અર્થઘટનો પણ સામેલ કરીએ;
વિસ્તરણમાં લંબાઈ~$k+1$ થાય છે અને ક્રમ~$n^*-(k+1)$ થાય છે, જ્યારે
જોડીનો સૂચક~$n^*$ બદલાતો નથી. પરંતુ
~~~
