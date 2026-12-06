
## સંકલન અને સુધારો

આ રિપોઝિટરીને OpenLogic માં locale/gu તરીકે ક્લોન કરો. નીચેના આદેશો સંપૂર્ણ લખાણ, ડિબગ આવૃત્તિ અને એક પ્રકરણ બનાવે છે. content/ ની ફાઇલો માટે સુધારાની પુલ વિનંતી મોકલો. પરિભાષા માટે TERMS.tsv જુઓ અને “શબ્દ X નો અનુવાદ Y હોવો જોઈએ” એવો મુદ્દો નોંધાવો.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```


# Open Logic — Gujarati

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/gu`. Start the following commands in `locale/gu`. The root `latexmkrc` selects lualatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -lualatex sets
latexmk -lualatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The 2e19d095 English baseline hash records that commit; separately documented proposed corrections are part of the translation's provenance.

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra Pro in ChatGPT; the effort setting was not exposed. No human review is claimed.


## આઉટપુટ ફાઇલો / Output filenames (26.12)

- `open-logic-complete-gu.pdf`
- `open-logic-debug-gu.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-gu.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.
