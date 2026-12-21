# content/many-valued-logic/infinite-valued-logics/lukasiewicz.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3cfbc2c4e16d803b763c8c3af0a29bfde76bf0a8978ba2d7cdf1f1e88153e2f9.

## Drop the extra interpretation of the falsity constant. · line 25

~~~tex
  \item અસત્ય-અચલનું મૂલ્ય શૂન્ય છે. અન્ય સત્યવિધેયો
  નીચેના વિધેયો વડે અપાય છે:
~~~

## Separate the entire added proof for finite premises and counterexample for infinite sets. The authors give just the converse here. · line 99

~~~tex
હકીકતમાં, સાન્ત આધારગણ માટે વિપરીત દિશા પણ સાચી છે.

\emph{સાન્ત આધારગણ માટેની દલીલ.}
જો સાન્ત $\Gamma$ માટે $\Gamma\Entails/[\LogLuk[\infty]]!B$,
તો કોઈ સંમેય મૂલ્યાંકન બધાં આધારોને મૂલ્ય $1$ અને
નિષ્કર્ષને $1$ કરતાં નાનું મૂલ્ય આપે છે. $\Gamma$ અને $!B$માં
માત્ર સાન્ત ઘણા વિધાનચલો આવે છે. તેમના મૂલ્યોના છેદોનો
એક સામાન્ય ગુણજ $d\ge1$ લો. તે બધાં મૂલ્યો $V_{d+1}$માં છે;
બાકીના ચલોને $0$ આપીએ. ઉપરનાં સત્યવિધેયો આ જાળી પર બંધ છે,
તેથી સૂત્રોના મૂલ્યો બદલાતા નથી. આથી કોઈ સાન્ત જાળીમાં
પણ વિરોધી મૂલ્યાંકન મળે છે અને વિપરીત દિશા સાબિત થાય છે.

\emph{અનંત આધારગણ માટેનું સ્પષ્ટ પ્રતિઉદાહરણ.}
અહીં $!A\liff!B$ એ $(!A\lif!B)\land(!B\lif!A)$નું સંક્ષિપ્ત
લેખન છે. $S_1(p)=p$ અને
$S_{n+1}(p)=\lnot S_n(p)\lif p$ રાખીએ. $p$ને મૂલ્ય $x$ આપીએ
તો $S_n(p)$નું મૂલ્ય $\min(1,nx)$ છે, કારણ કે
$\lnot !A\lif!B$નું મૂલ્ય $\min(1,a+b)$ મળે છે.
જુદા ચલો $p_n$, $n\ge1$, માટે
\[
 E_n=S_n(p_n)\liff\lnot p_n,\qquad
 \Gamma=\{E_n:n\ge1\}
\]
રાખીએ. $E_n$નું મૂલ્ય $1$ ત્યારે જ છે જ્યારે
$\min(1,nx)=1-x$, એટલે $x=1/(n+1)$.
દરેક $V_m$, $m\ge2$,માં $E_{m-1}$ અસંતોષ્ય છે,
કારણ કે $1/m\notin V_m$; તેથી
$\Gamma\Entails[\LogLuk[m]]\lfalse$.
પરંતુ સંમેય મૂલ્યાંકન $\pAssign v(p_n)=1/(n+1)$ બધાં
$E_n$ને મૂલ્ય $1$ આપે છે અને અસત્ય-અચલને મૂલ્ય $0$ આપે છે.
આથી $\Gamma\Entails/[\LogLuk[\infty]]\lfalse$.
આ દલીલ OLMV-014ની સાન્તતા-મર્યાદાનું ચોક્કસ કારણ આપે છે.
~~~
