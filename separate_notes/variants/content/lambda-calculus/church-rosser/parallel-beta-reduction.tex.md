# content/lambda-calculus/church-rosser/parallel-beta-reduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 c0b3c3aeff2357efcef15cbf923c0068c8a300464d82197eb989aa5d0488951b.

## Preserve the printed beta arrow in the abstraction premise · line 21

~~~tex
    \item \ollabel{defn:bredpar2} જો $N \bredpar N'$, તો
~~~

## Retain the unprimed term in the substitution inside the abstraction · line 138

~~~tex
      \lambd[x][\Subst{N'}{R'}{y}]$.
~~~

## Place the additional condition on three variables outside the text · line 44

~~~tex
આ ઉદાહરણોમાં~$f,x,y$ જુદાં ચલો છે.

~~~

## Translate the authors’ editorial note without an extra introduction · line 78

~~~tex
  નીચે સ્થિર અંગ્રેજી મૂળની સંપાદકીય સ્થિતિ છે.

~~~

## Keep the proposed construction outside the authors’ text · line 84

~~~tex
પુનરાવર્તી વ્યાખ્યા પહેલાં મૂળ $\lambda$-પદોની સાન્ત
રચના પર કરીએ: ચલ, અમૂર્તીકરણ અને અનુપ્રયોગના કિસ્સા
દર્શાવેલી કલમોથી નક્કી થાય છે. અનુપ્રયોગની ડાબી બાજુ
અમૂર્તીકરણ છે કે નહીં તે પણ રચનાથી નક્કી થાય છે.
$\alpha$-સામ્ય આ રચના જાળવે છે. રચના પર આગમનથી,
મુક્ત ચલો, વર્ગો પરનાં અમૂર્તીકરણ અને અનુપ્રયોગ, તથા
સુવ્યાખ્યાયિત સ્થાનાપન્ન વાપરતાં,
$M\aeq N$ હોય તો બંને પૂર્ણ વિકાસોના પરિણામો
$\alpha$-સામ્યવાળાં મળે છે. તેથી
\olref[lam][syn][tr]{sec}ની વર્ગો પર વિધેય ઉતારવાની રીતથી
આ વ્યાખ્યા $\Lambda$-પદો પર સુવ્યાખ્યાયિત છે.

~~~

## Move the extra successive-substitution lemma and proof out of the translation · line 96

~~~tex
\begin{lem}\ollabel{lem:sub-compose}
  $x\neq y$ અને~$x\notin\FV{R}$ હોય તો
  \[
  \Subst{\Subst{M}{Q}{x}}{R}{y}
  =
  \Subst{\Subst{M}{R}{y}}{\Subst{Q}{R}{y}}{x}.
  \]
\end{lem}
\begin{proof}
  $M$ની રચના પર આગમનથી; સમાનતા $\alpha$-સામ્ય વર્ગોની છે.
  $M=x$ હોય તો બંને બાજુ~$\Subst{Q}{R}{y}$ મળે છે.
  $M=y$ હોય તો ડાબી બાજુ~$R$ અને જમણી બાજુ
  $\Subst{R}{\Subst{Q}{R}{y}}{x}$ છે; $x\notin\FV{R}$
  હોવાથી તે પણ~$R$ છે. અન્ય ચલ માટે બંને બાજુ તે ચલ મળે છે.
  અનુપ્રયોગ માટે તેના બંને ઉપપદો પર આગમનની ધારણા લાગુ પડે છે.
  અમૂર્તીકરણ $\lambd[z][N]$ માટે બાંધનાર~$z$ને
  $x,y$ તથા~$Q,R$ના બધા મુક્ત ચલોથી તાજો પસંદ કરો.
  ત્યારે~$z$ એ~$\Subst{Q}{R}{y}$માં પણ મુક્ત નથી:
  સ્થાનાપન્નથી નવા મુક્ત નામો ફક્ત~$Q$ કે~$R$માંથી આવે છે.
  બંને ક્રમિક સ્થાનાપન્નો અમૂર્તીકરણની અંદર ઉતરે છે.
  મુખ્ય ભાગ~$N$ પર આગમનની ધારણાથી સમાનતા મળે છે;
  પછી બંને બાજુ~$\lambd[z]$ લગાડીએ.
  તાજા પ્રતિનિધિની પસંદગી પરિણામનો વર્ગ બદલતી નથી.
\end{proof}

~~~

## Keep the original formulation without a new binder requirement · line 136

~~~tex
      યોગ્ય તાજા બાંધનાર~$x$ પસંદ કર્યા પછી

~~~

## Follow the original restatement of the substitution · line 145

~~~tex
      \Subst{\Subst{N'}{Q'}{x}}{R'}{y}$.
      બાંધનાર~$x$ને $y$, $R$ અને~$R'$થી તાજો
      પસંદ કર્યા પછી દાવાને નીચેના સ્વરૂપમાં લાવવાનો રહે છે:
~~~

## Keep the use of the additional lemma in the separate discussion · line 150

~~~tex
      \olref{lem:sub-compose}ને $N',Q',R'$ પર લાગુ કરતાં
      જમણી બાજુ દર્શાવેલા મૂળ ક્રમના સ્થાનાપન્ન બરાબર છે.

~~~

## Use the original one-line proof · line 221

~~~tex
  $M\bredpar P$ અને~$M\bredpar Q$ હોય તો
  \olref{lem:cont}થી $P\bredpar\bcd{M}$ અને
  $Q\bredpar\bcd{M}$. આ જ જરૂરી સમાન અનુગામી પદ છે.
~~~
