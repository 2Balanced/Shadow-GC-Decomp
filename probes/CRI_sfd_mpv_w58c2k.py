SCORE = ["fn_803F5134"]
OLD = "    csize = mbh / 2 * (cpitch = (mbw / 2 + 31) / 32 * 32);\n"
REPL = {"base": []}
REPL["nocp"] = [(OLD, "    csize = mbh / 2 * ((mbw / 2 + 31) / 32 * 32);\n"), ("    s32 cpitch;\n", "")]
REPL["noyp"] = [("    ypitch = (mbw + 31) / 32 * 32;\n    ysize = mbh * ypitch;\n", "    ysize = mbh * ((mbw + 31) / 32 * 32);\n"), ("    s32 ypitch;\n", "")]
REPL["both"] = REPL["nocp"] + REPL["noyp"]
