# મધ્યમ સ્તરનું તર્કશાસ્ત્ર

_મધ્યમ સ્તરનું તર્કશાસ્ત્ર_ એ મૂળભૂત ગણસિદ્ધાંત, પ્રથમ-ક્રમ તર્કશાસ્ત્ર અને ગડેલનાં અપૂર્ણતા પ્રમેયો પરના પાઠ્યપુસ્તકનો, Michael Hallett અને Richard Zachના [_Intermediate Logic_](https://builds.openlogicproject.org/textbooks/intermediate-logic/)નો, ગુજરાતી અનુવાદ છે. આ પુસ્તક મેકગિલના મધ્યમ સ્તરના તર્કશાસ્ત્રના અભ્યાસક્રમ (Intermediate Logic) માટે તૈયાર થયું છે અને Open Logic Project પર આધારિત છે.

આ અનુવાદ કૃત્રિમ બુદ્ધિમત્તાએ કર્યો છે અને કોઈ માણસે તેની સમીક્ષા કરી નથી. “આ પુસ્તક વિશે” પ્રકરણ, પ્રકરણ 15ના સારાંશ અને આ પુસ્તકનાં પોતાનાં શીર્ષકોનો અનુવાદ Claude Opus 5.6એ (Anthropic, effort max) Gemini 4 Neonના (Google, extra high effort) મુસદ્દા પરથી કર્યો છે; પ્રકરણ 18ના સારાંશ અને “ટાર્સ્કીનું પ્રમેય અને લોબનું પ્રમેય” વિભાગનો અનુવાદ એ જ મોડેલે સીધો અંગ્રેજી પાઠ પરથી કર્યો છે. પ્રકરણ 14, 16, 17 અને 19ના સારાંશ તથા “અંકગણિતીય સિદ્ધાંતોમાં નિષ્પત્તિઓ” પરિશિષ્ટ *અપૂર્ણતા અને સંગણનીયતા*માં છે તે જ છે, અને તેમનો અનુવાદ એ જ મોડેલોએ કર્યો છે. પ્રકરણ 1થી 12ના સારાંશ *ગણો, તર્ક, સંગણન*માં છે તે જ છે: તેમનો અનુવાદ OpenAI Codexએ (GPT-6.1 Sol અને GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max) કર્યો છે, અને Claude Opus 5.6એ (Anthropic, effort high) તેમને હાલના અંગ્રેજી પાઠ સાથે સરખાવ્યા છે. પ્રકરણો [Open Logic Projectના ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) (KokunoYumeto સંગ્રહ)માંથી લીધાં છે; તેમનો અનુવાદ કરનાર મોડેલોનાં નામ એ અનુવાદના READMEમાં છે.

આ ડિરેક્ટરીમાં ફક્ત આ પુસ્તકની પોતાની LaTeX ફાઇલો છે. બાકીની સામગ્રી _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ અને તેના [ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN)માં છે.

સંકલિત (compile) કરવા માટે:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) પરથી _Open Logic Text_ ડાઉનલોડ કરો, જેમાં [ફોટોગ્રાફ](https://github.com/OpenLogicProject/photos) `assets/photos`માં અને [રેખાચિત્રો](https://github.com/OpenLogicProject/portraits) `assets/portraits`માં હોય.
- ગુજરાતી અનુવાદને એ નકલના `locale/gu` તરીકે ક્લોન કરો.
- `locale/gu/textbooks/intermediate-logic/`માં `latexmk -r ../../latexmkrc il-screen.tex`, અથવા ફક્ત `make`, ચલાવો.

git વડે:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN.git gu
cd gu/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` સ્ક્રીન પર વાંચવા માટેની, નાના હાંસિયાવાળી રંગીન આવૃત્તિ (`il-screen-gu.pdf`) બનાવે છે, અને `il-print.tex` મુદ્રણ માટેની, આવરણ વગરની શ્વેત-શ્યામ આવૃત્તિ (`il-print-gu.pdf`). બંને `il.tex` લોડ કરે છે, જેમાં ખરેખરું પુસ્તક છે; તે વળી `locale/gu/content/`માંથી અનૂદિત પાઠ સમાવે છે.

[![ક્રિએટિવ કૉમન્સ પરવાનો](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[Michael Hallett](https://www.mcgill.ca/philosophy/michael-frank-hallett) અને [Richard Zach](https://richardzach.org/)નું _[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ [ક્રિએટિવ કૉમન્સ એટ્રિબ્યુશન 4.0 આંતરરાષ્ટ્રીય પરવાના](https://creativecommons.org/licenses/by/4.0/) હેઠળ છે; આ અનુવાદ પણ એ જ પરવાના હેઠળ છે. આવરણનાં અને ચિત્રોમાંનાં રેખાચિત્રો Matthew Leadbeaterનાં છે, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) પરવાના હેઠળ; ફોટોગ્રાફની પોતાની શરતો છે, જે “ફોટોગ્રાફનો શ્રેય”માં આપેલી છે.

---
title: 'મધ્યમ સ્તરનું તર્કશાસ્ત્ર: મુક્ત પરિચય'
lang: gu-Gujr-IN
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  મૂળભૂત ગણસિદ્ધાંત, પ્રથમ-ક્રમ તર્કશાસ્ત્ર અને ગડેલનાં અપૂર્ણતા પ્રમેયો પરના Michael Hallett અને Richard Zachના મુક્ત પાઠ્યપુસ્તક Intermediate Logicનો કૃત્રિમ બુદ્ધિમત્તાએ કરેલો ગુજરાતી અનુવાદ
---
