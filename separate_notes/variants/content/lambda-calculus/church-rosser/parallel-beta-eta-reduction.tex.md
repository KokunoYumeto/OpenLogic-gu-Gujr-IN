# content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 a23637bb6eb2ad7adec742ee15c8fa9bad2bb947b822e2c2cf396a76658506c6.

## Keep the single beta arrow in the premise of the second clause · line 22

~~~tex
    \item \ollabel{defn:beredpar2} જો $N \beredpar N'$,
~~~

## Use the free-variable expression as printed in the fifth clause · line 31

~~~tex
      $x \notin \FV{N}$.
~~~

## Keep the extra free-variable lemma and proof outside the section · line 47

~~~tex
\begin{lem}\ollabel{lem:fv}
  $M\beredpar M'$ હોય તો~$\FV{M'}\subseteq\FV{M}$.
\end{lem}
\begin{proof}
  નિયમ-ઉપજ પર આગમનથી. ચલ, અમૂર્તીકરણ અને અનુપ્રયોગના
  કિસ્સા મુક્ત ચલોની વ્યાખ્યાથી મળે છે. $\beta$-નિયમમાં
  સ્થાનાપન્નના મુક્ત ચલો
  $(\FV{N'}\setminus\{x\})\cup\FV{Q'}$માં સમાય છે;
  આગમનની ધારણાથી આ મૂળ અનુપ્રયોગના મુક્ત ચલોનો ઉપગણ છે.
  $\eta$-નિયમમાં~$\FV{N'}\subseteq\FV{N}$ છે અને
  $x\notin\FV{N}$ હોવાથી મૂળ અમૂર્તીકરણના મુક્ત ચલો
  બરાબર~$\FV{N}$ છે.
\end{proof}

~~~

## Use the same free-variable expression in the final equation · line 72

~~~tex
                                                      \notin \FV{N}$}
~~~

## Keep suggested precedence conditions separate from the definition · line 74

~~~tex
  પાંચમી કલમ લાગુ પડતી હોય ત્યારે તેને બીજી કલમથી
  પહેલાં લાગુ કરવાની છે; બીજી કલમ બાકી અમૂર્તીકરણો
  માટે છે. નહિ તો એક જ $\eta$-સંકોચ્ય પદને બંને
  કલમો જુદાં મૂલ્યો આપે.

~~~

## Separate the additional well-definedness argument from the translation · line 80

~~~tex
આ વ્યાખ્યા મૂળ પદોની રચના પર પુનરાવર્તનથી નક્કી થાય છે.
$\alpha$-સામ્ય પદની રચના તથા $\eta$-શરત જાળવે છે;
વર્ગો પરનું સ્થાનાપન્ન પણ સુવ્યાખ્યાયિત છે. તેથી
\olref[pb]{defn:bcd} પછીની દલીલની જેમ આ વ્યાખ્યા
$\Lambda$-પદો પર ઉતરે છે. વધુમાં,
$\FV{\becd{M}}\subseteq\FV{M}$: આ રચના પર આગમનથી,
સ્થાનાપન્નની મુક્ત-ચલ સીમા અને $\eta$-શરતથી મળે છે.

~~~

## Preserve the proof and both adjacent references without the additional substitution lemma · line 97

~~~tex
  પહેલા ચાર કિસ્સા \olref[pb]{lem:comp} જેવા છે;
  ક્રમિક સ્થાનાપન્નોના ક્રમ માટે ત્યાં સંપૂર્ણ સાબિત કરેલો
  \olref[pb]{lem:sub-compose} વાપરીએ. છેલ્લો નિયમ
  \olref{defn:beredpar5} હોય તો
  $M$ એ $\lambd[x][Nx]$ અને $M'$ એ $N'$, કોઈક
  $x$, $N$ અને~$N'$ માટે, જ્યાં $x \notin \FV{N}$ અને
  $N \beredpar N'$. બતાવવું છે કે
  $\Subst{(\lambd[x][Nx])}{R}{y} \beredpar
  \Subst{N'}{R'}{y}$. $x$ને $y$, $R$ અને~$R'$થી
  તાજો પસંદ કરીએ તો જરૂરી દાવો
  $\lambd[x][\Subst{N}{R}{y} x] \beredpar
  \Subst{N'}{R'}{y}$ બને છે. અહીં
  $x \notin \FV{\Subst{N}{R}{y}}$ પણ છે.
  તેથી આગમનની ધારણા અને
  \olref{defn:beredpar5}
  લાગુ પડે છે.
~~~

## Keep the new application lemma separate from the textbook · line 115

~~~tex
\begin{lem}\ollabel{lem:app-bridge}
  $P=\lambd[x][N]$, $P\beredpar P'$ અને
  $Q\beredpar Q'$ હોય તો
  \[
  P'Q'\beredpar
  \Subst{\becd{N}}{\becd{Q}}{x}.
  \]
\end{lem}
આ સહાયક લેમ્મો અને હવે પછીનો લેમ્મો નીચે એકસાથે સાબિત કરીએ.


~~~

## Return to induction on the derivation and the last eta case without the extra proof by term size · line 131

~~~tex
  પદમાં ચલો, અમૂર્તીકરણો અને અનુપ્રયોગોની કુલ સંખ્યા પર
  સબળ આગમન કરીએ. દરેક કદ માટે પહેલાં
  \olref{lem:app-bridge}નું લાગુ પડતું અનુપ્રયોગ-પદ સાબિત
  કરીએ, પછી હાલનો દાવો. નીચે વપરાતા ઉપપદો અને
  સહાયક અનુપ્રયોગોનું કદ કડક રીતે નાનું છે.

  સહાયક દાવામાં $P=\lambd[x][N]$ છે.
  $P\beredpar P'$નો છેલ્લો નિયમ અમૂર્તીકરણનો હોય તો
  $P'=\lambd[x][N']$ અને~$N\beredpar N'$.
  નાનાં પદો~$N,Q$ માટે આગમનની ધારણાથી
  $N'\beredpar\becd{N}$ અને~$Q'\beredpar\becd{Q}$.
  $\beta$-નિયમથી સહાયક દાવો મળે છે.
  બીજો શક્ય છેલ્લો નિયમ $\eta$નો છે:
  $N=Rx$, $x\notin\FV{R}$ અને~$R\beredpar P'$.
  $R$ અમૂર્તીકરણ ન હોય તો
  $\becd{Rx}=\becd{R}x$. આગમનની ધારણાથી
  $P'\beredpar\becd{R}$ અને~$Q'\beredpar\becd{Q}$,
  એટલે અનુપ્રયોગના નિયમથી
  $P'Q'\beredpar\becd{R}\becd{Q}$;
  આ જ~$\Subst{\becd{Rx}}{\becd{Q}}{x}$ છે.
  અહીં~$x\notin\FV{\becd{R}}$ વપરાય છે.
  $R=\lambd[y][B]$ હોય તો~$y$ને $x,Q$થી તાજો લો.
  નાનાં અનુપ્રયોગ~$RQ$ પર સહાયક આગમનની ધારણાથી
  \[
  P'Q'\beredpar\Subst{\becd{B}}{\becd{Q}}{y}.
  \]
  વળી~$\becd{Rx}=\Subst{\becd{B}}{x}{y}$.
  $x\notin\FV{\becd{B}}$ અને~$y\notin\FV{\becd{Q}}$
  હોવાથી \olref[pb]{lem:sub-compose}થી
  \[
  \Subst{\Subst{\becd{B}}{x}{y}}{\becd{Q}}{x}
  =\Subst{\becd{B}}{\becd{Q}}{y}.
  \]
  તેથી આ કિસ્સામાં પણ સહાયક દાવો મળે છે.

  હવે હાલના દાવાને છેલ્લા સમાંતર નિયમ મુજબ સાબિત કરીએ:
  \begin{enumerate}
  \item ચલનો નિયમ હોય તો બંને પદ અને પૂર્ણ વિકાસ એક જ ચલ છે.
  \item અમૂર્તીકરણનો નિયમ હોય:
    $M=\lambd[x][N]$, $M'=\lambd[x][N']$ અને
    $N\beredpar N'$.
    $M$ $\eta$-સંકોચ્ય ન હોય તો
    $\becd{M}=\lambd[x][\becd{N}]$ છે;
    મુખ્ય ભાગ પર આગમનની ધારણા અને અમૂર્તીકરણનો નિયમ વાપરીએ.
    જો~$N=Rx$ અને~$x\notin\FV{R}$ હોય, તો
    $Rx\beredpar N'$નો છેલ્લો નિયમ બે પ્રકારનો હોઈ શકે.
    અનુપ્રયોગનો નિયમ હોય તો
    $N'=R'x$ અને~$R\beredpar R'$.
    આગમનની ધારણાથી~$R'\beredpar\becd{R}$ અને
    \olref{lem:fv}થી~$x\notin\FV{R'}$.
    $\eta$-નિયમથી~$\lambd[x][R'x]\beredpar\becd{R}$
    મળે છે, જે~$\becd{M}$ છે.
    $\beta$-નિયમ હોય તો~$R=\lambd[y][B]$,
    $B\beredpar B'$ અને~$N'=\Subst{B'}{x}{y}$;
    $y\neq x$ પસંદ કરીએ.
    $x\notin\FV{B}$ હોવાથી
    \olref{lem:fv}થી~$x\notin\FV{B'}$.
    આમ~$\lambd[x][\Subst{B'}{x}{y}]$ અને
    $\lambd[y][B']$ એક જ $\alpha$-સામ્ય વર્ગ છે.
    $R\beredpar\lambd[y][B']$ હોવાથી નાનાં પદ~$R$
    માટે આગમનની ધારણાથી તે~$\becd{R}=\becd{M}$માં
    સમાંતર લઘુકૃત થાય છે.
  \item અનુપ્રયોગનો નિયમ હોય:
    $M=PQ$, $M'=P'Q'$, $P\beredpar P'$ અને
    $Q\beredpar Q'$.
    $P$ અમૂર્તીકરણ ન હોય તો બંને ઉપપદો પર આગમનની
    ધારણા અને અનુપ્રયોગનો નિયમથી
    $P'Q'\beredpar\becd{P}\becd{Q}=\becd{M}$.
    $P=\lambd[x][N]$ હોય તો હમણાં સાબિત કરેલો
    \olref{lem:app-bridge} વાપરીએ.
    તે~$P'$ પણ અમૂર્તીકરણ હોય એવી ધારણા લેતો નથી.
  \item $\beta$-નિયમ હોય:
    $M=(\lambd[x][N])Q$ અને
    $M'=\Subst{N'}{Q'}{x}$.
    બંને ઉપપદો પર આગમનની ધારણા અને
    \olref{lem:comp}થી
    \[
    \Subst{N'}{Q'}{x}\beredpar
    \Subst{\becd{N}}{\becd{Q}}{x}=\becd{M}.
    \]
  \item $\eta$-નિયમ હોય:
    $M=\lambd[x][Nx]$, $x\notin\FV{N}$,
    $M'=N'$ અને~$N\beredpar N'$.
    નાનાં પદ~$N$ પર આગમનની ધારણાથી
    $N'\beredpar\becd{N}=\becd{M}$.
  \end{enumerate}
~~~

## Use the original one-line proof · line 224

~~~tex
  $M\beredpar P$ અને~$M\beredpar Q$ હોય તો
  \olref{lem:cont}થી બંને~$\becd{M}$માં સમાંતર લઘુકૃત થાય છે.
~~~
