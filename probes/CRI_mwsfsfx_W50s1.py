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
