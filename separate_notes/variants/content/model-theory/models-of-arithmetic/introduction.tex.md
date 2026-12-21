# content/model-theory/models-of-arithmetic/introduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ca3b56acaac00181cc74c2b896f1e23274a5e598f7ebdff040c2030d2a892fa0.

## Reproduce the two arguments and the four rows in the original interpretation on strings · line 29

~~~tex
\begin{align*}
  \Assign{\Obj{0}}{M} & = \emptyset\\
  \Assign{\prime}{M}(s) & = s \concat a\\
  \Assign{+}{M}(a^n, a^m) & = a^{n + m}\\
  \Assign{\times}{M}(a^n, a^m) & = a^{nm}\\
  \Assign{<}{M} & = \Setabs{\tuple{a^n,a^m}}{n,m\in\Nat\text{ અને }n<m}
\end{align*}
~~~

## Keep the scope of the non-standard model assertion exactly as introduced · line 51

~~~tex
પરંતુ $\Th{Q}$ને સંતોષતા અપ્રમાણભૂત નિદર્શોમાં એવું નથી: જો
$\Sat{M}{\Th{Q}}$ અને $\Struct{M}$ અપ્રમાણભૂત હોય,
~~~

## Keep the argument list of the proof predicate at this occurrence · line 70

~~~tex
$\lexists[x][\OPrf[\Th{PA}](x,\gn{\lfalse})]$ને સત્ય બનાવતા સાક્ષીનું
~~~
