"""Wave 43 (w5): fn_804A5F48: the aligned size sums, one form per line."""
import itertools
SCORE = ["fn_804A5F48"]
OLD = """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size = RWALIGN4(size + numTevStages * sizeof(GcnMatTevStage));
    size = RWALIGN4(size + numIndStages * sizeof(GcnMatIndStage));
    size = RWALIGN4(size + numC * sizeof(GcnMatElementC));
    size = RWALIGN4(size + numE * sizeof(GcnMatElementE));
"""
TERMS = ["numTevStages * sizeof(GcnMatTevStage)", "numIndStages * sizeof(GcnMatIndStage)",
         "numC * sizeof(GcnMatElementC)", "numE * sizeof(GcnMatElementE)"]
def line(form, t):
    if form == "A": return "    size = RWALIGN4(size + %s);\n" % t
    if form == "T": return "    s = size + %s;\n    size = RWALIGN4(s);\n" % t
    if form == "P": return "    size += %s;\n    size = RWALIGN4(size);\n" % t
    if form == "O": return "    size = RWALIGN4(%s + size);\n" % t
    if form == "S": return "    s = size + %s;\n    s = RWALIGN4(s);\n    size = s;\n" % t
REPL = {}
for forms in itertools.product("ATPOS", repeat=4):
    body = "    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));\n"
    body += "".join(line(f, t) for f, t in zip(forms, TERMS))
    REPL["".join(forms)] = [(OLD, body), ("    u32 size;\n    GcnMatInstance *instance;\n", "    u32 size;\n    u32 s;\n    GcnMatInstance *instance;\n")]
