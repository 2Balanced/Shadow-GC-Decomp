NL = chr(10)
src = open("build/t/v1.c").read()
FL = """    f = (Float32)(b * a * 1000) + 0.5f;
    t = (Sint32)f;
    if ((Float32)t > f) {
        t--;
    }
"""
assert FL in src
FLOOR = """static inline Sint32 mwsfcre_Floor(Float32 f) {
    Sint32 t = (Sint32)f;
    if ((Float32)t > f) {
        t--;
    }
    return t;
}

"""
ANCH = "MwPly *mwPlyCreateSofdec(MwsfdCrePrm *cprm) {"
V = {
 "f1": [(ANCH, FLOOR + ANCH), (FL, "    t = mwsfcre_Floor((Float32)(b * a * 1000) + 0.5f);" + NL)],
 "f2": [(ANCH, FLOOR + ANCH), (FL, "    f = (Float32)(b * a * 1000) + 0.5f;" + NL + "    t = mwsfcre_Floor(f);" + NL)],
 "f3": [(FL, "    f = (Float32)(a * b * 1000) + 0.5f;" + NL + "    t = (Sint32)f;" + NL + "    if ((Float32)t > f) {" + NL + "        t--;" + NL + "    }" + NL)],
 "f4": [(FL, "    f = 0.5f + (Float32)(b * a * 1000);" + NL + "    t = (Sint32)f;" + NL + "    if ((Float32)t > f) {" + NL + "        t--;" + NL + "    }" + NL)],
 "f5": [(FL, "    f = (Float32)(b * a * 1000) + 0.5f;" + NL + "    t = (Sint32)f;" + NL + "    if ((Float32)t > f) {" + NL + "        t = t - 1;" + NL + "    }" + NL)],
}
REPL = V
SCORE = ["mwPlyCreateSofdec"]
