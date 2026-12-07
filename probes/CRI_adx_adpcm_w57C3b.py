"""Wave 57 (C3): fn_803C4ADC on the d2 form (v1L into s2L, v2L into s1L, v2R into s1R, v1R copied
at the end): the block scales read through a raw local t, and declaration orders that put the
histories, i, the sample bytes and the scales in retail's colouring order."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
BODY = """    nblk = nsmpl / 2;
    s1L = histL[0];
    s2L = histL[1];
    s1R = histR[0];
    s2R = histR[1];
    for (i = 0; i < nblk; i++) {
        %(SCL)s
        *key = *key * mul + add;
        *key &= 0x7FFF;
        %(SCR)s
        *key = *key * mul + add;
        *key &= 0x7FFF;
        src += 2;
        for (j = 0; j < 16; j++) {
            dL = src[0];
            dR = src[0x12];
            src++;
            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(s2L);
            v1R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(v1R);
            dstL[0] = s2L;
            dstR[0] = v1R;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);
            CLIP16(s1L);
            s1R = dR * scaleR + ((k0 * v1R + k1 * s1R) >> 12);
            CLIP16(s1R);
            dstL[1] = s1L;
            dstR[1] = s1R;
            s2R = v1R;
            dstL += 2;
            dstR += 2;
        }
        src += 0x12;
    }
    histL[0] = s1L;
    histL[1] = s2L;
    histR[0] = s1R;
    histR[1] = s2R;
    return nsmpl;
}
"""
SCL0 = """scaleL = *(s16 *)src;
        if (scaleL & 0x8000) {
            return i * 2;
        }
        scaleL = (s16)(((scaleL ^ *key) & 0x1FFF) + 1);"""
SCR0 = """scaleR = *(s16 *)(src + 0x12);
        if (scaleR & 0x8000) {
            return i * 2;
        }
        scaleR = (s16)(((scaleR ^ *key) & 0x1FFF) + 1);"""
SCLT = SCL0.replace("scaleL = *(s16", "t = *(s16").replace("(scaleL & 0x8000)", "(t & 0x8000)").replace("((scaleL ^", "((t ^")
SCRT = SCR0.replace("scaleR = *(s16", "t = *(s16").replace("(scaleR & 0x8000)", "(t & 0x8000)").replace("((scaleR ^", "((t ^")
def fn(decl, scl, scr):
    return HEAD + "".join("    s32 %s;\n" % d for d in decl) + "\n" + BODY % {"SCL": scl, "SCR": scr}
REPL = {}
D2 = ["nblk", "i", "j", "s1L", "s2L", "s1R", "s2R", "scaleL", "scaleR", "dL", "dR", "v1R"]
REPL["d2"] = [(OFN, fn(D2, SCL0, SCR0))]
R1 = ["s2L", "s2R", "s1R", "s1L", "i", "dL", "dR", "scaleL", "scaleR", "t", "v1R", "nblk", "j"]
REPL["r1"] = [(OFN, fn(R1, SCLT, SCRT))]
REPL["r1b"] = [(OFN, fn(R1, SCLT, SCR0))]
R2 = ["j", "s2L", "s2R", "s1R", "s1L", "i", "dL", "dR", "scaleL", "scaleR", "t", "v1R", "nblk"]
REPL["r2"] = [(OFN, fn(R2, SCLT, SCRT))]
R3 = ["s2L", "s2R", "s1R", "s1L", "i", "dL", "dR", "scaleL", "scaleR", "v1R", "t", "nblk", "j"]
REPL["r3"] = [(OFN, fn(R3, SCLT, SCRT))]
R0 = ["s2L", "s2R", "s1R", "s1L", "i", "dL", "dR", "scaleL", "scaleR", "v1R", "nblk", "j"]
REPL["r0"] = [(OFN, fn(R0, SCL0, SCR0))]
def fn2(decl, scl, scr, tbl=False):
    body = BODY % {"SCL": scl, "SCR": scr}
    if tbl:
        body = body.replace("lbl_80515A00[", "tbl[")
    return HEAD + "".join("    %s;\n" % d for d in decl) + "\n" + body
S1 = ["s32 s2L", "s32 s2R", "s32 s1R", "s32 s1L", "s32 i", "s32 dL", "s32 dR", "s16 scaleL", "s16 scaleR", "s32 t", "s32 v1R", "s32 nblk", "s32 j"]
REPL["s1"] = [(OFN, fn2(S1, SCLT, SCRT))]
REPL["s1b"] = [(OFN, fn2(S1, SCLT, SCR0))]
S2 = ["s32 s2L", "s32 s2R", "s32 s1R", "s32 s1L", "s32 i", "s32 dL", "s32 dR", "s16 scaleL", "s16 scaleR", "const s32 *tbl = lbl_80515A00", "s32 t", "s32 v1R", "s32 nblk", "s32 j"]
REPL["s2"] = [(OFN, fn2(S2, SCLT, SCRT, True))]
REPL["s2b"] = [(OFN, fn2(S2, SCLT, SCR0, True))]
# Locals whose live range stays inside one block become back-end temps; one that crosses a block
# keeps its declared index.  eR (the right table value, live across s1L's clamp) declared after
# nblk is scanned in pass 2 before nblk and lowers nblk's degree by one (scL/scR then go in pass 2).
def _e(decl, both):
    f = fn2(decl, SCLT, SCRT)
    if both:
        f = f.replace("            dL = lbl_80515A00[dL & 0xF];\n", "            eL = lbl_80515A00[dL & 0xF];\n")
        f = f.replace("            s1L = dL * scaleL", "            s1L = eL * scaleL")
    f = f.replace("            dR = lbl_80515A00[dR & 0xF];\n", "            eR = lbl_80515A00[dR & 0xF];\n")
    return f.replace("            s1R = dR * scaleR", "            s1R = eR * scaleR")
REPL["e1"] = [(OFN, _e(S1[:12] + ["s32 eR", "s32 j"], False))]
REPL["e2"] = [(OFN, _e(S1[:12] + ["s32 eL", "s32 eR", "s32 j"], True))]
REPL["e3"] = [(OFN, _e(S1[:12] + ["s32 j", "s32 eR"], False))]
