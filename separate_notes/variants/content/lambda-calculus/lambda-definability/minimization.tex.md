# content/lambda-calculus/lambda-definability/minimization.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b9c1893361e781242b2e9b87bb172141c60be5961b02f186fd9259443b868233.

## State the authors’ hypotheses on f · line 23

~~~tex
  સર્વત્ર વ્યાખ્યાયિત, નિયમિત અને !!{lambda definable} હોય, તો
~~~

## Use the original function h · line 25

~~~tex
  g(x_1, \dots, x_k) = \umin{y}{f(x_1,\dots,x_k, y) = 0}
~~~

## Use the original function h · line 27

~~~tex
  વડે વ્યાખ્યાયિત $g$ પણ !!{lambda definable} છે.
~~~

## Use the original function h · line 33

~~~tex
  $g$ને !!{lambda define} કરવા આપણે શોધ-વિધેય
~~~

## Use the original function h · line 64

~~~tex
    & \red \num{g(n_1, \dots, n_k)}.
~~~

## Translate the informal account without substituting a particular combinator · line 40

~~~tex
  અહીં~$Y$ એ \olref[fp]{defn:Turing-Y}નો ટ્યુરિંગ સ્થિરબિંદુ સંયોજક છે,
  જેથી~$YB\red B(YB)$નું દર્શાવેલું લઘુકરણ મળે છે.
  $H$માં નવા બાંધનાર~$\vec x$ને~$F$ના મુક્ત ચલોથી
  તાજા અને એકબીજાથી જુદા પસંદ કરીએ છીએ.
  શોધના પદમાં~$g,f,x_1,\ldots,x_k,y$ પણ એકબીજાથી જુદા છે.
  અનૌપચારિક રીતે, $\fn{Search}$ શોધના એક પગલાનું વર્ણન કરે છે:
  $y$થી શરૂ કરીને $f\,\vec x\,y$ શૂન્ય છે કે નહીં તે તપાસો;
  હોય તો $y$ પરત કરો, નહીંતર તેના પ્રાચલ $g$ને $f$, $\vec x$
  અને $\fn{Succ}\,y$ સાથે બોલાવો. સ્થિરબિંદુ $Y\,\fn{Search}$
  પુનરાવર્તી શોધ આપે છે. તેથી $(Y \, \fn{Search}) F
~~~

## Follow the order of the original calculation · line 61

~~~tex
    \intertext{અન્યથા. $f$ નિયમિત હોવાથી કોઈક $y$ માટે
      $f(n_1, \dots, n_k, y) = 0$ થાય છે, તેથી}
~~~

## Keep the closure statement as the authors wrote it · line 76

~~~tex
 સર્વત્ર વ્યાખ્યાયિત !!{lambda definable} વિધેયોનો ગણ સંયોજન,
~~~
