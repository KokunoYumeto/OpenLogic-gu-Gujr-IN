# content/proof-theory/sequent-calculus/rules-G3i.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 4ce69865775bcc54325fb28c50759780f05f0cc355fb51606e6c95519f24d857.

## Use the printed contexts on each disjunction-right premise and conclusion · line 42

~~~tex
\Axiom$\Gamma \fCenter !A$
\RightLabel{\RightR{\lor}}
\UnaryInf$ \Gamma \fCenter !A \lor !B$
\DisplayProof
\\[3ex]
\Axiom$\Gamma \fCenter !B$
\RightLabel{\RightR{\lor}}
\UnaryInf$ \Gamma \fCenter !A \lor !B$
\DisplayProof\\[3ex]
~~~

## Preserve G1m and G1i as printed in the G3i caption · line 89

~~~tex
ન્યૂનતમ કલન \Log{G3m}, \Log{G3i}ના અરિક્ત ઉત્તરાંગવાળા અંશનો
ઉપયોગ કરે છે, $\lnot !A$ને $!A\lif\lfalse$ તરીકે ગણે છે,
અને આદિમ નિષેધ-નિયમો તથા અસત્યતાનાં સ્વયંસિદ્ધો
$\lfalse,\Gamma\Sequent\Delta$ છોડે છે.}
~~~
