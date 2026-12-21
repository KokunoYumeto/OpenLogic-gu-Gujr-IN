# content/intuitionistic-logic/soundness-completeness/decidability.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 da653969f760b60e593465052755cb071b38ed7f7d92f3947d0a250a8cbf98c9.

## Use the proof about propositional variables and leave the indicated step for the reader. Preserve the replacement argument with the full subformula filtration separately. · line 26

~~~tex
$\mModel{M}=\tuple{W,R,V}$માં $!A$ અસત્ય હોય એવું
જગત~$w_0$ લો. પહેલાં વ્યાખ્યાયિત સંકેતોને તેમના
મૂળભૂત સંયોજકોમાં વિસ્તારો અને $!A$ના બધા ઉપસૂત્રોનો
સાન્ત ગણ~$\Sigma$ લો, જેમાં $!A$ પોતે પણ સામેલ છે.
દરેક $w\in W$ માટે
\[
 T(w)=\Setabs{!D\in\Sigma}{\mSat{M}{!D}[w]}
\]
મૂકો. $\mModel{M'}=\tuple{W',R',V'}$ને આ રીતે રચો:
\begin{align*}
 W'&=\Setabs{T(w)}{w\in W},\\
 R'T(w)T(u)&\quad\text{ત્યારે અને માત્ર ત્યારે જ જ્યારે }
 T(w)\subseteq T(u),\\
 V'(p)&=\Setabs{T(w)\in W'}{p\in T(w)}.
\end{align*}
$\Sigma$માં ન આવતા ચલો માટે $V'(p)=\emptyset$ છે.
$W'$ અખાલી છે અને $|W'|\le 2^{|\Sigma|}$ છે.
ગણો પરનો સમાવેશ આંશિક ક્રમ છે અને $V'$ તેની દૃષ્ટિએ
એકદિશવર્ધી છે. તેથી $\mModel{M'}$ સંબંધાત્મક નિદર્શ છે.
વળી, મૂળ નિદર્શમાં સત્યતાની એકદિશવર્ધિતાથી
$Rwu$ હોય, તો $T(w)\subseteq T(u)$ છે.

હવે દરેક $!D\in\Sigma$ અને $w\in W$ માટે
\[
 \mSat{M}{!D}[w]\quad\text{ત્યારે અને માત્ર ત્યારે જ જ્યારે }
 \mSat{M'}{!D}[T(w)]
\]
સૂત્ર પર આગમનથી બતાવીએ. પરમાણુક ચલો અને $\lfalse$
માટે દાવો વ્યાખ્યાથી મળે છે; સંયોજન અને વિયોજન માટે
તેમના ઉપસૂત્રો પણ $\Sigma$માં હોવાથી આગમનની ધારણા
અને સ્થાનિક સત્ય-શરતો લાગુ પડે છે.

ધારો કે $!D\ident !B\lif !C$. તે મૂળમાં $w$ ખાતે
સત્ય હોય અને $T(w)\subseteq T(u)$ હોય, તો
$!B\lif !C\in T(w)\subseteq T(u)$ હોવાથી તે મૂળમાં
$u$ ખાતે પણ સત્ય છે. નવા નિદર્શમાં $T(u)$ ખાતે $!B$
સત્ય હોય, તો આગમનથી મૂળમાં $u$ ખાતે $!B$ સત્ય છે.
સ્વવાચકતા અને અનુબંધની સત્ય-શરતથી મૂળમાં $u$ ખાતે
$!C$ મળે છે, અને આગમનથી નવા નિદર્શમાં $T(u)$ ખાતે
$!C$ મળે છે. તેથી નવા નિદર્શમાં $T(w)$ ખાતે
$!B\lif !C$ સત્ય છે.

ઊલટું, અનુબંધ મૂળમાં $w$ ખાતે અસત્ય હોય, તો એવું
$u$ છે કે $Rwu$, $\mSat{M}{!B}[u]$ અને
$\mSat/{M}{!C}[u]$. હવે $T(w)\subseteq T(u)$ છે,
અને આગમનથી નવા નિદર્શના સુલભ જગત $T(u)$ ખાતે
$!B$ સત્ય અને $!C$ અસત્ય છે. તેથી નવા નિદર્શમાં
$T(w)$ ખાતે અનુબંધ પણ અસત્ય છે. આથી આગમન પૂરું થાય છે.
ખાસ કરીને $\mSat/{M'}{!A}[T(w_0)]$ છે, એટલે જરૂરી
સાન્ત પ્રતિનિદર્શ મળે છે.
~~~

## The exercise asks for completion of this proof. Restore its reference and original models in place of the extra example. · line 79

~~~tex
ઉપરની રચનામાં મૂળ ઉદાહરણ $\lnot p$ને $p\lif\lfalse$
તરીકે વિસ્તારો. બંને મૂળ જગતોનાં $T(w)$ લખો અને નવા
નિદર્શમાં તે સૂત્રની સત્યતા જળવાય છે તે ચકાસો.
~~~

## The text asserts the existence of an algorithm without adding its construction, bound or efficiency caveat. · line 84

~~~tex
\olref{thm:decidability}ની સાબિતીમાં મળતી સ્પષ્ટ સીમા
નિર્ણય માટે કલનવિધિ આપે છે. $N=2^{|\Sigma|}$ ગણો.
$1$થી $N$ જગતો પરનાં બધા દ્વિસ્થાની સંબંધોમાંથી આંશિક
ક્રમોને અને સૂત્રના સાન્ત ચલગણ માટેની બધી એકદિશવર્ધી
સત્યમૂલ્ય-નિયુક્તિઓને તપાસો. આ સાન્ત યાદીના દરેક
નિદર્શના દરેક જગતમાં $!A$ની સત્યતા ગણો. કોઈ જગતમાં
તે અસત્ય મળે, તો સૂત્ર અપ્રામાણ્ય છે; ક્યાંય ન મળે, તો
પ્રમેય અને સીમા મુજબ તે પ્રામાણ્ય છે. આ કલનવિધિ સમાપ્ત
થાય છે; અહીં કાર્યક્ષમતાનો દાવો નથી.
~~~
