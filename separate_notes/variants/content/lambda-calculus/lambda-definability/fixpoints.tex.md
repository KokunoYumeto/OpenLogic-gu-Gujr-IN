# content/lambda-calculus/lambda-definability/fixpoints.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 fad98a65b1e13251082de0d464152ddfdd2f940410769d2a6f6baf64772f7041.

## Preserve the definition of Mult including the argument order and plain zero · line 24

~~~tex
\fn{Mult}' \ident \lambd[ab][b (\fn{Add}\, a) \num0]
~~~

## Restore the original binding and brackets in the recursive expansion · line 36

~~~tex
\begin{align*}
  \fn{Fac} & \ident \lambd[n][\fn{IsZero}\, n\, \num{1}\,
    (\fn{Mult}\, n
  ((\lambd[n][\fn{IsZero} \, n \, \num 1\, (\fn{Mult}\, n\, (\fn{Fac}
    (\fn{Pred}\, n)))]) (\fn{Pred}\, n)))]
\end{align*}
~~~

## Preserve the original conclusion about factorial as a fixed point · line 55

~~~tex
વિધેય પરત કરતું વિધેય ગણીએ તો, $f$ ક્રમગુણિત વિધેયનું
નિરૂપણ કરતું હોય ત્યારે $\fn{Fac'}\, f$ એ જ વિધેયનું
નિરૂપણ કરે છે. જે પદ~$f$ માટે વધુમાં $\fn{Fac}' \, f
\equal[\beta] f$ હોય, તેને $\fn{Fac}'$નું
\emph{સ્થિરબિંદુ} કહે છે. વિધેયોના સ્તરે ક્રમગુણિત
$\fn{Fac}'$ હેઠળ અચળ રહે છે; આવું બીટા-સ્થિરબિંદુ
આપતું ચોક્કસ પદ~$f$ નીચે બનાવશું.
~~~

## Follow the description of infinite self-application · line 102

~~~tex
તેથી $Yg$ને $g$ના અનુપ્રયોગોનું અનિશ્ચિત રીતે વારંવાર
એકની અંદર બીજું મૂકાતું સ્વરૂપ ગણી શકીએ. તેના પર $g$ એક વધુ વખત લાગુ
કરીએ તો, કહીએ તો, કંઈ વધારાનું થતું નથી: $Yg$ પર
અનંત વખત લાગુ થયેલા $g$ પર ફરી $g$ લાગુ કરીએ તોય
અનંત વખતનો જ અનુપ્રયોગ રહે છે. એટલે $Yg$ પર
$g$નો અનંત અનુપ્રયોગ જ મળે છે.
~~~

## Leave the added distinct-variable hypothesis separate · line 149

~~~tex
$g,x_1,\ldots,x_n$ એકબીજાથી જુદા ચલો છે.

~~~

## Retain the attribution to Alonzo Church in the source · line 167

~~~tex
કરીનો વિરોધાભાસી સંયોજક બીજો પ્રકાર છે, જેને આપણે~$Y_C$
કહીશું:
~~~

## Translate the comparison as written without inserting separate assumptions · line 172

~~~tex
કરીનો સંયોજક ટ્યુરિંગના સંયોજક કરતાં આ અર્થમાં થોડો
નબળો છે: દરેક~$g$ માટે $Y_Cg \equal[\beta] g(Y_Cg)$ છે,
પરંતુ દરેક~$g$ માટે~$Y_Cg \bred g(Y_Cg)$ હોવાનો
મજબૂત ગુણધર્મ નથી. નીચે~$g$ મુક્ત ચલ છે અને~$x\neq g$ છે.
~~~

## Keep the extra argument about reductions and free variables separate · line 184

~~~tex
મુક્ત ચલ~$g$ માટેના અંતિમ પરિણામમાંથી
$Y_Cg\bred g(Y_Cg)$ મળતું નથી: $Y_Cg$ના પહેલા
સંકોચનથી~$VV$ મળે છે. ત્યાર પછી દરેક સાન્ત લઘુકરણ
$g^j(VV)$ સ્વરૂપનું છે, કારણ કે~$V=\lambd[x][g(xx)]$
સામાન્ય છે અને ફક્ત અંદરના~$VV$નો સંકોચન થઈ શકે છે.
આમાંથી કોઈ પદ~$g(Y_Cg)$ નથી. તેથી બધા~$g$ માટેનો
મજબૂત દાવો નિષ્ફળ છે; કોઈ ખાસ જટિલ~$g$ માટેનું
વર્તન આ ચલના પ્રતિઉદાહરણ પરથી નક્કી થતું નથી.

~~~

## Keep the original parentheses in the application of the fixpoint theorem · line 157

~~~tex
G \ident (Y \lambd[g][\lambd[x_1\dots x_n][N]]) & \red (\lambd[g][\lambd[x_1\dots x_n][N]])(Y \lambd[g][\lambd[x_1\dots x_n][N]])\\
~~~
