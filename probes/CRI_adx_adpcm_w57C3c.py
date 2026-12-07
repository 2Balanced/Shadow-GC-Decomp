"""Wave 57 (C3): fn_803C4D3C on fn_803C4ADC's d2 form (v1L into s2L, v2L into s1L, v2R into s1R,
v1R copied into s2R at the end), with the table reads inline or through dL/dR."""
import os
SCORE = ["fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
_RD = "            src++;\n"
_ib = OFN.index(_RD, OFN.index("for (j = 0")) + len(_RD)
_ie = OFN.index("            dstL += 2;")
INL = """            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(s2L);
            v1R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(v1R);
            mix = (s2L + v1R) * 7 / 10;
            CLIP16(mix);
            dstR[0] = mix;
            dstL[0] = mix;
%(TB)s            s1L = %(DL)s * scaleL + ((k0 * s2L + k1 * s1L) >> 12);
            CLIP16(s1L);
            s1R = %(DR)s * scaleR + ((k0 * v1R + k1 * s1R) >> 12);
            CLIP16(s1R);
            mix = (s1L + s1R) * 7 / 10;
            CLIP16(mix);
            dstR[1] = mix;
            dstL[1] = mix;
            s2R = v1R;
"""
INLINE = {"TB": "", "DL": "lbl_80515A00[dL & 0xF]", "DR": "lbl_80515A00[dR & 0xF]"}
SEP = {"TB": "            dL = lbl_80515A00[dL & 0xF];\n            dR = lbl_80515A00[dR & 0xF];\n", "DL": "dL", "DR": "dR"}
_d0 = OFN.index("    s32 nblk;\n")
_d1 = OFN.index("\n    nblk = nsmpl / 2;")
def fn(decl, form):
    f = OFN[:_ib] + INL % form + OFN[_ie:]
    f = f[:_d0] + "".join("    %s;\n" % d for d in decl) + f[_d1:]
    return f
REPL = {}
D2 = ["s32 nblk", "s32 i", "s32 j", "s32 s1L", "s32 s2L", "s32 s1R", "s32 s2R", "s32 scaleL", "s32 scaleR", "s32 dL", "s32 dR", "s32 v1R", "s32 mix"]
C1 = ["s32 s2L", "s32 s2R", "s32 s1R", "s32 s1L", "s32 i", "s32 dL", "s32 dR", "s32 scaleL", "s32 scaleR", "s32 v1R", "s32 mix", "s32 nblk", "s32 j"]
C2 = ["s32 s2L", "s32 s2R", "s32 s1R", "s32 s1L", "s32 i", "s32 dL", "s32 dR", "s16 scaleL", "s16 scaleR", "s32 v1R", "s32 mix", "s32 nblk", "s32 j"]
for n, d in (("d", D2), ("c1", C1), ("c2", C2)):
    REPL[n + "i"] = [(OFN, fn(d, INLINE))]
    REPL[n + "s"] = [(OFN, fn(d, SEP))]
REPL["base"] = [(OFN, OFN)]
# Retail copies v1R into s2R (mr r31,r21) in the block after v1R's clamp, before the mix's clamp.
def mv(f, where, later):
    f = f.replace("            s2R = v1R;\n            dstL += 2;", "            dstL += 2;")
    if where == "clip":
        f = f.replace("            CLIP16(v1R);\n", "            CLIP16(v1R);\n            s2R = v1R;\n")
    else:
        f = f.replace("            mix = (s2L + v1R) * 7 / 10;\n", "            mix = (s2L + v1R) * 7 / 10;\n            s2R = v1R;\n")
    if later:
        f = f.replace("((k0 * v1R + k1 * s1R) >> 12)", "((k0 * s2R + k1 * s1R) >> 12)")
    return f
for fm, form in (("s", SEP), ("i", INLINE)):
    for w in ("clip", "mix"):
        for lt in (0, 1):
            REPL["m%s%s%d" % (fm, w[0], lt)] = [(OFN, mv(fn(D2, form), w, lt))]
