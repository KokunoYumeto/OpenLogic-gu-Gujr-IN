# content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 440430ed3d479f6b20c7c1135785cf49342c73f2c8512cc86e6af26f64a3a26c.

## Use the stated hypothesis of the lemma · line 32

~~~tex
  \ollabel{lem:comp} ધારો કે સર્વત્ર વ્યાખ્યાયિત
~~~

## Use the original list of component functions · line 34

~~~tex
  સર્વત્ર વ્યાખ્યાયિત $n$-સ્થાનીય વિધેયો $g_0, \dots, g_{k-1}$ અનુક્રમે
~~~

## Separate the condition about free variables · line 43

~~~tex
  નવા બાંધનાર~$x_0,\ldots,x_{n-1}$ એકબીજાથી જુદા તથા
  $F,G_0,\ldots,G_{k-1}$ના બધા મુક્ત ચલોથી તાજા છે.

~~~

## Preserve the hypotheses as the authors state them · line 64

~~~tex
  ધારો કે $f$ એ સર્વત્ર વ્યાખ્યાયિત $n$-સ્થાનીય વિધેય
  અને~$g$ એ સર્વત્ર વ્યાખ્યાયિત
~~~

## Separate the condition on the binders in the construction · line 86

~~~tex
  નીચેના બાંધનાર~$x,y,p$ એકબીજાથી જુદા અને~$F,G$ના
  બધા મુક્ત ચલોથી તાજા પસંદ કરીએ છીએ.

~~~

## Keep the parentheses, abstraction syntax and entire final display as printed · line 148

~~~tex
  \begin{align*}
    H\,\num n\,\num m &\ident (\lambd[x][\lambd[y][\fn{Snd} (y
        (\lambd[p][\tuple{\fn{Succ} (\fn{Fst}\, p), (G\, x\,
          (\fn{Fst}\, p)\, (\fn{Snd}\, p))}]) \tuple{\num{0}, F x})]])\\
    & \qquad\,\num n\, \num m\\
    & \red \fn{Snd} (\num m \,
    \underbrace{(\lambd[p][\tuple{\fn{Succ} (\fn{Fst}\, p), (G \,\num n\,
      (\fn{Fst}\, p) (\fn{Snd}\, p))}])}_{D_n} \tuple{\num{0}, F \num n})\\
    & \ident \fn{Snd} (\num m \, D_n\, \tuple{\num{0}, F \num n})\\
    & \red \fn{Snd} \, (D_n^m \tuple{\num{0}, F \num n})\\
    & \red \fn{Snd} \,\tuple{\num{m}, \num{h(n, m)}} \\
    & \red \num{h(n,m)}.
  \end{align*}
~~~
