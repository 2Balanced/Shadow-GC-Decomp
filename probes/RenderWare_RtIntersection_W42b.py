# Wave 42: RtIntersection fn_8047BDD0 (box-triangle): the outcodes' common bits.
OLD = """    if (code0 & code1 & code2) {
        return 0;
    }
    R5EDGEBOXTEST(v0, v1, code0, code1)"""
V = {
    "base": OLD,
    "both_var": """    both = code0 & code1;
    if (both & code2) {
        return 0;
    }
    R5EDGEBOXTEST(v0, v1, code0, code1)""",
    "paren": """    if ((code0 & code1) & code2) {
        return 0;
    }
    R5EDGEBOXTEST(v0, v1, code0, code1)""",
    "ne0": """    if ((code0 & code1 & code2) != 0) {
        return 0;
    }
    R5EDGEBOXTEST(v0, v1, code0, code1)""",
    "rev": """    if (code2 & (code0 & code1)) {
        return 0;
    }
    R5EDGEBOXTEST(v0, v1, code0, code1)""",
}
REPL = {}
for k, v in V.items():
    rep = [(OLD, v)]
    if "both" in v:
        rep.append(("    s32 code2;\n", "    s32 code2;\n    s32 both;\n"))
    REPL[k] = rep
    # the edge test written with the negation
    REPL[k + "_not"] = rep + [("    if (((codeP) & (codeQ)) == 0) {", "    if (!((codeP) & (codeQ))) {     ")]
SCORE = ["fn_8047BDD0"]
