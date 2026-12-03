"""Wave 50 (S1): fn_80403A68's second plane: retail loads the address before the pitch (the third
plane pitch first). schedtrace: both loads wait on the store chain, equal height, so the input
order (the inline's arguments right to left) decides."""
SCORE = ["fn_80403A68"]
NL = chr(10)
P2 = "        mwsfsfx_SetPlane(&cnv->f14, pl[1], pl[4], f10 / 2);" + NL
INL = "static inline void mwsfsfx_SetPlane(Sint32 *pl, Sint32 addr, Sint32 pitch, Sint32 height) {"
R = ("static inline void mwsfsfx_SetPlaneR(Sint32 *pl, Sint32 height, Sint32 pitch, Sint32 addr) {" + NL +
     "    pl[0] = addr;" + NL + "    pl[1] = pitch;" + NL + "    pl[2] = height;" + NL + "}" + NL + NL)
R2 = ("static inline void mwsfsfx_SetPlaneR(Sint32 *pl, Sint32 pitch, Sint32 height, Sint32 addr) {" + NL +
     "    pl[0] = addr;" + NL + "    pl[1] = pitch;" + NL + "    pl[2] = height;" + NL + "}" + NL + NL)
REPL = {
 "m2": [(INL, R + INL), (P2, "        mwsfsfx_SetPlaneR(&cnv->f14, f10 / 2, pl[4], pl[1]);" + NL)],
 "m2b": [(INL, R2 + INL), (P2, "        mwsfsfx_SetPlaneR(&cnv->f14, pl[4], f10 / 2, pl[1]);" + NL)],
 "wo": [(P2, "        cnv->f14 = pl[1];" + NL + "        cnv->f18 = pl[4];" + NL + "        cnv->f1C = f10 / 2;" + NL)],
 "wo2": [(P2, "        {" + NL + "            Sint32 a = pl[1];" + NL + "            Sint32 p = pl[4];" + NL + "            mwsfsfx_SetPlane(&cnv->f14, a, p, f10 / 2);" + NL + "        }" + NL)],
}
# round 2: a folded no-op leaving a dead instruction in the plane block, so it is scheduled again
# after allocation (CRI/mpv_coef's lever)
P23 = P2 + "        mwsfsfx_SetPlane(&cnv->f24, pl[2], pl[5], f10 / 2);" + NL
def halves(e2, e3):
    return [(P23, "        mwsfsfx_SetPlane(&cnv->f14, pl[1], pl[4], %s);" % e2 + NL + "        mwsfsfx_SetPlane(&cnv->f24, pl[2], pl[5], %s);" % e3 + NL)]
EX = "(f10 + (Sint32)((Uint32)f10 >> 31)) >> 1"
MK = "(f10 + (Sint32)((Uint32)(f10 & 0x80000000) >> 31)) >> 1"
REPL["h_ex"] = halves(EX, EX)
REPL["h_mk"] = halves(MK, MK)
REPL["h_mk2"] = halves(MK, "f10 / 2")
REPL["h_mk3"] = halves("f10 / 2", MK)
REPL["p_mk"] = [(P2, "        mwsfsfx_SetPlane(&cnv->f14, pl[1], (pl[4] & 0x7FFFFFFF) | (pl[4] & 0x80000000), f10 / 2);" + NL)]
REPL["a_mk"] = [(P2, "        mwsfsfx_SetPlane(&cnv->f14, (Sint32)(((Uint32)pl[1] << 1 & 0xFFFFFFFE) >> 1 | ((Uint32)pl[1] & 0x80000000)), pl[4], f10 / 2);" + NL)]
