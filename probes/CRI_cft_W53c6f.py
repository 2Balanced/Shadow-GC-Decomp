_s = open("src/CRI/cft.c", "rb").read().decode().replace("\r\n", "\n")
_h = "void fn_8040A044(CftFrm *frm, CftSrc *src, Uint8 **mode) {\n"
_a = _s.index(_h); _e = _s.index("\n}\n", _a) + 3
_F = _s[_a:_e]
T = "    if (m == NULL) {\n        fn_8040A30C(&dst, &arg);\n    } else {\n        fn_8040A0E0(&dst, &arg, m);\n    }\n"
DS = "    dst.f00 = frm->f04;\n    dst.f04 = frm->f14;\n    dst.f08 = frm->f24;\n    dst.f0C = frm->f10;\n    dst.f10 = frm->f20;\n    dst.f14 = frm->f30;\n"
AS = "    arg.f00 = src->f04;\n    arg.f04 = src->f08;\n    arg.f08 = src->f0C;\n    arg.f0C = src->f10;\n"
LOADS = "    a0 = frm->f04;\n    a1 = frm->f14;\n    a2 = frm->f24;\n    a3 = frm->f10;\n    a4 = frm->f20;\n    a5 = frm->f30;\n    b0 = src->f04;\n    b1 = src->f08;\n    b2 = src->f0C;\n    b3 = src->f10;\n"
STS = "    dst.f00 = a0;\n    dst.f04 = a1;\n    dst.f08 = a2;\n    dst.f0C = a3;\n    dst.f10 = a4;\n    dst.f14 = a5;\n    arg.f00 = b0;\n    arg.f04 = b1;\n    arg.f08 = b2;\n    arg.f0C = b3;\n"
DL = "    void *b3, *b2, *b1, *b0, *a5, *a4, *a3, *a2, *a1, *a0;\n"
DL2 = "    void *a0, *a1, *a2, *a3, *a4, *a5, *b0, *b1, *b2, *b3;\n"
V = {}
V["d1"] = "    CftArg arg;\n    CftDst dst;\n    Uint8 *m = *mode;\n" + DS + AS + T
V["d2"] = "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DS + AS + "    m = *mode;\n" + T
V["d3"] = "    Uint8 *m = *mode;\n    CftArg arg;\n    CftDst dst;\n" + DS + AS + T
V["d4"] = "    CftArg arg;\n    CftDst dst;\n" + DS + AS + T.replace("m == NULL", "*mode == NULL").replace(", m)", ", *mode)")
for nm, pre in [("A", "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DL), ("B", "    CftArg arg;\n    CftDst dst;\n" + DL + "    Uint8 *m;\n"),
                ("C", "    Uint8 *m;\n    CftArg arg;\n    CftDst dst;\n" + DL), ("D", "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DL2),
                ("E", "    CftArg arg;\n    CftDst dst;\n" + DL2 + "    Uint8 *m;\n"), ("F", "    Uint8 *m;\n    CftArg arg;\n    CftDst dst;\n" + DL2)]:
    V[nm + "top"] = pre + "    m = *mode;\n" + LOADS + STS + T
    V[nm + "mid"] = pre + LOADS + "    m = *mode;\n" + STS + T
    V[nm + "end"] = pre + LOADS + STS + "    m = *mode;\n" + T
REPL = {k: [(_F, _h + v + "}\n")] for k, v in V.items()}
SCORE = ["fn_8040A044"]
import itertools
V = {}
L = LOADS.split("\n")[:-1]
alt = [L[1], L[0]] + L[2:]
LOADS2 = "\n".join(alt) + "\n"
for nm, pre in [("A", "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DL), ("D", "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DL2)]:
    V[nm + "sw"] = pre + "    m = *mode;\n" + LOADS2 + STS + T
    V[nm + "cast"] = pre + "    m = *mode;\n" + LOADS.replace("frm->f04", "((CftFrm *)frm)->f04") + STS + T
    V[nm + "init"] = pre.replace("*a0;", "*a0 = frm->f04;").replace("*a0, ", "*a0 = frm->f04, ") + "    m = *mode;\n" + LOADS.replace("    a0 = frm->f04;\n", "") + STS + T
REPL = {k: [(_F, _h + v + "}\n")] for k, v in V.items()}
REPL = {}
for p in ["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction", "peephole", "scheduling"]:
    REPL["pr_" + p] = [(_F, "#pragma %s off\n" % p + _F + "#pragma %s reset\n" % p)]
REPL["pr_pa"] = [(_F, "#pragma opt_pointer_analysis on\n" + _F + "#pragma opt_pointer_analysis reset\n")]
REPL = {}
P = "#pragma opt_propagation off\n"
PR = "#pragma opt_propagation reset\n"
for nm, sig in [("c1", "void fn_8040A044(const CftFrm *frm, const CftSrc *src, Uint8 **mode) {\n"),
                ("c2", "void fn_8040A044(const CftFrm *frm, const CftSrc *src, Uint8 *const *mode) {\n"),
                ("c3", "void fn_8040A044(CftFrm *frm, CftSrc *src, Uint8 *const *mode) {\n"),
                ("c4", "void fn_8040A044(const CftFrm *frm, CftSrc *src, Uint8 **mode) {\n"),
                ("c5", "void fn_8040A044(CftFrm *frm, const CftSrc *src, Uint8 **mode) {\n")]:
    REPL[nm] = [(_F, P + _F.replace(_h, sig) + PR)]
    REPL[nm + "np"] = [(_F, _F.replace(_h, sig))]
