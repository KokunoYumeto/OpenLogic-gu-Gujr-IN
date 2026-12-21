# content/computability/recursive-functions/trees.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 70937c75314230276c434dbf9c4545dd149994639434afbada5a760de216aff6.

## Use the stated level and distance measured in nodes in the induction · line 42

~~~tex
  શકીએ, જે મૂળથી વધુમાં વધુ $n$ કડીઓ દૂરનાં બધાં ઉપવૃક્ષોનો
  અનુક્રમ ગણે છે. મૂળથી $0$ કડી દૂરનાં~$t$નાં ઉપવૃક્ષોનો
  અનુક્રમ---અર્થાત્~$t$ના મૂળથી શરૂ થતો અનુક્રમ---માત્ર~$t$ ધરાવે છે.
  વૃક્ષ~$t$ના મૂળથી વધુમાં વધુ $n+1$ કડીઓ દૂરનાં બધાં ઉપવૃક્ષોનો
  અનુક્રમ મેળવવા, વધુમાં વધુ $n$ કડીઓ દૂરનાં ઉપવૃક્ષોના અનુક્રમ
  સાથે આ $n$ સ્તર સુધીનાં ઉપવૃક્ષોનાં બધાં તત્કાલ ઉપવૃક્ષોનો
  અનુક્રમ જોડીએ. આ બધાની યાદી બનાવવા નોંધો કે
~~~

## Restore the last index k and the original base and recursion for g · line 50

~~~tex
  પહેલાં $k$ ઘટકો પરનું જોડાણ $g_f(s, k) = f((s)_0) \concat
  \dots \concat f((s)_{k-1})$ પણ આદિમ પુનરાવર્તી છે; શૂન્ય
  ઘટકો માટે તે ખાલી અનુક્રમ છે:
    \begin{align*}
      g_f(s, 0) & = \emptyseq\\
      g_f(s, k+1) & = g_f(s, k) \concat f((s)_k)
    \end{align*}
~~~
