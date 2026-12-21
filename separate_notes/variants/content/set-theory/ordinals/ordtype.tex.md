# content/set-theory/ordinals/ordtype.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 5b280e102448ef980d207a3c6f54d36c8375a2395d63ff29822d01190ddcbaf5.

## Translate the three equivalences in the authors’ proof, with the original references following them · line 71

~~~tex
\lessdot} = \beta$ લો, અને $f \colon \beta \to B$
આપણી એકરૂપતા હોય.

જો $\alpha \in \beta$ હોય, તો
\olref[iso]{wellordinitialsegment} અને
\olref[basic]{ordissetofsmallerord} મુજબ
$\funrestrictionto{f}{\alpha} \colon \alpha \to B_{f(\alpha)}$
એકરૂપતા છે. તેથી
$\ordeq{\tuple{A, <}}{\tuple{B_{f(\alpha)}, \lessdot_{f(\alpha)}}}$.

ઊલટું, કોઈ $b \in B$ માટે
$\ordeq{\tuple{A, <}}{\tuple{B_b, \lessdot_b}}$ હોય એમ ધારો.
$\gamma=f^{-1}(b)\in\beta$ લો. ફરી
\olref[iso]{wellordinitialsegment} મુજબ
$\funrestrictionto{f}{\gamma} \colon \gamma \to B_b$ એકરૂપતા છે.
આથી $\ordeq{\alpha}{\gamma}$; તેથી
\olref[basic]{ordisoidentity} મુજબ $\alpha=\gamma\in\beta$.
~~~
