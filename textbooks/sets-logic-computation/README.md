# ગણો, તર્ક, સંગણન

[![ગણો, તર્ક, સંગણન](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/latest/download/slc-gu.png)](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/latest/download/slc-screen-gu.pdf)

_ગણો, તર્ક, સંગણન_ એ અધિતર્કના પ્રારંભિક પાઠ્યપુસ્તકનો, Richard Zachના
[_Sets, Logic, Computation_](https://slc.openlogicproject.org/)નો, ગુજરાતી
અનુવાદ છે. તેમાં સહજ ગણસિદ્ધાંત, પ્રથમ-ક્રમ તર્કશાસ્ત્ર, સિક્વન્ટ કલન અને
સ્વાભાવિક નિગમન, પૂર્ણતા, સઘનતા અને લેવેનહાઇમ–સ્કોલેમ પ્રમેયો, ટ્યુરિંગ
મશીનો, તથા અટકવાની સમસ્યાની અને પ્રથમ-ક્રમ તર્કશાસ્ત્રની અનિર્ણેયતા આવે છે. તે
સ્નાતક કક્ષાના એવા વિદ્યાર્થીઓ માટે છે જેમને ઔપચારિક તર્કશાસ્ત્રની થોડી પૂર્વજાણકારી
છે, દાખલા તરીકે [_forall x_](https://forallx.openlogicproject.org)માં આવરી
લેવાયેલી સામગ્રીની.

- [સ્ક્રીન આવૃત્તિ (PDF)](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/latest/download/slc-screen-gu.pdf)
- [મુદ્રણ આવૃત્તિ (PDF)](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/latest/download/slc-print-gu.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/latest/download/slc-gu.epub)
- [આવરણ (PDF)](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/releases/latest/download/slc-print-cover-gu.pdf)

આ અનુવાદ કૃત્રિમ બુદ્ધિમત્તાએ કર્યો છે અને કોઈ માણસે તેની સમીક્ષા કરી નથી. આ
પુસ્તકની પ્રસ્તાવના, પ્રકરણોના સારાંશ અને પરિભાષાકોશનો અનુવાદ અને ગોઠવણી OpenAI
Codexએ (GPT-6.1 Sol, Ultra) કર્યાં છે; ગુજરાતી પાઠનો અનુવાદ GPT-5.6 Sol, GPT-6
Sol અને GPT-6.1 Solએ (Ultra); પાઠસંપાદન અને ગાણિતિક સંકેતોની સુધારણા GPT-6 Astraએ
(Ultra); અંગ્રેજી પાઠ સાથે સંકલન અને અક્ષરાંકન GPT-6.0 Astra અને GPT-6 Astraએ
(OpenAI, ChatGPT Pro); સંકલન તથા ગાણિતિક સુધારા Claude Opus 5.5એ (Anthropic,
effort max); અને વધારાનો અનુવાદ, સંપાદન અને પૃષ્ઠોની ગોઠવણી OpenAI Codexએ (GPT-6.3
Astra, reasoning effort max) કર્યાં છે. Claude Opus 5.6એ (Anthropic, effort high)
આ પાઠોને હાલના અંગ્રેજી પાઠ સાથે સરખાવ્યા છે અને મૂળ પુસ્તકની ફાઇલોના સ્વરૂપમાં
મૂક્યા છે. પ્રકરણો
[Open Logic Projectના ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/blob/main/README.md)
(KokunoYumeto સંગ્રહ)માંથી લીધાં છે; તેમનો અનુવાદ કરનાર મોડેલોનાં નામ એ READMEમાં
છે.

આ ડિરેક્ટરીમાં ફક્ત આ પુસ્તકની પોતાની LaTeX ફાઇલો અને ચિત્રો છે. બાકીની સામગ્રી
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ અને તેના
ગુજરાતી અનુવાદમાં છે.

સંકલિત (compile) કરવા માટે:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) પરથી _Open Logic Text_
  ડાઉનલોડ કરો, જેમાં [ફોટોગ્રાફ](https://github.com/OpenLogicProject/photos)
  `assets/photos`માં અને [રેખાચિત્રો](https://github.com/OpenLogicProject/portraits)
  `assets/portraits`માં હોય.
- ગુજરાતી અનુવાદને એ નકલના `locale/gu` તરીકે ક્લોન કરો.
- `locale/gu/textbooks/sets-logic-computation/`માં
  `latexmk -r ../../latexmkrc slc-screen.tex`, અથવા ફક્ત `make`, ચલાવો.

git વડે:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN.git gu
cd gu/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` સ્ક્રીન પર વાંચવા માટેની રંગીન આવૃત્તિ (`slc-screen-gu.pdf`) બનાવે
છે, અને `slc-print.tex` મુદ્રણ માટેની શ્વેત-શ્યામ આવૃત્તિ (`slc-print-gu.pdf`).
બંને `slc.tex` લોડ કરે છે, જેમાં ખરેખરું પુસ્તક છે; તે વળી `locale/gu/content/`માંથી
અનૂદિત પાઠ સમાવે છે.

[![ક્રિએટિવ કૉમન્સ પરવાનો](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[Richard Zach](https://richardzach.org/)નું
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_
[ક્રિએટિવ કૉમન્સ એટ્રિબ્યુશન 4.0 આંતરરાષ્ટ્રીય
પરવાના](https://creativecommons.org/licenses/by/4.0/) હેઠળ છે; આ અનુવાદ પણ એ જ
પરવાના હેઠળ છે. આવરણ અને ચિત્રોનાં રેખાચિત્રો Matthew Leadbeaterનાં છે, CC BY-NC
4.0 પરવાના હેઠળ; ફોટોગ્રાફની પોતાની શરતો છે, જે ફોટો-શ્રેયમાં આપેલી છે.

---
title: 'ગણો, તર્ક, સંગણન: અધિતર્કનો મુક્ત પરિચય'
lang: gu
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zachના અધિતર્કના મુક્ત પાઠ્યપુસ્તક Sets, Logic, Computationનો કૃત્રિમ બુદ્ધિમત્તાએ કરેલો ગુજરાતી અનુવાદ: પ્રથમ-ક્રમ તર્કશાસ્ત્રનો સાબિતી-સિદ્ધાંત અને નિદર્શસિદ્ધાંત, પૂર્ણતા પ્રમેય, ટ્યુરિંગ મશીનો વડે સંગણનીયતા, અને પ્રથમ-ક્રમ તર્કશાસ્ત્રની અનિર્ણેયતા
---
