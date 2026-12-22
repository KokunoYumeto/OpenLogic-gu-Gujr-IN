# જો આમ હોય તો?

_જો આમ હોય તો?_ એ Open Logic Project પર આધારિત, અશાસ્ત્રીય તર્કશાસ્ત્રો પરના પાઠ્યપુસ્તકનો, Audrey Yap અને Richard Zachના [_What If?_](https://builds.openlogicproject.org/textbooks/what-if/)નો, ગુજરાતી અનુવાદ છે. આ પુસ્તક પર હજી કામ ચાલુ છે અને તે હજી પૂરું થયું નથી!

આ અનુવાદ કૃત્રિમ બુદ્ધિમત્તાએ કર્યો છે અને કોઈ માણસે તેની સમીક્ષા કરી નથી. આ પુસ્તકની પ્રસ્તાવના, પરિચય અને તેનાં પોતાનાં શીર્ષકોનો અનુવાદ Claude Opus 5.6એ (Anthropic, effort max) કર્યો છે. પ્રકરણો [Open Logic Projectના ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN) (KokunoYumeto સંગ્રહ)માંથી લીધાં છે; તેમનો અનુવાદ કરનાર મોડેલોનાં નામ એ અનુવાદના READMEમાં છે.

આ ડિરેક્ટરીમાં ફક્ત આ પુસ્તકની પોતાની LaTeX ફાઇલો છે. બાકીની સામગ્રી _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ અને તેના [ગુજરાતી અનુવાદ](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN)માં છે.

સંકલિત (compile) કરવા માટે:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) પરથી _Open Logic Text_ ડાઉનલોડ કરો, જેમાં [ફોટોગ્રાફ](https://github.com/OpenLogicProject/photos) `assets/photos`માં અને [રેખાચિત્રો](https://github.com/OpenLogicProject/portraits) `assets/portraits`માં હોય.
- ગુજરાતી અનુવાદને એ નકલના `locale/gu` તરીકે ક્લોન કરો.
- `locale/gu/textbooks/what-if/`માં `latexmk -r ../../latexmkrc wi-screen.tex`, અથવા ફક્ત `make`, ચલાવો.

git વડે:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN.git gu
cd gu/textbooks/what-if
latexmk -r ../../latexmkrc wi-screen.tex
```

`wi-screen.tex` સ્ક્રીન પર વાંચવા માટેની, નાના હાંસિયાવાળી રંગીન આવૃત્તિ (`wi-screen-gu.pdf`) બનાવે છે, અને `wi-print.tex` મુદ્રણ માટેની, આવરણ વગરની શ્વેત-શ્યામ આવૃત્તિ (`wi-print-gu.pdf`). બંને `wi.tex` લોડ કરે છે, જેમાં ખરેખરું પુસ્તક છે; તે વળી `locale/gu/content/`માંથી અનૂદિત પાઠ સમાવે છે.

[![ક્રિએટિવ કૉમન્સ પરવાનો](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[Audrey Yap](https://audreysh.wordpress.com/) અને [Richard Zach](https://richardzach.org/)નું _[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_ [ક્રિએટિવ કૉમન્સ એટ્રિબ્યુશન 4.0 આંતરરાષ્ટ્રીય પરવાના](https://creativecommons.org/licenses/by/4.0/) હેઠળ છે; આ અનુવાદ પણ એ જ પરવાના હેઠળ છે. આવરણનાં અને ચિત્રોમાંનાં રેખાચિત્રો Matthew Leadbeaterનાં છે, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) પરવાના હેઠળ; ફોટોગ્રાફની પોતાની શરતો છે, જે “ફોટોગ્રાફનો શ્રેય”માં આપેલી છે.

---
title: 'જો આમ હોય તો?: અશાસ્ત્રીય તર્કશાસ્ત્રોનો મુક્ત પરિચય'
lang: gu-Gujr-IN
author:
- Audrey Yap
- Richard Zach
- Open Logic Project
description: |
  અશાસ્ત્રીય તર્કશાસ્ત્રો પરના Audrey Yap અને Richard Zachના પાઠ્યપુસ્તક What If?નો કૃત્રિમ બુદ્ધિમત્તાએ કરેલો ગુજરાતી અનુવાદ
---
