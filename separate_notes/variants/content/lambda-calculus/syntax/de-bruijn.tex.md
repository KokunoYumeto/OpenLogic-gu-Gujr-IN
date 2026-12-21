# content/lambda-calculus/syntax/de-bruijn.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f9c67426fcfb865a979a3150bbebd5abb1db6cb2d332152b3c672959a5c704d9.

## End the example at the authors’ notation · line 31

~~~tex
$\lambd[][\lambd[][0\,1]]$ લખીએ છીએ. અહીં~$0\,1$ બે
સૂચકાંકનો અનુપ્રયોગ છે, એક સંખ્યાનો દશાંશ સંકેત નથી.
~~~

## Restore the definition of the list and position without added hypotheses · line 51

~~~tex
  અહીં~$\Gamma$ એ શૂન્યથી સૂચકાંકિત કરેલી ચલોની સાન્ત યાદી છે,
  જેમાં રૂપાંતરિત થનારા પદના બધા મુક્ત ચલો છે.
  $\Gamma(x)$ એ~$\Gamma$માં ચલ~$x$નું પહેલું, એટલે સૌથી નાનું
  સ્થાન દર્શાવે છે. તે ચલ યાદીમાં ન હોય તો આ મૂલ્ય અવ્યાખ્યાયિત છે.
~~~

## Keep the extra example involving repeated names separate · line 61

~~~tex
  નામ પુનરાવર્તિત થઈ શકે છે: $\Gamma=x,y$ હોય તો
  $x,\Gamma=x,x,y$. પહેલા સ્થાનનો નિયમ સૌથી નજીકના
  બાંધનારને સૂચવે છે.

~~~

## Separate the additional restriction on the indices · line 81

~~~tex
  રૂપાંતરણ ફક્ત એવા પદ માટે વ્યાખ્યાયિત છે જેમાં દરેક સૂચકાંક~$n$
  તેના સ્થાને ઉપલબ્ધ યાદીના લંબાણથી નાનો છે. બહારના પરિવેશનું
  લંબાણ~$k$ અને તે ઘટનાની અમૂર્તીકરણ-ઊંડાઈ~$d$ હોય તો આ
  શરત~$0\leq n<k+d$ છે. ખાલી પરિવેશમાં બધા સૂચકાંક તેમના
  બાંધનારને સૂચવતા હોય તેવાં બંધ પદો જ પાછાં મેળવી શકાય છે.

~~~
