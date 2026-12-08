SCORE = ["fn_803F5134"]
OLD = """    ypitch = (mbw + 31) / 32 * 32;
    ysize = mbh * ypitch;
    cpitch = (mbw / 2 + 31) / 32 * 32;
    csize = mbh / 2 * cpitch;
    pw = (w->prm.x08 + 15) / 16 * 16;
    ph = (w->prm.x0c + 15) / 16 * 16;
    psize = ph * ((pw + 31) / 32 * 32) + ph / 2 * ((pw / 2 + 31) / 32 * 32) * 2 + 0x20;
    fsize = ysize + csize * 2 + 0x20;
"""
FS = "    fsize = mbh * ((mbw + 31) / 32 * 32) + mbh / 2 * ((mbw / 2 + 31) / 32 * 32) * 2 + 0x20;\n"
PW = "    pw = (w->prm.x08 + 15) / 16 * 16;\n    ph = (w->prm.x0c + 15) / 16 * 16;\n"
PS = "    psize = ph * ((pw + 31) / 32 * 32) + ph / 2 * ((pw / 2 + 31) / 32 * 32) * 2 + 0x20;\n"
VARS = "    ypitch = (mbw + 31) / 32 * 32;\n    cpitch = (mbw / 2 + 31) / 32 * 32;\n    ysize = mbh * ypitch;\n    csize = mbh / 2 * cpitch;\n"
VARS2 = "    ypitch = (mbw + 31) / 32 * 32;\n    ysize = mbh * ypitch;\n    cpitch = (mbw / 2 + 31) / 32 * 32;\n    csize = mbh / 2 * cpitch;\n"
REPL = {"base": []}
REPL["a1"] = [(OLD, FS + PW + PS + VARS)]
REPL["a2"] = [(OLD, FS + VARS + PW + PS)]
REPL["a3"] = [(OLD, PW + PS + FS + VARS)]
REPL["a4"] = [(OLD, FS + PW + PS + VARS2)]
REPL["a5"] = [(OLD, FS + VARS2 + PW + PS)]
REPL["c1"] = [(OLD, "    ypitch = (mbw + 31) / 32 * 32;\n    ysize = mbh * ypitch;\n    csize = mbh / 2 * (cpitch = (mbw / 2 + 31) / 32 * 32);\n" + PW + PS + "    fsize = ysize + csize * 2 + 0x20;\n")]
