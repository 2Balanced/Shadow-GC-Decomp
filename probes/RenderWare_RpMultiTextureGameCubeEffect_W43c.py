"""Wave 43 (w5): fn_804A5F48: parameter types (the copies' order)."""
import itertools
SCORE = ["fn_804A5F48"]
DECL = """GcnMatInstance *fn_804A5F48(u32 numTevStages, u32 numTexGens, u32 numC, u32 numIndStages,
                            u32 numE);
"""
DEF = """GcnMatInstance *fn_804A5F48(u32 numTevStages, u32 numTexGens, u32 numC, u32 numIndStages,
                            u32 numE) {
"""
NAMES = ["numTevStages", "numTexGens", "numC", "numIndStages", "numE"]
TY = {"L": "u32", "U": "unsigned int", "I": "int"}
REPL = {}
for combo in itertools.product("LU", repeat=5):
    if combo == tuple("LLLLL"):
        continue
    params = ", ".join("%s %s" % (TY[c], n) for c, n in zip(combo, NAMES))
    REPL["".join(combo)] = [(DECL, "GcnMatInstance *fn_804A5F48(%s);\n" % params), (DEF, "GcnMatInstance *fn_804A5F48(%s) {\n" % params)]
REPL["IIIII"] = [(DECL, "GcnMatInstance *fn_804A5F48(%s);\n" % ", ".join("int " + n for n in NAMES)), (DEF, "GcnMatInstance *fn_804A5F48(%s) {\n" % ", ".join("int " + n for n in NAMES))]
