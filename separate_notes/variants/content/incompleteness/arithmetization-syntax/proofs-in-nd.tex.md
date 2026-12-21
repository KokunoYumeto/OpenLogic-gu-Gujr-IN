# content/incompleteness/arithmetization-syntax/proofs-in-nd.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e6ab3b20acdefaa5474e125998e555d15e85efd0cd3de898f32dca5d78413ccd.

## Original inductive definition without preliminary relabelling of assumptions · line 29

~~~tex
  સ્વાભાવિક નિગમનની !!a{derivation}નો કોડ આપતાં પહેલાં ધન અંકીય
  ચિહ્નનોને ફરી નામ આપો જેથી જુદાં નિવૃત્તિ-અનુમાનોને જુદાં ચિહ્નનો મળે.
  ધારણા પરનું ચિહ્નન એ અનુમાનનો નિર્દેશ કરે છે અને માત્ર એવા આધારવાક્યોમાં
  આવે છે જ્યાં તે નિયમ નિવૃત્તિની પરવાનગી આપે છે. આ પુનઃનામકરણથી કોઈ
  સૂત્ર કે નિવૃત્તિ-સંબંધ બદલાતો નથી. પછી $\Gn{\delta}$ને નીચેના આધાર
  અને અનુગામી રચના-નિયમોથી વ્યાખ્યાયિત કરીએ:
~~~

## Preserve the condition undischarged and the numerical label in the second case · line 40

~~~tex
    ધારણાને નિવૃત્તિ માટે ચિહ્નન આપેલું ન હોય તો
    નંબર~$n$ એ~$0$ છે; અન્યથા તે
    ધારણાનું ધન અંકીય ચિહ્નન છે. કોઈ મોટા વૃક્ષમાં
    ચિહ્નિત ધારણા નિવૃત્ત થવાની હોય તો તેના ઉપવૃક્ષના
    સંકેતમાં પણ એ જ ચિહ્નન રહે છે. ખરેખર નિવૃત્ત થઈ છે
    કે નહીં તે આગળનું $\fn{OpenAssum}$ તપાસે છે.
~~~

## Keep this first code distinct from the example of conjunction introduction · line 92

~~~tex
    \Gn{(!A \land !B)}, 1}$ થાય.
~~~

## No condition or default value for the last rule here · line 123

~~~tex
નિવૃત્તિ-ચિહ્નન આપે છે અને બિનધારણા
કિસ્સામાં
$\fn{LastRule}(d) = (d)_{(d)_0 + 3}$
છેલ્લા અનુમાનનો પ્રકાર દર્શાવતો નંબર
આપે છે. માત્ર ધારણા હોય ત્યારે આ
વિધેયને શૂન્ય મૂલ્ય આપીને સર્વત્ર
વ્યાખ્યાયિત કરી શકીએ.
~~~

## The authors proceed directly to the proposition without inserting a Node predicate or extra tests on each subderivation · line 140

~~~tex
આદિમ પુનરાવર્તી વિધેય $\fn{Node}(d)$ આ પ્રમાણે લો:
\[
\fn{Seq}(d)\land
[((d)_0=0\land\len{d}=3)\lor
 ((d)_0\leq3\land\len{d}=(d)_0+4)].
\]
તે ધારણા અથવા અનુમાનના ટપલનો ચોક્કસ આકાર તપાસે છે. નીચે દરેક નિયમની
તપાસમાં $\fn{Node}(d)$ અને દરેક સીધા ઉપનિગમન માટે
$\fn{Node}((d)_i)$, જ્યાં $1\leq i\leq(d)_0$, પણ જરૂરી છે.


~~~

## The sequence length has the stated bound d · line 185

~~~tex
    શ્રેણી આપે છે. તેમાં પુનરાવૃત્તિઓ હોઈ શકે છે.
~~~

## Use the bound i less than d, with no paragraph about a different bound · line 187

~~~tex
    \begin{multline*}
    \fn{Assum}(x, d, n) \defiff {}\\
    \bexists{i<\len{\fn{SubtreeSeq}(d)}}{(\fn{SubtreeSeq}(d))_i =
      \tuple{0, x, n}}.
    \end{multline*}
~~~

## Translate the condition on assumptions for the given n, without a new exception for n equal to zero · line 192

~~~tex
  \item $\fn{Discharge}(x, d, n)$
    સંબંધ આદિમ પુનરાવર્તી છે તે બતાવવું છે.
    તે ત્યારે સત્ય છે જ્યારે ગડેલ-સંખ્યા~$d$
    ધરાવતી !!{derivation}માં ચિહ્નન~$n$
    ધરાવતી બધી ધારણાઓ ગડેલ-સંખ્યા~$x$
    ધરાવતા !!{formula} હોય. ધન ચિહ્નન માટે આ શરત
    તપાસવી પડે; $n=0$ હોય તો કોઈ ધારણા નિવૃત્ત કરવાની નથી.
    એટલે નિવૃત્તિની અનુમતિનો સંબંધ આ છે:
    $n=0 \lor \bforall{y<d}{(\fn{Assum}(y, d, n) \lif y
      = x)}$.
~~~

## Keep the identity case without inserting a last-rule test · line 264

~~~tex
  \begin{multline*}
    (d)_0 = 0 \land \fn{DischargeLabel}(d) = 0 \land
    \fn{LastRule}(d) = 15 \land {}\\
    \bexists{t<d}{(\fn{ClTerm}(t) \land 
      \fn{EndFmla}(d) = {}\\
      \Gn{{\eq}(} \concat t \concat \Gn{,} \concat t \concat \Gn{)})}.
  \end{multline*}
~~~

## Keep the stated discharge condition in implication introduction without additional tests or a separate zero case · line 281

~~~tex
  \begin{multline*}
    (d)_0 = 1 \land \fn{LastRule}(d)=5 \land {}\\
    \bexists{a<d}{((\fn{DischargeLabel}(d)=0 \lor
      \fn{Discharge}(a, (d)_1, \fn{DischargeLabel}(d))) \land {}}\\
      (\fn{DischargeLabel}(d)=0 \lor
      \fn{Assum}(a,(d)_1,\fn{DischargeLabel}(d))) \land {}\\
      \fn{EndFmla}(d) = (\Gn{(} \concat a \concat \Gn{\lif}
      \concat \fn{EndFmla}((d)_1) \concat \Gn{)}))
  \end{multline*}
~~~

## Use the existential introduction condition as printed · line 305

~~~tex
  \begin{multline*}
    (d)_0 = 1 \land \fn{DischargeLabel}(d) = 0 \land
    \fn{LastRule}(d) = 13 \land {} \\
    \bexists{a < d}{\bexists{x<d}{\bexists{t<d}{
          (\fn{ClTerm}(t) \land \fn{Var}(x)  \land {}}}}\\
    \fn{Subst}(a,t,x) = \fn{EndFmla}((d)_1) \land
    \fn{EndFmla}(d) = (\Gn{\lexists} \concat x \concat a)).
  \end{multline*}
~~~

## The five NodeCode cases precede Correct only in this version · line 314

~~~tex
  $\fn{NodeCode}(d)$ એ નીચેના પાંચ ચોક્કસ
  ટપલ-સ્વરૂપોમાંથી એક હોવાની શરત છે. અહીં સંક્ષેપમાં
  $e=\fn{EndFmla}(d)$, $n=\fn{DischargeLabel}(d)$ અને
  $k=\fn{LastRule}(d)$ લખ્યાં છે:
  \begin{multline*}
    d=\tuple{0,e,n} \lor d=\tuple{0,e,n,k} \lor {}\\
    [(d)_0=1 \land d=\tuple{1,(d)_1,e,n,k}] \lor {}\\
    [(d)_0=2 \land d=\tuple{2,(d)_1,(d)_2,e,n,k}] \lor {}\\
    [(d)_0=3 \land d=\tuple{3,(d)_1,(d)_2,(d)_3,e,n,k}].
  \end{multline*}

~~~

## Keep the authors’ disjunction, the scope of Sent and the bounds in the assumption case · line 326

~~~tex
  \begin{multline*}
    \fn{NodeCode}(d) \land \fn{Sent}(\fn{EndFmla}(d)) \land \bigl[{}\\
    (\fn{LastRule}(d) = 1 \land
    \fn{FollowsBy}_{\Intro\land}(d)) \lor \dots \lor {}\\
    (\fn{LastRule}(d) = 16 \land \fn{FollowsBy}_{\Elim\eq}(d)) \lor {}\\
    \bexists{n<d}{\bexists{x<d}{(d = \tuple{0, x, n})}}\bigr].
  \end{multline*}
~~~

## The proposition gives the condition with if · line 365

~~~tex
  ગડેલ-સંખ્યા~$d$ હોય ત્યારે અને માત્ર ત્યારે સત્ય
~~~

## Deriv uses Correct on the subtree sequence, with no Labels conjunct or argument about node occurrences · line 378

~~~tex
  \[
  \fn{Labels}(d)\land\bforall{i<\len{\fn{SubtreeSeq}(d)}}{\fn{Correct}((\fn{SubtreeSeq}(d))_i)}.
  \]

અહીં $\fn{Labels}(d)$ સંકેતબદ્ધીકરણની વ્યાખ્યામાંની ચિહ્નન-રૂઢિ
તપાસે છે. ધન અનુમાન-ચિહ્નનો માત્ર નિવૃત્તિ-નિયમો પર આવવાં જોઈએ અને દરેક
એવું ચિહ્નન અનુમાનની માત્ર એક ઘટનાનું હોવું જોઈએ. તે ચિહ્નનવાળી દરેક
ધારણા એ અનુમાનની ઉપર એવા આધારવાક્યમાં હોવી જોઈએ જ્યાં નિયમ નિવૃત્તિ
સ્વીકારે: $\Elim{\lor}$ માટે બીજા અને ત્રીજા આધારવાક્યોમાં, તથા
$\Elim{\lexists}$ માટે બીજા આધારવાક્યમાં. જે ધારણાના ધન ચિહ્નનને વૃક્ષમાં
મેળ ખાતું અનુમાન ન હોય તે આ ઉપનિગમનમાં હજી ખુલ્લી છે. આ આદિમ પુનરાવર્તી
તપાસ છે: વધુમાં વધુ $d$ લંબાઈના સંતાન-સૂચકોના માર્ગોથી ગાંઠની ઘટનાઓને
પરિગણિત કરો અને તેમનાં ચિહ્નનો તથા પૂર્વજ-માર્ગો સરખાવો. સાચા સંતાનના
કોડ માતૃગાંઠના કોડ કરતાં નાના હોય છે, તેથી આ સીમામાં દરેક ઘટના આવે છે.
સંચયી ઉપવૃક્ષ-યાદીથી વિપરીત, ઘટનાના માર્ગો ઉપવૃક્ષની જુદી પ્રતિઓને અલગ
ઓળખે છે.
~~~

## Retain if in the statement introducing OpenAssum · line 401

~~~tex
  ગડેલ-સંખ્યા~$z$ હોય ત્યારે અને માત્ર ત્યારે સત્ય
~~~

## Preserve the label n without qualifying its sign · line 408

~~~tex
  ઉપ-!!{derivation}માં ધન ચિહ્નન~$n$
~~~

## There is no zero case in the condition on sequences · line 426

~~~tex
  છે. ધારણાનું ચિહ્નન શૂન્ય હોય અથવા એવી શ્રેણી
~~~

## Preserve the discharge label n without qualifying its sign · line 428

~~~tex
  ધન નિવૃત્તિ-ચિહ્નન~$n$ ધરાવતા
~~~

## Use subsequence, the name Subseq and the printed quantification over any sequence · line 437

~~~tex
  $\delta$ની ઉપ-!!{derivation}sના
  સંકેતોની કોઈ માર્ગ-શ્રેણીના બધા
  ઘટકો તેમાં આવે છે. ઘટક-સમાવેશ
  આદિમ પુનરાવર્તી સંબંધ છે:
  $\fn{AllIn}(s, s')$ ત્યારે અને
~~~

## Use the stated subderivation index j. Put the additional bound B outside the proof · line 448

~~~tex
  $\bexists{j<(d')_0}{d = (d')_{j+1}}$.
  અંતિમ વૃક્ષમાં માર્ગની લંબાઈ અને
  તેના સભ્યોના સંકેતો મૂળ કોડથી
  મર્યાદિત છે; તેથી અગાઉનું
  $\fn{sequenceBound}$ વિધેય
  વાપરીને $B(d)=\fn{sequenceBound}(d,d+1)+1$
  બધા આવા માર્ગોના સંકેતોની
  આદિમ પુનરાવર્તી મર્યાદા આપે છે.
~~~

## Retain Subseq and the strict bound by SubtreeSeq with the final discharge inequality, without a separate argument justifying an alternative test · line 458

~~~tex
  \begin{multline*}
    \bexists{s<B(d)}{(\fn{Seq}(s)\land\len{s}>0\land {}} \\
      \fn{AllIn}(s, \fn{SubtreeSeq}(d)) \land (s)_0 = d \land {} \\
    \bexists{n<d}{((s)_{\len{s} \tsub 1} = \tuple{0, z, n} \land {}}\\
      \bforall{i<(\len{s} \tsub 1)}{(\fn{Subderiv}((s)_{i+1}, (s)_i) \land {}}\\
      (n=0 \lor \fn{DischargeLabel}((s)_i) \neq n)))).
  \end{multline*}
  અલગ $\fn{Subderiv}$ તપાસો માર્ગનો ક્રમ નક્કી કરે છે. અહીં વપરાયેલો
  $B(d)$નો સ્વતંત્ર પરિમિત સીમાનો તર્ક જળવાય છે: માર્ગની લંબાઈ અને તેના
  ઘટકોના કોડ ઉપરથી મર્યાદિત હોવાથી દરેક માર્ગ આ શોધમાં સામેલ થાય છે.

~~~
