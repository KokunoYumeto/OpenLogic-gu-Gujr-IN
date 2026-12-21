# content/computability/recursive-functions/sequences.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 535e9db8ab035a8925c190ca5754fb0f8b651fe44c7af785d773413ec46dd145.

## Keep the two original codes for the empty sequence, without an additional validity test · line 119

~~~tex
દરેક પ્રાકૃતિક સંખ્યા કોઈ અનુક્રમનો કોડ નથી. આદિમ પુનરાવર્તી વિધેય
$\fn{Seq}(s)$ આ તપાસે છે:
\[
\fn{Seq}(s) \defiff s=0 \lor
  s=\prod_{i<\len{s}} p_i^{(s)_i+1}.
\]
ખાલી ગુણાકાર $1$ છે, તેથી ખાલી અનુક્રમના બંને કોડ સામેલ થાય છે.
આ સમાનતા વધારાના અવિભાજ્ય અવયવો અને અવિભાજ્ય સંખ્યાઓના શરૂઆતના
અનુક્રમમાં ખાલી જગ્યાઓને બાકાત રાખે છે.


~~~

## Use the given bound with no additional case for zero length · line 158

~~~tex
\[
\fn{sequenceBound}(x,k) =
\begin{cases}
  1 & \text{જો $k=0$ હોય},\\
  p_{k-1}^{k \cdot (x+1)} & \text{જો $k\geq 1$ હોય}.
\end{cases}
\]
~~~

## Retain the original concatenation formula, including both quantifiers and their grouping · line 172

~~~tex
ક્યાં સુધી શોધવું તેની સીમા લખવી પૂરતી છે. જોકે શોધમાં મળતી સંખ્યા
ખરેખર અનુક્રમનો કોડ છે તે પણ ચકાસવું પડે. નીચેનો સંબંધ આદિમ
પુનરાવર્તી છે (ખાલી ગુણાકારનું મૂલ્ય $1$ લઈએ):
\[
  \fn{SeqCode}(v) \defiff v=0 \lor
  v=\prod_{i<\len{v}}p_i^{(v)_i+1}.
\]
અહીં $0$ અને $1$ બંને ખાલી અનુક્રમના કોડ છે; બાકીના સ્વીકારેલા
કોડમાં શરૂઆતની અવિભાજ્ય સંખ્યાઓના સતત, ધન ઘાતો જ હોય છે. હવે
\[
  B(s,t)=\fn{sequenceBound}(s+t,\len{s}+\len{t})
\]
રાખીએ. $t$ ખાલી હોય ત્યારે પહેલેથી આપેલી પુનરાવર્તી વ્યાખ્યા
પ્રમાણે પરિણામ $s$ છે. બાકી કિસ્સામાં નીચેની સીમિત શોધ ચાલે છે:
\[
  \fn{concat}(s,t)=
  \begin{cases}
    s & \text{જો $\len{t}=0$ હોય},\\
    c(s,t) & \text{અન્યથા},
  \end{cases}
\]
\begin{align*}
  c(s,t) = {} & \bmin{v < B(s,t)}{} \\
  & \quad\bigl(\fn{SeqCode}(v) \land
      \len{v} = \len{s} + \len{t} \land {}\\
  & \qquad \bforall{i < \len{s}}{((v)_i = (s)_i)} \land {}\\
  & \qquad \bforall{j < \len{t}}{((v)_{\len{s}+j} = (t)_j)}\bigr).
\end{align*}
જ્યારે $s$ અને $t$ અનુક્રમોના કોડ હોય અને $t$ બિનખાલી હોય, ત્યારે
જોડાયેલા અનુક્રમનો એકમાત્ર કોડ આ શરતો સંતોષે છે. તેના દરેક ઘટકનું
મૂલ્ય $s+t$થી નાનું છે; તેથી તેનો કોડ $B(s,t)$થી નાનો છે અને શોધમાં
મળી આવે છે. $\fn{SeqCode}$, બે સીમિત સર્વપરિમાણકો અને સીમા-વિધેય
આદિમ પુનરાવર્તી હોવાથી આ વ્યાખ્યા પણ આદિમ પુનરાવર્તી છે.
~~~

## Keep the domain wording of the original subsequence exercise · line 225

~~~tex
  $i+n\leq\len{s}$ હોય ત્યારે $s$ના $i$મા ઘટકથી શરૂ થતો લંબાઈ~$n$નો
  ઉપઅનુક્રમ અને અન્યથા $0$ આપતું વિધેય $\fn{subseq}(s, i, n)$ આદિમ
  પુનરાવર્તી છે.
~~~
