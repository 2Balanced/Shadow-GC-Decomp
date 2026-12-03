SCORE = ["fn_803F4584"]
A = """        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
"""
B = """        pl->p[1].x0e = ypitch;
        pl->p[1].x0c = cpitch;
"""
V = {
    "s16": ("(s16)",),
    "u16": ("(u16)",),
    "s32": ("(s32)",),
}
REPL = {}
for k, (c,) in V.items():
    REPL[k] = [(A, A.replace("= ypitch", "= " + c + "ypitch").replace("= cpitch", "= " + c + "cpitch")), (B, B.replace("= ypitch", "= " + c + "ypitch").replace("= cpitch", "= " + c + "cpitch"))]
REPL["once"] = [("s32 fn_803F4584(SfdMpvHn *hn, SfdMpvPic *pic, SfdMpvPlanes *pl, SfdMpvFrm **out) {\n", "#pragma scheduling once\ns32 fn_803F4584(SfdMpvHn *hn, SfdMpvPic *pic, SfdMpvPlanes *pl, SfdMpvFrm **out) {\n"), ("    hn->x97C = 0;\n    return 0;\n}\n", "    hn->x97C = 0;\n    return 0;\n}\n#pragma scheduling reset\n")]
REPL["decl16"] = [("    s32 cpitch;\n    s32 ypitch;\n", "    s16 cpitch;\n    s16 ypitch;\n")]
