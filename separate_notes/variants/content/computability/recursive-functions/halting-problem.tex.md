# content/computability/recursive-functions/halting-problem.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f98cbc7fc444f8c81e2736a57988c5565dc12784dd7daf604fed9e7107dc671a.

## Retain the alternative where e is not an index · line 46

~~~tex
નોંધો કે $\cfind{e}(x) \fundefined$ હોય ત્યારે અને માત્ર ત્યારે જ
$h(e, x) = 0$ છે. અહીં પસંદ કરેલા $T$ અને $U$થી ઉપરનું સૂત્ર
દરેક પ્રાકૃતિક સંખ્યા $e$ માટે આંશિક પુનરાવર્તી વિધેય
$\cfind{e}$ વ્યાખ્યાયિત કરે છે.
~~~

## Leave the additional minimization formula and proof outside the translation · line 66

~~~tex
$h$ હંમેશાં $0$ અથવા $1$ આપે છે. તે આંશિક પુનરાવર્તી હોય એવી
ધારણા હેઠળ $d$ની આ વ્યાખ્યા ખરેખર આંશિક પુનરાવર્તી છે: સમકક્ષ
રીતે તેને
\[
  d(y)\simeq\Succ(\umin{x}{h(y,y)=0})
\]
લખી શકાય. $h(y,y)=0$ હોય તો શોધ $x=0$ આપે છે; અન્યથા તેને કોઈ
સાક્ષી મળતો નથી.

~~~

## Restore the second disjunct in the first case · line 79

~~~tex
\item $\cfind{y}(y) \fundefined$ હોય ત્યારે અને માત્ર ત્યારે જ
  $d(y) \fdefined$ છે.
~~~

## Translate both alternatives for the index of d, including the final equivalence · line 92

~~~tex
\item જો $h(e_d, e_d) = 0$ હોય, તો $\cfind{e_d}(e_d)
  \fundefined$. પરંતુ $\cfind{e_d} \simeq d$ હોવાથી
  $d(e_d)$ પણ અવ્યાખ્યાયિત છે. બીજી બાજુ, $h(e_d,e_d)=0$થી
  $d$ની વ્યાખ્યા $d(e_d)=1$ આપે છે. આ પણ અસંગતિ છે.
~~~

## Keep the conclusion about the admissibility of the index · line 97

~~~tex
બંને કિસ્સાઓમાં અસંગતિ મળે છે. જો $h$ આંશિક પુનરાવર્તી હોત, તો
$d$ પણ હોત અને સામાન્ય સ્વરૂપ પ્રમેયથી તેને સૂચક $e_d$ મળત.
તેથી $h$ આંશિક પુનરાવર્તી હોઈ શકે નહીં.
~~~
