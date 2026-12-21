# content/lambda-calculus/syntax/eta.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 25874f70bb1f20121f2c0e116b0030733e54cd85ec9e6f4257430a1a52969cb8.

## Preserve the printed application · line 16

~~~tex
$(\lambd[x][(fx)])N$ અને~$fN$ બંનેનું
~~~

## Follow the original notation in the contraction rule · line 25

~~~tex
    \lambd[x][M x] \eredone M \text{ જો } x \notin \FV{M}
~~~

## Retain the authors’ conversion rule without extra conditions · line 44

~~~tex
  \lambd[x][f x] \equal f \qquad \text{જો }x\neq f
~~~

## Use the printed notation in the extensionality rule · line 55

~~~tex
  જો $Mx \equal Nx$, તો $M \equal N$; શરત છે કે $x \notin \FV{MN}$.
~~~

## Refer to lambda terms with the original symbol · line 12

~~~tex
$\Lambda$-પદો પર બીજો પણ એક સંબંધ છે. \olref[fv]{sec}માં
~~~

## Use the example without an additional restriction · line 15

~~~tex
જેવું જ વિધેય છે, જ્યાં~$f\neq x$ છે:
~~~

## Keep the original wording of the interpretation of the rule · line 61

~~~tex
મનસ્વી આર્ગ્યુમેન્ટ પર તેમનું વર્તન સમાન હોય તો તેમને
~~~

## Translate the opening of the actual proof and keep the supplementary derivation separate · line 73

~~~tex
  પ્રદર્શિત $\eta$-નિયમમાં $f$ ચલ છે. પરંતુ
  $x \notin \FV{M}$ હોય અને~$f$ને $M$ તથા~$x$થી
  તાજો લઈએ તો રચના-સુસંગતતાથી
  $\lambd[f][\lambd[x][f x]] \equal[\eta]
  \lambd[f][f]$. બંને બાજુ~$M$ લાગુ કરી
  $\beta$-સામ્ય વાપરતાં $\lambd[x][Mx]
  \equal[\eta] M$ મળે છે. આથી આગળ સામાન્ય પદો માટે
  $\eta$-નિયમ વાપરી શકીએ.
  પહેલાં બતાવીએ કે $\equal[\eta]$ વિસ્તારાત્મકતાના
  નિયમ હેઠળ બંધ છે. તેથી~\ext{} નિયમ
  $\equal[\eta]$માં નવી જોડી ઉમેરતો નથી: નિયમ-ઉપજ
  પર આગમનથી $\equal[\ext]$નો દરેક સંબંધ
  $\equal[\eta]$માં આવે છે. તેથી
~~~

## Translate the argument for closure without rewriting it as an induction · line 88

~~~tex
  \ext{} નિયમ હેઠળની બંધતા માટે, એ નિયમ લાગુ કરતાં
  $Mx \equal[\ext] Nx$ એ પૂર્વધારણા હોય છે અને
  $x \notin \FV{MN}$ હોય છે. આગમનની ધારણાથી
  $Mx \equal[\eta] Nx$. રચના-સુસંગતતાથી
  $\lambd[x][Mx] \equal[\eta] \lambd[x][Nx]$.
  $x$ બંને પદોમાં મુક્ત ન હોવાથી, બંને બાજુ
  $\eta$-નિયમ લગાડી પરંપરિતતાથી
  $M \equal[\eta] N$ મળે છે.
~~~

## Use the original closing direction, including the two forms of ext · line 97

~~~tex
  ઊલટું, $\eta$-નિયમ $\equal[\ext]$માં સમાયેલો છે.
  જો $x \notin \FV{M}$ હોય તો $\beta$-નિયમથી
  $(\lambd[x][Mx])x \equal[\ext] Mx$. વળી,
  $x \notin \FV{(\lambd[x][Mx])M}$; તેથી
  \ext{} નિયમથી $\lambd[x][Mx] \equal[\ext] M$.
  આ રીતે
  $\equal[\eta]$ના નિયમો પણ $\equal[\ext]$માં
  સમાયેલા છે; એટલે બંને સંબંધો સમાન છે.
~~~
