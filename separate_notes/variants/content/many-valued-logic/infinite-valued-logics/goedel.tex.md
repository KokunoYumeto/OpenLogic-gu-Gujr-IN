# content/many-valued-logic/infinite-valued-logics/goedel.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 9b1f31bab8c0cf2f05d3c0c45acb1aece5fc11ad0158d20cef8925728974ac98.

## Separate the entire added proof for finite premises and counterexample for infinite sets. The authors give just the converse here. · line 102

~~~tex
હકીકતમાં, સાન્ત આધારગણ માટે વિપરીત દિશા પણ સાચી છે.

\emph{સાન્ત આધારગણ માટેની દલીલ.}
સાન્ત $\Gamma$ અને $!B$નું કોઈ સંમેય વિરોધી મૂલ્યાંકન હોય,
તો તેમાં આવતા સાન્ત ઘણા ચલમૂલ્યોના છેદોનો સામાન્ય
ગુણજ $d\ge1$ લઈ તે બધાં મૂલ્યો $V_{d+1}$માં મૂકી શકાય છે.
બાકીના ચલોને $0$ આપીએ. ગોડેલનાં સત્યવિધેયો આ જાળી પર
બંધ છે અને અગાઉનાં મૂલ્યો જ આપે છે. તેથી દરેક સાન્ત
જાળીમાં ફલિતતા હોય, તો સંમેય અનંત જાળીમાં પણ ફલિતતા છે.

\emph{અનંત આધારગણ માટેનું સ્પષ્ટ પ્રતિઉદાહરણ.}
જુદા ચલો $q,p_0,p_1,\ldots$ માટે
\[
 \Gamma=\{(p_n\lif p_{n+1})\lif q:n\ge0\}
\]
રાખીએ. જો $q$નું મૂલ્ય $c<1$ હોય અને દરેક આધારનું
મૂલ્ય $1$ હોય, તો દરેક $n$ માટે
$\pAssign v(p_n)>\pAssign v(p_{n+1})$ હોવું જરૂરી છે:
નહિતર અંદરનું પ્રેરણ $1$ થાય અને બહારનું પ્રેરણ $c<1$ થાય.
સાન્ત સત્યમૂલ્ય-ગણમાં આવો અનંત કડક ઉતરતો અનુક્રમ શક્ય નથી.
તેથી દરેક સાન્ત જાળી માટે $\Gamma\Entails[\LogGod[m]]q$.
પરંતુ સંમેય જાળીમાં
$\pAssign v(q)=1/2$ અને $\pAssign v(p_n)=1/(n+2)$ લઈએ.
દરેક આધારનું અંદરનું પ્રેરણ $1/(n+3)\le1/2$ છે, તેથી
બહારના પ્રેરણનું મૂલ્ય $1$ છે. નિષ્કર્ષનું મૂલ્ય $1/2$ છે;
આથી $\Gamma\Entails/[\LogGod[\infty]]q$.
આ દલીલ OLMV-016ની સાન્તતા-મર્યાદાનું ચોક્કસ કારણ આપે છે.
~~~
