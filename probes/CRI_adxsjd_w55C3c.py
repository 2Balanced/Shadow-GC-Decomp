"""Wave 55 (C3): fn_803B67C0 with the silence and take-back blocks as expanded inlines / block locals."""
import os
SCORE = ["fn_803B67C0"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adxsjd.c"), encoding="utf-8").read().replace("\r\n", "\n")
a = _s.index("void fn_803B67C0(AdxsjdObj *sjd) {\n")
b = _s.index("\n}\n", a) + 3
FN = _s[a:b]
MS = [("extern void *memset(void *dst, int val, u32 n);\n", "extern void *memset(void *dst, int val, s32 n);\n")]
p1 = FN.index("    /* Silence")
p2 = FN.index("    if (sjd->stat == 2) {")
p3 = FN.index("    /* Samples taken back")
SIL = FN[p1:p2]
MID = FN[p2:p3]
TB = FN[p3:-2]
def body(blk, ckname):
    lines = blk.split("\n")
    # drop the comment line and the outer if
    assert lines[1].startswith("    if (")
    cond = lines[1]
    inner = "\n".join(l[4:] if l.startswith("    ") else l for l in lines[2:])
    inner = inner.rstrip()
    assert inner.endswith("}")
    inner = inner[:-1].rstrip() + "\n"
    return cond, inner
c1, i1 = body(SIL, "ck")
c2, i2 = body(TB, "ck2")
LOC = {
 "a": "    SjChunk %s;\n    s32 i;\n    s32 n;\n    s32 m;\n    s32 len;\n\n",
 "b": "    s32 len;\n    s32 m;\n    s32 n;\n    s32 i;\n    SjChunk %s;\n\n",
 "c": "    SjChunk %s;\n    s32 n;\n    s32 i;\n    s32 m;\n    s32 len;\n\n",
 "d": "    SjChunk %s;\n    s32 m;\n    s32 len;\n    s32 i;\n    s32 n;\n\n",
}
REPL = {}
for lk, loc in LOC.items():
    f1 = "static inline void adxsjd_pad(AdxsjdObj *sjd) {\n" + loc % "ck" + i1 + "}\n\n"
    f2 = "static inline void adxsjd_takeback(AdxsjdObj *sjd) {\n" + loc % "ck2" + i2 + "}\n\n"
    # inline variant
    newfn = "void fn_803B67C0(AdxsjdObj *sjd) {\n    ADXB adxb;\n\n" + c1 + "\n        adxsjd_pad(sjd);\n    }\n" + MID + c2 + "\n        adxsjd_takeback(sjd);\n    }\n}\n"
    for ms in ["", "s"]:
        REPL["inl" + lk + ms] = [(FN, f1 + f2 + newfn)] + (MS if ms else [])
        # block-local variant
        blk = "void fn_803B67C0(AdxsjdObj *sjd) {\n    ADXB adxb;\n\n" + c1 + "\n" + "\n".join(("    " + l) if l else l for l in (loc % "ck" + i1).split("\n")).rstrip() + "\n    }\n" + MID + c2 + "\n" + "\n".join(("    " + l) if l else l for l in (loc % "ck2" + i2).split("\n")).rstrip() + "\n    }\n}\n"
        REPL["blk" + lk + ms] = [(FN, blk)] + (MS if ms else [])
# decode part as an inline with adxb its local; decode_end's adxb declared after n
DE0 = "    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk ck;\n    SjChunk rest;\n    s32 n;\n    s32 nbyte;\n    s32 nsmpl;\n    s32 i;\n\n    n = fn_803BA9F4(adxb);\n"
DE1 = "    SJ sji = sjd->sji;\n    SjChunk ck;\n    SjChunk rest;\n    s32 n;\n    ADXB adxb = sjd->adxb;\n    s32 nbyte;\n    s32 nsmpl;\n    s32 i;\n\n    n = fn_803BA9F4(adxb);\n"
DE2 = "    ADXB adxb;\n    SJ sji = sjd->sji;\n    SjChunk ck;\n    SjChunk rest;\n    s32 n;\n    s32 nbyte;\n    s32 nsmpl;\n    s32 i;\n\n    adxb = sjd->adxb;\n    n = fn_803BA9F4(adxb);\n"
assert DE0 in _s
DEC = "static inline void adxsjd_decode(AdxsjdObj *sjd) {\n    ADXB adxb;\n\n" + "\n".join(l[4:] if l.startswith("    ") else l for l in MID.split("\n")[1:]).rstrip()
for lk, loc in LOC.items():
    f1 = "static inline void adxsjd_pad(AdxsjdObj *sjd) {\n" + loc % "ck" + i1 + "}\n\n"
    f2 = "static inline void adxsjd_takeback(AdxsjdObj *sjd) {\n" + loc % "ck2" + i2 + "}\n\n"
    newfn = "void fn_803B67C0(AdxsjdObj *sjd) {\n    ADXB adxb;\n\n" + c1 + "\n        adxsjd_pad(sjd);\n    }\n" + MID + c2 + "\n        adxsjd_takeback(sjd);\n    }\n}\n"
    for dk, de in {"0": DE0, "1": DE1, "2": DE2}.items():
        REPL["inl" + lk + "_de" + dk] = [(FN, f1 + f2 + newfn), (DE0, de)]
MIDI = "    if (sjd->stat == 2) {\n        adxsjd_decode(sjd);\n    } else if (sjd->stat == 1) {\n        adxsjd_decode_prep(sjd);\n    }\n"
DECB = DEC.split("\n")
# DEC currently starts with the if (sjd->stat == 2) body lines; build it properly
_mid = MID.split("\n")
_body = [l[8:] if l.startswith("        ") else l for l in _mid[1:_mid.index("    } else if (sjd->stat == 1) {")]]
DECF = "static inline void adxsjd_decode(AdxsjdObj *sjd) {\n    ADXB adxb;\n\n" + "\n".join("    " + l if l else l for l in _body) + "\n}\n\n"
for lk, loc in LOC.items():
    f1 = "static inline void adxsjd_pad(AdxsjdObj *sjd) {\n" + loc % "ck" + i1 + "}\n\n"
    f2 = "static inline void adxsjd_takeback(AdxsjdObj *sjd) {\n" + loc % "ck2" + i2 + "}\n\n"
    for order in ["pdt", "dpt", "ptd"]:
        fs = {"p": f1, "d": DECF, "t": f2}
        pre = "".join(fs[c] for c in order)
        newfn = "void fn_803B67C0(AdxsjdObj *sjd) {\n" + c1 + "\n        adxsjd_pad(sjd);\n    }\n" + MIDI + c2 + "\n        adxsjd_takeback(sjd);\n    }\n}\n"
        for dk, de in {"0": DE0, "1": DE1}.items():
            REPL["dec" + lk + order + dk] = [(FN, pre + newfn), (DE0, de)]
