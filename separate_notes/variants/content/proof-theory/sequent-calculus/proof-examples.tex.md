# content/proof-theory/sequent-calculus/proof-examples.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 d77d7a43e0535de6e69b52f93568127ff8cf5f5005e33e32732c23aac0fe53e4.

## Preserve the proof as printed, including the rule labels, succedents and premise multiplicity · line 63

~~~tex
\[
\Axiom$!D, !C \fCenter !E, !C$
\Axiom$!D, !C \fCenter !E, !D$
\RightLabel{\RightR{\land}}
\BinaryInf$!D, !C \fCenter !E, !C \land !D$
\Axiom$!D, !C, !E \fCenter !E$
\RightLabel{\LeftR{\lif}}
\BinaryInf$ !D, !C, (!C \land !D) \lif !E \fCenter !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$!C, (!C \land !D) \lif !E \fCenter !D \lif !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$(!C \land !D) \lif !E \fCenter !C \lif (!D \lif !E)$
\DisplayProof
\]
~~~

## Preserve the proof as printed, including the rule labels, succedents and premise multiplicity · line 98

~~~tex
\[
\Axiom$!C \fCenter !C$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!D, !C \fCenter !C$
\RightLabel{\RightR{\Weakening}}
\UnaryInf$!D, !C \fCenter !E, !C$
\Axiom$!D \fCenter !D$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!D, !C \fCenter !D$
\RightLabel{\RightR{\Weakening}}
\UnaryInf$!D, !C \fCenter !E, !D$
\RightLabel{\RightR{\land}}
\BinaryInf$!D, !C \fCenter !E, !C \land !D$
\Axiom$!E \fCenter !E$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!C, !E \fCenter !E$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!D, !C, !E \fCenter !E$
\RightLabel{\LeftR{\lif}}
\BinaryInf$ !D, !C, (!C \land !D) \lif !E \fCenter !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$!C, (!C \land !D) \lif !E \fCenter !D \lif !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$(!C \land !D) \lif !E \fCenter !C \lif (!D \lif !E)$
\DisplayProof
\]
~~~

## Preserve the proof as printed, including the rule labels, succedents and premise multiplicity · line 220

~~~tex
\[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$!B \fCenter !B$
  \RightLabel{\LeftR{\Weakening}}
  \UnaryInf$!B, !C \fCenter !B$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !C\fCenter !B$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !B \land !C \fCenter !B$
  \AxiomC{}
  \RightLabel{$\pi_2$}
  \Deduce$!C \fCenter !C$
  \RightLabel{\LeftR{\Weakening}}
  \UnaryInf$!B, !C \fCenter !C$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !C \fCenter !C$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !B \land !C \fCenter !C$
  \RightLabel{\RightR{\land}}
  \BinaryInf$!B \land !C, !B \land !C \fCenter !B \land !C$
  \RightLabel{\LeftR{\Contraction}}
  \UnaryInf$!B \land !C \fCenter !B \land !C$
  \DisplayProof
  \]
~~~

## Use the context in the text, distinct from the example below · line 28

~~~tex
તો $\Gamma = \{(!C \land !D) \lif !E\}$,
~~~

## Retain G1c in the displayed statement · line 143

~~~tex
\[\Log{G3c} \Proves (!C \land !D) \lif !E \fCenter !C \lif (!D \lif
~~~

## The depth definition has A in the quantifier body · line 156

~~~tex
  \item $!A \ident \lnot !B$, $!A \ident \lforall[x][!B]$
~~~

## The depth definition has A in the quantifier body · line 157

~~~tex
  અથવા $!A \ident \lexists[x][!B]$ હોય,
~~~

## The induction example has A(x) in this body · line 193

~~~tex
  અથવા $!A \ident \lforall[x][!B(x)]$.
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 246

~~~tex
  હવે $!A \ident \lforall[x][!B(x)]$ છે એમ ધારો.
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 247

~~~tex
  $\lforall[x][!B(x)]$માં ન આવતો !!a{constant}~$c$ લો.
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 251

~~~tex
  તેને $\lforall[x][!B(x)] \Sequent \lforall[x][!B(x)]$ની
~~~

## Preserve B(c) in the first depth expression · line 248

~~~tex
  ત્યારે $\depth{!B(c)} = \depth{!B(x)} < \depth{!A}$ છે.
~~~

## Keep the stated substitution for Pi · line 334

~~~tex
બીજી વાર $!D = !C$, $\Pi = !B, \Gamma$
~~~

## The source names the constant first in the formula · line 357

~~~tex
ન આવતો !!a{constant}~$c$ પસંદ કરો.
~~~

## Preserve active in these examples · line 15

~~~tex
તેમાંના !!a{formula}ને મુખ્ય !!{formula} તરીકે પસંદ કરી,
~~~

## Preserve active in these examples · line 36

~~~tex
$!D \lif !E$ને મુખ્ય સૂત્ર ગણીને વિચાર દોહરાવીએ,
~~~

## No additional family of axioms in this paragraph · line 131

~~~tex
\Log{G3c}માં $!A, \Gamma \Sequent \Delta, !A$ સ્વરૂપના
સ્વયંસિદ્ધોમાં $!A$ આણ્વિક હોવું જોઈએ
(તે ઉપરાંત $\lfalse, \Gamma \Sequent \Delta$ સ્વરૂપના સિક્વન્ટો પણ સ્વયંસિદ્ધો છે).
~~~

## Translate the only-if conditions as printed · line 137

~~~tex
પરંતુ $!C$ ખરેખર આણ્વિક હોય ત્યારે
તે આ મેળ ખાતી આવૃત્તિઓથી \emph{ખરેખર} સ્વયંસિદ્ધ છે.
$!C$, $!D$ અને $!E$ આણ્વિક !!{formula}s હોય,
તો આપણો સાબિતી-અંશ \Log{G3c}માં સંપૂર્ણ સાબિતી છે.
~~~

## Use the original general comparison of depths · line 167

~~~tex
આપણા માટે મહત્ત્વની વાત એ છે કે વિઘટનના તાર્કિક નિયમોમાં
મુખ્ય !!{formula}ની ઊંડાઈ તેમાંથી મળતાં સક્રિય
ઉપ-!!{formula}sની ઊંડાઈ કરતાં મોટી છે.
~~~

## The authors use the empty-Delta condition · line 288

~~~tex
વળી $\LeftR{\lif}$નો પહેલો આધાર બાજુના ઉત્તરાંગ વગર
$\Gamma \Sequent !A$ થાય છે.
ઉપ-!!{proof}~$\pi_1$ના દરેક ઉત્તરાંગમાં વધુમાં વધુ એક !!{formula}
હોય, તો પહેલી !!{proof}
~~~

## No added free-occurrence condition · line 298

~~~tex
જો $x$,~$!B(x)$માં મુક્ત આવતું હોય, તો આ !!a{proof} \emph{નથી}:
~~~

## Use the original reason · line 309

~~~tex
કારણ કે ત્યારે~$\RightR{\lforall}$ની આઇગનચલ-શરત તૂટે છે.
~~~
