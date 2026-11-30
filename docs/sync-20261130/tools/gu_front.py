r"""Gujarati: the front matter of reader/full-reader.tex names the 30 Nov 2026 update (30 Nov 2026, session 5c7e951b fork 1,
Claude Opus 5.5 at effort max). Run after gu_carry.py (which needs the released skeleton). Adds one title-page line
after the source revision and one paragraph to 'આ ગુજરાતી આવૃત્તિ વિશે' after the AI-translation paragraph, naming
the English changes followed (upstream 2e19d095 and the 154 proposed corrections) and the models of the update, as
the other editions' title pages and notes do. Byte-preserving; refuses to run twice.
usage: python -X utf8 -I -B gu_front.py"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
P = HERE / "work/gu/after/reader/full-reader.tex"
B = chr(92)

TITLE_ANCHOR = "સ્રોત આવૃત્તિ: " + B + "texttt{3aacf4af}" + B + "par\n"
TITLE_LINE = ("અંગ્રેજી ફેરફારો સાથે સુમેળ: " + B + "texttt{2e19d095} અને સૂચિત સુધારા, ૩૦ નવેમ્બર ૨૦૨૬" + B + "par\n")
ABOUT_ANCHOR = ("આ ગુજરાતી AI-અનુવાદ અને AI-નિર્મિત સંપાદકીય તથા ગણિતીય નોંધો OpenAI Codexના GPT-5.6 Sol, GPT-6 Sol અને "
                "GPT-6.1 Sol (Ultra effort) વડે તૈયાર થયાં છે.\n")
ABOUT_PARA = ("\n૩૦ નવેમ્બર ૨૦૨૬ની આ આવૃત્તિમાં અંગ્રેજી મૂળમાં પછીથી થયેલા ફેરફારો ગુજરાતી પાઠમાં લાવવામાં આવ્યા છે: "
              "ઓપન લોજિક પ્રોજેક્ટના " + B + "href{https://github.com/OpenLogicProject/OpenLogic/tree/"
              "2e19d0957dca5effe1e739efb13018573bbc41ce}{" + B + "texttt{2e19d095}} (૨૪ નવેમ્બર ૨૦૨૬) સુધીના ફેરફારો, "
              "અને આ સંગ્રહના અનુવાદોમાં મળેલી ભૂલો પરથી બનેલા ૧૫૪ અંગ્રેજી સુધારા, જે ૨૯ નવેમ્બર ૨૦૨૬ના રોજ ઓપન લોજિક "
              "પ્રોજેક્ટને સૂચવાયા છે. આ ફેરફારો GPT-6.0 Astra (OpenAI), ChatGPT Pro મોડ વડે ગુજરાતી પાઠમાં લાવવામાં આવ્યા છે; "
              "જોડાણ, નિર્માણ અને ચકાસણી Claude Opus 5.5 (Anthropic), effort max વડે થયાં છે.\n")


def main():
    raw = P.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    t = raw.replace("\r\n", "\n")
    if TITLE_LINE in t or ABOUT_PARA in t:
        raise SystemExit("already applied")
    assert t.count(TITLE_ANCHOR) == 1 and t.count(ABOUT_ANCHOR) == 1
    t = t.replace(TITLE_ANCHOR, TITLE_ANCHOR + TITLE_LINE)
    t = t.replace(ABOUT_ANCHOR, ABOUT_ANCHOR + ABOUT_PARA)
    P.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    body = (HERE / "work/gu/after/reader/full-reader-resolved-body.tex").read_bytes()
    assert body in P.read_bytes(), "the reader must still contain the exact resolved body"
    print("front matter updated; body still contained verbatim;", "CRLF" if crlf else "LF")


if __name__ == "__main__":
    main()
