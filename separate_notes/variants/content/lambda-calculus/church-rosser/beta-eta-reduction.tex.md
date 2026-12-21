# content/lambda-calculus/church-rosser/beta-eta-reduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 1e21edef63ccd8581b3d1a4f2ceb6ccbad585249b90d1b16ead9516fd84a6a0f.

## Keep the extra explanation of the one-step notation separate · line 14

~~~tex
ગુણધર્મ લાગુ પડે છે. અહીં $\beredone$નો અર્થ
$\bredone$ અથવા $\eredone$માંથી કોઈ એકનું
એક-પગલાનું સંકોચન છે.
~~~

## Preserve the printed reduction, two citations and the reference for the remaining cases · line 24

~~~tex
  મૂળ $\beta$-સંકોચન હોય તો
  \olref[pbe]{thm:refl} અને
  \olref[pbe]{defn:beredpar4} વાપરીએ; મૂળ
  $\eta$-સંકોચન, એટલે $M \eredone M'$, હોય તો
  \olref[syn][eta]{defn:beredone}ની તાજગી-શરત,
  \olref[pbe]{thm:refl} અને
  \olref[pbe]{defn:beredpar5} વાપરીએ.
  અમૂર્તીકરણ અથવા અનુપ્રયોગની અંદર સંકોચન
  થાય ત્યારે \olref[b]{lem:one-par}ની જેમ
  આગમનની ધારણા અને અનુક્રમે
  \olref[pbe]{defn:beredpar2} અથવા
  \olref[pbe]{defn:beredpar3} વાપરીએ.
  આથી દરેક એક-પગલાનું $\beta\eta$-સંકોચન
  સમાંતર પગલું છે.
~~~

## The proof treats just the last rule · line 46

~~~tex
  પહેલા ચાર નિયમો માટે
  \olref[b]{lem:par-red} જેવી દલીલ છે.

~~~

## Keep the formula in the stated side condition · line 52

~~~tex
  $x \notin \FV{N}$ અને $N \beredpar N'$.
~~~

## The original proof ends with the reduction given by induction · line 55

~~~tex
  પછી આગમનની ધારણાથી $N \bered N'$ માટેની
  $\beredone$-પગલાંની શ્રેણી લાગુ કરીએ;
  તેથી $\lambd[x][Nx] \bered N'$.
~~~

## Keep the authors’ short cross-reference · line 66

~~~tex
  \olref[b]{lem:str}ની દલીલ જેવી જ; શૂન્ય પગલાં
  માટે \olref[pbe]{thm:refl} વપરાય છે.
~~~

## Keep the alternative application argument and assessment outside the theorem · line 77

~~~tex
  \olref[pbe]{lem:app-bridge} અને \olref[pbe]{lem:cont}ની
  પૂરક સાબિતીથી સમાંતર સંબંધનો પહેલાં અધૂરો આધાર હવે પૂર્ણ છે.

~~~
