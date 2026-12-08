"""Wave 59 (C3): fn_803C4D3C with fn_803C4ADC's levers (history pointers saved and restored at
the block end, the table through a declared pointer, climbed declarations: 47 rows, 187 of 188
instructions; without the climb the copy of v1R into s2R stays and it has 188).  Retail copies v1R
into s2R after the first mix's add (mr r31,r21): where the copy stands, whether s1R's prediction and
the first mix read s2R after it, and where the restore stands."""
import os, itertools
SCORE = ["fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = "s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
def fn(path):
    t = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    a = t.index(HEAD)
    return t[a:t.index("\n}\n", a) + 3]
ROFN = fn(os.path.join(_root, "src", "CRI", "adx_adpcm.c"))
REPL = {"base": [(ROFN, ROFN)]}
CP = "            s2R = v1R;\n"
CLIPV = "            CLIP16(v1R);\n"
MIX1 = "            mix = (s2L + v1R) * 7 / 10;\n"
MIXCLIP1 = MIX1 + "            CLIP16(mix);\n"
DST1 = "            dstL[0] = mix;\n"
TBLR = "            dR = tbl[dR & 0xF];\n"
S1R = "k0 * v1R + k1 * s1R"
CMT_END = " (wave 59). */\n"
RST = "        histL = hL;\n        histR = hR;\n        src += 0x12;\n"
def var(f, cp, rd, rst):
    if cp != "end":
        f = f.replace(CP, "", 1)
        anchor = {"clip": CLIPV, "mix": MIX1, "mixclip": MIXCLIP1, "dst": DST1, "tbl": TBLR}[cp]
        f = f.replace(anchor, anchor + CP, 1)
        if rd in ("s1r", "both"):
            f = f.replace(S1R, "k0 * s2R + k1 * s1R", 1)
        if rd in ("mix", "both") and cp == "clip":
            f = f.replace(MIX1, "            mix = (s2L + s2R) * 7 / 10;\n", 1)
    if rst == "after_src":
        f = f.replace(RST, "        src += 0x12;\n        histL = hL;\n        histR = hR;\n")
    elif rst == "inner_end":
        f = f.replace(RST, "        src += 0x12;\n").replace("            dstR += 2;\n        }\n",
                                                          "            dstR += 2;\n            histL = hL;\n            histR = hR;\n        }\n")
    return f
for cp, rd, rst in itertools.product(["end", "clip", "mix", "mixclip", "dst", "tbl"],
                                     [None, "s1r", "mix", "both"], ["before_src", "after_src", "inner_end"]):
    if cp == "end" and rd:
        continue
    if rd in ("mix", "both") and cp != "clip":
        continue
    name = "%s_%s_%s" % (cp, rd or "v", rst)
    REPL[name] = [(ROFN, var(ROFN, cp, rd, rst))]
