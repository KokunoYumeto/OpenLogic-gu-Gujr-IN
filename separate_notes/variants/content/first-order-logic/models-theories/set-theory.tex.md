# content/first-order-logic/models-theories/set-theory.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ef36b2071b6c51f5e29e820d918176687172f3c693386159d45cd4eb07277039.

## First display defining a function · line 117

~~~tex
\begin{align*}
& \lforall[u][(u \in f \lif
   \lexists[x][\lexists[y][(x \in X \land y \in
      Y \land \tuple{x, y} = u)]])] \land {}\\
& \lforall[x][(x \in X \lif
   (\lexists[y][(y \in Y \land \mathrm{maps}(f, x, y))] \land {}\\
&\qquad \lforall[y][\lforall[y'][((\mathrm{maps}(f, x, y) \land
    \mathrm{maps}(f, x, y')) \lif y = y')]]))]
\end{align*}
~~~

## Displayed condition for injectivity · line 131

~~~tex
\begin{multline*}
 f \colon X \to Y \land \lforall[x][\lforall[x'][((x \in X \land x' \in
     X \land {} \\
 \lexists[y][(\mathrm{maps}(f, x, y) \land \mathrm{maps}(f,
        x', y))]) \lif x = x')]]
\end{multline*}
~~~

## Introduction to comprehension · line 149

~~~tex
ચલ~$x$ ધરાવતું ગણસિદ્ધાંતનું સૂત્ર હોય, તો $!A(x)$માં ન આવતો $y$ પસંદ કરો.
નીચેના !!{formula}ના બાકી બધા મુક્ત પ્રાચલોનું સર્વપરિમાણન કરીને મળતા બંધ સૂત્રને
~~~

## What is known about satisfaction · line 83

~~~tex
!!{formula}s જ વાપરી શકીએ છીએ. હકીકતમાં, માત્ર આ વ્યાખ્યાઓ પરથી હજી આપણે જાણતા નથી કે દરેક નિવેશ માટે
આ સંબંધોને સંતોષતો કોઈ નિર્ગમ મળે છે, એટલે કે યોગગણો અને ઘાતગણો
હંમેશાં અસ્તિત્વ ધરાવે છે. દાખલા તરીકે, !!{sentence}
~~~

## Description of separation · line 162

~~~tex
આ સિદ્ધાંતનું મર્યાદિત---અને સુસંગત---સ્વરૂપ, પૃથક્કરણ સિદ્ધાંત, છે (ફરી બાકી બધા મુક્ત પ્રાચલોનું
સર્વપરિમાણન કરીને બંધ સૂત્ર લેતાં):
~~~
