import itertools
SCORE = ["fn_80403A68"]
NL = chr(10)
P2 = "        mwsfsfx_SetPlane(&cnv->f14, pl[1], pl[4], f10 / 2);" + NL
P3 = "        mwsfsfx_SetPlane(&cnv->f24, pl[2], pl[5], f10 / 2);" + NL
INL = "static inline void mwsfsfx_SetPlane(Sint32 *pl, Sint32 addr, Sint32 pitch, Sint32 height) {"
FN = "/* Fills the SFX conversion information from a frame. */" + NL
END = "    fn_803CFB1C(ply->sfx, ply->f050);" + NL + "}" + NL
PG = [(FN, FN + "#pragma opt_propagation off" + NL), (END, END + "#pragma opt_propagation reset" + NL)]
ARGS2 = {"addr": "pl[1]", "pitch": "pl[4]", "height": "f10 / 2"}
ARGS3 = {"addr": "pl[2]", "pitch": "pl[5]", "height": "f10 / 2"}
REPL = {}
for perm in itertools.permutations(["addr", "pitch", "height"]):
    nm = "".join(p[0] for p in perm)
    R = ("static inline void mwsfsfx_SetPlaneR(Sint32 *pl, %s) {" % ", ".join("Sint32 " + p for p in perm) + NL +
         "    pl[0] = addr;" + NL + "    pl[1] = pitch;" + NL + "    pl[2] = height;" + NL + "}" + NL + NL)
    REPL[nm] = PG + [(INL, R + INL), (P2, "        mwsfsfx_SetPlaneR(&cnv->f14, %s);" % ", ".join(ARGS2[p] for p in perm) + NL)]
    REPL[nm + "3"] = PG + [(INL, R + INL), (P2, "        mwsfsfx_SetPlaneR(&cnv->f14, %s);" % ", ".join(ARGS2[p] for p in perm) + NL),
                           (P3, "        mwsfsfx_SetPlaneR(&cnv->f24, %s);" % ", ".join(ARGS3[p] for p in perm) + NL)]
