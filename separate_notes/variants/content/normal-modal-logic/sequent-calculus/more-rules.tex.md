# content/normal-modal-logic/sequent-calculus/more-rules.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e823b662eb6e83abde9f26cc4c929741fc66a3bca51e8383e9116bc6dcd4cd59.

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 174

~~~tex
      $\Log{T} = \Log{KT}$ & સ્વવાચક & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 179

~~~tex
      $\Log{D} = \Log{KD}$ & સિરિયલ & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 183

~~~tex
      $\Log{K4}$ & પરંપરિત & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 188

~~~tex
      $\Log{B} = \Log{KTB}$ & સ્વવાચક, & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 197

~~~tex
      $\Log{S4} = \Log{KT4}$ & સ્વવાચક, & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 206

~~~tex
      $\Log{S5} = \Log{KT5}$ & સ્વવાચક, & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The displayed proof goes directly from rule 5 to negation without another exchange. · line 274

~~~tex
    \RightLabel{\RightR{\Exchange}}
    \UnaryInf$ \fCenter \Box\lnot\Box\lnot!A, \Box\lnot!A$

~~~

## Keep the general A of the S5 example. The extra restriction to a propositional variable is separate. · line 301

~~~tex
અહીંના નિયમોથી મળતું \Log{S5} માટેનું સિક્વન્ટ કલન
\Cut{} નિયમ વિના પૂર્ણ નથી;
દાખલા તરીકે, પ્રતિજ્ઞાપન ચલ~$p$ માટે
\iftag{prvBox}{$\Diamond\Box p \lif p$}{$p \lif
\Box\Diamond p$} એ~$\Log{S5}$માં માન્ય છે, પણ આ
કલનમાં તેનું \Cut વિના પ્રમાણ નથી. અહીં મનસ્વી $!A$ માટે માન્ય,~\Cut વાપરતું !!a{derivation} છે:
~~~

## Restore both original derivations with Cut, their precise exchange label and premise order, and omit two extra exchanges. · line 307

~~~tex
\begin{prooftree}
\iftag{prvBox}{\iftag{prvDiamond}{% both [] and <> primitive
\Axiom$\Box !A \fCenter \Box!A$
\RightLabel{5$\Diamond$}
\UnaryInf$\Diamond\Box!A \fCenter \Box!A$

\Axiom$!A \fCenter !A$
\RightLabel{T$\Box$}
\UnaryInf$\Box!A \fCenter !A$
\RightLabel{\Cut}
\BinaryInf$\Diamond\Box!A \fCenter !A$
\RightLabel{\RightR{\lif}}
\UnaryInf$\fCenter \Diamond\Box!A \lif !A$
}{% only [] primitive
\Axiom$\Box !A \fCenter \Box!A$
\RightLabel{\RightR{\lnot}}
\UnaryInf$\fCenter \Box!A, \lnot\Box!A$
\RightLabel{5$\Box$}
\UnaryInf$\fCenter \Box!A, \Box\lnot\Box!A$
\RightLabel{\RightR{\Exchange}}
\UnaryInf$\fCenter \Box\lnot\Box!A, \Box!A$

\Axiom$!A \fCenter !A$
\RightLabel{T$\Box$}
\UnaryInf$\Box!A \fCenter !A$
\RightLabel{\Cut}
\BinaryInf$ \fCenter \Box\lnot\Box!A, !A$
\RightLabel{\RightR{\Exchange}}
\UnaryInf$ \fCenter !A, \Box\lnot\Box!A$
\RightLabel{\LeftR{\lnot}}
\UnaryInf$\lnot\Box\lnot\Box!A \fCenter !A$
\RightLabel{\RightR{\lif}}
\UnaryInf$\fCenter \lnot\Box\lnot\Box!A \lif !A$
}}{% only <> primitive
\Axiom$!A \fCenter !A$
\RightLabel{T$\Diamond$}
\UnaryInf$!A \fCenter \Diamond!A$

\Axiom$\Diamond !A \fCenter \Diamond!A$
\RightLabel{\LeftR{\lnot}}
\UnaryInf$\lnot\Diamond!A , \Diamond!A \fCenter$
\RightLabel{5$\Diamond$}
\UnaryInf$\Diamond\lnot\Diamond!A , \Diamond!A\fCenter$
\RightLabel{\LeftR{\Exchange}}
\UnaryInf$\Diamond!A, \Diamond\lnot\Diamond!A\fCenter $

\RightLabel{\Cut}
\BinaryInf$!A, \Diamond\lnot\Diamond!A\fCenter $
\RightLabel{\LeftR{\Exchange}}
\UnaryInf$\Diamond\lnot\Diamond!A, !A\fCenter $
\RightLabel{\RightR{\lnot}}
\UnaryInf$!A \fCenter \lnot\Diamond\lnot\Diamond!A$
\RightLabel{\RightR{\lif}}
\UnaryInf$\fCenter !A \lif \lnot\Diamond\lnot\Diamond!A$
}
\end{prooftree}
~~~
