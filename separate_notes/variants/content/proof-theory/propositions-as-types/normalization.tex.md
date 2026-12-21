# content/proof-theory/propositions-as-types/normalization.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 7ace513c2ffafe420fa8b9f1e2bf830b0f6274d4f52febe253f0bb5613125785.

## Opening and scope of normalization · line 13

~~~tex
આ વિભાગ $\land$, $\lor$, $\lif$ અને $\lfalse$વાળા પ્રતિજ્ઞાપનાત્મક
અંશનાં યોગ્ય રીતે પ્રકારિત પદો વિશે છે. મુખ્ય બીટા સંબંધ $\redone[\beta]$
અને સંપૂર્ણ પદ-રૂપાંતર સંબંધ $\redone$ જુદા રાખીએ; બીજામાં સાબિતીનાં
ક્રમપરિવર્તનો અને અસત્યતા-રૂપાંતરો પણ આવે છે. પહેલાં સ્થાનિક બીટા સંકોચ્ય
પદોના કટ-ક્રમ તપાસીએ. સંપૂર્ણ સંબંધમાં કોઈ સામાન્ય સ્વરૂપ સુધી પહોંચતો
ઘટાડો અગાઉના સ્વાભાવિક નિગમન સામાન્યીકરણ પ્રમેય અને પ્રતિજ્ઞાપનો-પ્રકારોની
અનુરૂપતાથી મળે છે. ગણતરી અને સંગમની ચર્ચામાં પ્રમાણભૂત સબળ બીટા
સામાન્યીકરણનો ગુણધર્મ અલગથી જણાવીશું.
~~~

## Definition of length · line 25

~~~tex
\begin{align*}
  \len{p} &= 0,\qquad \len{\lfalse}=0\\
  \len{!A \land !B} &= \len{!A} + \len{!B} + 1\\
  \len{!A \lor !B} &= \len{!A} + \len{!B} + 1 \\
  \len{!A \lif !B} &= \len{!A} + \len{!B} + 1.
\end{align*}
~~~

## Types and ranks in the third equation · line 33

~~~tex
\begin{align*}
  \cutrank{(\lambd[\typeof{x}{!A}][\typeof{N}{!B}])Q} &=
  \len{!A} + \len{!B} + 1 \\
  \cutrank{\ande{i}{\andi{\typeof{M}{!A}}{\typeof{N}{!B}}}} &=
  \len{!A} + \len{!B} + 1 \\
  \cutrank{\ore{\ori{i}{!A_{3-i}}{\typeof{M}{!A_i}}}
    {\typeof{x_1}{!A_1}}{\typeof{N_1}{!C}}
    {\typeof{x_2}{!A_2}}{\typeof{N_2}{!C}}} &=
  \len{!A_1} + \len{!A_2} + 1
\end{align*}
~~~

## Maximum rank and qualifications on the next lemmas · line 43

~~~tex
સાબિતી-પદની જટિલતા તેમાંના સૌથી જટિલ
મુખ્ય બીટા સંકોચ્ય ઉપપદથી માપીએ; પદ બીટા-સામાન્ય હોય,
તો માપ~$0$ છે:
અહીં કટ-ક્રમ ફક્ત આગળ દર્શાવેલા ત્રણ મૂળભૂત
બીટા-કટ માટે છે; સામાન્ય પદ માટે મૂળ ગદ્યમાં
આપેલો શૂન્યનો કિસ્સો સૂત્રમાં સ્પષ્ટ કર્યો છે.
આણ્વિક પ્રકારો અને $\lfalse$ની લંબાઈ~$0$ છે.
\[
  \maxrank{M} = \max \bigl(\{0\} \cup \{\cutrank{N} | N \text{ એ } M \text{
    નું મુખ્ય બીટા સંકોચ્ય ઉપપદ છે}\}\bigr)
\]

આગળનાં બંને ઉપપાદ્યોમાં પદો યોગ્ય રીતે પ્રકારિત
છે અને સંકોચ્ય પદનો અર્થ આ ત્રણ મૂળભૂત બીટા-કટ
છે. પ્રતિસ્થાપન હંમેશાં ગ્રહણમુક્ત છે.
~~~

## Third case in the substitution lemma · line 66

~~~tex
\ore{x}{x_1}{P_1}{x_2}{P_2}
~~~

## Fourth case and binder · line 69

~~~tex
    $N$નું સ્વરૂપ $\lambd[y][P]$ (જરૂર મુજબ તેનો બંધક તાજો પસંદ કરીને) છે.
~~~

## Rank in the projection case · line 100

~~~tex
        તેનો કટ-ક્રમ પ્રકારની લંબાઈ $\len{!A}$ છે.
~~~

## Second case of the contraction proof · line 126

~~~tex
    અથવા તે પ્રતિસ્થાપિત~$Q$ના કોઈ આંતરિક સંકોચ્ય
    પદની નકલ છે, જેનો કટ-ક્રમ પણ ધારણા મુજબ નાનો છે;
    અથવા નવો બનતો તેનો કટ-ક્રમ $\len{!A}$ છે, જે વ્યાખ્યા મુજબ
~~~

## Third case of the contraction proof · line 140

~~~tex
    અથવા તે પ્રતિસ્થાપિત~$N$ના આંતરિક સંકોચ્ય
    પદની નકલ છે, જેનો કટ-ક્રમ પણ ધારણા મુજબ નાનો છે;
    અથવા નવો બનતો તેનો કટ-ક્રમ $\len{!A_i}$ છે, જે વ્યાખ્યા મુજબ
~~~

## Question about the value of the computation and Church-Rosser property · line 210

~~~tex
એક જ યોગ્ય રીતે પ્રકારિત પદની જુદી બીટા ગણતરીઓ બદ્ધ ચલોનું નામબદલણ
અવગણતાં એક જ સામાન્ય સ્વરૂપ આપે છે. એક-પગલાનો સંબંધ $\redone[\beta]$
સબળ સામાન્યીકરણ ધરાવે છે અને તેનું સ્વવાચક પરંપરિત સંવરણ $\red[\beta]$
સંગમક્ષમ છે: $N\red[\beta]N_1$ અને $N\red[\beta]N_2$ હોય, તો એવું
$N'$ છે કે $N_1\red[\beta]N'$ અને $N_2\red[\beta]N'$. બંને ઉત્તરગામી
બીટા-સામાન્ય હોય તો આ છેલ્લા ઘટાડાઓ શૂન્ય પગલાં લે છે, તેથી બંને
સામાન્ય સ્વરૂપ બદ્ધ ચલોનું નામબદલણ અવગણતાં સમાન છે. સમાપ્તિ એક-પગલાના
ઘટાડા વિશે છે, તેના સ્વવાચક સંવરણ વિશે નહીં. નીચે ફક્ત બીટા ઘટાડા માટે
સંગમક્ષમતા સાબિત કરીએ; મોટા સંપૂર્ણ સાબિતી-રૂપાંતર સંબંધ માટે એવો દાવો
જરૂરી નથી.
~~~

## Weak Church-Rosser property · line 225

~~~tex
\begin{prop}[બીટા ઘટાડા માટેનો નબળો ચર્ચ--રોસર ગુણધર્મ]
$N \redone[\beta] N_1$ અને $N \redone[\beta] N_2$ હોય,
તો એવું પદ~$N'$ છે કે $N_1 \red[\beta] N'$
અને $N_2 \red[\beta] N'$ થાય.
~~~

## Overlap · line 236

~~~tex
આંશિક રીતે પરસ્પર આવરી લેતાં નથી.
~~~

## Outcome of the projection example and end of proof · line 258

~~~tex
  જે પણ~$O_1'$માં ઘટે છે.
  કાઢી નાખાતા ઘટકમાંનો ઘટાડો બહારના ઘટાડા પછી
  અદૃશ્ય થાય છે. બીટા-પ્રતિસ્થાપનમાં અંદરનો ઘટાડો
  જેટલી નકલો થાય તેમાં બધામાં લગાવીએ; બંને ક્રમ
  ગ્રહણમુક્ત પ્રતિસ્થાપનનું એક જ પરિણામ આપે છે.
  સરવાળા-કટમાં પણ પસંદ કરેલી શાખાની નકલો રાખીએ
  અને કાઢી નાખેલી શાખાના ઘટાડા અદૃશ્ય થાય છે.
  આ રીતે જરૂરી રાખેલા, નકલ થયેલા અને કાઢી નાખેલા
  અંદરના કિસ્સા બંને ઘટાડા-માર્ગોને જોડે છે.
  
~~~

## Newman’s lemma · line 271

~~~tex
એક-પગલાનો સંબંધ $\redone[\beta]$ સબળ સામાન્યીકરણ અને નબળો
ચર્ચ--રોસર ગુણધર્મ ધરાવે, તો તેનું સ્વવાચક પરંપરિત સંવરણ $\red[\beta]$
સંગમક્ષમ છે.
~~~

## Reduction sequences and indices · line 277

~~~tex
  $\redone[\beta]$ સબળ સામાન્યીકરણ ધરાવે છે, એટલે
  દરેક ઘટાડા-અનુક્રમ સામાન્ય સ્વરૂપ આપે છે.
  સામાન્ય સ્વરૂપ અનન્ય છે જો અને તો જ~$\red[\beta]$
  સંગમક્ષમ છે. તેથી ધારો કે કોઈ પદ~$N$ને
  બે જુદાં સામાન્ય સ્વરૂપો $N'$ અને $N''$
  છે, જે આ ઘટાડા-અનુક્રમોથી મળે છે:
  \begin{align*}
  N & = N_0' \redone[\beta] N_1' \redone[\beta] \dots \redone[\beta] N_k' = N' \text{ અને}\\
  N & = N_0'' \redone[\beta] N_1'' \redone[\beta] \dots \redone[\beta] N_l'' = N''
  \end{align*}
~~~

## Common reduct · line 294

~~~tex
  કે $N_1' \red[\beta] N'''$ અને $N_1'' \red[\beta] N'''$
  થાય. આ સંયુક્ત ઉત્તરગામી~$N'''$ને સામાન્ય
  સ્વરૂપ~$Q$ સુધી ઘટાડીએ; સબળ સામાન્યીકરણથી તે
  મળે છે. $N'\neq N''$ હોવાથી $Q$ બંનેની સમાન
  ન હોઈ શકે. એટલે
  કાં તો $Q \neq N'$ અથવા
  $Q \neq N''$ છે. પરિણામે,
~~~

## Last reduction sequence · line 304

~~~tex
  તો એવું $N_1$ છે કે $N \redone[\beta] N_1$
  થાય અને $N_1$ને પણ બે જુદાં સામાન્ય
  સ્વરૂપો હોય. આ રીતે આગળ વધીને
  $N \redone[\beta] N_1 \redone[\beta] N_2 \redone[\beta] \dots$
  મેળવી શકાય. પરંતુ~$\redone[\beta]$ સબળ
  સામાન્યીકરણ ધરાવે છે, એટલે આ અશક્ય છે.
  અંતે $N$ના કોઈ બે ઉત્તરગામીને સામાન્ય સ્વરૂપો સુધી ઘટાડો.
  એ સ્વરૂપો $N$નાં પણ સામાન્ય સ્વરૂપો છે; અનન્યતાથી તે સમાન છે,
  તેથી જરૂરી સંયુક્ત ઉત્તરગામી મળે છે.
~~~
