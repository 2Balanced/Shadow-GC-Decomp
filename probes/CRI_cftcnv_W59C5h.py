"""cftcnv wave 59 (C5): fn_80408740's entry: the table parameter's type and copies of it."""
SCORE = ["fn_80408740"]
FN = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n"
HEAD = """    CftEnt *cb = tbl + 0x100;
    CftEnt *cr = tbl + 0x200;
"""
PROTO = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2);\n"
REPL = {"base": []}
def sig(t):
    return [(FN, "void fn_80408740(%s, Uint8 a0, Uint8 a1, Uint8 a2) {\n" % t), (PROTO, "void fn_80408740(%s, Uint8 a0, Uint8 a1, Uint8 a2);\n" % t)]
REPL["void"] = sig("void *p") + [(HEAD, "    CftEnt *tbl = p;\n" + HEAD)]
REPL["voidb"] = sig("void *p") + [(HEAD, "    CftEnt *cb = (CftEnt *)p + 0x100;\n    CftEnt *cr = (CftEnt *)p + 0x200;\n    CftEnt *tbl = p;\n")]
REPL["copy2"] = [(HEAD, "    CftEnt *t = tbl;\n    CftEnt *cb = t + 0x100;\n    CftEnt *cr = t + 0x200;\n")]
REPL["copy3"] = [(HEAD, "    CftEnt *cb = tbl;\n    CftEnt *cr = tbl;\n"), ("    i = 0;\n    while (i < 256) {\n", "    cb += 0x100;\n    cr += 0x200;\n    i = 0;\n    while (i < 256) {\n")]
REPL["copy4"] = [(HEAD, "    CftEnt *cb = tbl;\n    CftEnt *cr;\n"), ("    i = 0;\n    while (i < 256) {\n", "    cb += 0x100;\n    cr = cb + 0x100;\n    i = 0;\n    while (i < 256) {\n")]
REPL["copy5"] = [(HEAD, "    CftEnt *cb;\n    CftEnt *cr;\n"), ("    i = 0;\n    while (i < 256) {\n", "    cb = tbl + 0x100;\n    cr = cb + 0x100;\n    i = 0;\n    while (i < 256) {\n")]
