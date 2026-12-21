# content/second-order-logic/sol-and-set-theory/cardinalities.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3a1ec1f3e3dbfd3a5ace98613e3dd4c188a21cb4e34b50a909284dd39c6adce1.

## Set aside the prefatory discussion of choice and Dedekind infinity · line 14

~~~tex
અહીં પસંદગી સહિતના પરિપ્રેક્ષ્યમાં ડેડેકિન્ડ-અનંતતા સામાન્ય
અનંતતાની સમકક્ષ છે; અને કાર્ડિનલ કદોને આલેફ-સંખ્યાઓ દ્વારા
સરખાવી શકાય છે.

~~~

## Translate the displayed Inf formula without adding an image condition · line 25

~~~tex
\begin{multline*}
\lexists[u][(\lforall[x][\lforall[y][(\eq[u(x)][u(y)] \lif
      \eq[x][y])]] \land {} \\
\lforall[x][(X(x) \lif X(u(x)))] \land {} \\
\lexists[y][(X(y) \land \lforall[x][(X(x)
      \lif \eq/[y][u(x)])])])]
\end{multline*}
~~~

## The printed Count formula has equality and no empty case · line 46

~~~tex
\begin{multline*}
\lnot \lexists[x][X(x)] \lor {} \\
\lexists[z][\lexists[u][(X(z) \land
    \lforall[x][(X(x) \lif X(u(x)))] \land {} \\ \lforall[Y][((Y(z) \land
      \lforall[x][(Y(x) \lif Y(u(x)))]) \lif X \subseteq Y)])]]
\end{multline*}
~~~

## The Inf proposition has no proof in the source · line 35

~~~tex
\begin{proof}
સૂત્ર સંતોષતો $u$ જ્યારે $s(X)$ પર મર્યાદિત થાય, ત્યારે તે
$s(X)$માંથી પોતાનામાં જતું એક-એક પરંતુ અવ્યાપ્ત વિધેય છે.
ઊલટું, આવું વિધેય $f$ હોય તો તેને $s(X)$ની બહાર ઓળખ-વિધેય
તરીકે વિસ્તૃત કરીએ. અંદરનાં મૂલ્યો અંદર અને બહારનાં મૂલ્યો બહાર
રહે છે, તેથી મળેલું સંપૂર્ણ $u$ આખા વ્યાપકક્ષેત્ર પર એક-એક છે
અને દર્શાવેલી બધી કલમો સંતોષે છે.
\end{proof}

~~~

## The Count proposition has no proof in the source · line 55

~~~tex
\begin{proof}
રિક્ત $s(X)$ માટે પહેલી વિસંયોજિકા સાચી છે. અરિક્ત કિસ્સામાં
સૂત્ર સંતોષે એમ માનીને $z$ની $u$-કક્ષા લો. $X$ની $u$ હેઠળની
બંધતાથી કક્ષા $s(X)$માં સમાય છે. કક્ષા પોતે $z$ ધરાવતી અને
$u$ હેઠળ બંધ છે, તેથી છેલ્લી સર્વવાચી કલમ તેને $s(X)$ને સમાવતી
બનાવે છે. આમ કક્ષા બરાબર $s(X)$ છે, એટલે $s(X)$ પરિગણનીય છે.
ઊલટું, અરિક્ત પરિગણનીય $s(X)$ માટે તેની પરિગણનાનો પહેલો ઘટક
$z$ લો અને આગળના ઘટક સુધી મોકલતું વિધેય લો; સાન્ત પરિગણનાના
છેલ્લા ઘટકને પોતાને જ મોકલો. બહાર વિધેયને કોઈ એક નિશ્ચિત
ઘટકના મૂલ્યથી વિસ્તૃત કરીએ. આ $z,u$ બધી કલમો સંતોષે છે.
\end{proof}

~~~

## Restore the parenthesis, the equivalence symbol and the authors’ all-subsets definition in words and in symbols · line 73

~~~tex
છે: સૌથી નાનું અપરિગણનીય કાર્ડિનલ કદ. ``$X$નું કદ~$\aleph_0$ છે''
તેને $\fn{Aleph}_0(X) \ident \fn{Inf}(X) \land \fn{Count}(X)$
થી વ્યાખ્યાયિત કરી શકીએ છીએ. $X$નું કદ~$\aleph_1$ ત્યારે અને માત્ર
ત્યારે જ જ્યારે~$X$ પોતે અપરિગણનીય હોય અને તેનો દરેક અપરિગણનીય
ઉપગણ~$X$ સાથે સામ્ય હોય. તેથી આ ગુણધર્મ સૂત્ર
$\fn{Aleph}_1(X) \ident \lnot\fn{Count}(X) \land
\lforall[Y][((Y \subseteq X \land \lnot\fn{Count}(Y))
  \lif \cardeq{X}{Y})]$ દ્વારા વ્યક્ત કરી શકાય છે. $\aleph_2$નું
કદ પણ એ જ રીતે વ્યાખ્યાયિત કરી શકાય છે; વગેરે.
~~~
