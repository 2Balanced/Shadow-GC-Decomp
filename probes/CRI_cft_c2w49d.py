SYMBOLS = {"fn_8040A044": "void fn_8040A044(CftFrm *frm, CftSrc *src, Uint8 **mode) {"}
import subprocess
src = open("build/t/a044.txt").read().replace("\r\n", "\n")
body = src[src.index("{\n") + 2: src.rindex("}")]
V = {"cur": body}
V["nodecl"] = body.replace("    Uint8 *m;\n", "").replace("    m = *mode;\n", "    Uint8 *m = *mode;\n" , 1)
V["direct"] = body.replace("    Uint8 *m;\n", "").replace("    m = *mode;\n", "").replace("m == NULL", "*mode == NULL").replace(", m)", ", *mode)")
V["late"] = body.replace("    m = *mode;\n", "").replace("    if (m == NULL)", "    m = *mode;\n    if (m == NULL)")
BODIES = {"fn_8040A044": V}
V["nopass"] = body.replace(", m)", ")")
V["nopass_dir"] = body.replace(", m)", ", (Uint8 *)0)")
V = {}
B0 = body
V["p0"] = B0.replace("fn_8040A0E0(&dst, &arg)", "fn_8040A0E0(&dst, &arg, m)")
V["p1"] = B0.replace("fn_8040A30C(&dst, &arg)", "fn_8040A30C(&dst, &arg, m)")
V["p2"] = B0.replace("(&dst, &arg)", "(&dst, &arg, m)")
V["p3"] = B0.replace("(&dst, &arg)", "(&dst, &arg, mode)")
V["p4"] = B0.replace("(&dst, &arg)", "(&dst, &arg, *mode)")
SYMBOLS = {"fn_8040A044": "void fn_8040A044(CftFrm *frm, CftSrc *src, Uint8 **mode) {"}
BODIES = {"fn_8040A044": V}
V["p5"] = B0.replace("(&dst, &arg)", "(&dst, &arg, 0)")
V = {}
V["noloc"] = B0.replace("    Uint8 *m;\n", "").replace("    m = *mode;\n", "").replace("    if (m == NULL)", "    if (*mode == NULL)").replace("(&dst, &arg)", "(&dst, &arg, *mode)")
V["top"] = B0.replace("    Uint8 *m;\n", "").replace("    m = *mode;\n", "").replace("    CftArg arg;\n", "    Uint8 *m = *mode;\n    CftArg arg;\n").replace("(&dst, &arg)", "(&dst, &arg, m)")
V["mtop2"] = B0.replace("    Uint8 *m;\n", "").replace("    m = *mode;\n", "").replace("    CftArg arg;\n", "    Uint8 *m;\n    CftArg arg;\n").replace("    a0 = frm->f04;\n", "    m = *mode;\n    a0 = frm->f04;\n").replace("(&dst, &arg)", "(&dst, &arg, m)")
BODIES = {"fn_8040A044": V}
V = {}
T = "    if (m == NULL) {\n        fn_8040A30C(&dst, &arg, m);\n    } else {\n        fn_8040A0E0(&dst, &arg, m);\n    }\n"
DS = "    dst.f00 = frm->f04;\n    dst.f04 = frm->f14;\n    dst.f08 = frm->f24;\n    dst.f0C = frm->f10;\n    dst.f10 = frm->f20;\n    dst.f14 = frm->f30;\n"
AS = "    arg.f00 = src->f04;\n    arg.f04 = src->f08;\n    arg.f08 = src->f0C;\n    arg.f0C = src->f10;\n"
V["d1"] = "    CftArg arg;\n    CftDst dst;\n    Uint8 *m = *mode;\n" + DS + AS + T
V["d2"] = "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DS + AS + "    m = *mode;\n" + T
V["d3"] = "    Uint8 *m = *mode;\n    CftArg arg;\n    CftDst dst;\n" + DS + AS + T
V["d4"] = "    CftArg arg;\n    CftDst dst;\n" + DS + AS + T.replace("m == NULL", "*mode == NULL").replace(", m)", ", *mode)")
BODIES = {"fn_8040A044": V}
V = {}
LOADS = "    a0 = frm->f04;\n    a1 = frm->f14;\n    a2 = frm->f24;\n    a3 = frm->f10;\n    a4 = frm->f20;\n    a5 = frm->f30;\n    b0 = src->f04;\n    b1 = src->f08;\n    b2 = src->f0C;\n    b3 = src->f10;\n"
STS = "    dst.f00 = a0;\n    dst.f04 = a1;\n    dst.f08 = a2;\n    dst.f0C = a3;\n    dst.f10 = a4;\n    dst.f14 = a5;\n    arg.f00 = b0;\n    arg.f04 = b1;\n    arg.f08 = b2;\n    arg.f0C = b3;\n"
DL = "    void *b3, *b2, *b1, *b0, *a5, *a4, *a3, *a2, *a1, *a0;\n"
DL2 = "    void *a0, *a1, *a2, *a3, *a4, *a5, *b0, *b1, *b2, *b3;\n"
for nm, pre in [("A", "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DL), ("B", "    CftArg arg;\n    CftDst dst;\n" + DL + "    Uint8 *m;\n"),
                ("C", "    Uint8 *m;\n    CftArg arg;\n    CftDst dst;\n" + DL), ("D", "    CftArg arg;\n    CftDst dst;\n    Uint8 *m;\n" + DL2),
                ("E", "    CftArg arg;\n    CftDst dst;\n" + DL2 + "    Uint8 *m;\n"), ("F", "    CftArg arg;\n    CftDst dst;\n    register Uint8 *m;\n" + DL)]:
    V[nm + "top"] = pre + "    m = *mode;\n" + LOADS + STS + T
    V[nm + "mid"] = pre + LOADS + "    m = *mode;\n" + STS + T
    V[nm + "end"] = pre + LOADS + STS + "    m = *mode;\n" + T
BODIES = {"fn_8040A044": V}
