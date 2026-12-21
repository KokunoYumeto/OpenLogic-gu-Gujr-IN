# content/incompleteness/arithmetization-syntax/proofs-in-ax.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f2b9bdbff019ba72181eba97e0ac642ca03186dc589a6117f9c1e1c63e6ea42e.

## The original test of the schema uses Sent twice. · line 116

~~~tex
  \begin{multline*}
  \fn{IsAx}_{!B \lif (!C \lif !B)}(n) \defiff \bexists{b< n}{
    \bexists{c < n}{(\fn{Frm}(b) \land \fn{Frm}(c) \land {}}}\\ n =
  \Gn{(} \concat b \concat \Gn{\lif} \concat \Gn{(} \concat c \concat
  \Gn{\lif} \concat b \concat \Gn{))}).
  \end{multline*}
~~~

## Use the exclusion of c from B in the list of conditions below. · line 149

~~~tex
  એ~$!B$માં કે $!A(x)$માં ન આવતો હોય. આ ત્યારે
~~~

## B is described as a sentence. · line 152

~~~tex
  \item કોઈ !!a{formula}~$!B$ હોય,
~~~

## Keep the stated single free variable. · line 153

~~~tex
  \item કોઈ !!a{formula}~$!A(x)$ અને ચલ~$x$ હોય,
~~~

## Use the original final condition of the list. · line 159

~~~tex
  \item અને એ~$!B$માં કે $!A(x)$માં ન આવતું હોય.
~~~

## Restore the original bound for a without the added fresh-constant argument. · line 165

~~~tex
  નાની છે. જો $x$ એ~$!A(x)$માં મુક્ત રીતે આવે, તો અચળનો કોડ~$c$
  પંક્તિ~$j$ પરના આધારના કોડ કરતાં નાનો છે. નહિતર નવો અચળ $\Obj c_d$
  પસંદ કરી શકાય, કારણ કે સાબિતીમાં ચિહ્નોના બધા સૂચકો~$d$ કરતાં નાના
  છે. તેથી બંને કિસ્સામાં $c<1+\Gn{\Obj c_d}$ પૂરતું છે:
~~~

## Use the original QR bounds, Sent and Subst tests and the single symbol condition. Keep the alternative formula separately. · line 169

~~~tex
  \begin{multline*}
    \fn{QR}_1(d, i) \defiff \bexists{j<i}{}\bexists{b < (d)_i}{}\bexists{x <
        (d)_i}{}\\ \bexists{a < (d)_i}{}\bexists{c < 1+\Gn{\Obj c_d}}{(}
    \fn{Var}(x) \land \fn{Const}(c) \land {} \\
    (d)_i = \Gn{(} \concat
    b \concat \Gn{\lif} \concat \Gn{\lforall} \concat x \concat a
    \concat \Gn{)} \land {}\\
    (d)_j = \Gn{(} \concat b \concat
    \Gn{\lif} \concat \fn{Subst}(a,c,x) \concat \Gn{)} \land {}\\ \fn{Frm}(b) \land \fn{Frm}(a) \land {} \bforall{k <
      \len{b \concat a}}{(b \concat a)_k \neq (c)_0})
  \end{multline*}
~~~

## Preserve the order of variable and constant, the original substitution test and the comparison of every symbol of B with c. · line 180

~~~tex
  અહીં $c$ અને $x$ અનુક્રમે અચળ અને ચલને પદ તરીકે ગણતાં તેમની
  ગડેલ-સંખ્યાઓ છે; માત્ર તેમના ચિહ્નોના કોડ નથી. $!B$ અને $!A(x)$
  સૂત્રો છે તે તપાસીએ છીએ; બંને સૂત્રોના દરેક ચિહ્નને કોડ~$(c)_0$ ધરાવતા
  ચિહ્નથી જુદું રાખવાની શરતથી $c$ એ~$!B$ કે~$!A(x)$માં નથી તેની ખાતરી
  કરીએ છીએ.
~~~

## Retain the displayed definition of Deriv without adding SeqCode or a length condition. · line 193

~~~tex
  \begin{multline*}
  \fn{Deriv}(d) \defiff \fn{SeqCode}(d) \land \len{d}>0 \land {}\\
  \bforall{i < \len{d}}{\bigl(\fn{Frm}((d)_i) \land {}}\\
  (\fn{IsAx}((d)_i) \lor
    \fn{MP}(d,i) \lor \fn{QR}(d, i))\bigr)
  \end{multline*}
~~~

## Use a derivation from Gamma in the statement. Leave the transition to a conditional for the proof. · line 216

~~~tex
ત્યારે $\Prf[\Gamma](x, y)$ આદિમ
પુનરાવર્તી છે: અહીં~$x$ એ
મૂળ નિષ્કર્ષ~$!A$ માટે
$\Gamma$માંથી મળતાં સાન્ત
ધારણાવાક્યોને પૂર્વપક્ષ બનાવીને
રચાયેલા શરતી વાક્યની બંધ
!!a{derivation}~$\delta$નો સંકેત છે
અને $y$ એ મૂળ નિષ્કર્ષ~$!A$ની
ગડેલ-સંખ્યા છે.
~~~

## Retain the full biconditional and remove the added comparison with the English original from the reader. · line 232

~~~tex
પુનરાવર્તી છે. અહીં $y$ એ !!a{sentence}~$!A$ની ગડેલ-સંખ્યા છે અને
$x$ એ~$\Gamma$માંના પૂર્વપક્ષો તથા~$!A$ ઉત્તરપક્ષ ધરાવતા નેસ્ટેડ
શરતી વાક્યની ધારણારહિત !!{derivation}નો સંકેત છે. અંગ્રેજી મૂળની
શરૂઆતમાં $\Prf[\Gamma](x, y)$નો
આશય એવો આપ્યો છે કે
$y$ એ !!a{sentence}~$!A$ની
ગડેલ-સંખ્યા છે અને $x$ એ
$\Gamma$માંથી~$!A$ની
!!a{derivation}નો સંકેત છે. નીચેની
રચના જોકે પુરાવા-સંકેત માટે બંધ નિગમનનો
સંકેત લે છે; આ ભેદ ઉપર નોંધ્યો છે.
~~~

## Name Gamma in the additional justification of lines. · line 251

~~~tex
ધારણાગણ લેવાયો નથી. \QR{} વડે
~~~

## Keep the original two references to Gamma, without restricting them to a finite set. · line 254

~~~tex
અચળ~$c$ એ~$\Gamma$માંથી વપરાયેલી ધારણાઓના સાન્ત ગણમાં આવવો
જોઈએ નહીં એવી શરત પણ સામેલ નથી. એ સાન્ત આધારનો કોડ આપીને સીધી
તપાસ શક્ય છે; પરંતુ
~~~

## Avoid repeating the membership condition stated at the end of the list. · line 260

~~~tex
ત્યારે જ્યારે~$\Gamma$માંનાં
~~~

## The added conclusion about proof certificates is recorded separately. · line 279

~~~tex
નિગમન પ્રમેય ખાતરી આપે છે કે આવું પ્રમાણપત્ર ત્યારે અને માત્ર ત્યારે
અસ્તિત્વમાં હોય છે જ્યારે $\Gamma\Proves !A$.

~~~

## Keep the printed n index, Cond with three arguments, sequence bound and membership test. Retain the translated intertext. · line 287

~~~tex
\begin{align*}
  \fn{hCond}(s, y, 0) & = y \\
  \fn{hCond}(s, y, n+1) & = \Gn{(} \concat (s)_{\len{s}\tsub(n+1)} \concat \Gn{\lif}
  \concat \fn{hCond}(s, y, n) \concat \Gn{)}\\
  \fn{Cond}(s, y) & = \fn{hCond}(s, y, \len{s})\\
  \intertext{તેથી $\Prf[\Gamma](x, y)$ને આ પ્રમાણે વ્યાખ્યાયિત કરી શકીએ:}
  \Prf[\Gamma](x, y) & \defiff \fn{Sent}(y) \land
    \bexists{s < \fn{sequenceBound}(x,x)+1}{(} \\
  &\qquad \fn{SeqCode}(s) \land {} \\
  &\qquad (x)_{\len{x}-1} = \fn{Cond}(s,y) \land {} \\
  &\qquad\bforall{i<\len{s}}{R_\Gamma((s)_i)} \land {} \\
  &\qquad\fn{Deriv}(x)).
\end{align*}
~~~
