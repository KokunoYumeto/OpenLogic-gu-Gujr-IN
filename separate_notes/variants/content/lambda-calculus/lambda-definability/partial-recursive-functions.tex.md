# content/lambda-calculus/lambda-definability/partial-recursive-functions.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 a503daa004d1b0f9d76a01f534bfbf321f0ea4ed6fcd9aef404c39eeb7e5f9e6.

## Distinguish unbounded minimization and search as the authors do · line 13

~~~tex
સંયોજન, આદિમ પુનરાવર્તન અને અનિયત મર્યાદા
સુધીની શોધક્રિયા દ્વારા મળે છે. સામાન્ય પુનરાવર્તી
વિધેયોથી તેમનો તફાવત એ છે કે અનિયત મર્યાદા સુધીની
શોધમાં વપરાતાં વિધેયો નિયમિત હોવાં જરૂરી નથી.
~~~

## Preserve the conditional language and the exact counterexample to the composition argument · line 24

~~~tex
દાખલા તરીકે, $f$ અને $g$ને અનુક્રમે $F$ અને~$G$
પદો !!{lambda define} કરતાં હોય, તો $f$નું $g$ સાથેનું
સંયોજન $\lambd[x][F (G x)]$ વડે !!{lambda define}
થાય છે. પરંતુ વિધેયો આંશિક હોય ત્યારે આમાં
મુશ્કેલી આવે છે. $g(x)$ અવ્યાખ્યાયિત હોય ત્યારે
$G x$નું સામાન્ય સ્વરૂપ હોતું નથી. કડક સંયોજન માટે
$F (G x)$નું પણ સામાન્ય સ્વરૂપ ન હોવું જોઈએ.
પરંતુ અંદરની ગણતરી બહારના પદથી ભૂંસાઈ શકે છે.
$F$ એ $\lambd[x][\num0]$ હોય તે કિસ્સો
વિચારો: ત્યારે $F (G x)$નું સામાન્ય સ્વરૂપ
$\num0$ છે, ભલે~$Gx$ને કોઈ સામાન્ય સ્વરૂપ ન હોય.
આ~$F$ પોતે શૂન્ય અચલ વિધેયને વ્યાખ્યાયિત કરે છે.
~~~

## Keep the authors’ explicit decision to state the theorem without proof · line 42

~~~tex
જટિલ અને ઓછી સહજ છે. સ્થિર મૂળ નીચેનું પ્રમેય પુરાવા
વિના નોંધે છે. હાલની આવૃત્તિમાં
\olref[lam][int][lrp]{thm:computable-lambda} અને
\olref[lam][int][min]{sec}ની પૂરક દલીલ એ આધાર પૂરો કરે છે:
ક્લીનીના સંપૂર્ણ પરીક્ષણ પર શોધ અને પરિણામ-ગણતરીને
એક જ પુનરાવર્તી પદમાં જોડવાથી નિષ્ફળ શોધને બહારનો
પરિણામ-પદ ભૂંસી શકતો નથી. અવ્યાખ્યાયિત કિસ્સામાં
સામાન્ય-ક્રમની શોધ ચાલતી જ રહે છે; માનકીકરણના પરિણામથી
એ પદને કોઈ સામાન્ય સ્વરૂપ નથી.
~~~
