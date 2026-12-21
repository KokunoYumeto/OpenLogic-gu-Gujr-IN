# content/first-order-logic/sequent-calculus/provability-consistency.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f16f40442eb9e9cec69b358185cd63791aa166e0db1e3f985e576d25f47b64cf.

## First direction with the context as printed · line 53

~~~tex
પહેલાં માનો કે $\Gamma \Proves !A$. સાન્ત ઉપગણ
$\Gamma_0 \subseteq \Gamma$ અને $\Gamma_0 \Sequent !A$ની
!!a{derivation}~$\pi_0$ પસંદ કરો. તેમાં $\LeftR{\lnot}$ નિયમ ઉમેરીએ તો
$\lnot !A, \Gamma_0 \Sequent \quad$ની !!a{derivation} મળે છે;
તેથી $\Gamma \cup \{\lnot !A\}$ અસુસંગત છે.
~~~

## Converse with the same context as printed · line 59

~~~tex
જો $\Gamma \cup \{\lnot !A\}$ અસુસંગત હોય, તો તેની સાન્ત સાક્ષી પસંદ કરો.
જરૂર પડે તો શિથિલીકરણ અને વિનિમય વાપરવાથી કોઈ સાન્ત
$\Gamma_0 \subseteq \Gamma$ માટે $\lnot !A, \Gamma_0 \Sequent \quad$ની
!!a{derivation}~$\pi_1$ મળે છે. નીચે આપેલું $\Gamma_0 \Sequent !A$નું
!!a{derivation} છે અને તેથી તે $\Gamma \Proves !A$ની સાક્ષી આપે છે:
~~~

## Contexts in the proof by cut · line 64

~~~tex
\begin{prooftree}
  \Axiom$!A \fCenter !A$
  \RightLabel{\RightR{\lnot}}
  \UnaryInf$\fCenter !A, \lnot !A$
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$\lnot !A, \Gamma_0 \fCenter$
  \RightLabel{\Cut}
  \BinaryInf$\Gamma_0 \fCenter !A$
\end{prooftree}
~~~
