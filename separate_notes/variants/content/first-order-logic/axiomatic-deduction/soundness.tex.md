# content/first-order-logic/axiomatic-deduction/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3556c6aa49bbe581af214f225356f36823b0bfc6d955bd9d3c003c5ca510eef7.

## The first item says valid in both modes. Keep the two forms in the later corollary · line 22

~~~tex
\item દરેક !!{derivable}~$!A$ \iftag{FOL}{પ્રામાણ્ય}{પુનરુક્તિ} છે;
~~~

## Keep the theorem as the implication stated by the authors, without an additional sentence hypothesis · line 55

~~~tex
\iftag{FOL}{માનો કે $\Gamma$ વાક્યોનો ગણ છે અને $!A$ એક વાક્ય છે. }{}

~~~

## The authors begin with induction on length, without an extra reduction to a finite set and replacement of variables with constants · line 60

~~~tex
\iftag{FOL}{સાન્ત આધારવાક્યોનો આધારગણ પસંદ કરો. તેની સાન્ત !!{derivation}માં
દરેક મુક્ત ચલને એક જુદા નવા અચળથી બદલો અને તેના દરેક મુક્ત આવર્તન પર એ જ
પ્રતિસ્થાપન કરો. તેથી વાક્યરૂપ આધારવાક્યો અને ફલિતવાક્ય યથાવત્ રહે છે તથા
વચલાં બધાં સૂત્રો વાક્યો બને છે. આ પ્રતિસ્થાપનો સ્વયંસિદ્ધિઓના દૃષ્ટાંતો,
મોડસ પોનેન્સ અને પરિમાણક-નિયમોને જાળવે છે: નવા અચળો !!{derivation}માં
પહેલેથી આવેલા દરેક આઇગનચલ-અચળથી જુદા છે. મૂળ ભાષાની દરેક સંરચનાનો એવો
વિસ્તાર છે જે આ સાન્ત સંખ્યામાં નવા અચળોનું અર્થઘટન કરે છે. તેથી આ સાન્ત
આધારગણમાંથી મળતી વાક્યોની !!{derivation} માટે યથાર્થતા સાબિત કરવી પૂરતી
છે; આ ગણને ફરી $\Gamma$ કહીએ છીએ.}{}

~~~

## Start the proof directly with the set of premises · line 69

~~~tex
~$\Gamma$માંથી $!A$ની !!{derivation}ની લંબાઈ પર ગણિતીય અનુમાન વડે.
~~~

## Keep the original base case without our further explanation · line 77

~~~tex
અગાઉનાં અનુમાન-પગલાં ગમે તે હોય, છેલ્લી પંક્તિ સ્વયંસિદ્ધિ કે આધારવાક્ય
હોય ત્યારે પણ આ જ સીધી દલીલ લાગુ પડે છે.


~~~

## Keep the antecedent in the weak soundness corollary as printed · line 137

~~~tex
જો $\Proves !A$ હોય\iftag{FOL}{ અને $!A$ વાક્ય હોય}{}, તો $!A$ \iftag{FOL}{પ્રામાણ્ય}{પુનરુક્તિ} છે.
~~~

## The corollary assumes satisfiability without adding a sentence restriction · line 142

~~~tex
જો $\Gamma$ \iftag{FOL}{વાક્યોનો સંતોષ્ય ગણ}{સંતોષ્ય} હોય, તો તે સુસંગત છે.
~~~
