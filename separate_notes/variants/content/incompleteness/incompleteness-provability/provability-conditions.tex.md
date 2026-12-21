# content/incompleteness/incompleteness-provability/provability-conditions.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 32580edbebff8b6391386906a57c5062f68dc24b2a47cfbf6c5b59d32e783bd5.

## Use the printed zero in the induction schema · line 23

~~~tex
(!A(\Obj{0}) \land \lforall[x][(!A(x) \lif !A(x'))]) \lif \lforall[x][!A(x)]
~~~

## Keep the induction schema for every formula without adding universal closure of parameters · line 26

~~~tex
માટે. જો $!A(x)$માં બીજા મુક્ત ચલો, એટલે પ્રાચલો,
હોય તો આખી સ્વયંસિદ્ધિમાં તેમને સર્વવાચક પરિમાણકોથી
બંધ કરીએ. આમ સ્વયંસિદ્ધિઓ વાક્યો છે.
~~~

## Use Prf in the formula for OProv as printed. Retain the preceding definition of OPrf · line 68

~~~tex
$\lexists[x][\OPrf[\Th{PA}](x,y)]$
~~~

## The original places no separate restriction to sentences on the conditions · line 83

~~~tex
નીચે P1--P4માં $!A$ અને $!B$ વાક્યો છે;
અગાઉનો $\Prf[\Th{PA}]$ વાક્યોની નિષ્પત્તિઓ માટે
વ્યાખ્યાયિત છે.

~~~

## Use formulas in P2 · line 92

~~~tex
  !!{sentence} $!A$ અને
~~~

## Use formula in P3 · line 99

~~~tex
  !!{sentence}~$!A$ માટે,
~~~

## Stop the paragraph after the statement that P4 is not needed. Keep the additional explanation of soundness separate · line 134

~~~tex
P4 બહારની તાર્કિક દલીલથી મળે છે: $\Th{PA}$ની
સ્વયંસિદ્ધિઓ પ્રમાણભૂત સંરચનામાં સાચી છે, તેથી ત્યાં
તેના બધા પ્રમેયો સાચા છે. જો તે સંરચનામાં
$\OProv[\Th{PA}](\gn{!A})$ સાચું હોય તો કોઈ
પ્રાકૃતિક સંખ્યા ખરેખર $!A$ની નિષ્પત્તિનો સંકેત છે;
એટલે $\Th{PA}\Proves !A$. આ બહારનો નિષ્કર્ષ છે,
$\Th{PA}$ પોતાની અંદર દરેક વાક્ય માટે સત્યનું
સામાન્ય પરાવર્તન સાબિત કરે છે એવો દાવો નથી.

~~~
