# content/proof-theory/cut-elimination/midsequent.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b70c7c283a47cc9ff6df98ebcd130a2af54e7fcde3bfa6bf8e803455e9ba99df.

## Restore the two printed axioms at the top of the Herbrand example · line 82

~~~tex
\[
\AxiomC{}
\Deduce$!B(t_1) \fCenter \lexists[x][!B(x)], !B(t_1), !B(t_2)$
\AxiomC{}
\Deduce$!B(t_2) \fCenter \lexists[x][!B(x)], !B(t_1), !B(t_2)$
\RightLabel{\LeftR{\lor}}
\BinaryInf$!B(t_1) \lor !B(t_2) \fCenter \lexists[x][!B(x)], !B(t_1), !B(t_2)$
\RightLabel{\RightR{\lexists}}
\UnaryInf$!B(t_1) \lor !B(t_2) \fCenter \lexists[x][!B(x)], !B(t_2)$
\RightLabel{\RightR{\lexists}}
\UnaryInf$!B(t_1) \lor !B(t_2) \fCenter \lexists[x][!B(x)]$
\DisplayProof
\]
~~~

## Keep pi sub 3 unprimed above the right premise of the permuted proof · line 247

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_2'$}
\Deduce$\Gamma' \fCenter \Delta', \lforall[x][!A(x)], !A(c), !B$
\AxiomC{}
\RightLabel{$\pi_3'$}
\Deduce$!C, \Gamma' \fCenter \Delta', \lforall[x][!A(x)], !A(c)$
\RightLabel{\LeftR{\lif}}
\BinaryInf$!B \lif !C, \Gamma' \fCenter \Delta', \lforall[x][!A(x)], !A(c)$
\RightLabel{\RightR{\lforall}}
\UnaryInf$!B \lif !C, \Gamma' \fCenter \Delta', \lforall[x][!A(x)], \lforall[x][!A(x)]$
\DisplayProof
\]
~~~

## Do not add a matrix condition in the opening definition · line 33

~~~tex
અથવા~$\lexists$ છે અને~$!B$ પરિમાણક-રહિત છે.)
~~~

## Keep the existing example without adding a reference · line 80

~~~tex
~$\Log{G3c}$માં આ !!a{proof} છે, જેમાં ઉપરની બે ઉપ-!!{proof}s માટે
\olref[seq][ex]{prop:G3c-axioms} વાપર્યું છે:
~~~

## Retain active in the actual position · line 115

~~~tex
મુખ્ય હોય એવાં
~~~

## Use pi sub 1 prime here · line 118

~~~tex
તો~$\pi_1$માં બીજું કોઈ
~~~

## Translate the original argument without adding an alternative for no quantifier inferences · line 177

~~~tex
  પરિમાણક-અનુમાનો હોય તો
  બધાં એક-આધારવિધાનવાળાં હોવાથી
  સૌથી ઉપરનું એક પરિમાણક-અનુમાન
  છે; તેનું આધારવિધાન
  મધ્ય-સિક્વન્ટ છે.
  પરિમાણક-અનુમાન જ ન હોય તો
  અંતિમ સિક્વન્ટ મધ્ય-સિક્વન્ટ લઈએ.
~~~

## State the single weakening of pi sub 2 · line 262

~~~tex
કરવાથી~$\pi_2'$ મળે છે; તેમજ~$\pi_3$ની જમણે
$\lforall[x][!A(x)]$થી શિથિલીકરણ કરતાં $\pi_3'$ મળે છે.
~~~

## Retain the original assertion of no change to order · line 287

~~~tex
સાબિતી કોઈ અનુમાનનો ક્રમ
વધારતી નથી: વધુમાં વધુ
અનુમાનો દૂર કરે છે.
~~~

## Keep equality with the following exception · line 295

~~~tex
તેનાં~$\pi_1$માંનાં
અનુરૂપ અનુમાન કરતાં વધુ
વિધાનાત્મક અનુમાનો નથી,
એક અપવાદ સિવાય:
~~~
