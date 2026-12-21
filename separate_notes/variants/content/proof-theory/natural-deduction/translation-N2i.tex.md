# content/proof-theory/natural-deduction/translation-N2i.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 9103ff3bb9aad69c9fb236ac634ad60b0c6073727da7204cfa0c5d21bf6792fe.

## Keep the printed N2i in the proposition, distinct from G2i in the final sentence · line 16

~~~tex
તો~$\Log{G2c}\ (\Log{G2i}) + \Cut \Proves \Gamma'
~~~

## Use the printed classical cut tree including the label x in the premise and A in the conclusion · line 209

~~~tex
  \[
  \Axiom$!A \fCenter \Delta$
  \RightLabel{\RightR{\lnot}}
  \UnaryInf$\fCenter \Delta, \lnot !A$
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$\lnot !A, \Gamma' \fCenter $
  \RightLabel{\Cut}
  \BinaryInf$\Gamma' \fCenter \Delta$
  \DisplayProof
  \]
~~~

## Keep just the stated proof and left weakening in the second implication case · line 92

~~~tex
  $!C \not\ident \lfalse$ હોય તો
  $\Gamma' \Sequent !C$ની,
  અને $!C \ident \lfalse$ હોય તો
  $\Gamma' \Sequent \ $ની
  !!a{proof}~$\pi_1$ મળે છે.
  બીજા કિસ્સામાં પહેલાં~\RightR{\Weakening}થી
  ઉત્તરાંગમાં~$!C$ ઉમેરીએ.
  પછી~$!B$ સાથે
~~~

## Give the two induction results as printed without an added split · line 123

~~~tex
  અને $!B \not\ident \lfalse$ હોય તો
  $\Gamma_2' \Sequent !B$ની સાબિતી મળે છે.
  $!B \ident \lfalse$ હોય તો આગમનથી મળતી
  સાબિતીનો ઉત્તરાંગ ખાલી હોય છે; તેમાં
  \RightR{\Weakening}થી~$!B$ ઉમેરીએ.
  બંને કિસ્સામાં $\Gamma_2' \Sequent !B$ની
  મેળવેલી સાબિતીને~$\pi_2$ કહીએ.
  $!A\not\ident\lfalse$ હોય તો !!{proof}~$\pi$
  આ રીતે મળે છે:
~~~

## Restore the two kinds of weakening and the actual enumeration. Keep alternative derivations and the additional item outside the translation · line 163

~~~tex
  જો~$!A \ident \lfalse$
  હોય, તો~$\delta_2$ પર
  આગમન-પરિકલ્પના લગાવી અને
  $!B \ident \lfalse$ હોય તો ઉપર મુજબ
  \RightR{\Weakening} ઉમેરી,
  $\Gamma_2' \Sequent !B$ની
  !!a{proof} મળે છે.
  તેને પહેલા આધારવિધાનની
  સાબિતી અને અસત્યના
  ખાલી-ઉત્તરાંગ સ્વયંસિદ્ધ
  સાથે~\LeftR{\lif}
  અને પછી~\Cut વડે
  જોડીને
  !!{proof}~$\pi$
  મળે છે; અહીં~$!A$
  માટે ઉત્તરાંગ ખાલી છે.
  અહીં પણ બંને સંદર્ભોમાંનાં એકસરખાં ચિહ્નિત
  સૂત્રોની વધારાની નકલો~\LeftR{\Contraction}થી
  દૂર કરીએ.
  
\item બાકીના નિયમોમાં પરિચય-નિયમોનું સંબંધિત જમણા નિયમોથી અને
  નિવારણ-નિયમોનું સંબંધિત ડાબા નિયમો પછી \Cut{}થી રૂપાંતર કરો. અનુબંધના
  કિસ્સાની જેમ અસત્ય નિષ્કર્ષો માટે ખાલી ઉત્તરાંગ વાપરો, જરૂરી હોય ત્યારે
  મધ્યવર્તી અસત્ય-સૂત્રને જમણા શિથિલીકરણથી પાછું લાવો અને કોઈ ધારણા
  ખરેખર નિવૃત્ત ન થાય ત્યારે ડાબું શિથિલીકરણ વાપરો. \FalseInt{}નું
  રૂપાંતર જમણા શિથિલીકરણથી કરો. પુનરાવર્તિત સંદર્ભોનું અને \Log{G2c}માં
  \LeftR{\lor}થી પુનરાવર્તિત સામાન્ય ઉત્તરાંગનું જરૂર મુજબ સંકોચન કરો.
  ચિહ્નો દૂર કરવાથી મૂળ સ્વનિર્ધારક-ચલની શરતો જળવાય છે.
~~~

## End this case at the displayed tree as in English · line 220

~~~tex
  અહીં $\Delta$ પ્રતિજ્ઞાપન પ્રમાણે છે:
  $!A \not\ident \lfalse$ હોય તો પહેલું સ્વયંસિદ્ધ
  $!A \Sequent !A$ છે, જ્યારે $!A \ident \lfalse$
  હોય તો તે $\lfalse \Sequent\ $ છે.
  જો $\FalseCl$ અનુમાન કોઈ ધારણા નિવૃત્ત ન કરતું હોય, તો તેના
  આધારવિધાનમાં $x:\lnot !A$ નથી. આગમન-પરિકલ્પના પહેલેથી
  $\Gamma'\Sequent\ $ની સાબિતી આપે છે; $!A\ident\lfalse$ હોય તો એ જ
  સાબિતી રાખો, નહિતર $!A$ સાથે \RightR{\Weakening} લગાવો.

~~~

## Keep the stated observation about the right side and the G2i conclusion · line 229

~~~tex
બધા બિનશાસ્ત્રીય કિસ્સા સમાન ઉત્તરાંગવાળો \LeftR{\lor} નિયમ વાપરી
સીધા $\Log{G2i}+\Cut$માં કરી શકાય છે. \FalseCl{}ની રચનામાં જમણી બાજુ
બે સૂત્રો ધરાવતો શાસ્ત્રીય સિક્વન્ટ આવી શકે છે. તેથી \Log{N2i}ની
!!{proof}નું રૂપાંતર $\Log{G2i}+\Cut$ની !!{proof} છે.
~~~
