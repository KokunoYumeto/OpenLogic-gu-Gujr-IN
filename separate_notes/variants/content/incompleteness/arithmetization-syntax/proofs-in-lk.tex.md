# content/incompleteness/arithmetization-syntax/proofs-in-lk.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 915ce31aaec75df8b53372173a10eaeef4e9bed796e75c8a764796aef8dc5e4c.

## Both immediate subproofs are named together here without a separate clause for binary inferences · line 50

~~~tex
  $\pi_1$ તથા, લાગુ પડે ત્યારે, $\pi_2$
  છેલ્લા અનુમાનના આધાર-સિક્વન્ટોમાં
  પૂરાં થતાં સીધાં ઉપપ્રમાણો હોય,
  તો અનુક્રમે $\Gn{\pi}$ આ છે:
~~~

## Keep the first projection name as printed. Leave EndSequent in the later tests · line 119

~~~tex
$\fn{EndSequent}(p) = (p)_{(p)_0+1}$
~~~

## The last rule is introduced without a restriction in this sentence · line 121

~~~tex
આરંભિક સિક્વન્ટ સિવાયના કિસ્સામાં

~~~

## The proposed default value of the last rule is separate · line 124

~~~tex
આરંભિક સિક્વન્ટના કિસ્સામાં આ વિધેયને
ઇચ્છીએ તો શૂન્ય મૂલ્ય આપીને સર્વત્ર
વ્યાખ્યાયિત કરી શકીએ.

~~~

## Keep the alternative SentSeq and Node definitions out of the proposition · line 146

~~~tex
અહીં $\fn{SentSeq}(u)$ એ $\fn{Seq}(u)\land\bforall{i<\len{u}}{\fn{Sent}((u)_i)}$
નો સંક્ષેપ છે. આદિમ પુનરાવર્તી વિધેય $\fn{Node}(p)$ પણ વાપરીશું:
\begin{multline*}
\fn{Seq}(p)\land\fn{Sequent}(\fn{EndSequent}(p))\land{}\\
[((p)_0=0\land\len{p}=2)\lor
 ((p)_0=1\land\len{p}=4)\lor{}\\
 ((p)_0=2\land\len{p}=5)].
\end{multline*}
તે નિર્ધારિત ટપલ-આકાર અને અંતિમ સિક્વન્ટ તપાસે છે; અનુમાન અને તેના
ઉપનિગમનોની યોગ્યતા અલગથી તપાસાય છે.


~~~

## The conjunction case starts with the four bounded witnesses, without new Node or type tests · line 235

~~~tex
\begin{align*}
& \fn{Node}(p)\land\fn{Node}((p)_1)\land\fn{Node}((p)_2)\land{}\\
& \bexists{g < p}{\bexists{d < p}{\bexists{a < p}{\bexists{b < p}{\quad}}}} \\
& \qquad \fn{SentSeq}(g)\land\fn{SentSeq}(d)\land
  \fn{Sent}(a)\land\fn{Sent}(b)\land{}\\
& \qquad \fn{EndSequent}(p) = 
  \tuple{g, d \concat 
    \tuple{\Gn{(} \concat a \concat \Gn{\land} \concat b \concat \Gn{)}}} \land {} \\
& \qquad \fn{EndSequent}((p)_1) = \tuple{g, d \concat \tuple{a}} \land {}\\
& \qquad \fn{EndSequent}((p)_2) = \tuple{g, d \concat \tuple{b}} \land {}\\
& \qquad (p)_0 = 2 \land \fn{LastRule}(p) = 10.
\end{align*}
~~~

## The added NodeCode specification and its display are separate · line 295

~~~tex
અહીં નોડનો સંકેત નીચેના ત્રણ ચોક્કસ સ્વરૂપોમાંથી
એક હોવો પણ જરૂરી છે. આ શરતને
$\fn{NodeCode}(p)$ કહીએ:
\begin{multline*}
[(p)_0=0 \land p=\tuple{0,\fn{EndSequent}(p)}] \lor {}\\
[(p)_0=1 \land p=\tuple{1,(p)_1,\fn{EndSequent}(p),\fn{LastRule}(p)}] \lor {}\\
[(p)_0=2 \land p=\tuple{2,(p)_1,(p)_2,\fn{EndSequent}(p),\fn{LastRule}(p)}].
\end{multline*}

~~~

## Keep the authors’ length and concatenation test for Sequent · line 129

~~~tex
\begin{multline*}
  \fn{SeqCode}(s) \land \len{s} = 2 \land {}\\
  \fn{SeqCode}((s)_0) \land \fn{SeqCode}((s)_1) \land {}\\
  \bforall{i<\len{(s)_0} + \len{(s)_1}}{\fn{Sent}(((s)_0 \concat (s)_1)_i)}
\end{multline*}
~~~

## The authors say term without an extra closedness condition · line 170

~~~tex
  અથવા કોઈ બંધ પદ~$t$ માટે
~~~

## The authors say term without an extra closedness condition · line 268

~~~tex
ચલ~$x$, બંધ પદ~$t$ અને શ્રેણીઓ
~~~

## Use the two initial sequent clauses in the original, including Term in the reflexivity clause. Keep the two optional cases outside · line 176

~~~tex
  \begin{align*}
  \bexists{x < s}{} (\fn{Sent}(x) & \land
  s = \tuple{\tuple{x},\tuple{x}})
  \lor {}\\
  \bexists{t<s}{} (\fn{ClTerm}(t) & \land
  s = \tuple{0, \tuple{\Gn{{\eq}(} \concat t \concat \Gn{,} \concat t \concat \Gn{)}}})
  \iftag{prvTrue}{\\
  {}\lor s &= \tuple{0,\tuple{\Gn{\ltrue}}}}{}
  \iftag{prvFalse}{\\
  {}\lor s &= \tuple{\tuple{\Gn{\lfalse}},0}}{}.
  \end{align*}

  \iftag{prvTrue}{સત્યનો આરંભિક સિક્વન્ટ પણ સામેલ છે.}{}
  \iftag{prvFalse}{અસત્યનો આરંભિક સિક્વન્ટ પણ સામેલ છે.}{}
~~~

## Restore the exact definition for existential right, with the original five witnesses · line 278

~~~tex
\begin{align*}
  & \fn{Node}(p)\land\fn{Node}((p)_1)\land{}\\
  & \bexists{g<p}{\bexists{d<p}{\bexists{a<p}{\bexists{x<p}{\bexists{t<p}{\quad}}}}}\\
  & \qquad \fn{SentSeq}(g)\land\fn{SentSeq}(d)\land
  \fn{Frm}(a)\land\fn{Var}(x)\land\fn{ClTerm}(t)\land{}\\
  & \qquad \fn{EndSequent}(p) = 
  \tuple{
    g,
    d \concat \tuple{\Gn{\lexists} \concat x \concat a}
  } \land {}\\
  & \qquad \fn{EndSequent}((p)_1) = 
  \tuple{
    g,
    d \concat \tuple{\fn{Subst}(a, t, x)}
  } \land {}\\
  & \qquad (p)_0 = 1 \land \fn{LastRule}(p) = 18.
\end{align*}
~~~

## The test for Correct starts with Sequent, without a new code or arity test · line 305

~~~tex
\begin{multline*}
  \fn{NodeCode}(p) \land \fn{Sequent}(\fn{EndSequent}(p)) \land {}\\ 
  [(\fn{LastRule}(p) = 1 \land 
  \fn{FollowsBy}_{\LeftR\Weakening}(p)) \lor \dots \lor {}\\
  (\fn{LastRule}(p) = 20 \land \fn{FollowsBy}_{\eq}(p)) \lor {}\\
  (p)_0 = 0 \land \fn{InitSeq}(\fn{EndSequent}(p))]
\end{multline*}
~~~

## The explanation of the first line refers to d · line 312

~~~tex
પહેલી પંક્તિથી~$p$નું અંતિમ સિક્વન્ટ
~~~

## Preserve the printed argument d preceding the condition on subtrees of p · line 351

~~~tex
  $\fn{Deriv}(p)$ ત્યારે અને માત્ર ત્યારે,
~~~

## Keep x in this prose formula before the final display with y · line 397

~~~tex
\land ((\fn{EndSequent}(x))_1)_0 = y$
~~~
