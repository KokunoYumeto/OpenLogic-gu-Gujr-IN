# content/turing-machines/machines-computations/configuration.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 efddfc6aa76bea784fe5b719db7b47d3f3145f76b0d433ec5bd0eec6cc541134.

## Initial configuration as a single tuple · line 54

~~~tex
આ છે, જ્યાં $\varepsilon$ ખાલી શબ્દમાળા છે:
\[
\begin{cases}
\tuple{\TMendtape \frown I, 1, q_0} & \text{જો $I\neq\varepsilon$ હોય},\\
\tuple{\TMendtape \frown \TMblank, 1, q_0} & \text{જો $I=\varepsilon$ હોય}.
\end{cases}
\]
\end{defn}
~~~

## Explanation of concatenation · line 67

~~~tex
શબ્દમાળા ડાબા છેડાના ચિહ્નની તરત જમણે શરૂ થાય છે. ખાલી ઇનપુટના કિસ્સામાં અંતિમ~$\TMblank$
ખાનું~$1$ અસ્તિત્વમાં હોય તેની ખાતરી કરે છે.
~~~

## Definition of a run · line 98

~~~tex
સાન્ત અથવા અનંત અનુક્રમ $C_i$ છે, જેમાં $C_0$ એ ઇનપુટ~$I$ માટે
$M$નું પ્રારંભિક સંરૂપણ છે અને અનુગામી $C_{i+1}$ હાજર હોય
ત્યારે દરેક $C_i$ એક પગલામાં $C_{i+1}$ આપે છે. મશીન થંભે
તો સંપૂર્ણ ચલન તેના અંતિમ સંરૂપણમાં પૂરું થાય છે.
~~~

## Definition of output · line 106

~~~tex
$k$ પગલાં પછી થંભે છે}. એ કિસ્સામાં, જો કોઈ~$j \in \Nat$
માટે $C = \TMendtape \concat O \concat \TMblank^j$
થાય એવી, $\TMblank$માં પૂરી ન થતી પ્રતીકોની શબ્દમાળા~$O$
હોય, તો તે ઇનપુટ~$I$ માટે $M$નું \emph{આઉટપુટ} છે.
આવી શબ્દમાળા ન હોય, તો મશીનનું આઉટપુટ અવ્યાખ્યાયિત છે.
~~~
