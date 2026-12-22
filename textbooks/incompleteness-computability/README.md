# અપૂર્ણતા અને સંગણનીયતા

_અપૂર્ણતા અને સંગણનીયતા_ એ ગડેલનાં અપૂર્ણતા પ્રમેયો અને સંગણનીયતા સિદ્ધાંત પરના પાઠ્યપુસ્તકનો, Richard Zachના _[Incompleteness and Computability](https://ic.openlogicproject.org/)_નો, ગુજરાતી અનુવાદ છે. આ પુસ્તક કૅલ્ગરીના તર્કશાસ્ત્ર III અભ્યાસક્રમ માટે તૈયાર થયું છે અને Open Logic Project પર આધારિત છે. તેમાં પુનરાવર્તી ફલનોનો સિદ્ધાંત, વાક્યરચનાનું અંકગણિતીકરણ, પ્રથમ અને બીજું અપૂર્ણતા પ્રમેય, અંકગણિતનાં નિદર્શો, દ્વિતીય-ક્રમ તર્કશાસ્ત્ર અને લૅમ્બડા કલન આવે છે.

આ અનુવાદ કૃત્રિમ બુદ્ધિમત્તાએ કર્યો છે અને કોઈ માણસે તેની સમીક્ષા કરી નથી. આ પુસ્તકની પ્રસ્તાવના, પ્રકરણોના સારાંશ, “અંકગણિતીય સિદ્ધાંતોમાં નિષ્પત્તિઓ” પ્રકરણ અને ફક્ત આ પુસ્તક માટે લખાયેલા બીજા ભાગોનો અનુવાદ Claude Opus 5.6એ (Anthropic, effort max) Gemini 4 Neonના (Google, extra high effort) મુસદ્દા પરથી કર્યો છે. પ્રકરણો [Open Logic Projectના ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) (KokunoYumeto સંગ્રહ)માંથી લીધાં છે; તેમનો અનુવાદ કરનાર મોડેલોનાં નામ એ અનુવાદના READMEમાં છે.

આ ડિરેક્ટરીમાં ફક્ત આ પુસ્તકની પોતાની LaTeX ફાઇલો છે. બાકીની સામગ્રી _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ અને તેના [ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN)માં છે.

સંકલિત (compile) કરવા માટે:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) પરથી _Open Logic Text_ ડાઉનલોડ કરો, જેમાં [ફોટોગ્રાફ](https://github.com/OpenLogicProject/photos) `assets/photos`માં અને [રેખાચિત્રો](https://github.com/OpenLogicProject/portraits) `assets/portraits`માં હોય.
- ગુજરાતી અનુવાદને એ નકલના `locale/gu` તરીકે ક્લોન કરો.
- `locale/gu/textbooks/incompleteness-computability/`માં `latexmk -r ../../latexmkrc ic-screen.tex`, અથવા ફક્ત `make`, ચલાવો.

git વડે:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN.git gu
cd gu/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` સ્ક્રીન પર વાંચવા માટેની, નાના હાંસિયાવાળી રંગીન આવૃત્તિ (`ic-screen-gu.pdf`) બનાવે છે, અને `ic-print.tex` મુદ્રણ માટેની, આવરણ વગરની શ્વેત-શ્યામ આવૃત્તિ (`ic-print-gu.pdf`). બંને `ic.tex` લોડ કરે છે, જેમાં ખરેખરું પુસ્તક છે; તે વળી `locale/gu/content/`માંથી અનૂદિત પાઠ સમાવે છે.

[![ક્રિએટિવ કૉમન્સ પરવાનો](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[Richard Zach](https://richardzach.org/)નું _[Incompleteness and Computability](https://ic.openlogicproject.org/)_ [ક્રિએટિવ કૉમન્સ એટ્રિબ્યુશન 4.0 આંતરરાષ્ટ્રીય પરવાના](https://creativecommons.org/licenses/by/4.0/) હેઠળ છે; આ અનુવાદ પણ એ જ પરવાના હેઠળ છે. આવરણનાં અને ચિત્રોમાંનાં રેખાચિત્રો Matthew Leadbeaterનાં છે, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) પરવાના હેઠળ; ફોટોગ્રાફની પોતાની શરતો છે, જે “ફોટોગ્રાફનો શ્રેય”માં આપેલી છે.

---
title: 'અપૂર્ણતા અને સંગણનીયતા: ગડેલનાં અપૂર્ણતા પ્રમેયોનો મુક્ત પરિચય'
lang: gu-Gujr-IN
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zachના મુક્ત પાઠ્યપુસ્તક Incompleteness and Computabilityનો કૃત્રિમ બુદ્ધિમત્તાએ કરેલો ગુજરાતી અનુવાદ: પુનરાવર્તી ફલનોનો સિદ્ધાંત, ગડેલનું અપૂર્ણતા પ્રમેય, અંકગણિતનાં નિદર્શો, દ્વિતીય-ક્રમ તર્કશાસ્ત્ર અને લૅમ્બડા કલન
---
