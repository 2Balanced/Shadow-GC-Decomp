"""Wave 58 (C3): fn_803C4ADC: each new sample either written into its history in place or kept in
a variable of its own and copied at the end of the inner loop (16 combinations)."""
import os, itertools
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
_d0 = OFN.index("    s32 nblk;\n")
_d1 = OFN.index("\n    nblk = nsmpl / 2;")
_ib = OFN.index("            s2L = (dL >> 4)")
_ie = OFN.index("            dstL += 2;")
def body(sep):
    # sep: flags for v1L, v2L, v1R, v2R kept separately
    n1L = "v1L" if sep[0] else "s2L"
    n2L = "v2L" if sep[1] else "s1L"
    n1R = "v1R" if sep[2] else "s2R"
    n2R = "v2R" if sep[3] else "s1R"
    b = """            %(a)s = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(%(a)s);
            %(c)s = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(%(c)s);
            dstL[0] = %(a)s;
            dstR[0] = %(c)s;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
            %(b)s = dL * scaleL + ((k0 * %(a)s + k1 * s1L) >> 12);
            CLIP16(%(b)s);
            %(d)s = dR * scaleR + ((k0 * %(c)s + k1 * s1R) >> 12);
            CLIP16(%(d)s);
            dstL[1] = %(b)s;
            dstR[1] = %(d)s;
""" % {"a": n1L, "b": n2L, "c": n1R, "d": n2R}
    for flag, d, s in zip(sep, ("s2L", "s1L", "s2R", "s1R"), ("v1L", "v2L", "v1R", "v2R")):
        if flag:
            b += "            %s = %s;\n" % (d, s)
    return b
def fn(sep):
    decl = ["s32 nblk", "s32 i", "s32 j", "s32 s1L", "s32 s2L", "s32 s1R", "s32 s2R", "s32 scaleL", "s32 scaleR", "s32 dL", "s32 dR"]
    decl += [v for f, v in zip(sep, ("s32 v1L", "s32 v2L", "s32 v1R", "s32 v2R")) if f]
    f = OFN[:_ib] + body(sep) + OFN[_ie:]
    a = f.index("    s32 nblk;\n"); b = f.index("\n    nblk = nsmpl / 2;")
    return f[:a] + "".join("    %s;\n" % d for d in decl) + f[b:]
REPL = {}
for sep in itertools.product((0, 1), repeat=4):
    REPL["s" + "".join(map(str, sep))] = [(OFN, fn(sep))]
