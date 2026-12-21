# content/second-order-logic/sol-and-set-theory/power-of-continuum.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 a1797a2c70f4eff982e18855de620ac5b414f880b5d54a64f5be4bc51bc02960.

## Keep the printed grouping of the two quantified conditions in Pow · line 67

~~~tex
\begin{multline*}
  \fn{Pow}(Y, R, X) \ident \\
  \lforall[Z][(Z \subseteq X \lif \lexists[x][(Y(x) \land
    \fn{Codes}(x, R, Z))])] \land {} \\ \lforall[x][(Y(x) \lif
  \lforall[Z][(\fn{Codes}(x, R, Z) \lif Z \subseteq X)])]
\end{multline*}
~~~

## Move the extra introductory conventions out of the reader · line 13

~~~tex
અહીં $\Pow X$ એટલે $X$ના બધા ઉપગણોનો ગણ, જેને \emph{ઘાતગણ}
કહીએ છીએ. $X,Y,Z$ એકસ્થાની સંબંધ-ચલો અને $R$ દ્વિસ્થાની
સંબંધ-ચલ છે. પ્રમાણભૂત અર્થવિજ્ઞાન અને અગાઉ જણાવેલો
ગણસિદ્ધાંતીય પરિપ્રેક્ષ્ય જાળવીએ છીએ.


~~~

## Preserve the domain of any relation rather than a designated coding set · line 81

~~~tex
દાખલા તરીકે, કૅન્ટૉરનો પ્રમેય હવે એ રીતે કહી શકાય કે~$X$ના
ઘાતગણને સંકેતિત કરતા કોઈપણ સંબંધના સંકેતોના ગણમાંથી~$X$
સુધી કોઈ !!{injective} વિધેય નથી.
~~~

## Restore the explicit universal sentence and existential function condition in place of its abbreviation · line 88

~~~tex
\begin{multline*}
  \lforall[X][\lforall[Y][\lforall[R][(\fn{Pow}(Y, R, X) \lif \\
      \lnot\cardle{Y}{X})]]]
\end{multline*}
~~~

## The proposition on validity is followed directly by the authors’ explanation, without the added diagonal proof · line 94

~~~tex
\begin{proof}
માનો કે $f\colon Y\to X$ એક-એક હોય અને $Y$ના $R$-સંકેતો
$X$ના બધા ઉપગણોને આવરે. આ ઉપગણ લો:
\[
D=\Setabs{t\in X}{\text{કોઈ }q\in Y\text{ માટે }f(q)=t
  \text{ અને }\lnot R(q,t)}.
\]
કોઈ $p\in Y$ એ $D$ને સંકેતિત કરે છે. $t=f(p)$ લો.
એક-એકતાથી $f(q)=t$ હોય એવો $q$ માત્ર $p$ છે; તેથી
$t\in D$ ત્યારે અને માત્ર ત્યારે જ $\lnot R(p,t)$.
પરંતુ $p$ એ $D$ને સંકેતિત કરતો હોવાથી $t\in D$ ત્યારે અને
માત્ર ત્યારે જ $R(p,t)$. આ વિરોધાભાસ છે.
\end{proof}

~~~

## Use the stated equinumerosity condition. The qualification on repeated codes occurs later in the proof · line 114

~~~tex
કરવા જેટલા ઘટકો હોય, તો $\aleph_0$-કદના ગણ~$X$નો ઘાતગણ
સંકેતિત કરતા ગણ~$Y$ માટે દરેક ઉપગણને બરાબર એક ઘટક સંકેતિત
કરે એવી શરત સાથે કોઈ ગણ સાતત્યકના કદનો છે તે વ્યક્ત કરી શકીએ
છીએ. માત્ર આવરણથી સમાન કદ ફલિત થતું નથી: એક જ ઉપગણના ઘણા
સંકેતો હોઈ શકે છે. (વ્યાપકક્ષેત્ર એટલું
~~~

## Retain the word countable · line 138

~~~tex
$\fn{Aleph}_0(X)$ કહે છે કે તે ગણનીય અનંત છે. તેથી~$s(Y)$
~~~

## The last sentence of the proof refers to the value of Z in the original · line 141

~~~tex
છેલ્લો સંયુક્ત ઘટક એ શક્યતા દૂર કરે છે: તે~$s(Y)$ના ઘટકો અને~$s(X)$ના
~~~

## The converse construction and the further statement for every domain were additions · line 143

~~~tex
ઊલટું, $s(Y)$નું કદ સાતત્યક જેટલું હોય, તો વ્યાપકક્ષેત્રમાં
કોઈ ગણનીય અનંત $X$ મળે છે. $s(Y)$ અને $\Pow X$ વચ્ચેની
એક-એક અને વ્યાપ્ત અનુરૂપતા લો અને દરેક $y\in s(Y)$ની $R$-પંક્તિને
તેને અનુરૂપ ઉપગણ બરાબર રાખો. આ $R$ ઘાતગણને આવરે છે અને
જુદા સંકેતોની પંક્તિઓ જુદી છે, તેથી $\fn{Cont}(Y)$ સંતોષાય છે.
આ દલીલ કોઈપણ વ્યાપકક્ષેત્ર માટે બતાવે છે કે $\fn{Cont}(Y)$
ત્યારે અને માત્ર ત્યારે જ સાચું છે જ્યારે $\cardeq{s(Y)}{\Real}$;
નાના વ્યાપકક્ષેત્રમાં બંને શરતો ખોટી છે.

~~~

## The original has no proof after the statement about the equivalence for the size of the domain · line 161

~~~tex
\begin{proof}
સૂત્ર સંતોષે તો $u$ની એક-એકતા અને તેના બરાબર $Y$ એવા મૂલ્યસમૂહથી
વ્યાપકક્ષેત્ર $Y$ સાથે સામ્ય છે; $\fn{Cont}(Y)$થી $Y$નું કદ
સાતત્યક જેટલું છે. ઊલટું, વ્યાપકક્ષેત્રનું કદ સાતત્યક જેટલું હોય
તો $Y$ને આખું વ્યાપકક્ષેત્ર અને $u$ને ઓળખ-વિધેય લઈએ.
ઉપરની દલીલથી $\fn{Cont}(Y)$ સાચું છે અને બાકી કલમો પણ સાચી છે.
\end{proof}

~~~

## The original has no proof after the statement about the continuum hypothesis · line 181

~~~tex
\begin{proof}
સાતત્યક પરિકલ્પના સાચી હોય તો $\aleph_1$ અને સાતત્યકનાં કદ
એક જ છે, એટલે દરેક વ્યાપકક્ષેત્રના દરેક ઉપગણ માટે બંને
ગુણધર્મો સમકક્ષ છે. તે ખોટી હોય તો વ્યાપકક્ષેત્ર તરીકે
$\Real$ અને $X$ તરીકે આખું વ્યાપકક્ષેત્ર લો: $\fn{Cont}(X)$
સાચું છે પરંતુ $\fn{Aleph}_1(X)$ ખોટું છે. તેથી $\fn{CH}$
સર્વત્ર સત્ય નથી.
\end{proof}

~~~

## The original has no proof after the statement about the negation of the continuum hypothesis · line 205

~~~tex
\begin{proof}
સાતત્યક પરિકલ્પના ખોટી હોય તો સાતત્યકનું કદ $\aleph_1$થી
મોટું છે. તેથી દરેક સાતત્યક-કદના $X$માં $\aleph_1$-કદનો
ઉપગણ $Y$ મળે છે; તે અપરિગણનીય છે પણ $X$ સાથે સામ્ય નથી.
નાના વ્યાપકક્ષેત્રમાં $\fn{Cont}(X)$ ખોટું હોવાથી નિહિતાર્થ
સાચું રહે છે. ઊલટું, પરિકલ્પના સાચી હોય તો વ્યાપકક્ષેત્ર અને
$X$ બંને $\Real$ લો. તેના દરેક અપરિગણનીય ઉપગણનું કદ
$\aleph_1$ જ છે, એટલે જરૂરી અસામ્ય $Y$ મળતું નથી.
આ એક નિદર્શ $\fn{NCH}$નું પ્રામાણ્ય નકારે છે.
\end{proof}

~~~

## Restore the quantified sentence with X, Y, R, the two original conjuncts and the displayed implication · line 155

~~~tex
\begin{multline*}
  \Sat{M}{\lexists[Y][(\fn{Cont}(Y) \land \\
          \lexists[u][(\lforall[x][\lforall[y][(\eq[u(x)][u(y)] \lif \eq[x][y])]] \land {} \\
\lforall[y][(Y(y) \liff \lexists[x][\eq[y][u(x)]])])])]}.
\end{multline*}
~~~
