# content/proof-theory/natural-deduction/quantifiers.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8d906d05b2076fddca5cb2a795313eb5b7968297c9f403d858b279bf302d1266.

## The lemma requires a term without the specified eigenvariables and imposes no closedness condition · line 53

~~~tex
અને~$t$ એવું બંધ પદ હોય
~~~

## The original repeats its universal-introduction display here. Keep the alternative existential tree separate · line 183

~~~tex
    \[
    \AxiomC{}
    \RightLabel{$\Subst{\delta_1'}{t}{c}$}
    \DeduceC{$\lexists[x][!A(x,t)]$}
    \AxiomC{$\Discharge{!A(a,t)}{x}$}
    \RightLabel{$\Subst{\delta_2'}{t}{c}$}
    \DeduceC{$\Subst{!C}{t}{c}$}
    \DischargeRule{\Elim{\lexists}}{x}
    \BinaryInfC{$\Subst{!C}{t}{c}$}
    \DisplayProof
    \]
~~~

## Keep c in the existential formula in the induction step · line 173

~~~tex
    $\lexists[x][!A(x,t)]$ની
~~~

## Restore the second conclusion C as written · line 176

~~~tex
    $\Subst{!C}{t}{c}$ની
~~~

## Preserve the stated condition on C and the open assumptions · line 197

~~~tex
    $\Subst{!C}{t}{c}$માં
    કે કોઈ બાકી ખુલ્લી ધારણામાં
    $a$ આવતો નથી.
~~~

## State that only eigenvariables change in this proposition · line 213

~~~tex
માત્ર સ્વનિર્ધારક ચલો બદલવામાં અને નિવૃત્ત ધારણાઓનાં ચિહ્નોનું
સાતત્યપૂર્વક નામબદલવામાં જુદી પડે છે.
~~~

## Remove additional discharge preparation · line 218

~~~tex
પહેલાં નિવૃત્ત ધારણાઓનાં ચિહ્નોનું સાતત્યપૂર્વક નામબદલો, જેથી કોઈ
નિવૃત્તિ-ચિહ્ન તેનો અનુમાન નિવૃત્ત કરે તે ધારણાઓની બહાર ફરી વપરાય નહીં.
આથી બધી ખુલ્લી ધારણાઓ અને સાબિતીની રચના જળવાય છે, અને આગળનાં સ્થાનિક
પ્રતિસ્થાપનો એક જ ચિહ્ન ધરાવતાં અસુસંગત સૂત્રો બનાવતાં નથી.

~~~

## The clean and dirty terminology is for this proof alone · line 222

~~~tex
આ સાબિતી માટે~$\delta$માંના
~~~

## Retain the immediate subproof wording without adding two special cases · line 228

~~~tex
અને તે અનુક્રમે \Intro{\lforall}ની તાત્કાલિક ઉપ-!!{proof}
અથવા \Elim{\lexists}ના ગૌણ આધારવિધાન સુધીની ઉપ-!!{proof}
~~~

## Do not add another selection condition · line 245

~~~tex
નહિતર સૌથી ઉપરનું
અસ્વચ્છ સ્વનિર્ધારક ચલવાળું
અનુમાન પસંદ કરો;
~~~

## Translate the stated reason for regularity, without the alternative argument · line 265

~~~tex
તેમાં અસ્વચ્છ
સ્વનિર્ધારક ચલવાળું અનુમાન
નથી, તેથી~$\delta_2$
નિયમિત છે. વળી પસંદ કરેલો
ચલ તેના કોઈ અનુમાનનો
સ્વનિર્ધારક ચલ નથી;
હોય તો તે અનુમાન પણ
અસ્વચ્છ બનત.
~~~

## Follow the authors’ comparison with n · line 304

~~~tex
વધુમાં વધુ~$n-1$
~~~

## Preserve the instruction to take the topmost inference in the exercise · line 313

~~~tex
સાબિતીમાં સૌથી ઉપરનું
અસ્વચ્છ સ્વનિર્ધારક
ચલવાળું અનુમાન~\Elim{\lexists}
~~~
