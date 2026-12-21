# content/turing-machines/machines-computations/representing-tms.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 9234cbc6e0919cd24093e3d1cba481a167bb57d82627f8663032c242ea71cdcc.

## Wording after the first configuration · line 89

~~~tex
ઉપરનું સંરૂપણ સમજવું સહેલું છે. મશીન અવસ્થા~$q_0$માં
~~~

## Display of the two-state machine that runs indefinitely · line 155

~~~tex
\begin{maxwidth}
$\displaystyle
\begin{tikzpicture}[->,>=stealth',shorten >=1pt,auto,node distance=2.8cm,
                    semithick]
  \tikzstyle{every state}=[fill=none,draw=black,text=black]

  \node[initial,state] (A)              {$q_0$};
  \node[state]         (B) [right of=A] {$q_1$};

  \path
  (A) edge [bend left] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
      edge [loop above] node {\TMtrans{\TMblank}{\TMblank}{\TMright}} (A)
  (B) edge [loop above] node {\TMtrans{\TMblank}{\TMblank}{\TMright}} (B)
      edge [bend left] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A);
\end{tikzpicture}
$
\end{maxwidth}
~~~

## Tracing configurations · line 68

~~~tex
ચાલુ રહે છે. કોઈ પણ મશીન અને ઇનપુટ માટે મશીનની
\emph{સંરૂપણો}નો ક્રમ પગલે પગલે અનુસરી શકાય છે. મશીન
થંભે તો આ રીતે તેનું આઉટપુટ જાણી શકાય; મશીન ન થંભે
તો આ અનુસરણ ક્યારેય પૂરું થતું નથી. તેથી આ રીત દરેક
ઇનપુટ માટે થંભવું કે આઉટપુટ સાન્ત સમયમાં નક્કી કરતી નથી.
~~~

## Order of fields in the instruction · line 176

~~~tex
છેદે સૂચનાનો બાકીનો ભાગ---નવું પ્રતીક, નવી અવસ્થા અને ખસવાની
~~~
