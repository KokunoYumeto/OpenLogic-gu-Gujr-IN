# content/intuitionistic-logic/tableaux/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 edb13d18256d51fa6b624142f408cc23f96bd346945ded8a60ff5bfe63e121c0.

## Keep the reference to the modal case. · line 35

~~~tex
  સ્ફુરણાવાદી કિસ્સામાં આ રીત લાગુ કરવા
~~~

## Keep the immediate extension in the definition. · line 47

~~~tex
  $\sigma,\tau\in P$ હોય અને $\sigma$ એ~$\tau$નો
  પ્રારંભિક ખંડ હોય, ત્યારે $Rf(\sigma)f(\tau)$ હોય.
~~~

## Enumerate the extensions as in the original observation. · line 62

~~~tex
આથી, જ્યારે $\sigma$ અને $\sigma.{*}$ બંને~$P$માં હોય, ત્યારે
$Rf(\sigma)f(\sigma.{*})$ હોય છે. ખાલી વિસ્તારનો કિસ્સો~$R$ની
સ્વવાચકતાથી પણ મળે છે.
~~~

## The proof uses the bare signed constant. · line 91

~~~tex
  $\sFmla{\True}{\lfalse}[\sigma]$ ધરાવતો
~~~

## Preserve the printed relation, citation and repeated value at sigma in the conditional. · line 94

~~~tex
  વળી, બંને વિરોધી ચિહ્નિત સૂત્રોને સંતોષતું
  નિદર્શ~$\mModel{M}$ અને $P(\Gamma)$નું અર્થઘટન~$f$
  હોઈ શકે નહીં. જો $\mSat{M}{!A}[f(\sigma)]$
  હોય, તો $Rf(\sigma)f(\sigma.{*})$ અને
  \olref[sem][rel]{prop:true-monotonic} મુજબ
  $\mSat{M}{!A}[f(\sigma.{*})]$ પણ હોય.
~~~

## The exercise has no displayed prefix on this formula. · line 174

~~~tex
\item $\sFmla{\False}{!B \lor !C}[\sigma] \in \Gamma$
~~~

## Use membership of the one prefix, without a condition on extensions. · line 183

~~~tex
  $\sigma.n$ શાખા પર નવો ઉપસર્ગ છે: તે પોતે કે
  તેનો કોઈ વિસ્તાર $P(\Gamma)$માં નથી.
~~~

## The goal adds a single signed implication. · line 190

~~~tex
  $\Gamma \cup \{\sFmla{\True}{!B}[\sigma.n],
  \sFmla{\False}{!C}[\sigma.n]\}$ સંતોષ્ય છે
~~~

## Omit the alternative proof for arbitrary prefix extensions. · line 204

~~~tex
  અર્થઘટન છે. ખરેખર, નવા ઉપસર્ગનો દરેક અગાઉથી
  વપરાયેલો પ્રારંભિક ખંડ $\sigma$નો પણ પ્રારંભિક
  ખંડ છે, તેથી $f$ની શરત અને પરંપરિતતાથી તેના
  જગતમાંથી $w$ સુલભ છે. નવા ઉપસર્ગનો કોઈ અગાઉથી
  વપરાયેલો વિસ્તાર નથી; તેથી બીજી કોઈ નવી
  સુલભતા-શરત ઉમેરાતી નથી. સ્પષ્ટ છે કે
~~~

## The conclusion retains the sign and connective of the goal. · line 215

~~~tex
  એ $\Gamma \cup \{\sFmla{\True}{!B}[\sigma.n],
  \sFmla{\False}{!C}[\sigma.n]\}$ સંતોષે છે.
~~~

## Retain the reference to two premises. · line 218

~~~tex
હવે બે નવી શાખાઓ આપતા નિયમો જોઈએ.
~~~

## Restore the syntactic sign at the end of the proof. · line 272

~~~tex
  $\Gamma \Entails !A$ હોવું જ જોઈએ.
~~~
