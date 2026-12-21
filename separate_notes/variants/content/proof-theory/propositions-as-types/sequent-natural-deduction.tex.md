# content/proof-theory/propositions-as-types/sequent-natural-deduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 db47a903f801c1895a75918a408ec503cdd8c585fdc914cee9aa32aeafb50ad9.

## Keep the repeated A in the first description, distinct from the restatement · line 23

~~~tex
નોંધો કે $\Gamma \Sequent !A \land !B$ હોય,
~~~

## Keep the repeated A in the first description, distinct from the restatement · line 25

~~~tex
અંતિમ !!{formula}~$!A \land !B$ ધરાવતી
~~~

## Preserve the proof tree, premise order, arrows and parentheses as in the actual source · line 130

~~~tex
\begin{prooftree}
  \Axiom$!B \fCenter !B$
  \Axiom$!B \fCenter !B$
  \Axiom$!A \fCenter !A$
  \UnaryInf$!A \fCenter !A \lor (!A \lif \lfalse)$
  \BinaryInf$!A, !B \fCenter \lfalse$
  \UnaryInf$!B \fCenter !A \lif \lfalse$
  \UnaryInf$!B \fCenter !A \lor (!A \lif \lfalse)$
  \BinaryInf$!B \fCenter \lfalse$
  \UnaryInf$\fCenter !B \lif \lfalse$
\end{prooftree}
~~~
