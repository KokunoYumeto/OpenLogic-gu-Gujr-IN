# content/proof-theory/normalization/introduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ac9c48a6ebefba5cc41a047230e24e04fa761c6366feaa6dea942bab2f0ffcbc.

## Preserve the proof identifier for the conditional · line 21

~~~tex
તમારી !!{proof}~$\delta$
~~~

## Translate the claim about subformulas and both calculi without extra conditions · line 104

~~~tex
અહીંના અંતઃપ્રજ્ઞાવાદી તંત્ર માટે ઉપ-!!{formula}
ગુણધર્મનું યોગ્ય સ્વરૂપ એ છે કે નિષ્કર્ષ અને ખુલ્લી
ધારણાઓનાં ઉપ-!!{formula}s, પરિમાણકીય પદ-અવેજીથી
મળતાં તેમનાં દૃષ્ટાંતો અને~$\lfalse$ વાપરીને
તે જ નિષ્કર્ષની સામાન્ય !!{proof} મેળવી શકાય છે.
ખુલ્લી ધારણા વિનાના પ્રમેય માટે ફક્ત નિષ્કર્ષનાં
આવાં ઉપસૂત્રો અને અસત્ય પૂરતાં છે. શાસ્ત્રીય રૂપમાં શાસ્ત્રીય વિરોધાભાસ-તર્કમાં
વપરાતી નકારેલી ધારણાઓ માટે અનુરૂપ શરત ઉમેરવી પડે છે.
સિક્વન્ટ-કલનમાં આ
ગુણધર્મ કટ-નિવારણમાંથી
અને સ્વાભાવિક નિગમનમાં
સામાન્યીકરણમાંથી ફલિત
થાય છે.
~~~

## Keep the two delta two labels in the original diagram · line 31

~~~tex
\[
\AxiomC{$\Discharge{!A}{x}$}
\RightLabel{$\delta_2$}
\DeduceC{$!B$}
\DischargeRule{\Intro{\lif}}{x}
\UnaryInfC{$!A \lif !B$}
\AxiomC{}
\RightLabel{$\delta_1$}
\DeduceC{$!A$}
\RightLabel{\Elim{\lif}}
\BinaryInfC{$!B$}
\DisplayProof
\]
~~~
