# content/first-order-logic/tableaux/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 a8afab8cd2cdb4b74fca9a66e9e1c4ed329327e95cc6695e559f4c8398b94239.

## The opening refers to a structure. The following definition distinguishes the two modes · line 34

~~~tex
પહેલાં આપણે !!a{signed
  formula}ને \iftag{FOL}{!!a{structure}}{!!a{valuation}}માં સંતોષવામાં આવે તેનો અર્થ
વ્યાખ્યાયિત કરીશું અને પછી દર્શાવીશું કે !!{tableau} બંધ હોય તો કોઈ
\iftag{FOL}{!!{structure}}{!!{valuation}} તેની બધી ધારણાઓને સંતોષતી નથી. ત્યાર પછી આ પરિણામમાંથી (1)--(3)
~~~

## Keep the incompatible pair on every branch without introducing other ways of closing a branch · line 68

~~~tex
દેખીતી રીતે સંતોષ્ય નથી: કોઈ \iftag{FOL}{!!{structure}}{!!{valuation}}
$\sFmla{\True}{!A}$ અને $\sFmla{\False}{!A}$ બંનેને સંતોષી શકે નહીં.
\iftag{prvTrue}{તે $\sFmla{\False}{\ltrue}$ને પણ સંતોષી શકે નહીં.}{}
\iftag{prvFalse}{તે $\sFmla{\True}{\lfalse}$ને પણ સંતોષી શકે નહીં.}{}
તેથી દરેક બંધ શાખા અસંતોષ્ય છે.
~~~

## Do not add an exception to this sentence. Retain the authors’ later Cut case · line 82

~~~tex
એ શાખા પરના !!{signed formula}sનો ગણ $\Gamma$ અને, \Cut{} સિવાય,
~~~

## Preserve B in the specified place at source line 128, leaving the adjacent instances in A unchanged · line 125

~~~tex
\item $\sFmla{\True}{\lforall[x][!A(x)]} \in \Gamma$ને
~~~

## Preserve B in the specified place at source line 136, leaving the adjacent instances in A unchanged · line 133

~~~tex
\item $\sFmla{\False}{\lforall[x][!A(x)]} \in \Gamma$ને
~~~

## Preserve B in the specified place at source line 140, leaving the adjacent instances in A unchanged · line 138

~~~tex
  $\Sat/{M}{\lforall[x][!A(x)]}$. આપણે દર્શાવવું છે કે
~~~

## Preserve B in the specified place at source line 144, leaving the adjacent instances in A unchanged · line 143

~~~tex
  $\Sat/{M}{\lforall[x][!A(x)]}$ જો અને માત્ર જો કોઈ $s$ માટે
~~~

## Preserve B in the specified place at source line 145, leaving the adjacent instances in A unchanged · line 144

~~~tex
  $\Sat/{M}{!A(x)}[s]$. હવે $\Struct{M'}$ એ $\Struct{M}$ જેવી જ હોય,
~~~
