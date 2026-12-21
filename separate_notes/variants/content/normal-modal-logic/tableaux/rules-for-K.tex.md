# content/normal-modal-logic/tableaux/rules-for-K.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 fec688a9dbebc3cd41512c96befd3378375669d33f702f5ab169b3e1fcd98163.

## The printed rule at the last leaf is the true negation rule. · line 212

~~~tex
  \begin{oltableau}
    [\pFmla{\True}{\lnot\Diamond\lnot \formula{A}}{1}, just = \TAss
      [\pFmla{\False}{\Diamond\formula{A}}{1}, just = \TAss
        [\pFmla{\False}{\formula{A}}{1.1}, just = {\TRule{\False}{\Diamond}[2]}
          [\pFmla{\False}{\Diamond\lnot\formula{A}}{1},
            just ={\TRule{\True}{\lnot}[1]}
            [\pFmla{\False}{\lnot\formula{A}}{1.1},
              just = {\TRule{\False}{\Diamond}[4]}
              [\pFmla{\True}{\formula{A}}{1.1},
                  just ={\TRule{\False}{\lnot}[5]}, close]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~

## Restore the printed citation of the true box rule at line 2. · line 248

~~~tex
  \begin{oltableau}
    [\pFmla{\True}{\lnot\Box\lnot \formula{A}}{1}, just = \TAss
      [\pFmla{\False}{\Box \formula{A}}{1}, just = \TAss
        [\pFmla{\False}{\formula{A}}{1.1}, just = {\TRule{\False}{\Box}[2]}
          [\pFmla{\False}{\Box\lnot\formula{A}}{1},
            just ={\TRule{\True}{\lnot}[1]}
            [\pFmla{\False}{\lnot\formula{A}}{1.1},
              just = {\TRule{\False}{\Box}[4]}
              [\pFmla{\True}{\formula{A}}{1.1},
                  just ={\TRule{\False}{\lnot}[5]}, close]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~

## Preserve the wording about other worlds without the alternative qualification. · line 19

~~~tex
$!A$ અને $!B$ પણ~$\sigma$ પર જ સત્ય છે (અન્ય જગત પર જરૂરી
નથી). વિધાનસંબંધી નિયમો \olref{tab:prop-rules}માં એકત્ર કર્યા છે.
~~~

## The constant and biconditional rules were inserted between branch closure and the assumption convention. · line 91

~~~tex
સત્ય અને અસત્યનાં આદિમ અચળો માટે,
$\sFmla{\True}{\lfalse}[\sigma]$ અથવા
$\sFmla{\False}{\ltrue}[\sigma]$ હોય તો શાખા તરત બંધ થાય છે.
$\sFmla{\True}{\ltrue}[\sigma]$ અને
$\sFmla{\False}{\lfalse}[\sigma]$ને વિસ્તૃત કરવાની જરૂર નથી.
આદિમ દ્વિઅનુબંધ માટે બે શાખા આપતા નિયમો પણ ઉમેરીએ:
\begin{enumerate}
\item $\sFmla{\True}{!A \liff !B}[\sigma]$ પરથી એક શાખામાં
  $\sFmla{\True}{!A}[\sigma]$ અને
  $\sFmla{\True}{!B}[\sigma]$ બંને ઉમેરો; બીજી શાખામાં
  $\sFmla{\False}{!A}[\sigma]$ અને
  $\sFmla{\False}{!B}[\sigma]$ બંને ઉમેરો.
\item $\sFmla{\False}{!A \liff !B}[\sigma]$ પરથી એક શાખામાં
  $\sFmla{\True}{!A}[\sigma]$ અને
  $\sFmla{\False}{!B}[\sigma]$ બંને ઉમેરો; બીજી શાખામાં
  $\sFmla{\False}{!A}[\sigma]$ અને
  $\sFmla{\True}{!B}[\sigma]$ બંને ઉમેરો.
\end{enumerate}


~~~
