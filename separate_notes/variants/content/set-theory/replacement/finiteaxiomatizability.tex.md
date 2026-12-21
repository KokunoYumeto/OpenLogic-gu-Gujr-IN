# content/set-theory/replacement/finiteaxiomatizability.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 6b78705a6a8bc859f20b5446a0f7411baf62b833bb02c2249b678db357a3de65.

## Keep the two original assertions about finite axiomatizability · line 12

~~~tex
	$\ZF$ સુસંગત હોય તો તેનું સીમિત સ્વયંસિદ્ધીકરણ શક્ય નથી. વધુ સામાન્ય રીતે:
~~~

## Use Reflection with the stated conjunction and the two existential claims in the proof · line 27

~~~tex
	$\theta$ તરીકે ફરી લખી શકીએ. આ સૂત્રને તબક્કા $0$થી ઉપર પ્રતિબિંબિત
	કરીને $\Th{T} \Proves \exists \beta(\beta>0\land(\theta \liff \theta^{V_\beta}))$
	મળે છે. સ્પષ્ટપણે $\Th{T} \Proves \theta$ હોવાથી,
	$\Th{T} \Proves \exists \beta(\beta>0\land\theta^{V_\beta})$ મળે છે.
~~~

## Use the original definition of psi and the description of minimality · line 34

~~~tex
		\begin{aligned}
        &\theta^X \land X\neq\emptyset \land X\text{ પરંપરિત છે} \\
        &\quad\land (\forall Y \in X)((Y\neq\emptyset\land Y\text{ પરંપરિત છે})\lif \lnot \theta^{Y})
        \end{aligned}
~~~

## Use the original definition of psi and the description of minimality · line 39

~~~tex
	આશરે તેનો અર્થ એ છે કે $X$ એ $\theta$નો અખાલી પરંપરિત
~~~

## Use Reflection with the stated conjunction and the two existential claims in the proof

~~~tex
	$\Th{T} \Proves \exists \beta(\beta>0\land\theta^{V_\beta})$
~~~

## Use the first conjunct as printed · line 47

~~~tex
	$\psi(X)$ના પહેલા બે સંયોજકોનો ઉપયોગ કરીએ તો,
~~~

## Keep the two original superscripts in the penultimate line and transitivity in the conclusion · line 56

~~~tex
		\Th{T} &\Proves \exists M(\psi(M) \land (\exists N \in M)(N\neq\emptyset\land (N\text{ પરંપરિત છે})^M \land (\theta^N)^M))
	\intertext{તેથી, પરંપરિતતા અંગેના મૂળભૂત તર્કથી:}
		\Th{T} &\Proves \exists M(\psi(M) \land (\exists N \in M)(N\neq\emptyset\land N\text{ પરંપરિત છે} \land \theta^N))
~~~

## Restore the proof for extensions of Z, including what the reader is asked to show · line 75

~~~tex
    પૃથક્કરણના (અનંત સંખ્યાના) કિસ્સાઓ સિવાય $\Th{T}$ની
    બધી સ્વયંસિદ્ધિઓનું સંયોજન $\theta$ લો. આ વખતે માત્ર
    પરંપરિત નિદર્શ લેવાને બદલે નીચેની શરત વાપરીએ:
    \[
        C(X)\text{ એટલે }X\neq\emptyset\land X\text{ પરંપરિત અને ઉપગણ-સંવૃત છે}.
    \]
    હવે વ્યાખ્યા આપીએ:
    \begin{align*}
        \chi(X)&\text{ એટલે }C(X)\land\theta^X,\\
        \psi(X)&\text{ એટલે }\chi(X)\land(\forall Y\in X)\lnot\chi(Y).
    \end{align*}
    પ્રતિબિંબનથી કોઈ $V_\beta$માં $\theta$ સાચું છે.
    $V_\beta$ અખાલી, પરંપરિત અને ઉપગણ-સંવૃત લઈ શકાય છે.
    તેથી $\chi$ સંતોષતો લઘુતમ સ્તરાંકનો ગણ લઈને,
    \olref{zfnotfinitely}ની જેમ
    $\Th{T}\Proves\exists M\psi(M)$ મળે છે.

    હવે $\psi(X)$માંથી $\theta^X$ મળે છે. બાકીનાં
    પૃથક્કરણ-કિસ્સાઓ માટે આપણે નીચેનો સુધારેલો પ્રરૂપ વાપરીએ:
    દરેક પૃથક્કરણ-કિસ્સા $\sigma$ માટે
    \[
        \Z\Proves\forall X((X\text{ પરંપરિત અને ઉપગણ-સંવૃત છે})\lif\sigma^X).
    \]
    આ નીચેના સ્વાધ્યાયમાં વાચક માટે છોડ્યું છે. તેથી
    $\Th{T}$ની દરેક સ્વયંસિદ્ધિ $X$માં સાચી છે, અને જ્યારે
    $\Th{T}\Proves\rho$ હોય ત્યારે
    $\Th{T}\Proves\forall X(\psi(X)\lif\rho^X)$ મળે છે.

    હવે \olref{zfnotfinitely}ની જેમ $\exists M\psi(M)$ને
    $M$માં સાપેક્ષીકૃત કરીએ. તેથી $N\in M$ એવો મળે છે કે
    $\chi^M(N)$. $M$ પરંપરિત અને ઉપગણ-સંવૃત હોવાથી,
    $N\in M$ માટે $C^M(N)$માંથી $C(N)$ મળે છે; વળી
    $(\theta^N)^M\liff\theta^N$. તેથી $\chi(N)$,
    જે $\psi(M)$ના છેલ્લા સંયોજકથી વિરુદ્ધ છે.
    આમ $\Th{T}$ અસુસંગત છે.
~~~

## Use the authors’ statement of the first exercise · line 114

~~~tex
	\[
	\Z \Proves \forall X((X\text{ પરંપરિત અને ઉપગણ-સંવૃત છે}) \lif \sigma^X)
	\].
~~~
