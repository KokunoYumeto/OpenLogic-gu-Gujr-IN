# content/lambda-calculus/syntax/term-revisited.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 02fb4ceb53b52ee10dd7ac6f8d9b05c66e3b6e91c793bd397a35f61ae3ddcfbd.

## Preserve the reason given by the authors · line 38

~~~tex
આ વ્યાખ્યાઓ સુવ્યાખ્યાયિત છે, કારણ કે $\alpha$-રૂપાંતરણ
રચના સાથે સુસંગત છે.
~~~

## Use the original notation · line 43

~~~tex
  $\FV{M}$, એ $\FV{\rep{M}}$ તરીકે વ્યાખ્યાયિત થાય છે.
~~~

## Use the equality as printed · line 47

~~~tex
$\FV{\rep{M}[0]} = \FV{\rep{M}[1]}$.
~~~

## Translate the actual definition of substitution without a further characterization · line 52

~~~tex
  $\Subst{M}{R}{y}$, એ એવા કોઈપણ $\rep{M}$ અને
  $\rep{R}$ માટે $\Subst{\rep{M}}{\rep{R}}{y}$ને
  સમાવતો $\alpha$-સામ્ય વર્ગ છે, જેના માટે અંદરનું
  સ્થાનાપન્ન વ્યાખ્યાયિત હોય.
~~~

## Retain the printed equations including the grouping · line 61

~~~tex
\begin{align}
  \Subst{(\lambd[x][x])}{y}{x} & \ollabel{eq:1}\\
  &= \Subst{(\lambd[z][z])}{y}{x} \ollabel{eq:2}\\
  &= \lambd[z][\Subst{z}{y}{x}] \\
  &= \lambd[z][z]
\end{align}
~~~

## Restore the expression as typeset in the original · line 76

~~~tex
$\Subst{(\lambd[x][N])}{R}{y}$ દેખાય ત્યારે
~~~

## Keep the notation for free variables · line 78

~~~tex
$x \neq y$ અને $x \notin \FV{R}$.
~~~
