SYMBOLS = {}
BODIES = {}
SCORE = ["fn_8040A044"]
_s = open("src/CRI/cft.c", "rb").read().decode().replace("\r\n", "\n")
_h = "void fn_8040A044(CftFrm *frm, CftSrc *src, Uint8 **mode) {\n"
_a = _s.index(_h); _e = _s.index("\n}\n", _a) + 3
_F = _s[_a:_e]
REPL = {}
REPL["reg"] = [(_F, _F.replace("    Uint8 *m;\n", "    register Uint8 *m;\n"))]
REPL["mfirst"] = [(_F, _F.replace("    Uint8 *m;\n", "").replace("    CftArg arg;\n", "    Uint8 *m;\n    CftArg arg;\n"))]
REPL["mlast"] = [(_F, _F.replace("    Uint8 *m;\n", "").replace("    void *b3, *b2, *b1, *b0, *a5, *a4, *a3, *a2, *a1, *a0;\n", "    void *b3, *b2, *b1, *b0, *a5, *a4, *a3, *a2, *a1, *a0;\n    Uint8 *m;\n"))]
REPL["swapst"] = [(_F, _F.replace("    CftArg arg;\n    CftDst dst;\n", "    CftDst dst;\n    CftArg arg;\n"))]
REPL["both"] = [(_F, _F.replace("fn_8040A30C(&dst, &arg);", "fn_8040A30C(&dst, &arg, m);"))]
