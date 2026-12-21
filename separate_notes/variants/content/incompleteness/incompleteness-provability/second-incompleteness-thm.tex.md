# content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 165a355cbc9bbc0c61e2516f0eb2ae0c6ba3c2c8d7ef4cffe42bd928fbf879e2.

## Put the proof of zero equals one back in the initial statement of consistency and leave the alternative definition with falsity outside · line 13

~~~tex
$\Th{PA}$ પોતાની સુસંગતતા સાબિત કરતું નથી એવો દાવો કેવી રીતે વ્યક્ત કરવો? $\Th{PA}$ અસુસંગત છે એમ કહેવું એટલે $\Th{PA} \Proves \eq[0][1]$ એમ કહેવું. તેથી તેની સુસંગતતાનું વિધાન $\OCon[\Th{PA}]$ આપણે !!{sentence} $\lnot\OProv[\Th{PA}](\gn{\lfalse})$ લઈ શકીએ: અહીં બંને વિરોધાભાસ સમકક્ષ છે. પછીનું પ્રમેય આપણને જોઈતું પરિણામ આપે છે.
~~~

## The prose uses Prov here, while the preceding display uses OProv · line 26

~~~tex
હવે માનો કે $\Th{PA}$ એ $\OCon[\Th{PA}]$ને !!{derive} કરે છે. ત્યારે તે $\lnot\OProv[\Th{PA}](\gn{!G_\Th{PA}})$ને પણ !!{derive} કરે છે. પરંતુ $!G_\Th{PA}$ ગડેલનું વાક્ય હોવાથી આ $!G_\Th{PA}$ની સમકક્ષ છે. તેથી $\Th{PA}$ એ $!G_\Th{PA}$ને !!{derive} કરે છે.
~~~

## Go directly to the display after suppressing the subscripts. Set the added discussion of equivalent statements of consistency aside · line 31

~~~tex
$\Th{PA}$ એ $\eq[0][1]\liff\lfalse$ સાબિત કરતું હોવાથી, શરતો P1 અને P2
તેમનાં સાબિતીક્ષમતા-વિધાનોની અનુરૂપ સમકક્ષતા આપે છે. તેથી $\Th{PA}$
એ $\OCon\liff\lnot\OProv(\gn{\lfalse})$ સાબિત કરે છે.

~~~

## G2-9 uses the identity sign with contraposition as printed · line 60

~~~tex
  & \qquad\text{\olref{G2-8}નું પ્રતિધનાત્મક રૂપ અને સાબિતીક્ષમ સમકક્ષતા}\notag \\
  & \qquad\text{$\OCon \liff \lnot \OProv(\gn{\lfalse})$ પરથી}\notag \\
~~~

## The abstract formulation goes directly from the introductory line to the theorem · line 68

~~~tex
આ સ્વરૂપમાં $\OCon[\Th{T}]$નો ચોક્કસ અર્થ
$\lnot\OProv[\Th{T}](\gn{\lfalse})$ છે.

~~~

## Retain the literal T in the final consistency expression · line 73

~~~tex
$\Th{T}$ એ $\Th{Q}$નું કોઈ સુસંગત, !!{axiomatized} વિસ્તરણ હોય અને $\OProv[\Th{T}](y)$ એ $\Th{T}$ માટે !!{derivability} શરતો P1--P3 સંતોષતું કોઈ સૂત્ર હોય. તો $\Th{T}$ એ $\OCon[\Th{T}]$ને !!{derive} કરતું નથી.
~~~

## The authors proceed straight from the general theorem to the exercise. Preserve the separate added argument outside the translation · line 75

~~~tex
\begin{proof}
નિશ્ચિત-બિંદુ લેમ્માથી $\Th{T}\Proves
!G\liff\lnot\OProv[\Th{T}](\gn{!G})$ એવું વાક્ય
લો. જો $\Th{T}\Proves !G$ હોય તો P1થી તે
$\OProv[\Th{T}](\gn{!G})$ને પણ સાબિત કરે; બીજી
બાજુ સમકક્ષતાથી તે તેનો નિષેધ સાબિત કરે. તેથી
સુસંગતતા મુજબ $\Th{T}\Proves/ !G$.
ઉપરની દસ પંક્તિની ઔપચારિક દલીલમાં $\Th{PA}$ને
$\Th{T}$થી બદલીને, એ જ P1--P3 અને સમકક્ષતા
વાપરીને $\Th{T}\Proves\OCon[\Th{T}]\lif !G$
મળે છે. તેથી $\Th{T}$ સુસંગતતાનું આ વિધાન સાબિત
કરે તો $!G$ પણ સાબિત કરે, જે અશક્ય છે.
\end{proof}

~~~
