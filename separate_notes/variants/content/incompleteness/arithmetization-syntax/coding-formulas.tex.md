# content/incompleteness/arithmetization-syntax/coding-formulas.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ec6616dc5d7898312678ce65aaa0cb9dfa335c6e69ea67860899eae406763ced.

## Keep the upper bound z less than x without the alternative sequence bound or a length condition · line 29

~~~tex
\item એવાં~$n$, $j < x$ અને~$z \le p_{k-1}^{k(x+1)}$,
  જ્યાં $k = \len{x}$, હોય કે $\len{z}=n$, દરેક~$i < n$ માટે
~~~

## Use the authors’ strict comparison with x. Translate the parenthesis as referring to the code of the sequence, as in the existing Bengali and Marathi texts. The English parenthesis reads “and indeed of the code of the sequence” before the displayed tuple. · line 57

~~~tex
માત્ર~$s$નાં ઉપસૂત્રોની બનેલી એવી શ્રેણી પસંદ કરો. જો $x$ એ~$s$નો કોડ
અને $k=\len{x}$ હોય, તો આ શ્રેણીની લંબાઈ કોઈ $m\leq k$ છે, દરેક કોડ
$\Gn{s_i}$ વધુમાં વધુ~$x$ છે અને શ્રેણીનો કોડ
$\tuple{\Gn{s_0},\dots,\Gn{s_{m-1}}}$ વધુમાં વધુ $p_{k-1}^{k(x+1)}$ છે.
~~~

## The exercise refers once to the first proof of the proposition concerning terms · line 64

~~~tex
પહેલી સાબિતીની રીત અનુસરીને
\olref[inc][art][frm]{prop:frm-primrec}ની
વિગતવાર સાબિતી આપો;
\olref[inc][art][trm]{prop:term-primrec}ની
પહેલી સાબિતી માર્ગદર્શક છે.
~~~

## Keep the printed FreeOcc test for Sent without a further conjunct or explanation · line 105

~~~tex
\begin{multline*}
\fn{Frm}(x) \land \bforall{i<\len{x}}{\bforall{z<x}{}}\\
(\bexists{j<z}{z=\Gn{\Obj v_j}} \lif \lnot\fn{FreeOcc}(x,z,i)).
\end{multline*}
~~~
