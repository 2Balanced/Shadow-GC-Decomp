SYMBOLS = {"fn_80409C84": "void fn_80409C84(CftFrm *frm, CftSrc *src, Uint32 *mode) {"}
TAIL = """    if (%s == 0) {
        fn_8040977C(&dst, &arg);
    } else {
        fn_804091B4(&dst, &arg);
    }
"""
LOC = """    void *a0 = frm->f04;
    void *a1 = frm->f14;
    void *a2 = frm->f24;
    void *a3 = frm->f10;
    void *a4 = frm->f20;
    void *a5 = frm->f30;
    void *b0 = src->f04;
    void *b1 = src->f08;
    void *b2 = src->f0C;
    void *b3 = src->f10;
"""
ST = """    dst.f00 = a0;
    dst.f04 = a1;
    dst.f08 = a2;
    dst.f0C = a3;
    dst.f10 = a4;
    dst.f14 = a5;
    arg.f00 = b0;
    arg.f04 = b1;
    arg.f08 = b2;
    arg.f0C = b3;
"""
V = {}
V["loc"] = "    CftArg arg;\n    CftDst dst;\n" + LOC + ST + TAIL % "*mode"
V["loc_m"] = "    CftArg arg;\n    CftDst dst;\n    Uint32 m = *mode;\n" + LOC + ST + TAIL % "m"
V["loc_m2"] = "    Uint32 m = *mode;\n    CftArg arg;\n    CftDst dst;\n" + LOC + ST + TAIL % "m"
V["loc_dst_first"] = "    CftDst dst;\n    CftArg arg;\n" + LOC + ST + TAIL % "*mode"
BODIES = {"fn_80409C84": V}
DECLR = "    void *b3, *b2, *b1, *b0, *a5, *a4, *a3, *a2, *a1, *a0;\n"
ASG = """    a0 = frm->f04;
    a1 = frm->f14;
    a2 = frm->f24;
    a3 = frm->f10;
    a4 = frm->f20;
    a5 = frm->f30;
    b0 = src->f04;
    b1 = src->f08;
    b2 = src->f0C;
    b3 = src->f10;
"""
V2 = {}
V2["r1"] = "    CftArg arg;\n    CftDst dst;\n    Uint32 m;\n" + DECLR + "    m = *mode;\n" + ASG + ST + TAIL % "m"
V2["r2"] = "    Uint32 m;\n    CftArg arg;\n    CftDst dst;\n" + DECLR + "    m = *mode;\n" + ASG + ST + TAIL % "m"
V2["r3"] = "    CftArg arg;\n    CftDst dst;\n" + DECLR + "    Uint32 m;\n    m = *mode;\n" + ASG + ST + TAIL % "m"
V2["r4"] = "    CftArg arg;\n    CftDst dst;\n" + DECLR + ASG + ST + TAIL % "*mode"
BODIES = {"fn_80409C84": V2}
names = ["b3", "b2", "b1", "b0", "a5", "a4", "a3", "a2", "a1", "a0"]
V3 = {}
for pos in range(11):
    L = names[:pos] + ["m"] + names[pos:]
    decl = "".join(("    Uint32 m;\n" if n == "m" else "    void *%s;\n" % n) for n in L)
    V3["m%d" % pos] = "    CftArg arg;\n    CftDst dst;\n" + decl + "    m = *mode;\n" + ASG + ST + TAIL % "m"
BODIES = {"fn_80409C84": V3}
V4 = {}
V4["late"] = "    CftArg arg;\n    CftDst dst;\n    Uint32 m;\n" + DECLR + ASG + "    m = *mode;\n" + ST + TAIL % "m"
V4["late2"] = "    CftArg arg;\n    CftDst dst;\n    Uint32 m;\n" + DECLR + ASG + ST + "    m = *mode;\n" + TAIL % "m"
V4["mid"] = "    CftArg arg;\n    CftDst dst;\n    Uint32 m;\n" + DECLR + ASG.replace("    b0 = src->f04;\n", "    m = *mode;\n    b0 = src->f04;\n") + ST + TAIL % "m"
BODIES = {"fn_80409C84": V4}
XTRA = {"fn_80409C84": """static void cft_set_arg(CftDst *dst, CftArg *arg, CftFrm *frm, CftSrc *src) {
    void *b3, *b2, *b1, *b0, *a5, *a4, *a3, *a2, *a1, *a0;
""" + ASG + ST.replace("dst.", "dst->").replace("arg.", "arg->") + """}

static void cft_set_arg2(CftDst *dst, CftArg *arg, CftFrm *frm, CftSrc *src) {
    dst->f00 = frm->f04;
    dst->f04 = frm->f14;
    dst->f08 = frm->f24;
    dst->f0C = frm->f10;
    dst->f10 = frm->f20;
    dst->f14 = frm->f30;
    arg->f00 = src->f04;
    arg->f04 = src->f08;
    arg->f08 = src->f0C;
    arg->f0C = src->f10;
}

"""}
V5 = {}
V5["h1"] = "    CftArg arg;\n    CftDst dst;\n    Uint32 m = *mode;\n    cft_set_arg(&dst, &arg, frm, src);\n" + TAIL % "m"
V5["h2"] = "    CftArg arg;\n    CftDst dst;\n    cft_set_arg(&dst, &arg, frm, src);\n" + TAIL % "*mode"
V5["h3"] = "    CftArg arg;\n    CftDst dst;\n    Uint32 m = *mode;\n    cft_set_arg2(&dst, &arg, frm, src);\n" + TAIL % "m"
V5["h4"] = "    CftArg arg;\n    CftDst dst;\n    cft_set_arg2(&dst, &arg, frm, src);\n" + TAIL % "*mode"
BODIES = {"fn_80409C84": V5}
