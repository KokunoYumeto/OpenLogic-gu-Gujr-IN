# ગણો, તર્ક, સંગણન

Richard Zachનું આ પુસ્તક ગણો, ફલનો અને સંબંધોથી શરૂ કરીને પ્રથમ-ક્રમ તર્ક અને સંગણન સુધી પહોંચે છે. આ સંગ્રહમાં ગુજરાતી પુસ્તકનો સંપાદનયોગ્ય LaTeX પાઠ, આકૃતિઓ, ફોટોગ્રાફ, સંદર્ભગ્રંથસૂચિ અને HTML તથા EPUB બનાવવા માટેનાં સાધનો છે. પુસ્તકમાં લેખકો અને ચિત્રકારોના શ્રેય આપ્યા છે. ફોટોગ્રાફ અને ફોન્ટના પરવાના તેમની ફાઇલો સાથે આપ્યા છે.

## પુસ્તક વાંચવા માટે

EPUB વાંચવા માટે તેને તમારા ઈ-પુસ્તક વાચકમાં ખોલો. કમ્પ્યૂટર પર ઇન્ટરનેટ વિના વાંચવા માટે HTMLની ZIP ફાઇલ ખોલીને તેમાંની બધી ફાઇલો એક જ ફોલ્ડરમાં કાઢો. પછી બ્રાઉઝરમાં `reader.html` ખોલો. ચિત્રો અને ફોન્ટ દેખાય તે માટે `assets` ફોલ્ડર તેની બાજુમાં જ રાખો. સૂત્રો MathMLમાં આપ્યાં છે. આકૃતિની નીચેની કડી પરથી તેનું ગુજરાતી વર્ણન વાંચી શકાય છે.

## HTML અને EPUB ફરી બનાવવા માટે

સ્રોતની ZIP ફાઇલમાંથી બધી ફાઇલો એક ખાલી ફોલ્ડરમાં કાઢો. Python 3.13, Pandoc, Popplerનું `pdftocairo`, Java અને EPUBCheck 5.3.0 સ્થાપિત કરો. EPUBCheckના વિતરણમાંથી મળેલું `lib` ફોલ્ડર `epubcheck.jar`ની બાજુમાં રાખો.

PowerShellમાં `rebuild_web.py` ધરાવતા ફોલ્ડરમાંથી નીચેના આદેશો ચલાવો. EPUBCheck બીજા ફોલ્ડરમાં હોય તો ત્રીજા આદેશમાં તેનો પથ બદલો. પરિણામ માટે એવું ફોલ્ડર પસંદ કરો જે હજી અસ્તિત્વમાં નથી અને સ્રોતના ફોલ્ડરની બહાર છે.

    python -m venv .venv
    ./.venv/Scripts/python -m pip install -r requirements.txt
    ./.venv/Scripts/python rebuild_web.py --epubcheck-jar ../epubcheck-5.3.0/epubcheck.jar --out ../readers

Linux અને macOSમાં `.venv/Scripts/python`ની જગ્યાએ `.venv/bin/python` વાપરો. તૈયાર થયેલાં પુસ્તકો `readers/reader.html` અને `readers/reader.epub`માં મળશે.

## PDF બનાવવા માટે

LuaLaTeX, BibTeX, MakeIndex, makeglossaries, Perl, TeX Gyre, Baskervald X અને newtx સાથેનું સંપૂર્ણ TeX વિતરણ વાપરો. સ્રોતના મુખ્ય ફોલ્ડરમાંથી આ આદેશ ચલાવો. પરિણામ માટે સ્રોતના ફોલ્ડરની બહાર એક નવું ફોલ્ડર પસંદ કરો.

    python rebuild_pdf.py --out ../pdf-gu

પડદા પર વાંચવા માટે slc-screen-gu.pdf વાપરો. છાપવા માટે slc-print-gu.pdf અને તેના મુખપૃષ્ઠ માટે slc-print-cover-gu.pdf વાપરો. મુખપૃષ્ઠની વચ્ચેના ભાગની પહોળાઈ છાપવાના પુસ્તકનાં પૃષ્ઠોની સંખ્યા પરથી નક્કી થાય છે.

પ્રકરણોનો પાઠ source/locale/gu/content માં છે. પુસ્તકની રચના, સારાંશ અને પરિભાષાકોશ source/locale/gu/textbooks/sets-logic-computation માં છે. સંપાદકીય પરિશિષ્ટ «પરિભાષાકોશ અને સંકેતો»માં અંગ્રેજી મૂળશબ્દો, ગુજરાતી પ્રયોગો અને તેમના સંદર્ભો સાથે સંકેતોનો અર્થ આપ્યો છે. પાઠમાં ફેરફાર કર્યા પછી આંતરિક સંદર્ભો, પૃષ્ઠક્રમ, સૂત્રોનાં વાંચનો અને આકૃતિઓનાં વર્ણનો ફરી તપાસો. ઉપરની HTML અને EPUB માટેની સૂચનાઓ આ આવૃત્તિના મૂળ સ્રોત માટે છે.

## લેખન અને અનુવાદ

મૂળ પાઠ Richard Zach અને Open Logic Projectના સહયોગીઓનો છે. પ્રથમ-ક્રમ તર્કશાસ્ત્રથી આગળનું પ્રકરણ Jeremy Avigadની નોંધો પર આધારિત છે. ગુજરાતી AI-અનુવાદ અને AI-નિર્મિત નોંધો OpenAI Codex (GPT-5.6 Sol, GPT-6 Sol અને GPT-6.1 Sol, Ultra effort) વડે તૈયાર થયાં છે. પુસ્તકનો અનુવાદ અને ગોઠવણી GPT-6.1 Sol (Ultra effort) વડે અને સંકેતોનું સંપાદન, આકૃતિઓનાં વર્ણનો અને સૂત્રોનાં વાચનો GPT-6 Astra (Ultra) વડે થયાં છે. અંગ્રેજી પાઠ સાથે સંકલન અને અક્ષરાંકન માટે GPT-6.0 Astra અને GPT-6 Astra (OpenAI, ChatGPT Pro) અને સંકલન તથા ગણિતીય સુધારા માટે Claude Opus 5.5 (Anthropic, effort max) વપરાયાં છે. આ આવૃત્તિમાં વધારાનો અનુવાદ, સંપાદન, વધારાનાં સૂત્રવાચનો, સંપાદકીય પરિશિષ્ટ અને પૃષ્ઠોની ગોઠવણી OpenAI Codex (GPT-6.3 Astra, reasoning effort max) વડે તૈયાર થયાં છે.

મૂળ આવૃત્તિનાં સૂત્રો માટેનાં ગુજરાતી વાંચનો OpenAI Codex, GPT-6 Astra (Ultra) વડે તૈયાર કરવામાં આવ્યાં છે. આ પુસ્તકનાં સૂત્રો સાથે તેમનું સંકલન અને વધારાનાં વાંચનો OpenAI Codex (GPT-6.3 Astra, reasoning effort max) વડે તૈયાર થયાં છે.

મૂળ પાઠ અને ગુજરાતી અનુવાદ CC BY 4.0 હેઠળ છે. Matthew Leadbeaterનાં ચિત્રો CC BY-NC 4.0 હેઠળ છે. ફોટોગ્રાફના પરવાના અને શ્રેય અલગ આપેલા છે. ગુજરાતી AI-અનુવાદની સ્વતંત્ર માનવીય સમીક્ષા થઈ નથી.

અંગ્રેજી પાઠ માટે સૂચવેલા 243 સુધારા ગુજરાતી પાઠમાં સામેલ છે. [સૂચવેલા સુધારાની યાદી](PROPOSED_CORRECTIONS_CARRIED.tsv)માં બંને પાઠનાં સ્થાનો આપ્યાં છે. આ સૂચનો હજી વિચારાધીન છે.

## Texts, images and tools

[Richard Zach’s Sets, Logic, Computation](https://github.com/rzach/sets-logic-computation/tree/6178f32f61645f3b62ef621b4c5a88f8e67778ad) draws on [The Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) by the Open Logic Project authors and contributors named in the front matter. The chapter on logics beyond first-order logic draws on Jeremy Avigad’s notes. This course combines the [AI-translated Gujarati text](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/tree/146346f9c0f2c6b34c598c01749ffcfb71466b40) and [course materials](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/tree/72fb22459e0126e722d4c4b2a93382af42fd4a2b). OpenAI Codex (GPT-6.3 Astra, reasoning effort max) produced additional translation, editing, typesetting, glossary references and formula readings. The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The 176 sections are shared by the screen, print, HTML and EPUB editions. The [table of 243 proposed corrections](PROPOSED_CORRECTIONS_CARRIED.tsv) identifies the passages that incorporate proposals still under review. Locations refer to source/locale/gu and to the linked English Open Logic source. The glossary and notation appendix includes a reference for each term and distinguishes established usage from editorial formulations.

[Matthew Leadbeater’s illustrations](https://github.com/OpenLogicProject/portraits/tree/1a92d54a0bf964d35b5300f45f1830749c462544) are © 2016 Matthew Leadbeater and licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). For the [biographical photographs](https://github.com/OpenLogicProject/photos/tree/81c1990df896568410b452fea68b81cbb6ce46fa), see the credits in the book and the individual notices under source/assets/photos. Use the illustrated book noncommercially and observe the separate terms for each image, institutional mark, font and software component.

The [Gujarati edition](https://github.com/KokunoYumeto/OpenLogic-gu-Gujr-IN/tree/146346f9c0f2c6b34c598c01749ffcfb71466b40) supplies the course layout materials. See the [TeX notices](TEX-NOTICES.md) and [Gujarati fonts](GUJARATI-FONTS.md). For PDF builds use Python 3.13 and a full TeX distribution with LuaLaTeX, BibTeX, MakeIndex, makeglossaries, Perl, TeX Gyre, Baskervald X and newtx. Run the PDF command above from this directory. The web build uses its own Python environment and the enclosed LuaLaTeX numbering reference. The MathML, formula readings and diagram descriptions have not been tested with a live screen reader.
