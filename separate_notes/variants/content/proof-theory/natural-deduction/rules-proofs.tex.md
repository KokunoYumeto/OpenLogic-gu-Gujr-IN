# content/proof-theory/natural-deduction/rules-proofs.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 fde3094f801785ebdbc45bb87fbe310280be6155dcde4f873a618ff0f261e1c7.

## Restore the x label in the first introduction, with the original explanation kept separately in the prose · line 128

~~~tex
\[
\AxiomC{$\Discharge{!A}{y}$}
\RightLabel{\Intro{\lif}}
\UnaryInfC{$!B \lif !A$}
\DischargeRule{\Intro{\lif}}{y}
\UnaryInfC{$!A \lif (!B \lif !A)$}
\DisplayProof
\]
~~~

## Use all three original trees, including A sub 2 above the third rule on the right · line 295

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\delta_1$}
  \DeduceC{$!A_1$}
  \RightLabel{$R$}
  \UnaryInfC{$!A$}
  \DisplayProof
\qquad
  \AxiomC{}
  \RightLabel{$\delta_1$}
  \DeduceC{$!A_1$}
  \AxiomC{}
  \RightLabel{$\delta_2$}
  \DeduceC{$!A_2$}
  \RightLabel{$R$}
  \BinaryInfC{$!A$}
  \DisplayProof
\qquad
  \AxiomC{}
  \RightLabel{$\delta_1$}
  \DeduceC{$!A_1$}
  \AxiomC{}
  \RightLabel{$\delta_2$}
  \DeduceC{$!A_2$}
  \AxiomC{}
  \RightLabel{$\delta_3$}
  \DeduceC{$!A_3$}
  \RightLabel{$R$}
  \TrinaryInfC{$!A$}
  \DisplayProof
  \]
~~~

## Restore the original finite trees of sequents generated from axioms · line 241

~~~tex
સૂત્રસ્થાનોના સાન્ત વૃક્ષો છે, જે
ધારણાઓ અને
અનુમાન-નિયમોથી
આગમનાત્મક રીતે બને છે.
~~~

## Keep just the two introductions in this discharge instruction · line 349

~~~tex
  તો~\Intro{\lif}, \Intro{\lnot} અને (\Log{N1c}માં) \FalseCl માટે
~~~

## Restore the N2 system names with the original table N1 · line 379

~~~tex
\Log{N1c} અને~\Log{N1i}
ના નિયમો
\olref{tab:N1}માં છે.
~~~

## Translate the height convention for a sequent · line 415

~~~tex
જો !!a{formula}~$S$ની
~~~

## Keep the unbracketed original exponent on B before the final tree with discharged assumptions · line 428

~~~tex
\[
\Discharge{!A \land !B}{x}
\]
~~~

## Keep the unbracketed original exponent on B before the final tree with discharged assumptions · line 438

~~~tex
\[
\AxiomC{$\Discharge{!A \land !B}{x}$}
\RightLabel{\Elim{\land}[2]}
\UnaryInfC{$!B$}
\DisplayProof
\qquad
\AxiomC{$\Discharge{!A \land !B}{x}$}
\RightLabel{\Elim{\land}[1]}
\UnaryInfC{$!A$}
\DisplayProof
\]
~~~

## Keep the unbracketed original exponent on B before the final tree with discharged assumptions · line 468

~~~tex
\[
\AxiomC{$\Discharge{!A \land !B}{x}$}
\RightLabel{\Elim{\land}[2]}
\UnaryInfC{$!B$}
\LeftSubproofLabel{$\delta_2$}
\AxiomC{$\Discharge{!A \land !B}{x}$}
\RightLabel{\Elim{\land}[1]}
\UnaryInfC{$!A$}
\RightSubproofLabel{$\delta_3$}
\RightLabel{\Intro{\land}}
\BinaryInfC{$!B \land !A$}
\DisplayProof
\]
~~~

## Use the original indices 1 and 2 in the height statement · line 458

~~~tex
$\pheight{\delta_2} = \pheight{\delta_3} = 1$
~~~
