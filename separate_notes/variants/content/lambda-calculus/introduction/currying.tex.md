# content/lambda-calculus/introduction/currying.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 2b16ba46beef5609de67e7197e00a600e2f4f01635813942fac221e95dc99c7d.

## Use the original example and variables · line 41

~~~tex
$\lambd[x][\lambd[y][x]]$ને બે દલીલો પર લાગુ કરીએ.
અંદરના બંધ ચલનું નામ પહેલેથી~$v$ રાખીએ, જ્યાં~$v$ એ $x$થી જુદું હોય અને તેની મુક્ત હાજરી
$M$ કે~$N$માં ન હોય:
~~~

## Keep y in both steps of the original application · line 44

~~~tex
\begin{align*}
  (\lambd[x][\lambd[v][x]])MN
  \bredone & (\lambd[v][M])N \\
  \bredone & M
\end{align*}
~~~

## Separate the added renaming instruction · line 53

~~~tex
જરૂર હોય તો બંધ ચલોને નવાં નામ આપીને $x_1$, \dots,~$x_n$ પરસ્પર
જુદાં અને કોઈ પણ~$M_j$માં મુક્ત ન હોય એમ પસંદ કરીએ. હવે આ વિધેયને
~~~

## Use the authors’ display and last line · line 56

~~~tex
\begin{align*}
  & (\lambd[x_1][\lambd[x_2][\ldots\lambd[x_n][N]]]) M_1 \dots M_n \\
  \bredone {} & (\Subst{(\lambd[x_2][\ldots\lambd[x_n][N]])}{M_1}{x_1}) M_2
  \dots M_n\\
   \eqs {} & (\lambd[x_2][\ldots\lambd[x_n][\Subst{N}{M_1}{x_1}]]) M_2
            \dots M_n \\
  \vdots & \\
  \bredone {} &\Subst{\Subst{N}{M_1}{x_1}\ldots}{M_n}{x_n}
\end{align*}
~~~

## Keep the extra example about variable capture in the separate file · line 69

~~~tex
તાજાં નામ શા માટે જોઈએ તે પહેલાંના દાખલામાં જોઈ શકાય.
જો $M=y$ અને $N=z$ હોય અને અંદરના બંધ ચલનું નામ ન બદલીએ,
તો મુક્ત $y$ બંધાઈ જાય અને પરિણામ $z$ મળે. નામ બદલવાથી
આપણને જોઈએ તે મુક્ત $y$ મળે છે.

~~~

## Match the authors’ olfileid, preserving the language option. · line 9

~~~tex
\olfileid[gu]{lam}{int}{cur}
~~~
