# ગણસિદ્ધાંત: મુક્ત પરિચય

_ગણસિદ્ધાંત: મુક્ત પરિચય_ એ Tim Buttonના [_Set Theory: An Open Introduction_](https://st.openlogicproject.org/)નો ગુજરાતી અનુવાદ છે. આ પુસ્તક ગણસિદ્ધાંતના તત્ત્વજ્ઞાનનો સંક્ષિપ્ત પરિચય છે. તે તર્કશાસ્ત્રની થોડી પૃષ્ઠભૂમિ અને માધ્યમિક શાળાનું થોડું ગણિત જાણતા વિદ્યાર્થીઓ માટે લખાયું છે. આ પુસ્તકના અંત સુધીમાં, તેને વાંચતા વિદ્યાર્થીઓને આ બાબતોનો ખ્યાલ આવી શકે છે: ગણસિદ્ધાંત શા માટે ઉદ્ભવ્યો; ગણિતના વિશાળ ભાગોને ગણસિદ્ધાંત + અંકગણિત સુધી કેવી રીતે ઘટાડવા; અંકગણિતને ગણસિદ્ધાંતમાં કેવી રીતે સ્થાપિત કરવું; ગણની સંચયી-પુનરાવર્તી કલ્પનાનો અર્થ શું છે; અને ZFCની સ્વયંસિદ્ધિઓને વાજબી ઠરાવવાનો પ્રયાસ કેવી રીતે કરી શકાય. આ પાઠની મોટા ભાગની સામગ્રી [Tim Button](http://www.nottub.com/)ના *Open Set Theory*માંથી આવે છે.

આ અનુવાદ કૃત્રિમ બુદ્ધિમત્તાએ કર્યો છે અને કોઈ માણસે તેની સમીક્ષા કરી નથી. “આ પુસ્તક વિશે” પ્રકરણ, “પૂર્વરંગ” ભાગનાં પોતાનાં લખાણો, ભાગોના પરિચયો અને આ પુસ્તકનાં પોતાનાં શીર્ષકોનો અનુવાદ Claude Opus 5.6એ (Anthropic, effort max) કર્યો છે. પ્રકરણો [Open Logic Projectના ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) (KokunoYumeto સંગ્રહ)માંથી લીધાં છે; તેમનો અનુવાદ કરનાર મોડેલોનાં નામ એ અનુવાદના READMEમાં છે.

આ ડિરેક્ટરીમાં ફક્ત આ પુસ્તકની પોતાની LaTeX ફાઇલો છે. બાકીની સામગ્રી _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ અને તેના [ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN)માં છે.

સંકલિત (compile) કરવા માટે:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) પરથી _Open Logic Text_ ડાઉનલોડ કરો, જેમાં [ફોટોગ્રાફ](https://github.com/OpenLogicProject/photos) `assets/photos`માં અને [રેખાચિત્રો](https://github.com/OpenLogicProject/portraits) `assets/portraits`માં હોય.
- ગુજરાતી અનુવાદને એ નકલના `locale/gu` તરીકે ક્લોન કરો.
- `locale/gu/textbooks/set-theory/`માં `latexmk -r ../../latexmkrc settheory-screen.tex`, અથવા ફક્ત `make`, ચલાવો.

git વડે:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN.git gu
cd gu/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` સ્ક્રીન પર વાંચવા માટેની, નાના હાંસિયાવાળી રંગીન આવૃત્તિ (`settheory-screen-gu.pdf`) બનાવે છે, અને `settheory-print.tex` મુદ્રણ માટેની, આવરણ વગરની શ્વેત-શ્યામ આવૃત્તિ (`settheory-print-gu.pdf`). બંને `settheory.tex` લોડ કરે છે, જેમાં ખરેખરું પુસ્તક છે; તે વળી `locale/gu/content/`માંથી અનૂદિત પાઠ સમાવે છે.

[![ક્રિએટિવ કૉમન્સ પરવાનો](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[Tim Button](http://nottub.com/)નું _[Set Theory](https://st.openlogicproject.org/)_ [ક્રિએટિવ કૉમન્સ એટ્રિબ્યુશન 4.0 આંતરરાષ્ટ્રીય પરવાના](https://creativecommons.org/licenses/by/4.0/) હેઠળ છે; આ અનુવાદ પણ એ જ પરવાના હેઠળ છે. આવરણનાં અને ચિત્રોમાંનાં રેખાચિત્રો Matthew Leadbeaterનાં છે, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) પરવાના હેઠળ; ફોટોગ્રાફની પોતાની શરતો છે, જે “ફોટોગ્રાફનો શ્રેય”માં આપેલી છે.

---
title: 'ગણસિદ્ધાંત: મુક્ત પરિચય'
lang: gu-Gujr-IN
author:
- Tim Button
- Open Logic Project
description: |
  ગણસિદ્ધાંત અને તેના તત્ત્વજ્ઞાન પરના Tim Buttonના મુક્ત પાઠ્યપુસ્તક Set Theoryનો કૃત્રિમ બુદ્ધિમત્તાએ કરેલો ગુજરાતી અનુવાદ
---
