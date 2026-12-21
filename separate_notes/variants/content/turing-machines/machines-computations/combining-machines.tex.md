# content/turing-machines/machines-computations/combining-machines.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 6ac901de3bcdf42129888eee05a81db71afdcc06df9703a0de949182ae421782.

## First row in the combined transition function · line 40

~~~tex
      \delta(q,\sigma) & \text{જો $q \in Q$ અને $\delta(q,\sigma)$ વ્યાખ્યાયિત હોય}\\
~~~

## Conclusion for the composition of two disciplined machines · line 162

~~~tex
    $M \frown M'$, $\comp{f}{f'}$ ગણે છે. જો $M$ અને $M'$ની
    ટેપની વર્ણમાળા એક જ હોય, તો $M \frown M'$ શિસ્તબદ્ધ પણ છે.
~~~

## Final assertion of the proof for the composition · line 172

~~~tex
    ટેપની વર્ણમાળા એક જ હોય, તો \olref[dis]{defn:disciplined}ની બીજી શરતો પણ
~~~

## Target in machine diagram 1 · line 76

~~~tex
  \node[state]         (C) [right of=B] {$q_2$};

  \path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B)
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
        (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~

## Target in machine diagram 2 · line 100

~~~tex
  \node[state]         (E) [below left of=D] {$q_4$};

  \path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B)
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
        (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~

## Target in machine diagram 3 · line 131

~~~tex
  \node[state]         (6) [left of=5]  {$q_9$};

  \path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B)
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
        (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~
