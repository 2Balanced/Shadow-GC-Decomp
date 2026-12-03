import re
src = open('src/CRI/mpv_vlctbl.c', newline='').read().replace('\r\n', '\n')
a = src.index("void fn_803DD014(void) {")
b = src.index("\n}\n", a) + 3
F = src[a:b]
pat = re.compile(r"        c = \((\d+) << 8\) \| \((-?i) & 0xFF\);\n        for \(j = 0; j < (\d+); j\+\+\) \{\n            \*p\+\+ = c;\n        \}\n")
FN = "void fn_803DD014(void) {"
INL = {
 "A": ("static inline s16 *MpvFill(s16 *p, s32 len, s32 v, s32 n) {\n    s16 c = (len << 8) | (v & 0xFF);\n    s32 j;\n    for (j = 0; j < n; j++) {\n        *p++ = c;\n    }\n    return p;\n}\n\n", "        p = MpvFill(p, %s, %s, %s);\n"),
 "B": ("static inline s16 *MpvFill(s16 *p, s32 len, s32 v, s32 n) {\n    s32 j;\n    for (j = 0; j < n; j++) {\n        *p++ = (len << 8) | (v & 0xFF);\n    }\n    return p;\n}\n\n", "        p = MpvFill(p, %s, %s, %s);\n"),
 "C": ("static inline void MpvFill(s16 **pp, s32 len, s32 v, s32 n) {\n    s16 c = (len << 8) | (v & 0xFF);\n    s32 j;\n    for (j = 0; j < n; j++) {\n        *(*pp)++ = c;\n    }\n}\n\n", "        MpvFill(&p, %s, %s, %s);\n"),
 "D": ("static inline s16 MpvEnt(s32 len, s32 v) {\n    return (len << 8) | (v & 0xFF);\n}\n\n", None),
 "E": ("static inline s16 *MpvFill(s16 *p, s16 c, s32 n) {\n    s32 j;\n    for (j = 0; j < n; j++) {\n        *p++ = c;\n    }\n    return p;\n}\n\n", "E"),
 "G": ("static inline s16 *MpvFill(s16 *p, s32 len, s16 v, s32 n) {\n    s16 c = (len << 8) | (v & 0xFF);\n    s32 j;\n    for (j = 0; j < n; j++) {\n        *p++ = c;\n    }\n    return p;\n}\n\n", "        p = MpvFill(p, %s, %s, %s);\n"),
}
REPL = {}
for k, (h, call) in INL.items():
    if call is None:
        nf = pat.sub(lambda m: "        c = MpvEnt(%s, %s);\n        for (j = 0; j < %s; j++) {\n            *p++ = c;\n        }\n" % m.groups(), F)
    elif call == "E":
        nf = pat.sub(lambda m: "        p = MpvFill(p, (%s << 8) | (%s & 0xFF), %s);\n" % m.groups(), F)
    else:
        nf = pat.sub(lambda m: call % m.groups(), F)
    assert nf != F
    REPL[k] = [(F, h + nf)]
SCORE = ["fn_803DD014"]
