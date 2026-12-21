# content/turing-machines/undecidability/verification.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 711155aa669acc857533c4c1267a5c97eace5df3dde11c17f10007d6d7bb4576.

## Letter in the description of the converse · line 64

~~~tex
ત્યારે જ્યારે~$M$ ઇનપુટ~$w$ પર~$n$ પગલાં ચાલ્યા
~~~

## Rightmost non-blank square · line 86

~~~tex
અને~$k$ એ આખા ઇનપુટ શબ્દ~$w$ની લંબાઈ તથા સમય~$n$ સુધી
હેડે મુલાકાત લીધેલા સૌથી જમણા ખાનાનો સૂચક (પ્રારંભિક સ્થાન~$1$ સહિત)
એ બેમાંથી મોટું છે.
~~~

## State and symbol in the disjunction · line 114

~~~tex
કારણ કે $\tuple{q,\sigma} \in X$ હોવાથી
$\Obj Q_q(\num{m}, \num{n}) \land
\Obj S_{\sigma}(\num{m}, \num{n}) \Entails
\bigvee_{\tuple{q, \sigma} \in X}
(\Obj Q_q(\num{m}, \num{n}) \land
\Obj S_{\sigma}(\num{m}, \num{n}))$.
~~~

## Time condition in the configuration lemma · line 131

~~~tex
દરેક~$n$ માટે, $M$ જો~$n$ પગલાં પૂરાં થાય તે
પહેલાં અટક્યું ન હોય, તો
~~~

## Scope and end of the induction basis · line 137

~~~tex
ગાણિતિક અનુમાનનો આધાર: $n = 0$ અને $w$ ખાલી ન હોય, તો
$!C(M, w, 0)$ના સંયોજકો $!T(M, w)$ના સંયોજકો છે. $w$ ખાલી હોય,
તો $k=1$. ઇનપુટના પાછળના ખાલી ભાગનું સ્વયંસિદ્ધ વાક્ય અને
$\num{0}<\num{1}$ મળીને $\Obj S_\TMblank(\num{1},\num{0})$ આપે છે.
સંક્રામકતાથી $\num{1}<x\lif\num{0}<x$ મળે છે, તેથી એ જ
ઇનપુટના પાછળના ભાગનું સ્વયંસિદ્ધ વાક્ય~$\num{1}$ની આગળના ભાગનો
સંયોજક પણ આપે છે. આમ બંને કિસ્સામાં $!T(M,w)$માંથી બધા સંયોજકો ફલિત થાય છે.
~~~

## Premises of the exercise · line 298

~~~tex
$!A(\num{m}, \num{n})$ તથા $!T(M,w)$માંના $<$ માટેનાં
અનુગામી-વૃદ્ધિ અને સંક્રામકતાનાં સ્વયંસિદ્ધ વાક્યોમાંથી
~~~

## Range of times in the proof of validity · line 323

~~~tex
\olref{lem:config}થી જાણીએ છીએ કે પ્રથમ
અટકવાના સમય સુધીનાં દરેક~$n$ માટે
~~~

## Time in the induction step · line 151

~~~tex
માનો કે $n \ge 0$ અને ઇનપુટ~$w$ પર શરૂ થયેલું
~~~

## Conjunction after moving right · line 198

~~~tex
& \qquad\bigwedge_{\substack{0\le i\le k\\i\ne m}}
  \Obj S_{\sigma_i}(\num{i}, \num{n}') \land {}\\
~~~

## Instruction for moving left · line 252

~~~tex
  S_{\sigma'}(x', y') \land !A(x', y))) \land {}\\
& \lforall[y][((\Obj Q_{q}(\num{0}, y) \land \Obj S_{\sigma}(\num{0},
    y)) \lif {}]\\
& \qquad (\Obj Q_{q'}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0}, y')
  \land !A(\num{0}, y)))
~~~

## Instance of the first conjunct · line 264

~~~tex
\num{n}') \land !A(\num{l}', \num{n}))
~~~

## Instance of the second conjunct · line 268

~~~tex
& ((\Obj Q_{q}(\num{0}, \num{n}) \land \Obj S_{\sigma}(\num{0}, \num{n})) \lif {}\\
& \qquad   (\Obj Q_{q'}(\num{0}, \num{n}') \land \Obj S_{\sigma'}(\num{0}, \num{n}') \land
~~~

## Conjunction after moving left · line 275

~~~tex
&\qquad  \bigwedge_{\substack{0\le i\le k\\i\ne m}}
  \Obj S_{\sigma_i}(\num{i}, \num{n}') \land {} \\
~~~

## Range of times in the explanation · line 123

~~~tex
બતાવીશું કે પ્રથમ અટકવાના સમય સુધીના દરેક~$n$ માટે
~~~

## Range of times at the end of the induction · line 280

~~~tex
આપણે બતાવ્યું કે આવા દરેક~$n$ માટે
~~~
