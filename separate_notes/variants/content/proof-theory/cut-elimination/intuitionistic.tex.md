# content/proof-theory/cut-elimination/intuitionistic.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8a1afcc6c7416b6544aee78a3a9372470ed6beaff99a142808ba19fad9bda7c2.

## Keep the extra derivation of the persistent implication rule outside this fragment · line 23

~~~tex
અહીં મુખ્ય સૂત્ર જાળવતો \LeftR{\lif} નિયમ~\Log{G3c}ના નિષ્પન્ન નિયમ
તરીકે વપરાય છે: તેના બીજા આધારવિધાનમાં $!B \lif !C$થી શિથિલીકરણ કરો,
સામાન્ય \LeftR{\lif} નિયમ લગાવો અને નિષ્કર્ષમાં $!B \lif !C$ની
બંને નકલોનું સંકોચન કરો.

~~~

## Restore the displayed contexts including copy counts and B on the left of the conclusion · line 67

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1''$}
\Deduce$\Gamma, \Pi \fCenter \Delta, \Lambda, !B$
\AxiomC{}
\RightLabel{$\pi_2'''$}
\Deduce$!B, \Gamma, \Pi \fCenter \Delta, \Lambda$
\RightLabel{\Cut}
\BinaryInf$\Gamma, \Gamma, \Pi, \Pi \fCenter \Delta, \Delta, \Lambda, \Lambda$
\DisplayProof
\]
~~~

## Retain both copies of each context in the prose · line 63

~~~tex
$!B, \Gamma, \Pi \fCenter \Delta, \Lambda$ની
~~~

## Keep the same command spelling as English in this source-only fragment · line 78

~~~tex
(તેનો કટ-ક્રમ $< \cutrank{\pi}$ છે.)
~~~

## Retain the original number of copies in the last sequent · line 81

~~~tex
$\Gamma, \Gamma, \Pi, \Pi
\fCenter \Delta, \Delta, \Lambda, \Lambda$ની
~~~
