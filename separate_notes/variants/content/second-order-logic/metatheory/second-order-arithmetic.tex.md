# content/second-order-logic/metatheory/second-order-arithmetic.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b97ab1435921afc64e40f7a55acdb1ece74b83fe77724add98450ca63d23d12d.

## The authors stop after the explanation of the schema · line 30

~~~tex
ઉત્પન્ન કરતું માળખું. $!A$માં અન્ય મુક્ત પ્રાચલ-ચલો હોય, તો ઉપરના
આખા સ્વરૂપ પર તેમના સર્વવાચી પરિમાણકો મૂકીને વાક્ય બનાવીએ છીએ.
~~~

## Translate the claim about the first two axioms as it stands · line 101

~~~tex
કારણે શૂન્ય અને ઉત્તરગામી ધરાવતી પ્રાકૃતિક સંખ્યાઓની સંરચનાને
એકરૂપતા સુધી નક્કી કરવા માટે અંકગણિતીય સ્વયંસિદ્ધિઓમાંથી માત્ર
\emph{પ્રથમ બે} અને ગાણિતિક અનુમાન પૂરતાં છે. પછી ક્રમ, સરવાળો
અને ગુણાકારને એ પાયામાં વ્યાખ્યાયિત કરીએ છીએ; પહેલેથી આપેલા
મનસ્વી અર્થઘટનો માટે બાકી છ સ્વયંસિદ્ધિઓ આપોઆપ મળતી નથી.
~~~

## The theory is named directly · line 111

~~~tex
$\Th{PA^{2\dagger}}$ના શૂન્ય અને ઉત્તરગામી ધરાવતા પાયામાં વ્યાખ્યાયિત કરી શકાય છે.
~~~

## Keep the printed bound y · line 118

~~~tex
\[
!B(x, Y) \ident Y(x) \land \lforall[w][(Y(w) \lif Y(w'))]
\]
~~~

## Keep the stated equivalence and leave out the added argument using a tail and a witness · line 121

~~~tex
જો $!B(\num n, Y)$ કોઈ ગણ $Y \subseteq \Nat$થી સંતોષાય, તો
$n\in Y$ અને ઉત્તરગામી હેઠળની બંધતા પરથી ગાણિતિક અનુમાન દ્વારા
બધા $m\ge n$ પણ $Y$માં છે. વળી $Y_n=\Setabs{m}{n\le m}$ પોતે
$!B(\num n,Y_n)$ને સંતોષે છે. તેથી બધા આવા $Y$માં $m$ હોય
ત્યારે અને માત્ર ત્યારે જ $n\le m$: એક દિશામાં બધા $Y$માં પૂંછડી
સમાય છે; બીજી દિશામાં સાક્ષી તરીકે $Y_n$ લઈએ છીએ.
આમ $!A_\le(x, y) \ident
~~~

## Use x in the recurrence as typeset in the original · line 135

~~~tex
\[
!A_+(x,y,z) \ident \lexists[u][(u(\Obj 0)=x \land \lforall[w][u(w')=u
 (w)'] \land u(y)=z)]
\]
~~~
