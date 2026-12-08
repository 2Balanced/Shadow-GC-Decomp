"""Wave 58 (C3): fn_803C4ADC: which spellings of the prediction create the k1 product first
(retail colours every k0 product before its k1 product) while the add keeps k0's first."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
A = "            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);\n"
V = {
    "cast": "            s2L = (dL >> 4) * scaleL + (((s32)k0 * s1L + (s32)k1 * s2L) >> 12);\n",
    "cast1": "            s2L = (dL >> 4) * scaleL + ((k0 * s1L + (s32)k1 * s2L) >> 12);\n",
    "cast0": "            s2L = (dL >> 4) * scaleL + (((s32)k0 * s1L + k1 * s2L) >> 12);\n",
    "predfirst": "            s2L = ((k0 * s1L + k1 * s2L) >> 12) + (dL >> 4) * scaleL;\n",
    "nopar": "            s2L = (dL >> 4) * scaleL + (k0 * s1L + k1 * s2L >> 12);\n",
    "sub": "            s2L = (dL >> 4) * scaleL + ((k0 * s1L - -k1 * s2L) >> 12);\n",
    "u": "            s2L = (dL >> 4) * scaleL + ((s32)((u32)(k0 * s1L) + (u32)(k1 * s2L)) >> 12);\n",
    "shift4": "            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) / 4096);\n",
}
REPL = {"base": [(OFN, OFN)]}
for k, v in V.items():
    REPL[k] = [(OFN, OFN.replace(A, v))]
# k0 or k1 alone copied into an int local (the other converted at its uses)
_D = "    s32 nblk;\n"
_I = "    nblk = nsmpl / 2;\n"
REPL["c0only"] = [(OFN, OFN.replace(_D, "    s32 c0;\n" + _D).replace(_I, "    c0 = k0;\n" + _I).replace("(k0 * ", "(c0 * "))]
REPL["c1only"] = [(OFN, OFN.replace(_D, "    s32 c1;\n" + _D).replace(_I, "    c1 = k1;\n" + _I).replace(" k1 * ", " c1 * "))]
REPL["c0onlyz"] = [(OFN, OFN.replace("    s32 v1R;\n", "    s32 v1R;\n    s32 c0;\n").replace(_I, "    c0 = k0;\n" + _I).replace("(k0 * ", "(c0 * "))]
REPL["c1onlyz"] = [(OFN, OFN.replace("    s32 v1R;\n", "    s32 v1R;\n    s32 c1;\n").replace(_I, "    c1 = k1;\n" + _I).replace(" k1 * ", " c1 * "))]
