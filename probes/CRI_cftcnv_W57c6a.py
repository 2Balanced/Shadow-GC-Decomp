# Wave 57 (C6): cftcnv. fn_80408740/fn_80408BB8/fn_80408F2C differ from retail only in the entry
# block's order (retail's hoisted float loads ahead of the Cb/Cr pointer addi). W57c6j (CRI/cft)
# fixed fn_80409E1C's preheader order by moving its loop into an expanded inline: here the Cb/Cr
# loop as an inline, the pointers its locals, its parameters, or the caller's.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
REPL = {"base": []}
LOOP = """    for (i = 0; i < 256; i++) {
        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
    }
"""
assert SRC.count(LOOP) == 2
HEADS = {}
for f in ("fn_80408740", "fn_80408BB8"):
    h = "void %s(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n    CftEnt *cb = tbl + 0x100;\n    CftEnt *cr = tbl + 0x200;\n    Sint32 i;\n    Float32 v;\n" % f
    assert h in SRC
    HEADS[f] = h
INL = {
 "I1": ("static inline void cft_cbcr(CftEnt *tbl) {\n    CftEnt *cb = tbl + 0x100;\n    CftEnt *cr = tbl + 0x200;\n    Sint32 i;\n" + LOOP + "}\n\n",
        "    cft_cbcr(tbl);\n", True),
 "I1b": ("static inline void cft_cbcr(CftEnt *tbl) {\n    CftEnt *cb, *cr;\n    Sint32 i;\n    cb = tbl + 0x100;\n    cr = tbl + 0x200;\n" + LOOP + "}\n\n",
        "    cft_cbcr(tbl);\n", True),
 "I2": ("static inline void cft_cbcr(CftEnt *cb, CftEnt *cr) {\n    Sint32 i;\n" + LOOP + "}\n\n",
        "    cft_cbcr(tbl + 0x100, tbl + 0x200);\n", True),
 "I3": ("static inline void cft_cbcr(CftEnt *cb, CftEnt *cr) {\n    Sint32 i;\n" + LOOP + "}\n\n",
        "    cft_cbcr(cb, cr);\n", False),
}
for k, (fn, call, drop) in INL.items():
    rep = []
    s = SRC
    for f, h in HEADS.items():
        nh = h.replace("    CftEnt *cb = tbl + 0x100;\n    CftEnt *cr = tbl + 0x200;\n", "") if drop else h
        a = s.index(h)
        e = s.index("\n}\n", a)
        body = s[a:e].replace(h, nh).replace(LOOP, call, 1)
        s = s[:a] + body + s[e:]
    a = s.index("/* The alpha table of the first luminance-key mode")
    s = s[:a] + fn + s[a:]
    REPL[k] = [(SRC, s)]
SCORE = ["fn_80408740", "fn_80408BB8", "fn_80408F2C"]
# I4/I5: the pointers set inside the loop of the inline (loop-invariant, hoisted after the loads?).
LOOPIN = LOOP.replace("    for (i = 0; i < 256; i++) {\n", "    for (i = 0; i < 256; i++) {\n        cb = tbl + 0x100;\n        cr = tbl + 0x200;\n")
for k, fn in {
    "I4": "static inline void cft_cbcr(CftEnt *tbl) {\n    CftEnt *cb, *cr;\n    Sint32 i;\n" + LOOPIN + "}\n\n",
    "I5": "static inline void cft_cbcr(CftEnt *tbl) {\n    Sint32 i;\n    CftEnt *cb, *cr;\n" + LOOPIN + "}\n\n",
    "I6": "static inline void cft_cbcr(CftEnt *tbl) {\n    CftEnt *cr, *cb;\n    Sint32 i;\n" + LOOPIN + "}\n\n",
}.items():
    s = SRC
    for f, h in HEADS.items():
        nh = h.replace("    CftEnt *cb = tbl + 0x100;\n    CftEnt *cr = tbl + 0x200;\n", "")
        a = s.index(h)
        e = s.index("\n}\n", a)
        body = s[a:e].replace(h, nh).replace(LOOP, "    cft_cbcr(tbl);\n", 1)
        s = s[:a] + body + s[e:]
    a = s.index("/* The alpha table of the first luminance-key mode")
    s = s[:a] + fn + s[a:]
    REPL[k] = [(SRC, s)]
