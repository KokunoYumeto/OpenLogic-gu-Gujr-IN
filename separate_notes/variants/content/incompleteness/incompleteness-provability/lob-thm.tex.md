# content/incompleteness/incompleteness-provability/lob-thm.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 baf02753bb3e8efdabd42a729540f54e1a25ca0835752a6c47b8e2caa85e5a0c.

## Retain the opening statement and its argument without an added consistency assumption · line 17

~~~tex
સુસંગત સિદ્ધાંતમાં તે !!{derivable} નથી. કારણ કે જો $\Th{T} \Proves !G$, તો (a) !!{derivability} શરત~(1)થી $\Th{T} \Proves \OProv[\Th{T}](\gn{!G})$; અને (b) $\Th{T} \Proves !G$ તથા $\Th{T} \Proves \lnot \OProv[\Th{T}](\gn{!G}) \liff !G$ મળીને $\Th{T} \Proves \lnot \OProv[\Th{T}](\gn{!G})$ આપે. તેથી $\Th{T}$ અસુસંગત બને. હવે $\OProv[\Th{T}](y)$ના નિશ્ચિત-બિંદુની સ્થિતિ શું છે એ પૂછવું સ્વાભાવિક છે. એટલે એવું !!a{sentence}~$!H$ કે
~~~

## Keep the theorem as printed, without a new sentence about A · line 26

~~~tex
$\Th{T}$ એ $\Th{Q}$નું !!a{axiomatizable} વિસ્તરણ હોય અને $\OProv[\Th{T}](y)$ એ \olref[prc]{sec}ની શરતો P1--P3 સંતોષતું સૂત્ર હોય. $!A$ કોઈપણ વાક્ય હોય. જો $\Th{T}$ એ $\OProv[\Th{T}](\gn{!A}) \lif !A$ને !!{derive} કરે, તો હકીકતમાં $\Th{T}$ એ $!A$ને !!{derive} કરે છે.
~~~

## Keep the authors’ illustration without the added warning about reflection and informal self-reference · line 42

~~~tex
આ અનિયંત્રિત સ્વયંસંદર્ભ અને સત્યનો અનૌપચારિક
યુક્તિ-નમૂનો છે. નીચેની ઔપચારિક દલીલમાં
$\OProv[\Th{T}](\gn{!A})\lif !A$ સાબિતીક્ષમ હોવાની
પ્રમેયની ધારણા જરૂરી છે; તેને છોડીને મનગમતું
તારણ સાબિત થતું નથી.

~~~

## The exercise goes directly to the four statements · line 95

~~~tex
$\Th{T}$ એ સંગણનીય રીતે સ્વયંસિદ્ધીકૃત સિદ્ધાંત હોય અને $\OProv[\Th{T}]$ એ $\Th{T}$ માટેનો !!a{derivability} વિધેયધર્મ હોય. કોઈપણ વાક્ય~$!A$ માટે નીચેના ચાર દાવા વિચારો:
~~~

## Use plain T at the proof signs in the four statements and preserve the T macro in the subscripts · line 97

~~~tex
\item જો $\Th{T} \Proves !A$, તો $\Th{T} \Proves \OProv[\Th{T}](\gn{!A})$.
\item $\Th{T} \Proves !A \lif \OProv[\Th{T}](\gn{!A})$.
\item જો $\Th{T} \Proves \OProv[\Th{T}](\gn{!A})$, તો $\Th{T} \Proves !A$.
\item $\Th{T} \Proves \OProv[\Th{T}](\gn{!A}) \lif !A$.
~~~
