# content/proof-theory/cut-elimination/ce-largest.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 5675b8cd197cf77f6a4131e7e906884c719f69442845c5ec867858a8f964ebb7.

## Preserve equality of counts and ranks as stated · line 32

~~~tex
(b)~$\pi'$માં (અને $\pi''$માં) કોઈ પણ ક્રમનાં
\CutCS{} અનુમાનોની સંખ્યા~$\pi$માં એ ક્રમનાં અનુમાનોની
સંખ્યાથી વધુ નથી. તેથી નવા કટ ઉમેરાતા નથી અને શેષ કટના
ક્રમો વધતા નથી.
~~~

## Restore the original repeated R · line 48

~~~tex
એટલે છેલ્લા અનુમાન~$S$નાં આધારવિધાનો તરફ દોરી જતી
ઉપસાબિતીઓ, પર આગમન-પૂર્વધારણા લગાવી
અને પરિણામો પર એ જ નિયમ~$S$ ફરી લગાવ્યો.
~~~

## Separate the extra proof about weakening and contraction. Keep the authors’ actual warning about circularity · line 90

~~~tex
આ વિભાગમાં શિથિલીકરણ અને સંકોચનની સ્વીકાર્યતા
$\Log{G3c}+\CutCS$ માટે પણ વાપરીશું. અગાઉની
સાબિતીઓનું ઊંચાઈ પરનું આગમન આ પ્રણાલીમાં પણ ચાલે છે:
છેલ્લો નિયમ \CutCS{} હોય ત્યારે બંને આધારવિધાનો પર
આગમન-પૂર્વધારણા લગાવી એ જ કટ ફરી લગાવીએ. સંકોચનની
તાર્કિક મુખ્ય-સૂત્રવાળી શાખાઓમાં ઉપરનું ઉલટાવવાનું
ઉપપ્રમેય વાપરીએ. આમ કટોના ક્રમ વધાર્યા વિના બંને
રૂપાંતરો મળે છે.


~~~

## Keep the unqualified induction on the second proof height · line 149

~~~tex
આવા બધા પ્રથમ આધારવિધાનની સાબિતીઓ અને સંદર્ભો માટે એકસમાન રીતે,

~~~

## Translate the nonprincipal case without inserting a disjunction · line 154

~~~tex
જો~$!A$ મુખ્ય ન હોય, તો કાં તો $\Gamma$માં $\lfalse$ આવે છે, અથવા કોઈ પરમાણ્વીય
~~~

## Translate the principal case with unprimed Delta and without a separate falsity argument · line 158

~~~tex
જો~$!A\ident\lfalse$ મુખ્ય હોય, તો સ્વયંસિદ્ધ
\LeftR{\lfalse}નું ઉદાહરણ છે. $\pi_1$ના ઉત્તરાંગોમાંથી
જે $\lfalse$ની આવૃત્તિઓમાંથી અંતિમ સિક્વન્ટનું
$\lfalse$ ઊતરી આવે છે તે કાઢી નાખતાં
$\Gamma\Sequent\Delta$ની કટ-મુક્ત સાબિતી મળે છે,
કારણ કે $\lfalse$ જમણે કદી મુખ્ય હોતું નથી.
અન્યથા જો~$!A$ મુખ્ય હોય, તો
$\Delta = \Delta', !A$.
~~~

## Keep the original two proofs in the weakening step · line 179

~~~tex
~$\pi_1$ અને~$\pi_2$નાં યોગ્ય તત્કાળ
ઉપ-સાબિતીઓ પર લગાવતાં
~~~

## Close the instantiation at the original statement · line 298

~~~tex
  !!a{proof}~$\pi_1'$ છે; અહીં $c$ને બંને મૂળ
  સાબિતીઓમાં ન આવતું નવું અચળ લઈએ.
  દાખલ-પદ~$t$ સાથે~$\pi_1'$ની નકલ વાપરતાં પહેલાં તેના આઇગનચલોની
  નામબદલી કરો, જેથી તેઓ~$t$માં કે શિથિલીકરણથી ઉમેરાતા સંદર્ભોમાં ન આવે.
  પદ~$t$ બંધ છે. એકસમાન પ્રતિસ્થાપન અને શિથિલીકરણ \CutCS{}
  અનુમાનોને જાળવે છે અને તેમનાં કટ-!!{formula}sની ઊંડાઈ વધારતાં નથી.
  તેથી પ્રતિસ્થાપન અને શિથિલીકરણની દલીલો નીચા ક્રમના કટ ધરાવતી
  આ સાબિતીઓને પણ લાગુ પડે છે.
~~~

## Restore the original sentence about inactivity and origin in axioms · line 332

~~~tex
  જો મળેલું લખાણ સાચી !!{proof} હોય,
  તો તે !!{proof}નો અંત~$\Gamma \Sequent \Delta$થી
  થાય છે, તેથી~$\pi$ને તેનાથી બદલી શકાય.
~~~

## Omit additional steps for binary rules · line 365

~~~tex
  $\Gamma$ તથા જમણે $\Delta$ ઉમેરો. દરેક બે આધારવિધાનવાળા નિયમમાં
  તેના બીજા આધારવિધાનની સાબિતીમાં પણ એ જ સંદર્ભો શિથિલીકરણથી ઉમેરો,
  જેથી વહેંચાયેલા સંદર્ભો સમાન રહે; પહેલાં આઇગનચલોની નામબદલી કરીને
  તેમને ઉમેરાતા સંદર્ભોથી દૂર રાખો.
~~~

## Restore just the stated use of contraction · line 377

~~~tex
  સંકોચનની સ્વીકાર્યતા (તેની સાબિતી
  $\Log{G3c}+\CutCS$ની !!{proof}s માટે પણ ચાલે છે
  અને વધુ ઊંચા ક્રમના કટ ઉમેરતી નથી) લગાવી તેને
~~~

## Translate the original assertion that earlier cuts remain · line 385

~~~tex
  $\pi_1$ કે $\pi_2$માંથી શેષ રહેલા
  કટ પણ નીચા ક્રમના જ છે.
~~~

## Keep the separate existential extension outside the enumeration · line 387

~~~tex
  \item $!A \ident \lexists[x][!B(x)]$. આ કિસ્સામાં
  અગાઉની સર્વત્ર કિસ્સાની રચનામાં ડાબી અને જમણી બાજુઓ
  અદલાબદલ કરીએ. \LeftR{\lexists}ને ઉલટાવી
  $!B(c),\Gamma\Sequent\Delta$ની સાબિતી લઈએ, જ્યાં $c$
  બંને મૂળ સાબિતીઓમાં ન આવતું અચળ છે. $\pi_1$માં જમણી
  બાજુના ચિહ્નિત અસ્તિત્વસૂત્રો કાઢીએ અને અયોગ્ય બનેલા
  \RightR{\lexists}ના દરેક પગલાને $!B(t)$ પરના કટથી
  બદલીએ; બીજા આધારવિધાન માટે $c$ને $t$થી અવેજીએ.
  અગાઉની જેમ સંદર્ભો ઉમેરી અને સંકોચીને અંતિમ સિક્વન્ટ
  મેળવીએ છીએ. બધા નવા કટનો ક્રમ મૂળ કટ કરતાં નાનો છે.

~~~
