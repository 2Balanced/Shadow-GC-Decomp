"""Wave 60 (C3): fn_803C4D3C in the direct-index form (lbl_80515A00[...] as in the mono decoder):
the trace gives the table address and the /10 magic constant retail's r23/r22 at once (both
hoisted back-end temporaries numbered above the inner-loop values, pushed in the pass after
them at degree 28).  Variants: where the copy of v1R into s2R stands (retail: after the first
mix's add, s1R's prediction reading s2R) and the mix's spelling."""
import os, re
SCORE = ["fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
DECLS = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", OFN[len(HEAD):]).group(1).splitlines(keepends=True)
REST = OFN[len(HEAD) + len("".join(DECLS)):]
D = {re.search(r"(\w+)( = [^;]*)?;", d).group(1): d for d in DECLS}
CUR = [re.search(r"(\w+)( = [^;]*)?;", d).group(1) for d in DECLS]
B = [n for n in CUR if n != "tbl"]
CP = "            s2R = v1R;\n"
CLIPV = "            CLIP16(v1R);\n"
MIX1 = "            mix = (s2L + v1R) * 7 / 10;\n"
S1R = "k0 * v1R + k1 * s1R"
def make(order=None, cp="end", rd="v1r", mixs="v1r", rest_fn=None):
    order = order or B
    rest = REST.replace("tbl[", "lbl_80515A00[")
    if cp != "end":
        rest = rest.replace(CP, "", 1)
        anchor = {"clip": CLIPV, "mix": MIX1}[cp]
        rest = rest.replace(anchor, anchor + CP, 1)
    if rd == "s2r":
        rest = rest.replace(S1R, "k0 * s2R + k1 * s1R", 1)
    if mixs == "s2r":
        rest = rest.replace(MIX1, "            mix = (s2L + s2R) * 7 / 10;\n", 1)
    if rest_fn:
        rest = rest_fn(rest)
    return HEAD + "".join(D[n] for n in order) + rest
REPL = {"base": [(OFN, OFN)]}
for cp in ("end", "clip", "mix"):
    for rd in ("v1r", "s2r"):
        for mixs in ("v1r", "s2r"):
            if cp == "end" and (rd != "v1r" or mixs != "v1r"):
                continue
            if cp == "mix" and mixs == "s2r":
                continue
            REPL["d_%s_%s_%s" % (cp, rd, mixs)] = [(OFN, make(B, cp, rd, mixs))]
# v1R and the first mix as one variable: the copy into s2R comes before the mix overwrites v1R,
# so v1R's mix web is defined while s2R is live (they interfere and the copy stays).
MIXB1 = ("            mix = (s2L + v1R) * 7 / 10;\n            CLIP16(mix);\n            dstR[0] = mix;\n"
         "            dstL[0] = mix;\n")
MIXB2 = ("            mix = (s1L + s1R) * 7 / 10;\n            CLIP16(mix);\n            dstR[1] = mix;\n"
         "            dstL[1] = mix;\n")
def merged(second, mixsrc):
    def f(rest):
        rest = rest.replace(CP, "", 1)
        rest = rest.replace(MIXB1, CP + MIXB1.replace("mix = (s2L + v1R)", "v1R = (s2L + %s)" % mixsrc).replace("(mix)", "(v1R)").replace("= mix;", "= v1R;"), 1)
        if second == "v1R":
            rest = rest.replace(MIXB2, MIXB2.replace("mix", "v1R"), 1)
        rest = rest.replace(S1R, "k0 * s2R + k1 * s1R", 1)
        return rest
    return f
for second in ("mix", "v1R"):
    for mixsrc in ("v1R", "s2R"):
        o = B if second == "mix" else [n for n in B if n != "mix"]
        REPL["m_%s_%s" % (second, mixsrc)] = [(OFN, make(o, "end", "v1r", "v1r", merged(second, mixsrc)))]
# RESULTS (wave 60): fn_803C4D3C (60 rows then): direct form d_end 98; the copy after the clamp or the mix: 242
# (187 instructions, v1R and s2R share a register); m_* (v1R carries the first mix, the copy before
# it): 85, all 188 instructions (merged with the declared table pointer: W60C3i dm_decl).
