# content/normal-modal-logic/syntax-and-semantics/substitution.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 5b3cb4e00a70b2a8e50fe4f0ded81f1592e54f3268871c3692e8f166710c6d1e.

## Keep the introductory description of a single variable. · line 13

~~~tex
!!a{formula}~$!A$માં એક કે વધુ !!{propositional variable}sનાં બધાં આવર્તનોને
તેમના અનુરૂપ !!{formula}sથી એકસાથે બદલીને મળતું પરિણામ એ~$!A$નો
~~~

## The case for box is present independently of its primitive flag. · line 62

~~~tex
    \tagitem{prvBox}{\indcase{!A}{\Box !B}{%
        $\SSubst{\indfrm}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}$ એ
        $\Box
        \SSubst{!B}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}.$ છે}}{}
~~~

## Keep the printed placement of the substitution and the unevaluated antecedent in each intermediate line. · line 91

~~~tex
    &\Subst{\bigl(\Diamond(p_2 \lif p_3) \lif
      \Box(\Diamond(p_2 \lif p_3) \land p_2)\bigr)}
      {\lnot\Box p_1}{p_2}, \text{ અર્થાત્,}\\
~~~

## Keep the printed placement of the substitution and the unevaluated antecedent in each intermediate line. · line 98

~~~tex
    &\Subst{\bigl(p_1 \lif \Box(p_1 \land \lnot\Box p_1)\bigr)}
      {\Diamond(p_2 \lif p_3)}{p_1}, \text{ અર્થાત્,}\\
~~~
