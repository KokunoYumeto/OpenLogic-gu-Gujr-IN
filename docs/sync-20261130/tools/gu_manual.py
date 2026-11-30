r"""Gujarati: the decisions for the hunks the automatic placement cannot render (30 Nov 2026, session 5c7e951b fork 1,
Claude Opus 5.5 at effort max). Each entry is keyed 'OLP-nnnn:i1-i2' (hunk line range in the released unit, unwrapped)
and is one of: nochange (the change does not reach this reader's text: a tag list that resolves the same way, a
comment, a branch or problem not printed here), covered (handled by the entry named), replace (old -> new in the unit's
own text in the body; old must occur exactly once). Writes work/gu/GU_MANUAL.json.
usage: python -X utf8 -I -B gu_manual.py"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gu_body import unit_paths  # noqa: E402
from gu_place import balanced, unwrap  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "work/gu"
B = chr(92)
paths = unit_paths("before")


def unit(side, uid):
    return unwrap((G / side / "gu" / paths[uid]).read_bytes().decode("utf-8"))


def branches(text, label):
    k = text.find(B + "oliflabeldef{" + label + "}")
    assert k >= 0, label
    lab, j = balanced(text, k + len(B + "oliflabeldef"))
    yes, j = balanced(text, j)
    no, j = balanced(text, j)
    return yes, no


NO = lambda why: {"action": "nochange", "reason": why}
M = {
    "OLP-0132:263-264": NO("tag list of a problem gains probIff; the prob* tags are all off in this reader (upstream's default config; measured on the released body, gu_tags.py), so the problem is not printed, before or after"),
    "OLP-0132:271-272": NO("as above, for the notFOL problem"),
    "OLP-0060:27-27": NO("the sync wraps the example in \\iftag{notprvNot,notprvAnd,notprvIf}{}{...} (this opening line and the closing brace are two separate insertions); prvNot, prvAnd and prvIf are on in this reader, so the not-tags are false and the else-branch, the example, prints as before; the resolved body carries no tag constructs"),
    "OLP-0060:51-51": {"action": "covered", "reason": "OLP-0060:27-27 (the closing brace of the same \\iftag)"},
    "OLP-0386:20-21": NO("tag list loses defEx, defAll; the def* tags are off in this reader, before and after"),
    "OLP-0474:272-273": NO("a comment's spelling (prmitive -> primitive)"),
    "OLP-0474:342-343": NO("the corrected proof tree is in a branch this reader does not print (its old text is not in the body)"),
    "OLP-0462:218-219": NO("the corrected tableau line is in a branch this reader does not print (its old text is not in the body)"),
    "OLP-0058:9-10": NO("only the else-branch changes; the then-branch prints in this reader and is unchanged"),
    "OLP-0058:29-30": NO("tag list loses defEx, defAll; def* off before and after"),
    "OLP-0058:41-42": NO("tagblock list loses defEx, defAll; def* off before and after"),
    "OLP-0058:122-123": NO("tagblock list loses defEx, defAll; def* off before and after"),
    "OLP-0058:126-127": NO("tagenumerate list loses defEx, defAll; def* off before and after"),
    "OLP-0058:147-148": NO("inside a def* tagblock this reader does not print"),
    "OLP-0058:39-40": {"action": "replace", "old": "\n.\n", "new": "\n\n",
                       "reason": "the corrected braces put the full stop inside the def* construct (off here): the released body printed it as a lone full stop after the paragraph"},
    "OLP-0085:36-37": {"action": "replace",
                       "old": "$" + B + "land$, $" + B + "lor$, $" + B + "lif$, $" + B + "lnot$ અને $" + B + "lfalse$માંથી કેટલાક\n"
                              "કારકો વ્યાખ્યાયિત હોય તોપણ, તે બધા માટે નિયમો ધ્યાનમાં લેવાનો\nરિવાજ છે.\n",
                       "new": "",
                       "reason": "the condition is corrected from 'not all of prvNot..prvIf' (else branch, printed) to 'some of defNot..defIf defined' (then branch); no connective is defined in this reader, so the sentence no longer prints"},
    "OLP-0085:39-40": {"action": "covered", "reason": "OLP-0085:36-37"},
    "OLP-0061:130-132": {"action": "replace",
                         "old": "ચલો પર સંમત થાય છે; એટલે કે, કોઈ\nસૂત્ર~$!A$માં $" + B + "Obj p_n$ આવે ત્યારે",
                         "new": "ચલો પર સંમત થાય છે; એટલે કે,\n$!A$માં $" + B + "Obj p_n$ આવે ત્યારે",
                         "reason": "the unit drops 'કોઈ' and the placeholder for 'formula' (its line also holds the end of a placeholder broken across lines)"},
    "OLP-0039:42-44": {"action": "replace",
                       "old": "સ્પષ્ટ થશે.}\nજોકે હાલ આ સહેજ ઢીલી રજૂઆતથી કોઈ ગૂંચવણ થવી જોઈએ નહીં.\n",
                       "new": "સ્પષ્ટ થશે. જોકે હાલ આ સહેજ ઢીલી રજૂઆતથી કોઈ ગૂંચવણ થવી જોઈએ નહીં.}\n",
                       "reason": "the corrected English closes the footnote after the second sentence; the unit follows (and its note OLSIZ-011 says so)"},
}
# label conditions whose corrected label exists in this reader: the then-branch now prints
y13, n13 = branches(unit("after", "OLP-0013"), "sth:::part")
y13o, n13o = branches(unit("before", "OLP-0013"), "cumul:::part")
M["OLP-0013:42-44"] = {"action": "replace", "old": "ખરેખર, " + n13o, "new": "ખરેખર, " + y13,
                       "reason": "\\oliflabeldef{cumul:::part} (no such label: else-branch) is corrected to {sth:::part}, which \\olpart{sth} defines here: the then-branch prints"}
M["OLP-0013:48-49"] = {"action": "covered", "reason": "OLP-0013:42-44 (the reference inside the then-branch)"}
y10, n10 = branches(unit("after", "OLP-0010"), "sth:::part")
y10o, n10o = branches(unit("before", "OLP-0010"), "cumul:::part")
assert n10o == "" and n10 == ""
M["OLP-0010:79-80"] = {"action": "replace", "old": "વિકસાવવો શક્ય છે.\n\n" + B + "end{digress}",
                       "new": "વિકસાવવો શક્ય છે.\n" + y10 + "\n" + B + "end{digress}",
                       "reason": "\\oliflabeldef{cumul:::part} corrected to {sth:::part}, defined here: the then-branch prints"}
y7, n7 = branches(unit("after", "OLP-0007"), "sfr:arith:real:sec")
assert n7 == ""
M["OLP-0007:27-29"] = {"action": "replace", "old": "તે એટલું સ્પષ્ટ નથી.\n", "new": "તે એટલું સ્પષ્ટ નથી" + y7 + ".\n",
                       "reason": "\\oliflabeldef{sfr:arith:real:realline} (no such label) corrected to {sfr:arith:real:sec}, which the reals section defines here: the then-branch prints"}
M.update({
    "OLP-0109:27-28": NO("the corrected sentence chooses 'structure' or 'valuation' by FOL; this unit prints in the first-order part, where it renders 'રચના' as before"),
    "OLP-0153:39-41": {"action": "replace",
                       "old": "મુખ્ય કારક, સૂત્રનું " + B + "emph{વિધેય}\nહોય; એટલે કે, દરેક સૂત્રમાં",
                       "new": "મુખ્ય કારક, બિન-આણ્વિક સૂત્રનું " + B + "emph{વિધેય}\nહોય; એટલે કે, દરેક બિન-આણ્વિક સૂત્રમાં",
                       "reason": "'non-atomic' added twice (the hunk ends inside a placeholder broken across lines)"},
    "OLP-0426:36-37": {"action": "replace", "old": B + "liff " + B + "ST_x(!C))}$.", "new": B + "liff " + B + "ST_x(!C))$.}",
                       "reason": "the brace closing the case is moved after the formula's closing $ (as in the other cases)"},
    "OLP-0529:13-13": {"action": "replace", "old": "%%CHILD OLP-0592%%\n" + B + "endgroup\n",
                       "new": "%%CHILD OLP-0592%%\n" + B + "OLEndPartHook\n" + B + "endgroup\n",
                       "reason": "the part driver gains the end-of-part hook the other parts already have (defined by the edition's upstream style)"},
    "OLP-0605:1-2": {"action": "replace", "old": B + "olfileid{mod}{prf}{def}", "new": B + "olfileid{mth}{prf}{def}",
                     "reason": "file id of the Methods part corrected (mod -> mth); the body writes \\olfileid without the [gu] option"},
    "OLP-0643:152-154": {"action": "replace",
                         "old": B + "item   માનો કે\n$" + B + "Gamma_0 " + B + "Proves !A$ અને $" + B + "Gamma_0 " + B + "Proves !A " + B + "lif !B $ બંને છે.",
                         "new": B + "item   એવો સામાન્ય સાન્ત\n$" + B + "Gamma_0 " + B + "subseteq " + B + "Gamma$ પસંદ કરો કે $" + B + "Gamma_0 " + B + "Proves !A$ અને\n$" + B + "Gamma_0 " + B + "Proves !A " + B + "lif !B $ બંને હોય.",
                         "reason": "the reworded proof step (choose a finite Gamma_0 contained in Gamma); defIf is off and probIf is off in this reader, so the else-branches print, as before"},
    "OLP-0643:198-199": {"action": "replace",
                         "old": B + "olref[fol][axd][prvalt0643]{prop:provability}. ",
                         "new": B + "olref[fol][axd][prvalt0643]{prop:provability-properties}. ",
                         "reason": "reference corrected to prop:provability-properties, written in the namespace the body gives this unit (prvalt0643), as it does for the old reference"},
    "OLP-0644:154-155": NO("the body already has the migrated ppr labels the correction now uses"),
    "OLP-0644:168-169": NO("the body already has the migrated ppr labels the correction now uses"),
    "OLP-0644:201-202": NO("the body already has the migrated ppr labels the correction now uses"),
    "OLP-0644:221-222": NO("the body already has the migrated ppr labels the correction now uses"),
    "OLP-0644:237-238": NO("the body already has the migrated ppr labels the correction now uses"),
    "OLP-0644:247-248": NO("the body already has the migrated ppr labels the correction now uses"),
    "OLP-0644:188-190": {"action": "replace",
                         "old": "અને $" + B + "Gamma " + B + "cup " + B + "{!B" + B + "} " + B + "Proves " + B + "lfalse$.\nહવે\n" + B + "tagrefs{prfSC/{fol:seq:ppr:prop:provability-lor}",
                         "new": "અને $" + B + "Gamma " + B + "cup " + B + "{!B" + B + "} " + B + "Proves " + B + "lfalse$.\nવળી, " + B + "olref{prop:mcs-either-or} મુજબ $" + B + "lnot !A," + B + "lnot !B" + B + "in" + B + "Gamma$. પરંપરિતતા અને\n" + B + "tagrefs{prfSC/{fol:seq:ppr:prop:provability-lor}",
                         "reason": "the proof step gains the clause citing mcs-either-or; its tag references are the migrated ppr ones the body has"},
})
for k, v in M.items():
    if v["action"] == "replace":
        assert "!!" not in v["new"], (k, "placeholder left in replacement")
(G / "GU_MANUAL.json").write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
print("entries:", len(M), "| replace:", sum(1 for v in M.values() if v["action"] == "replace"))
for k in ("OLP-0013:42-44", "OLP-0010:79-80", "OLP-0007:27-29"):
    print(k, "NEW:", repr(M[k]["new"][:160]))
