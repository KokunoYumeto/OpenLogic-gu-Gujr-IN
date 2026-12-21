# content/many-valued-logic/three-valued-logics/multiple-designation.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 7b8894271ae416bfb8548d459bce3b557fe0276de033e8dc7e2d66767a6e7b2a.

## Translate the language in the LP matrix without the added fragment condition. · line 23

~~~tex
  \item $\lnot$, $\land$, $\lor$, $\lif$ ધરાવતી અને
  અસત્ય-અચલ વિનાની પ્રમાણભૂત વિધાનાત્મક ભાષા~$\Lang L_0$ની ઉપભાષા.
~~~

## Retain the unary plus in the standard language as in the text. · line 36

~~~tex
  સંયોજક~$+$ ધરાવતી, અસત્ય-અચલ વિનાની પ્રમાણભૂત
  વિધાનાત્મક ભાષા~$\Lang L_0$ની વિસ્તૃત ઉપભાષા.
~~~

## Keep the scope of the printed proposition. · line 57

~~~tex
\begin{prop}\ollabel{prop:LP-taut-CL} સામાન્ય ચાર-સંયોજક ખંડમાં
~~~

## The proof is by induction. · line 86

~~~tex
  હવે $!A$ પર અનુમાનથી બતાવીએ કે (a)~જો $\pValue v(!A)[\LogKs]
~~~

## Basis of this induction. · line 91

~~~tex
    \item અનુમાનનો આધાર: $!A \ident p$. 
~~~

## Keep the equality in the basis without a new case analysis. · line 93

~~~tex
    $\pValue v(!A)[\LogKs] = \pAssign v(p)$.
    જો આ મૂલ્ય $\False$ અથવા $\True$ હોય, તો ઉપરની
    $\pAssign {v'}$ની વ્યાખ્યા મુજબ $\pValue {v'}(!A)[\LogCL]$
    પણ એ જ મૂલ્ય છે; એટલે (a) અને~(b) બંને મળે છે.
    જો મૂલ્ય $\Undef$ હોય, તો બંને પૂર્વપક્ષ ખોટા છે.
~~~

## Translate induction step. · line 99

~~~tex
    અનુમાનના પગલા માટે નીચેના કિસ્સા લો:
~~~

## Translate the induction hypothesis. · line 104

~~~tex
      $\pValue v(!B)[\LogKs] = \True$. અનુમાનની પૂર્વધારણાના
~~~

## Translate the induction hypothesis. · line 109

~~~tex
      $\pValue v(!B)[\LogKs] = \False$. અનુમાનની પૂર્વધારણાના
~~~

## Keep the repeated B here. Retain the C in the following line. · line 119

~~~tex
      $\pValue v(!C)[\LogKs] = \False$. અનુમાનની પૂર્વધારણાના
~~~

## Keep the repeated B here. Retain the C in the following line. · line 126

~~~tex
      $\pValue v(!C)[\LogKs] = \True$. અનુમાનની પૂર્વધારણાના
~~~

## No added four-connective fragment condition. · line 154

~~~tex
સામાન્ય ચાર-સંયોજક ખંડમાં તેમની પુનરુક્તિઓ શાસ્ત્રીય તર્કશાસ્ત્ર
જેવી હોવા છતાં તેમના ફલિતતા-સંબંધો જુદા છે. દાખલા તરીકે,
~~~

## Restore the name R-Mingle as printed here. · line 177

~~~tex
\emph{બે નિર્દિષ્ટ મૂલ્યો ધરાવતું ત્રિમૂલ્ય લુકાશેવિચ
તર્કશાસ્ત્ર}~$\Log L_3^{+}$ નીચેની શ્રેણિક વડે વ્યાખ્યાયિત થાય છે:
~~~

## The exercise uses the name of the logic just defined. · line 189

~~~tex
  $\Log L_3^{+}$માં નીચેનામાંથી કયા સંબંધો સાચા છે?
~~~

## Keep the alternate table and its explanatory argument outside the translation. · line 198

~~~tex
સરખામણી માટે, માનક ત્રિમૂલ્ય આર-મિંગલ~$\LogRM[3]$માં
$V^+=\{\True,\Undef\}$ છે; નિષેધ, સંયોજન અને વિયોજન
ઉપરના લુકાશેવિચ તર્કશાસ્ત્ર જેવા છે, પરંતુ પ્રેરણનું
સત્યવિધેય આ છે:
\begin{center}
  \begin{tabular}{c|ccc}
    $\tf{\lif}[\LogRM[3]]$ & $\True$ & $\Undef$ & $\False$\\
    \hline
    $\True$ & $\True$ & $\False$ & $\False$\\
    $\Undef$ & $\True$ & $\Undef$ & $\False$\\
    $\False$ & $\True$ & $\True$ & $\True$
  \end{tabular}
\end{center}
અસત્ય-અચલનો સમાવેશ કરીએ તો તેનું મૂલ્ય $\False$ રાખીએ.
તફાવત ફલિતતામાં પણ દેખાય છે: $\LogRM[3]$માં
$p,p\lif q\Entails q$ છે, જ્યારે $\Log L_3^{+}$માં તે નથી.
બીજા તર્કશાસ્ત્રમાં $p$ને $\Undef$ અને $q$ને $\False$ આપીએ,
તો $p$ અને $p\lif q$ બંને નિર્દિષ્ટ છે, પણ $q$ નથી.


~~~
