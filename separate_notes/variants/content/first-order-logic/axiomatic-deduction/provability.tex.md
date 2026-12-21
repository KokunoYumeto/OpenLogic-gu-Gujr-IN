# content/first-order-logic/axiomatic-deduction/provability.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3d90fbbe02558ed11ec8aae6319e1eb2f742a517722768c0e737cab71d9a12d4.

## In the second derivation preserve the assumption with negation and all four lines as printed, including the conclusion. Keep the alternative proof separate. · line 77

~~~tex
\item માનો કે $\Gamma_0 \cup\{!A\} \Proves \lfalse$.

\begin{derivation} 
1. & $\Gamma_0 \cup\{!A\} \Proves \lfalse$ & ધારણા \\
2. & $\Gamma_0 \Proves !A \lif \lfalse$ & નિગમન પ્રમેય\\
3. & $\Gamma_0 \Proves (!A \lif \lfalse) \lif \lnot !A$ & Ax0\\
4. & $\Gamma_0 \Proves \lnot !A$ & MP 2, 3 \\
~~~

## The first premise in the next sentence has no subscript. The derivation below uses a subscript. · line 86

~~~tex
\item માનો કે $\Gamma_0 \cup \{ !A \} \Proves \lfalse$ અને
~~~

## The original third line in the conjunction case contains the disjunction, as in Bengali and Marathi. Retain the prose following it. · line 127

~~~tex
3. & $\Gamma_0 \Proves !A$ & MP 1, 2 \\
~~~

## Both assumptions and all three lines in this derivation use subscript zero. The sentence after it uses the union. · line 139

~~~tex
\tagitem{defIf}{}{ \iftag{probIf}{કસરત.}{ એવો સામાન્ય સાન્ત
$\Gamma_0 \subseteq \Gamma$ પસંદ કરો કે $\Gamma_0 \Proves !A$ અને
$\Gamma_0 \Proves !A \lif !B $ બંને હોય.
~~~

## Both assumptions and all three lines in this derivation use subscript zero. The sentence after it uses the union. · line 149

~~~tex
કારણ કે $\Gamma_0 \subseteq \Gamma$,
~~~

## First item in the weak generalization proof has an unindexed A. · line 219

~~~tex
\item જો $!A_i$ સ્વયંસિદ્ધિ હોય, તો
~~~

## Keep x in the opening of the proof and c in the lemma and the following line. · line 267

~~~tex
\begin{proof} જો $x$ એ
$\Subst{!A}{y}{c}$માં
~~~
