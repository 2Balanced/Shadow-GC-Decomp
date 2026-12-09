"""Wave 62 (C3): fn_803C4ADC in the direct-index form.  colsim on the traced graph: the address
needs one neighbour fewer, and ONLY `add` (v42) needs the history parameters' own nodes
(v35/v37: histL/histR's param webs, live in the entry and at the loop test); the inner-loop
temporaries need the hL/hR phantoms (live everywhere).  An entry-only param node gives add its
neighbour without touching the address (defined at the entry's end).  These keep hL/hR as
variables (the final stores through them) with histL/histR redefined in the loop by a DEAD
assignment, so copy propagation cannot fold hL back into histL, and histL's own node ends in
the entry block.  With opt_dead_assignments off the dead store reaches the allocator, which
deletes it (wave 61 C2)."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H1 = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
a = SRC.index(H1)
F1 = SRC[a:SRC.index("\n}\n", a) + 3]
D = F1.replace("    const s32 *tbl;\n", "").replace("    tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
RESTORE = "        histL = hL;\n        histR = hR;\n"
FIN = "    histL[0] = s1L;\n    histL[1] = s2L;\n    histR[0] = s1R;\n    histR[1] = s2R;\n"
FINH = FIN.replace("histL", "hL").replace("histR", "hR")
PRA = "#pragma opt_dead_assignments off\n"
PRB = "#pragma opt_dead_assignments reset\n"
REPL = {"cur": [(F1, F1)], "direct": [(F1, D)]}
for nm, dead in (("v1a", "        histL = 0;\n        histR = 0;\n"),
                 ("v1b", "        histL++;\n        histR++;\n"),
                 ("v1c", "        histL = (s16 *)src;\n        histR = (s16 *)src;\n")):
    f = D.replace(RESTORE, dead).replace(FIN, FINH)
    REPL[nm] = [(F1, PRA + f + PRB)]
    REPL[nm + "n"] = [(F1, f)]
# RESULTS (wave 62): cur 25, direct 31; v1a/v1b/v1c 115 (152 instructions: the dead stores are gone, but hL/hR are
# propagated anyway - the final stores read r6/r8 straight, no history nodes at all), v1*n 186.
# Wave 62 b: opt_propagation off (wave 57 C5: a copy whose use is a move is not propagated by the back end).
# Wanted: hL/hR live everywhere and coalesced into r6/r8, histL/histR's own nodes dead after the entry.
POA = "#pragma opt_propagation off\n"
POB = "#pragma opt_propagation reset\n"
NOREST = D.replace(RESTORE, "")
POST = "    histL = hL;\n    histR = hR;\n"
REPL["p_cur"] = [(F1, POA + F1 + POB)]
REPL["p_direct"] = [(F1, POA + D + POB)]
REPL["p_post"] = [(F1, POA + NOREST.replace(FIN, POST + FIN) + POB)]
REPL["p_fin"] = [(F1, POA + NOREST.replace(FIN, FINH) + POB)]
REPL["p_finload"] = [(F1, POA + NOREST.replace(FIN, FINH).replace("= histL[", "= hL[").replace("= histR[", "= hR[") + POB)]
# RESULTS (wave 62 b): p_cur 94, p_direct 96 (opt_propagation off costs elsewhere), p_post/p_fin/p_finload 115:
# hL/hR are collapsed into r6/r8 even under opt_propagation off when nothing redefines histL/histR in the loop.
# Wave 62 c: colsim on the direct graph: the address's edge to v35 (or v37) away gives every register (with the
# three renumberings); so does v35 left uncoalesced (a pushed node coloured r6 by chance) PLUS one entry-only
# node coalesced into r9 or r10 (k0 or k1 with a node of its own: a parameter that is assigned gets `MR vN = r9`
# and its first web ends at the extsh), or v35/v37 gone PLUS that node.  These give k0/k1 a node: s32
# parameters narrowed in place (`k0 = (s16)k0;`), the dispatcher's k0/k1 s32 as well so its code is unchanged.
def s32k(f):
    return f.replace("s16 k0, s16 k1,", "s32 k0, s32 k1,")
def narrow(f, which=("k0", "k1"), after="    nblk = nsmpl / 2;\n"):
    ins = "".join("    %s = (s16)%s;\n" % (k, k) for k in which)
    return f.replace(after, ins + after, 1) if after else f
HD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add);\n"
HDISP = "s32 fn_803C4A78(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
assert HD in SRC and HDISP in SRC
for nm, f in (("k_cur", F1), ("k_dir", D)):
    for w in (("k0", "k1"), ("k0",), ("k1",)):
        tag = "%s_%s" % (nm, "".join(x[1] for x in w))
        REPL[tag] = [(HD, s32k(HD)), (HDISP, s32k(HDISP)), (F1, narrow(s32k(f), w))]
    REPL[nm + "_top"] = [(HD, s32k(HD)), (HDISP, s32k(HDISP)),
                         (F1, s32k(f).replace(H1.replace("s16 k0, s16 k1,", "s32 k0, s32 k1,"),
                                               H1.replace("s16 k0, s16 k1,", "s32 k0, s32 k1,") + "", 1))]
SCORE = ["fn_803C4ADC", "fn_803C4A78"]
# RESULTS (wave 62 c): k_* 31-32 + 2 rows in the dispatcher: `k0 = (s16)k0;` on an s32 parameter is read straight
# from r9 (EXTSH vN = r9), so k0 still gets no node.
# Wave 62 d: the address's degree is 25 + H, H = the history-related coalesced nodes it meets (here 4: histL/histR's
# own nodes, live at the loop test, and hL/hR, live everywhere); retail needs H <= 3, the inner-loop temporaries
# need two live-everywhere ones.  A pointer stepped by integer arithmetic (not a pointer step the front end folds)
# gets a node of its own; if the back end then folds the step into the stores' offsets, that node is ONE web from
# the entry to the final stores: a live-everywhere carrier with no small node.
def stepped(f, ptrs=("L", "R"), mode="end", hack=False):
    g = f if hack else f.replace(RESTORE, "").replace("    s16 *hL = histL;\n    s16 *hR = histR;\n", "")
    for p in ptrs:
        h = "hist" + p
        a, b = ("s1" + p, "s2" + p)
        if mode == "end":
            old = "    %s[0] = %s;\n    %s[1] = %s;\n" % (h, a, h, b)
            new = "    %s = (s16 *)((u32)%s + 2);\n    %s[-1] = %s;\n    %s[0] = %s;\n" % (h, h, h, a, h, b)
        else:
            old = "    %s = %s[0];\n    %s = %s[1];\n" % (a, h, b, h)
            new = "    %s = %s[0];\n    %s = (s16 *)((u32)%s + 2);\n    %s = %s[0];\n" % (a, h, h, h, b, h)
            g = g.replace("    %s[0] = %s;\n    %s[1] = %s;\n" % (h, a, h, b), "    %s[-1] = %s;\n    %s[0] = %s;\n" % (h, a, h, b))
        assert old in g, (p, mode)
        g = g.replace(old, new)
    return g
for mode in ("end", "entry"):
    REPL["st_%s" % mode] = [(F1, stepped(D, mode=mode))]
    REPL["st_%s_L" % mode] = [(F1, stepped(D, ("L",), mode))]
    REPL["st_%s_hackR" % mode] = [(F1, stepped(D, ("L",), mode, hack=True).replace("        histL = hL;\n", "").replace("    s16 *hL = histL;\n", ""))]
SCORE = ["fn_803C4ADC"]
# RESULTS (wave 62 d): st_end/st_entry(_L) 186 (152 instructions: the integer step is folded by the FRONT end,
# histL/histR get no node, as wave 58's walked pointers), *_hackR 142 (151 instructions).
# Wave 62 e: the same under opt_propagation off, which keeps the step to the back end; its add propagation may
# fold the addi into the stores' offsets after histL got its node.
def stepped2(f, ptrs=("L", "R"), hack=False):
    g = f
    if not hack:
        g = g.replace(RESTORE, "").replace("    s16 *hL = histL;\n    s16 *hR = histR;\n", "")
    for p in ptrs:
        h = "hist" + p
        a, b = ("s1" + p, "s2" + p)
        old = "    %s[0] = %s;\n    %s[1] = %s;\n" % (h, a, h, b)
        assert old in g, p
        g = g.replace(old, "    %s++;\n    %s[-1] = %s;\n    %s[0] = %s;\n" % (h, h, a, h, b))
    return g
REPL["po_st"] = [(F1, POA + stepped2(D) + POB)]
REPL["po_stL"] = [(F1, POA + stepped2(D, ("L",)) + POB)]
HR = D.replace("        histL = hL;\n", "").replace("    s16 *hL = histL;\n", "")
REPL["po_stL_hackR"] = [(F1, POA + stepped2(HR, ("L",), hack=True) + POB)]
REPL["po_stLR_hack"] = [(F1, POA + stepped2(D, ("L", "R"), hack=True) + POB)]
# RESULTS (wave 62 e): po_st/po_stL 115, po_stL_hackR 156 (151 instructions), po_stLR_hack 96.
# Wave 62 f: colsim on the direct graph: histL/histR's own nodes entry-only (adjacent to the entry's nodes, not
# the address) with hL/hR live everywhere gives every register (with the renumberings); one node per pointer
# live everywhere needs entry-only nodes for k0 AND k1 as well.  A self-assignment in the loop gives the
# variable a second definition without an instruction: hL's two definitions (the copy at the entry and
# `hL = hL`) reach the final stores, so hL keeps a node and the copy from histL survives as an MR, and
# histL's own node ends with the entry's loads.  Not tried before (wave 59 put `histL = histL` at the entry).
SELF = "        hL = hL;\n        hR = hR;\n"
REPL["self_h"] = [(F1, D.replace(RESTORE, SELF).replace(FIN, FINH))]
REPL["self_h_da"] = [(F1, PRA + D.replace(RESTORE, SELF).replace(FIN, FINH) + PRB)]
REPL["self_h_po"] = [(F1, POA + D.replace(RESTORE, SELF).replace(FIN, FINH) + POB)]
REPL["self_p"] = [(F1, NOREST.replace("    s16 *hL = histL;\n    s16 *hR = histR;\n", "").replace(
    "        src += 0x12;\n", "        histL = histL;\n        histR = histR;\n        src += 0x12;\n"))]
# RESULTS (wave 62 f): self_h / self_p 186, self_h_da / self_h_po 115: the self-assignments are removed before the
# allocator (no second definition), so hL is propagated as in p_fin and neither pointer has a node.
