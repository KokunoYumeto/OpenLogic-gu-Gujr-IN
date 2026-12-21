# content/normal-modal-logic/sequent-calculus/proofs-in-K.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b872da82742586d3ff46e421c9d30cd15d90cb0a72046c74c1d7763129c58c7c.

## Keep the introductory sentence alone, without defining the biconditional by abbreviation. · line 83

~~~tex
  અહીં~\Dual નું !!a{derivation} છે, જેમાં $!B \liff !C$ એ
  $(!B \lif !C) \land (!C \lif !B)$નું સંક્ષિપ્ત રૂપ છે.
~~~

## Retain the right negation labels and all premises, including both conditional introductions before the final conjunction. · line 85

~~~tex
  \begin{prooftree}
    \Axiom$!A \fCenter !A$
    \RightLabel{\LeftR{\lnot}}
    \UnaryInf$\lnot !A, !A \fCenter $
    \RightLabel{$\Diamond$}
    \UnaryInf$\Diamond\lnot !A, \Box !A \fCenter $
    \RightLabel{\RightR{\lnot}}
    \UnaryInf$\Box !A \fCenter \lnot\Diamond\lnot !A$
    \Axiom$!A \fCenter !A$
    \RightLabel{\RightR{\lnot}}
    \UnaryInf$\fCenter !A, \lnot !A $
    \RightLabel{\RightR{\Exchange}}
    \UnaryInf$\fCenter \lnot !A, !A $
    \RightLabel{$\Box$}
    \UnaryInf$\fCenter \Diamond\lnot !A, \Box !A$
    \RightLabel{\RightR{\Exchange}}
    \UnaryInf$\fCenter \Box !A, \Diamond\lnot !A$
    \RightLabel{\LeftR{\lnot}}
    \UnaryInf$\lnot\Diamond\lnot !A \fCenter \Box !A$
    \RightLabel{\RightR{\liff}}
    \BinaryInf$\fCenter \Box !A \liff \lnot\Diamond\lnot !A$ 
  \end{prooftree} 
~~~
