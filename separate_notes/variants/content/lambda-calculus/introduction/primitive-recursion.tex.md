# content/lambda-calculus/introduction/primitive-recursion.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 6ec185dcd9a43cb338fa7f11d5c1f72c84e781bc30086d79478bf60c563e859f.

## Keep the introductory argument and its function names · line 13

~~~tex
તબક્કાવાર આગળ વધશું. પહેલાં સંપૂર્ણ ઘટક વિધેયો માટે સીધી રચના
આપીશું; સામાન્ય આંશિક કિસ્સો \olref[min]{sec}ના અંતે મળે છે. અગાઉની જેમ, ધારો કે આપણી પાસે એવા પદો~$G'$ અને
$H'$ છે જે અનુક્રમે સંપૂર્ણ વિધેયો~$g$ અને~$h$ને !!{lambda define} કરે છે.
આપણે નીચે પ્રમાણે વ્યાખ્યાયિત વિધેય~$f$ને !!{lambda define} કરતું
પદ~$F$ જોઈએ છે:
~~~

## Translate the original transition after the display · line 41

~~~tex
અહીં ઉપરનું પ્રાચલોવાળું $F(u,\vec z)$ એટલે $F(u)(\vec z)$ છે. બીજા શબ્દોમાં, લૅમ્બડા સંકેતનની યુક્તિથી વધારાના પ્રાચલો~$\vec z$
~~~

## Use the original quantification over terms · line 81

~~~tex
વિચારાધીન સંપૂર્ણ ઘટક વિધેયો માટે નીચેનો પુનરાવર્તક રચવો પૂરતો છે.
તેનાં સમીકરણો કોઈપણ પદો~$G$ અને~$H$ માટે સાચાં છે, પરંતુ માત્ર તેનાથી
કડક અવ્યાખ્યાયિતતા જળવાતી નથી: અગાઉનું મૂલ્ય અવગણતું પગથિયું અવ્યાખ્યાયિત
આધારને કાઢી શકે છે. નીચેની શરતો પૂરું કરતું પદ~$F$ શોધી શકાય:
~~~

## Keep the extra identification of the successor symbol separate · line 104

~~~tex
અહીં~$S\ident\fn{Succ}$ એ અગાઉ વ્યાખ્યાયિત ઉત્તરગામી લૅમ્બડા પદ છે.

~~~

## Keep the supplementary proof of normalization separate · line 148

~~~tex
સંપૂર્ણ~$g$ અને~$h$ માટે, સંખ્યાત્મક પ્રાચલો મૂક્યા પછી~$n$ પરના
ગાણિતિક અનુમાનથી દરેક~$F(\num{n},\num{\vec m})$ યોગ્ય ચર્ચ અંક
સાથે $\beta$-સામ્યવાળું છે. ચર્ચ--રોસર ગુણધર્મ અને અંકનું સામાન્ય
સ્વરૂપ હોવાથી તે અંક સુધીનું લઘુકરણ પણ મળે છે.

~~~

## Use the original parameter in the defining equations · line 18

~~~tex
\begin{align*}
f(0, \vec z) & = g(\vec z) \\
f(x+1, \vec z) & = h(x, f(x,\vec z), \vec z).
\end{align*}
~~~

## Preserve the prime marks and equality signs as printed · line 24

~~~tex
\begin{align*}
F(\num{0}, \vec z) & \equiv G'(\vec z) \\
F(\overline{n+1}, \vec z) & \equiv H'(\num{n}, F(\num{n}, \vec z), \vec z)
\end{align*}
~~~

## Retain both arguments in the displayed construction · line 39

~~~tex
H(u,v) & = \lambd[\vec z][H'(u,v(\vec z),\vec z)].
~~~
