# content/proof-theory/natural-deduction/sequents.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 078d82498feae30ca090a520a91cfd8f98f1134379252a2962b3d4530ae7f239.

## Follow the initial G1c and G1i, independently of the later N1 examples · line 13

~~~tex
\Log{N1c} અથવા~\Log{N1i}માંની
~~~

## End at the stated context for the four specified rules · line 102

~~~tex
લાગુ પાડી શકાય છે. આ જ પરિપાટી \Log{N2c}ના \FalseCl{}ને પણ લાગુ પડે છે:
તેની દર્શાવેલી નકારેલી ધારણા આધારવિધાનના સંદર્ભમાં ગેરહાજર હોઈ શકે છે.
~~~

## Preserve the original existence statement and delta prime in the second direction · line 264

~~~tex
  \Log{N1c} (\Log{N1i})
  માં~$!C$ની
  !!a{proof}~$\delta_1'$
  છે. પહેલા કિસ્સામાં
  $!B^x$ એ તેની
  ખુલ્લી ધારણા છે;
  બીજામાં નથી.
~~~

## Keep unprimed delta sub 1 in both final trees and translate the connecting word · line 273

~~~tex
  \[
  \bottomAlignProof
  \AxiomC{$\Discharge{!B}{x}$}
  \RightLabel{$\delta_1'$}
  \DeduceC{$!C$}
  \DischargeRule{\Intro{\lif}}{x}
  \UnaryInfC{$!B \lif !C$}
  \DisplayProof
  \quad\text{ અથવા }\quad
  \bottomAlignProof
  \AxiomC{}
  \RightLabel{$\delta_1'$}
  \DeduceC{$!C$}
  \RightLabel{\Intro{\lif}}
  \UnaryInfC{$!B \lif !C$}
  \DisplayProof
  \]
~~~
