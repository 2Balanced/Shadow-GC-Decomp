"""cftcnv wave 59 (C5): fn_80408740's entry block: the Cb/Cr tables as Float32 * indexed
[(i << 2) + k] (CRI/cft fn_80409E1C's wave 58 form)."""
SCORE = ["fn_80408740"]
HEAD = """    CftEnt *cb = tbl + 0x100;
    CftEnt *cr = tbl + 0x200;
    Sint32 i, j, k, m;
"""
L = """        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
"""
def idx(s, a="cb", b="cr"):
    for k in "0123":
        s = s.replace("cb[i][%s]" % k, ("%s[(i << 2) + %s]" % (a, k)) if k != "0" else ("%s[i << 2]" % a))
        s = s.replace("cr[i][%s]" % k, ("%s[(i << 2) + %s]" % (b, k)) if k != "0" else ("%s[i << 2]" % b))
    return s
REPL = {"base": []}
F = "    Float32 *cb = (Float32 *)tbl + 0x400;\n    Float32 *cr = (Float32 *)tbl + 0x800;\n    Sint32 i, j, k, m;\n"
REPL["f1"] = [(HEAD, F), (L, idx(L))]
F2 = "    Float32 *cb = tbl[0x100];\n    Float32 *cr = tbl[0x200];\n    Sint32 i, j, k, m;\n"
REPL["f2"] = [(HEAD, F2), (L, idx(L))]
F3 = "    Float32 *t = (Float32 *)tbl;\n    Sint32 i, j, k, m;\n"
REPL["f3"] = [(HEAD, F3), (L, idx(L, "t[0x400 + ", "t[0x800 + ").replace("t[0x400 + [", "t[0x400 + ").replace("t[0x400 + (", "t[0x400 + ("))]
