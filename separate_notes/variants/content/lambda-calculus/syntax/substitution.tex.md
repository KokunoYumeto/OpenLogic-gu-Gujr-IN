# content/lambda-calculus/syntax/substitution.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 9937cd0b1538dbec219bc5149299b74f6ad2ecaee68dc8675378ef045ac6c2b6.

## Keep the stated condition on the left-hand side · line 66

~~~tex
  $x \notin \FV{M}$ હોય અને સ્થાનાપન્ન વ્યાખ્યાયિત હોય તો
~~~

## The original free variable condition here mentions Q · line 79

~~~tex
    અને $y\notin\FV{N}$. હવે $x\notin\FV{M}$ અને $x\neq y$
    હોવાથી $x\notin\FV{P}$. પછી:
~~~

## Keep the stated condition on the left-hand side · line 100

~~~tex
  $x \in \FV{M}$ હોય અને સ્થાનાપન્ન વ્યાખ્યાયિત હોય તો
~~~

## Preserve the variables in the original abstraction case · line 119

~~~tex
    $y \notin \FV{N}$. વળી, $x \in
    \FV{\lambd[y][P]}$ હોવાથી~$x \in \FV{P}$ પણ છે.
~~~

## Preserve the reference to the right-hand side · line 142

~~~tex
  સ્થાનાપન્ન વ્યાખ્યાયિત હોય અને~$x \notin \FV{N}$ હોય તો
~~~

## Keep only the condition stated in the inverse proof · line 173

~~~tex
    $z \neq x$ અને $z \neq y$ છે. તેથી:
~~~

## Retain y at the opening of the application case · line 109

~~~tex
  \item $M$ એ~$PQ$ સ્વરૂપનું હોય: $\Subst{(PQ)}{N}{x}$
~~~

## Preserve the authors’ set expression and variable occurrences in the aligned derivation · line 127

~~~tex
      & = ((\FV{P} \setminus \{x\}) \cup \FV{N}) \setminus \{y\}
~~~

## Preserve the authors’ set expression and variable occurrences in the aligned derivation · line 130

~~~tex
       && y \notin \FV{N} \\
~~~
