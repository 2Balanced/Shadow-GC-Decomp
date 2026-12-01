SYMBOLS = {}
BODIES = {}
SCORE = ["fn_80408740"]
_s = open("src/CRI/cftcnv.c", "rb").read().decode().replace("\r\n", "\n")
_h = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n"
_a = _s.index(_h); _e = _s.index("\n}\n", _a) + 3
_F = _s[_a:_e]
D0 = "    CftEnt *cb = tbl + 0x100;\n    CftEnt *cr = tbl + 0x200;\n    Sint32 i;\n    Float32 v;\n"
REPL = {}
def R(name, new):
    REPL[name] = [(_F, _F.replace(D0, new, 1))]
R("stmt", "    CftEnt *cb;\n    CftEnt *cr;\n    Sint32 i;\n    Float32 v;\n    cb = tbl + 0x100;\n    cr = tbl + 0x200;\n")
R("stmt_i", "    CftEnt *cb;\n    CftEnt *cr;\n    Sint32 i;\n    Float32 v;\n    i = 0;\n    cb = tbl + 0x100;\n    cr = tbl + 0x200;\n")
R("forinit", "    CftEnt *cb;\n    CftEnt *cr;\n    Sint32 i;\n    Float32 v;\n")
REPL["forinit"] = [(_F, _F.replace(D0, "    CftEnt *cb;\n    CftEnt *cr;\n    Sint32 i;\n    Float32 v;\n", 1).replace("    for (i = 0; i < 256; i++) {\n        cb[i]", "    for (i = 0, cb = tbl + 0x100, cr = tbl + 0x200; i < 256; i++) {\n        cb[i]", 1))]
R("idx", "    CftEnt *cb = &tbl[0x100];\n    CftEnt *cr = &tbl[0x200];\n    Sint32 i;\n    Float32 v;\n")
R("cr_first", "    CftEnt *cr = tbl + 0x200;\n    CftEnt *cb = tbl + 0x100;\n    Sint32 i;\n    Float32 v;\n")
R("i_first", "    Sint32 i;\n    Float32 v;\n    CftEnt *cb = tbl + 0x100;\n    CftEnt *cr = tbl + 0x200;\n")
REPL = {}
G = _F.replace(D0, "    Sint32 i;\n    Float32 v;\n", 1)
REPL["paren"] = [(_F, G.replace("        cb[i][", "        (tbl + 0x100)[i][").replace("        cr[i][", "        (tbl + 0x200)[i][") )]
REPL["ipl"] = [(_F, G.replace("        cb[i][", "        tbl[i + 0x100][").replace("        cr[i][", "        tbl[i + 0x200][") )]
REPL["t2d"] = [(_F, _F.replace(D0, "    CftEnt (*t)[256] = (CftEnt (*)[256])tbl;\n    Sint32 i;\n    Float32 v;\n", 1).replace("        cb[i][", "        t[1][i][").replace("        cr[i][", "        t[2][i][") )]
REPL["t2d_b"] = [(_F, _F.replace(D0, "    Sint32 i;\n    Float32 v;\n    CftEnt (*t)[256] = (CftEnt (*)[256])tbl;\n", 1).replace("        cb[i][", "        t[1][i][").replace("        cr[i][", "        t[2][i][") )]
REPL = {}
TD = "typedef struct CftTbl { CftEnt y[256]; CftEnt cb[256]; CftEnt cr[256]; } CftTbl;\n"
REPL["st"] = [("static CftCoef cft_coef;\n", TD + "static CftCoef cft_coef;\n"), (_F, _F.replace(D0, "    CftTbl *t = (CftTbl *)tbl;\n    Sint32 i;\n    Float32 v;\n", 1).replace("        cb[i][", "        t->cb[i][").replace("        cr[i][", "        t->cr[i][") )]
REPL["st2"] = [("static CftCoef cft_coef;\n", TD + "static CftCoef cft_coef;\n"), (_F, _F.replace(D0, "    Sint32 i;\n    Float32 v;\n", 1).replace("        cb[i][", "        ((CftTbl *)tbl)->cb[i][").replace("        cr[i][", "        ((CftTbl *)tbl)->cr[i][") )]
REPL = {}
def P(name, prag, F2):
    pre = "".join("#pragma %s\n" % p for p in prag); post = "".join("#pragma %s reset\n" % p.split()[0] for p in prag)
    REPL[name] = [(_F, pre + F2 + post)]
for pr in ["opt_propagation off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off"]:
    P("cur_" + pr.split()[0][4:], [pr], _F)
REPL = {}
P("prop", ["opt_propagation off"], _F)
