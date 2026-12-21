# content/proof-theory/natural-deduction/grafting.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 780cf2c575e9bfe4a5547bb469d4d3ec49341a796e1afcc5b7c91a314c6d6602.

## Keep the implication B to C in the authors’ tree, distinct from the surrounding B to A · line 34

~~~tex
\UnaryInfC{$!B \lif !A$}
~~~

## Translate the two conditions as printed, including the statement about subproofs and the original combined assumptions · line 79

~~~tex
જો~$\delta_1$ અને~$\delta_2$માં
જુદાં ધારણા-!!{formula}sને
એક જ ચિહ્ન ન આપેલું હોય,~$\delta_2$ની કોઈ ખુલ્લી ધારણાનું ચિહ્ન
$\delta_1$માં નિવૃત્ત ન થતું હોય,
અને~$\delta_2$ની કોઈ ખુલ્લી
ધારણામાં~$\delta_1$નો
સ્વનિર્ધારક ચલ ન આવતો હોય,
તો મળેલી
$\Subst{\delta_1}{\delta_2}{!B^x}$
યોગ્ય !!{proof} છે.
તેની ખુલ્લી ધારણાઓ $!B^x$નાં બદલાયેલાં સ્થાનો સિવાય
$\delta_1$ની બાકી ખુલ્લી ધારણાઓ અને જોડાયેલી
$\delta_2$ની નકલોમાં ખુલ્લાં રહેલાં ધારણાસ્થાનો છે.
!!{proof}sનું કલમ-જોડાણ
કરતી વખતે આ શરતો સામાન્ય રીતે
પૂરી થાય છે. $\delta_1$ અને
$\delta_2$ કોઈ મોટી
!!{proof}ની ઉપસાબિતીઓ હોય
તો પહેલી શરત પૂરી થાય છે.
બાકીની શરતો~$\delta_1$ની નિવૃત્ત ધારણાઓનાં ચિહ્નો અને સ્વનિર્ધારક
ચલોનાં નામ સાતત્યપૂર્વક બદલીને પૂરી કરી શકાય છે. જરૂર પડે ત્યાં જોડાતી
નકલોનાં આંતરિક નિવૃત્ત ચિહ્નો નવા કરો, પણ તેમનાં ખુલ્લાં ચિહ્નો જાળવો.
~~~

## Keep the second proof in N1c or N1i and translate addition to the context · line 112

~~~tex
\Log{N2c}-!!{proof}
(\Log{N2i}-!!{proof}) હોય,
તો નિર્દિષ્ટ ખુલ્લી ધારણાને અનુરૂપ દરેક સ્વયંસિદ્ધ $x:!B \Sequent !B$ને
$\delta_2$થી બદલીને, અને બદલાયેલા સ્વયંસિદ્ધની નીચેના દરેક સિક્વન્ટના
સંદર્ભમાં $x:!B$ને~$\Gamma_2$થી બદલીને મળતું પરિણામ
$\Subst{\delta_1}{\delta_2}{x:!B}$ છે. પહેલાં જરૂર પ્રમાણે નિવૃત્ત
ધારણાઓનાં ચિહ્નોનું નામબદલો, જેથી પહેલેથી નિવૃત્ત થયેલા કોઈ સ્થાનને
નિર્દિષ્ટ ખુલ્લી ધારણા ન સમજી લેવાય.
~~~

## Keep the original eigenvariable condition without new label conditions · line 125

~~~tex
તો, જો ચિહ્નો સુસંગત હોય,~$\Gamma_2$નું કોઈ ચિહ્ન~$\delta_1$માં
નિવૃત્ત ન થતું હોય અને~$\delta_1$નો કોઈ સ્વનિર્ધારક ચલ~$\Gamma_2$માં
ન આવતો હોય,
$\Subst{\delta_1}{\delta_2}{x:!B} \Proves \Gamma_1, \Gamma_2 \Sequent
!A$.
~~~

## Restore the one-sentence induction on the original height · line 133

~~~tex
  $\pheight{\delta_1}$ પર આગમનથી. નિર્દિષ્ટ સ્વયંસિદ્ધે $\delta_2$
  વાપરો; બીજા સ્વયંસિદ્ધો યથાવત્ રાખો. અનુમાનની તાત્કાલિક ઉપ-!!{proof}s
  પર આગમન-પૂર્વધારણા લગાવીને સુધારેલા સંદર્ભો સાથે એ જ અનુમાન દોહરાવો.
  ચિહ્નોની શરતો અનિચ્છિત ધારણા-નિવૃત્તિ રોકે છે; નવા ખુલ્લા આધારોમાં
  $\delta_1$નો કોઈ સ્વનિર્ધારક ચલ ન હોવાથી તેની શરત પણ જળવાય છે.
~~~
