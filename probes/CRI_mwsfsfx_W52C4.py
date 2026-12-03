SCORE = ["fn_80403A68"]
P2 = "        mwsfsfx_SetPlane(&cnv->f14, pl[1], pl[4], f10 / 2);\n"
P3 = "        mwsfsfx_SetPlane(&cnv->f24, pl[2], pl[5], f10 / 2);\n"
ANCH = "/* Fills the SFX conversion information from a frame. */\n"
INL_P = ANCH.replace("/*", "static inline void mwsfsfx_SetPlaneP(Sint32 *d, const Sint32 *a, const Sint32 *p, Sint32 h) {\n    d[0] = *a;\n    d[1] = *p;\n    d[2] = h;\n}\n\n/*", 1)
INL_I = ANCH.replace("/*", "static inline void mwsfsfx_SetPlaneI(Sint32 *d, const Sint32 *s, Sint32 h) {\n    d[0] = s[0];\n    d[1] = s[3];\n    d[2] = h;\n}\n\n/*", 1)
REPL = {}
REPL["base"] = []
REPL["p2"] = [(ANCH, INL_P), (P2, "        mwsfsfx_SetPlaneP(&cnv->f14, &pl[1], &pl[4], f10 / 2);\n")]
REPL["p23"] = [(ANCH, INL_P), (P2, "        mwsfsfx_SetPlaneP(&cnv->f14, &pl[1], &pl[4], f10 / 2);\n"), (P3, "        mwsfsfx_SetPlaneP(&cnv->f24, &pl[2], &pl[5], f10 / 2);\n")]
REPL["i2"] = [(ANCH, INL_I), (P2, "        mwsfsfx_SetPlaneI(&cnv->f14, &pl[1], f10 / 2);\n")]
REPL["i23"] = [(ANCH, INL_I), (P2, "        mwsfsfx_SetPlaneI(&cnv->f14, &pl[1], f10 / 2);\n"), (P3, "        mwsfsfx_SetPlaneI(&cnv->f24, &pl[2], f10 / 2);\n")]
REPL["cq"] = [(P2, "        mwsfsfx_SetPlane(&cnv->f14, cq[1], cq[4], f10 / 2);\n"), ("    Sint32 pl[6];\n", "    Sint32 pl[6];\n    const Sint32 *cq = pl;\n")]
REPL["cq23"] = [(P2, "        mwsfsfx_SetPlane(&cnv->f14, cq[1], cq[4], f10 / 2);\n"), (P3, "        mwsfsfx_SetPlane(&cnv->f24, cq[2], cq[5], f10 / 2);\n"), ("    Sint32 pl[6];\n", "    Sint32 pl[6];\n    const Sint32 *cq = pl;\n")]
def W(body, name):
    return ANCH.replace("/*", "static inline void %s(Sint32 *d, Sint32 addr, Sint32 pitch, Sint32 h) {\n%s    d[0] = addr;\n    d[1] = pitch;\n    d[2] = h;\n}\n\n/*" % (name, body), 1)
for nm, body in [("wa", "    addr = (Sint32)addr;\n"), ("wp", "    pitch = (Sint32)pitch;\n"), ("wap", "    addr = (Sint32)addr;\n    pitch = (Sint32)pitch;\n"),
                 ("wpa", "    pitch = (Sint32)pitch;\n    addr = (Sint32)addr;\n"), ("wh", "    h = (Sint32)h;\n"), ("wd", "    d = (Sint32 *)d;\n")]:
    REPL[nm + "2"] = [(ANCH, W(body, "mwsfsfx_SetPlaneW")), (P2, P2.replace("SetPlane(", "SetPlaneW("))]
    REPL[nm + "23"] = [(ANCH, W(body, "mwsfsfx_SetPlaneW")), (P2, P2.replace("SetPlane(", "SetPlaneW(")), (P3, P3.replace("SetPlane(", "SetPlaneW("))]
P23 = P2 + P3
LOOP = "        for (i = 1; i < 3; i++) {\n            mwsfsfx_SetPlane(&cnv->f04 + i * 4, pl[i], pl[i + 3], f10 / 2);\n        }\n"
DI = ("    Sint32 a;\n    switch", "    Sint32 a;\n    Sint32 i;\n    switch")
REPL["loop"] = [(P23, LOOP), DI]
REPL["loop2"] = [(P23, LOOP.replace("f10 / 2", "half")), ("        pitch = pl[3];\n", "        pitch = pl[3];\n        half = f10 / 2;\n"), DI]
REPL["loopu"] = [(P23, "#pragma opt_unroll_loops on\n" + LOOP), DI]
REPL["loop3"] = [(P23, "        i = 1;\n        do {\n            mwsfsfx_SetPlane(&cnv->f04 + i * 4, pl[i], pl[i + 3], f10 / 2);\n        } while (++i < 3);\n"), DI]
