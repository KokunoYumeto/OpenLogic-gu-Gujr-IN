# content/applied-modal-logic/temporal-logic/possible-histories.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 19ee218034641c28ecd2e0229c6f9e81ae4744b7a64a30016507f6d8516a531b.

## Remove the additional index sets and length convention. · line 30

~~~tex
      જ્યાં દરેક $s_i \in T$ છે. દરેક ઇતિહાસ અખાલી સાન્ત
      અથવા ગણનીય અનંત શ્રેણી છે; તેના સૂચકોનો ગણ $I_\sigma$
      અનુક્રમે $\{1,\ldots,n\}$ અથવા $\{1,2,\ldots\}$ છે.
~~~

## Define precedence on the states as in the original. · line 39

~~~tex
  પણ તેમાં હોય. સમયની સ્થિતિ એક જ શ્રેણીમાં ફરી આવી શકે છે.
  તેથી બે સમય-સ્થાનો $(\sigma,i)$ અને $(\sigma,j)$ માટે
  $(\sigma,i) \prec_\sigma (\sigma,j)$ ત્યારે અને માત્ર ત્યારે જ
  જ્યારે $i<j$ કહીએ છીએ.
~~~

## Evaluate at a time relative to a history. Keep the authors’ explanation and omit the substitute atomic clauses. · line 46

~~~tex
અહીં સંબંધિત એક ફેરફાર એ છે કે નિદર્શ~$\mModel M$માં
!!a{formula}નું સત્ય ઇતિહાસ~$\sigma\in C$ અને તેમાંના
સૂચક~$i\in I_\sigma$ને અનુલક્ષીને ચકાસીએ છીએ.
અહીં વર્તમાન સ્થિતિ $t=s_i$ છે. !!{propositional
variable}s માટે $\mSat{M}{p}[\sigma,i]$ ત્યારે અને માત્ર ત્યારે જ
જ્યારે $s_i\in V(p)$. સત્યવિધેયી સંયોજકોના નિયમો
\olref[sem]{defn:tmodels} જેવા જ છે, પરંતુ તેમના દરેક ઉપસૂત્રનું
સત્ય એ જ $(\sigma,i)$એ ચકાસાય છે. આદિમ અચળોની અર્થવ્યાખ્યા પણ
બદલાતી નથી.
~~~

## Truth at a time and history in the stated order. · line 59

~~~tex
  નિદર્શ~$\mModel M$માં \emph{!!a{formula}~$!A$નું~$\sigma,i$એ સત્ય હોવું},
  સંજ્ઞામાં $\mSat{M}{!A}[\sigma,i]$:
~~~

## Future quantified over times, without the replacement index condition. · line 63

~~~tex
    !B}{$\mSat{M}{\indfrm}[\sigma,i]$ ત્યારે અને માત્ર ત્યારે જ જ્યારે
    $i<j$ ધરાવતા કોઈ $j\in I_\sigma$ માટે
    $\mSat{M}{!B}[\sigma,j]$.}
~~~

## Possibility quantified over histories in which the time occurs. · line 67

~~~tex
    !B}{$\mSat{M}{\indfrm}[\sigma,i]$ ત્યારે અને માત્ર ત્યારે જ જ્યારે
    કોઈ $\sigma' \in C$ અને $j\in I_{\sigma'}$ માટે
    $s'_j=s_i$ અને $\mSat{M}{!B}[\sigma',j]$.}
~~~

## Translate the short quotation in both tenses and its actual explanation. · line 75

~~~tex
દાખલા તરીકે, ``આ ઇતિહાસ-સ્થાન પછી $p$ બનશે નહીં, પણ સમાન
સ્થિતિ પરથી કોઈ સંભવિત આગળના માર્ગમાં બની શકે'' એ વાત
$\lnot \Ftemp p \land \Diamond \Ftemp p$ સૂત્રથી દર્શાવી શકીએ.
આ સૂત્ર એવા ઇતિહાસ-સ્થાને સત્ય હશે જ્યાં પછીના કોઈ પણ સૂચકે
$p$ સત્ય થતું નથી, પરંતુ સમાન વર્તમાન સ્થિતિ ધરાવતા કોઈ
વૈકલ્પિક ઇતિહાસ-સ્થાન પછી $p$ સત્ય થશે.
~~~
