# content/proof-theory/sequent-calculus/quantifiers.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e839a38ae1c0ca0051834a080535a481b1b3e05f0e331c7a77d9a36d9adc0185.

## The authors do not state a closedness hypothesis · line 33

~~~tex
અને $t$~એ~$\pi$નું કોઈ આઇગનચલ ન ધરાવતું બંધ પદ હોય,
~~~

## The lemma ends with the displayed set notation · line 40

~~~tex
સંદર્ભો બહુગણો હોવાથી આ રૂપાંતરમાં દરેક આવૃત્તિ જળવાય છે.

~~~

## Keep induction as printed · line 128

~~~tex
$n$ પર પ્રબળ આગમનથી બતાવીએ કે $\pi$~ને
~~~

## Keep the original instruction · line 132

~~~tex
નહિતર સૌથી ઉપરનું અસ્વચ્છ આઇગનચલ-અનુમાન પસંદ કરો,
~~~

## Use the reason stated about the upper proof · line 146

~~~tex
પસંદ કરેલા અસ્વચ્છ અનુમાનની ઉપરના આઇગનચલ-અનુમાન સ્વચ્છ છે.
પસંદ કરેલું આઇગનચલ તેમાં બીજા અનુમાનનું આઇગનચલ નથી.
~~~

## Keep the exact count · line 163

~~~tex
મળેલી સાબિતીમાં વધુમાં વધુ $n-1$ અસ્વચ્છ આઇગનચલ-અનુમાનો છે,
~~~

## Preserve the authors’ right rule label in this tree as distinct from the surrounding prose · line 81

~~~tex
\[
    \AxiomC{}
    \RightLabel{$\pi'$}
    \Deduce$!A(s(c),c), \lforall[x][!A(x,c)], \Gamma(c) \fCenter \Delta'(c)$
    \RightLabel{\LeftR{\lforall}}
    \UnaryInf$\lforall[x][!A(x,c)], \Gamma(c) \fCenter \Delta'(c)$
    \DisplayProof
    \]
~~~

## Preserve the authors’ right rule label in this tree as distinct from the surrounding prose · line 93

~~~tex
\[
    \AxiomC{}
    \RightLabel{$\Subst{\pi'}{t}{c}$}
    \Deduce$!A(s(t),t), \lforall[x][!A(x,t)], \Gamma(t) \fCenter \Delta'(t)$
    \RightLabel{\LeftR{\lforall}}
    \UnaryInf$\lforall[x][!A(x,t)], \Gamma(t) \fCenter \Delta'(t)$
    \DisplayProof
    \]
~~~
