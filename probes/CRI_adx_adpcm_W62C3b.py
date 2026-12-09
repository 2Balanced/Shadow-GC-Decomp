"""Wave 62 (C3): fn_803C4D3C.  Its entry rows (the /10 constant's lis and addi before the table's)
imply the direct-index form (wave 61); here the direct form is traced and colsim'd the way
fn_803C4ADC's was, to see which of the address's neighbours and which numberings retail needs."""
import os
SCORE = ["fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H2 = "s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
a = SRC.index(H2)
F2 = SRC[a:SRC.index("\n}\n", a) + 3]
D2 = F2.replace("    const s32 *tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
assert D2 != F2
REPL = {"cur": [(F2, F2)], "direct": [(F2, D2)]}
# RESULTS (wave 62): cur 39, direct 121 (187 instructions: v1R and s2R get one register by chance and the copy goes).
# colsim on the direct graph (autowant: 28 wrong of 78): s2L declared first and scaleL right after dR leave 17;
# with one more neighbour for add (any entry-only node coalesced into r9 or r10, as a node of k0's or k1's own
# would be) 2: the third prediction's dL * scaleL (v127) is pushed one pass late and takes r20, which the
# shift sum (v131) has in retail; one neighbour fewer for it (any of r3-r8, the coalesced parameters, hL/hR, i,
# s1R, s2R) gives every register.  The declared form: 10 wrong, no renumbering helps (the address first).
DO = ("    s32 s2R;\n    s32 s1R;\n    s32 s1L;\n    s32 i;\n    s32 v1R;\n    s32 dL;\n    s32 dR;\n    s32 s2L;\n"
      "    s16 scaleR;\n    s16 scaleL;\n")
assert DO in D2
DN = ("    s32 s2L;\n    s32 s2R;\n    s32 s1R;\n    s32 s1L;\n    s32 i;\n    s32 v1R;\n    s32 dL;\n    s32 dR;\n"
      "    s16 scaleL;\n    s16 scaleR;\n")
REPL["dir_ord"] = [(F2, D2.replace(DO, DN))]
# RESULTS (wave 62): dir_ord 45 rows, all 188 instructions (the copy back); autowant: exactly colsim's 17 wrong
# registers.  Left: add (r0) needs pushing after k0/k1's extsh (one neighbour more, or numbered after them; the
# extsh'd values numbered as the parameters k0/k1 themselves break everything), and v127 one neighbour fewer.
# No single renumbering of a temporary (v57-v150, any slot) fixes v127, with or without the extra add neighbour.
