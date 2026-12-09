"""Wave 61 (C3): fn_803C4ADC in the direct-index form (lbl_80515A00[...] as in the mono decoder:
the address is hoisted to the end of the entry block, after k0/k1's extsh, so it has no physical
r9/r10 edge).  colsim on that graph: retail's registers need the address one neighbour fewer
(any of r0, r3-r8, the coalesced params v32-v37, add, hL/hR), s2L declared first, scaleL before
scaleR and the fourth prediction's products the other way round.  In the save/restore form the
address meets three history nodes per pointer (r6, histL's restored node live at the header,
hL); these restore the other way (`hL = histL;` at the block end, the final stores through hL),
which leaves the pointer one node at the header and none in the inner loop."""
import os, re
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H1 = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
a = SRC.index(H1)
F1 = SRC[a:SRC.index("\n}\n", a) + 3]
G = F1.replace("    const s32 *tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
DECLS = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", G[len(H1):]).group(1).splitlines(keepends=True)
REST = G[len(H1) + len("".join(DECLS)):]
D = {re.search(r"(\w+)( = [^;]*)?;", d).group(1): d for d in DECLS}
CUR = list(D)
def mv(o, name, before):
    o = [n for n in o if n != name]
    o.insert(o.index(before) if before else len(o), name)
    return o
O1 = mv(mv(CUR, "s2L", CUR[0]), "scaleL", "scaleR")
def rest_for(mode):
    r = REST
    if mode in ("L", "LR"):
        r = r.replace("        histL = hL;\n", "        hL = histL;\n")
        r = r.replace("    histL[0] = s1L;\n    histL[1] = s2L;\n", "    hL[0] = s1L;\n    hL[1] = s2L;\n")
    if mode in ("R", "LR"):
        r = r.replace("        histR = hR;\n", "        hR = histR;\n")
        r = r.replace("    histR[0] = s1R;\n    histR[1] = s2R;\n", "    hR[0] = s1R;\n    hR[1] = s2R;\n")
    return r
REPL = {}
for on, o in (("cur", CUR), ("o1", O1)):
    for mode in ("0", "L", "R", "LR"):
        REPL["%s_%s" % (on, mode)] = [(F1, H1 + "".join(D[n] for n in o) + rest_for(mode))]
# Variant E: the final stores through hL and the block-end restore `histL = hL;` left dead: hL
# live everywhere (as now), histL's own node live at the entry only (not at the header), so the
# address loses one history node and the inner-loop values keep theirs.
def rest_e(mode):
    r = REST
    if mode in ("L", "LR"):
        r = r.replace("    histL[0] = s1L;\n    histL[1] = s2L;\n", "    hL[0] = s1L;\n    hL[1] = s2L;\n")
    if mode in ("R", "LR"):
        r = r.replace("    histR[0] = s1R;\n    histR[1] = s2R;\n", "    hR[0] = s1R;\n    hR[1] = s2R;\n")
    return r
PRA = "#pragma opt_dead_assignments off\n"
PRB = "\n#pragma opt_dead_assignments reset\n"
for on, o in (("cur", CUR), ("o1", O1)):
    for mode in ("L", "R", "LR"):
        body = H1 + "".join(D[n] for n in o) + rest_e(mode)
        REPL["E_%s_%s" % (on, mode)] = [(F1, body)]
        REPL["Eda_%s_%s" % (on, mode)] = [(F1, PRA + body + PRB)]
# RESULTS (wave 61): cur_* 31 (the reversed restore builds the same graph, the two history nodes swap roles),
# o1_* 98; E_* 142-186 (151 instructions for one pointer), Eda_* 113-165: with the restore dead both history
# nodes vanish, opt_dead_assignments off or not.
