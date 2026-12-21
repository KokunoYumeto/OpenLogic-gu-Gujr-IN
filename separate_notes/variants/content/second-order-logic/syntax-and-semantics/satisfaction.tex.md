# content/second-order-logic/syntax-and-semantics/satisfaction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 2df51021c1f9b08726f3fd7478907baa5b3a2b7c3009c84d9ee53e5980de5c61.

## Use the authors’ domain in the sentence and power in the formula · line 31

~~~tex
\item $n$-સ્થાની વિધેય-ચલ~$\Obj{u_i^n}$ને $\Domain{M}^n$માંથી
  $\Domain{M}$માં જતું $n$-સ્થાની વિધેય આપે છે, એટલે
  $s(\Obj{u_i^n})\colon \Domain{M}^n \to \Domain{M}$.
~~~

## The explanation of term values mentions only object and function variables · line 39

~~~tex
આપે છે; દ્વિતીય-ક્રમ ચલ-નિયુક્તિ દરેક વસ્તુ-ચલને વસ્તુ, દરેક
વિધેય-ચલને વિધેય અને દરેક સંબંધ-ચલને સંબંધ આપે છે. આ બંને સાથે
મળીને દરેક પદનું મૂલ્ય નક્કી કરી શકાય છે.
~~~

## Printed left side of the first display · line 71

~~~tex
  \[\Subst{s}{m}{x}(y) = \begin{cases}
~~~

## Use M throughout the relation definition with the original substitution at y · line 75

~~~tex
  જો~$X$ એ $n$-સ્થાની સંબંધ-!!{variable} હોય અને $N \subseteq
  \Domain{M}^n$ હોય, તો~$\Subst{s}{N}{X}$ નીચે મુજબ વ્યાખ્યાયિત
  !!{variable} નિયુક્તિ છે:
  \[\Subst{s}{N}{X}(y) = \begin{cases}
    N & \text{જો } y \ident X\\
~~~

## Printed left side of the third display · line 85

~~~tex
  \[\Subst{s}{f}{u}(y) = \begin{cases}
~~~

## Set aside the added sentence about types of variables · line 97

~~~tex
અહીં $X$ એ $n$-સ્થાની સંબંધ-ચલ અને $u$ એ $n$-સ્થાની વિધેય-ચલ છે.

~~~

## Use the authors’ quantified relation letter · line 105

~~~tex
  માત્ર ત્યારે જ જ્યારે દરેક $N \subseteq \Domain{M}^n$ માટે
  $\Sat{M}{!B}[\Subst{s}{N}{X}]$.}}{}
~~~

## Use the authors’ quantified relation letter · line 110

~~~tex
  માત્ર ત્યારે જ જ્યારે ઓછામાં ઓછા એક $N \subseteq \Domain{M}^n$
  માટે $\Sat{M}{!B}[\Subst{s}{N}{X}]$.}}{}
~~~

## Translate the wording about P and R without an added biconditional · line 133

~~~tex
  દરેક વસ્તુ~$P$ના અર્થઘટનમાં ત્યારે અને માત્ર ત્યારે જ આવે છે
  જ્યારે તે~$R$ના અર્થઘટનમાં આવતી નથી. કોઈ !!a{structure}માં !!a{predicate}~$P$નું અર્થઘટન
~~~

## Preserve both clauses, with the original explanation after them · line 142

~~~tex
  વ્યાપકક્ષેત્રના બધા ઘટકોને ધ્યાનમાં લઈએ તો, $s(X)$ના !!{element}s
  ચોક્કસ એ જ છે જે $s(Y)$ના !!{element}s નથી; એટલે દરેક ઘટક માટે આ
  દ્વિમુખી શરત સાચી હોય,
  ત્યારે $\Sat{M}{\lforall[z][(\Atom{X}{z} \liff \lnot
  \Atom{Y}{z})]}[s]$ સાચું છે; એટલે તે ત્યારે અને માત્ર ત્યારે જ
  જ્યારે $s(Y) = \Domain{M} \setminus s(X)$.
~~~

## An arbitrary proper subset M with the printed example · line 195

~~~tex
  કોઈપણ નિયુક્તિ~$s$ને સાપેક્ષ સંતોષાય છે: અરિક્ત વ્યાપકક્ષેત્રમાં
  $X$ને રિક્ત ગણ અને $Y$ને આખું $\Domain{M}$ આપીએ, તો
  $Y$ અરિક્ત છે અને બંને ગણ પરસ્પર પૂરક છે.
~~~

## Use the printed satisfaction notation without assigning extra variables · line 209

~~~tex
  \lforall[X][\lforall[y][X(y)]]}[s]$ ત્યારે અને માત્ર ત્યારે જ
  જ્યારે $\Sat{M}{\lnot !A}[s]$, દરેક ચલ-નિયુક્તિ~$s$ માટે.
~~~

## Set aside the additional variable conditions and hint on capture · line 219

~~~tex
  નીચે $X$ એકસ્થાની સંબંધ-ચલ છે જે $!A$ અને $!B$માં મુક્ત
  આવતો નથી. બીજી કલમની રચનામાં પણ નવા બદ્ધ ચલો મૂળ સૂત્રના
  મુક્ત ચલોને પકડી ન લે તે રીતે પસંદ કરો.

~~~
