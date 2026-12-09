"""cftcnv wave 60 (C5): fn_804091B4 generated from parts (hypothesis: optimizewithasm off, peephole
off, the block body's registers as register variables t9/t15..t25/t28, the GQR save/restore as asm
statements on register variables).  gen(**opts) returns the function; variants vary declaration
order, the zero definition and the prologue statement order."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_804091B4"]
a = SRC.index("void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
i0 = F.index("            asm {\n")
i1 = F.index("            }\n        }\n        ys += ypw * 3;")
BODY = F[i0:i1 + len("            }\n")]
TEMPS = ["t9"] + ["t%d" % i for i in range(15, 26)] + ["t28"]
BODY_T = re.sub(r"\br(9|1[5-9]|2[0-5]|28)\b", lambda m: "t" + m.group(1), BODY)
TY = {"out0": "Uint32 *", "out1": "Uint32 *", "ys": "Uint32 *", "pu0": "Uint16 *", "pv0": "Uint16 *",
      "pv1": "Uint16 *", "pu1": "Uint16 *", "u": "Uint16 *", "v": "Uint16 *", "ut": "CftEnt *",
      "vt": "CftEnt *", "ystr": "Sint32 ", "ystr2": "Sint32 ", "zero": "Sint32 ", "g": "Uint32 ",
      "q": "Uint32 ", "g2": "Uint32 ", "ga": "Uint32 *", "ga2": "Uint32 *"}
for t in TEMPS:
    TY[t] = "Sint32 "
CUR = ["out0", "out1", "ys", "pu0", "pv0", "pv1", "pu1", "u", "v", "ut", "vt", "ystr", "ystr2", "zero", "g", "q", "g2", "ga", "ga2"]
SAVE = """    asm {
        mfspr g, GQR4
        li q, 4
        lis ga, lbl_805DEFA0@ha
        oris q, q, 4
        stw g, lbl_805DEFA0@l(ga)
        mtspr GQR4, q
    }
"""
REST = """    asm {
        lis ga2, lbl_805DEFA0@ha
        lwz g2, lbl_805DEFA0@l(ga2)
        mtspr GQR4, g2
    }
"""
PRO = {
    "zero": "    zero = 0;\n",
    "bw": "    bw = (Sint32)dst->f0C / 4;\n",
    "bh": "    bh = (Sint32)arg->f08 / 4;\n",
    "skip": "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n",
    "skip16": "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n",
    "u": "    u = dst->f04;\n",
    "v": "    v = dst->f08;\n",
    "ypw": "    ypw = (Uint32)dst->f0C / 4;\n",
    "ys": "    ys = dst->f00;\n",
    "out0": "    out0 = arg->f00;\n",
    "cpw": "    cpw = (Uint32)dst->f10 / 2;\n",
    "out1": "    out1 = out0 + 8;\n",
    "out1a": "    out1 = (Uint32 *)arg->f00 + 8;\n",
    "ystr": "    ystr = ypw * 4;\n",
    "ystr2": "    ystr2 = ypw * 8;\n",
}
CURPRO = ["zero", "bw", "bh", "skip", "u", "v", "ypw", "ys", "out0", "cpw", "out1", "ystr", "ystr2"]
LOOP = """    for (y = 0; y < bh; y++) {
        pu0 = u;
        pv0 = v;
        pv1 = v + cpw;
        pu1 = u + cpw;
        for (x = 0; x < bw; x++) {
%s        }
        ys += ypw * 3;
        u += cpw * 2;
        v += cpw * 2;
        out0 += %s;
        out1 += %s;
    }
"""
def gen(order=CUR + TEMPS, pro=CURPRO, locals_="    Sint32 bw, bh, y, x, skip;\n    Uint32 ypw, cpw;\n", head="", skipstep="skip * 16", body=BODY_T, pre=""):
    s = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
    s += "".join("    register %s%s;\n" % (TY[n], n) for n in order)
    s += locals_
    s += "    ut = tbl + 0x100;\n    vt = tbl + 0x200;\n" + pre + SAVE
    s += head
    s += "".join(PRO[p] for p in pro)
    s += LOOP % (body, skipstep, skipstep)
    s += REST + "}\n"
    return "#pragma peephole off\n" + s + "#pragma peephole reset\n"
REPL = {"base": []}
REPL["g0"] = [(F, gen())]
REPL["g0_o1a"] = [(F, gen(pro=[p if p != "out1" else "out1a" for p in CURPRO]))]
REPL["g0_sk16"] = [(F, gen(pro=[p if p != "skip" else "skip16" for p in CURPRO], skipstep="skip"))]
REPL["g0_both"] = [(F, gen(pro=[{"skip": "skip16", "out1": "out1a"}.get(p, p) for p in CURPRO], skipstep="skip"))]
B2 = [{"skip": "skip16", "out1": "out1a"}.get(p, p) for p in CURPRO]
NOZ = [p for p in B2 if p != "zero"]
# zero from an asm statement (owa off: asm instructions are kept as written; is the li still
# rematerialised?)
REPL["z_asm_head"] = [(F, gen(pro=NOZ, skipstep="skip", head="    asm {\n        li zero, 0\n    }\n"))]
PRO["fw"] = "    fw = (Sint32)dst->f0C;\n"
PRO["fh"] = "    fh = (Sint32)arg->f08;\n"
PRO["zasm"] = "    asm {\n        li zero, 0\n    }\n"
PRO["bw_f"] = "    bw = fw / 4;\n"
PRO["bh_f"] = "    bh = fh / 4;\n"
PRO["skip16_f"] = "    skip = ((Sint32)arg->f0C - fw) / 4 * 16;\n"
PRO["ypw_f"] = "    ypw = (Uint32)fw / 4;\n"
L2 = "    Sint32 bw, bh, y, x, skip, fw, fh;\n    Uint32 ypw, cpw;\n"
REPL["z_asm_mid"] = [(F, gen(pro=["fw", "fh", "zasm", "bw_f", "bh_f", "skip16_f", "u", "v", "ypw_f", "ys", "out0", "cpw", "out1a", "ystr", "ystr2"], skipstep="skip", locals_=L2))]
# Zero, the GQR word and its reload as the physical r0 named in the asm statements (retail uses r0
# for nothing else, so taking it out of the allocator costs retail nothing), the block body's
# other registers as variables (K = 28): no zero node to spill or rematerialise.
BODY_R0 = re.sub(r"\bzero\b", "r0", BODY_T)
SAVE_R0 = """    asm {
        mfspr r0, GQR4
        li q, 4
        lis ga, lbl_805DEFA0@ha
        oris q, q, 4
        stw r0, lbl_805DEFA0@l(ga)
        mtspr GQR4, q
    }
"""
REST_R0 = """    asm {
        lis ga2, lbl_805DEFA0@ha
        lwz r0, lbl_805DEFA0@l(ga2)
        mtspr GQR4, r0
    }
"""
PRO["zr0"] = "    asm {\n        li r0, 0\n    }\n"
CUR0 = [n for n in CUR if n not in ("zero", "g", "g2")]
def gen0(order=CUR0 + TEMPS, pro=None, locals_=L2, skipstep="skip", peep=True, save=SAVE_R0, rest=REST_R0):
    if pro is None:
        pro = ["fw", "fh", "zr0", "bw_f", "bh_f", "skip16_f", "u", "v", "ypw_f", "ys", "out0", "cpw", "out1a", "ystr", "ystr2"]
    s = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
    s += "".join("    register %s%s;\n" % (TY[n], n) for n in order)
    s += locals_
    s += "    ut = tbl + 0x100;\n    vt = tbl + 0x200;\n" + save
    s += "".join(PRO[p] for p in pro)
    s += LOOP % (BODY_R0, skipstep, skipstep)
    s += rest + "}\n"
    return ("#pragma peephole off\n" + s + "#pragma peephole reset\n") if peep else s
REPL["r0a"] = [(F, gen0())]
REPL["r0a_pe"] = [(F, gen0(peep=False))]
REPL["r0b"] = [(F, gen0(pro=["fw", "fh", "zr0", "bw_f", "bh_f", "skip16_f", "u", "v", "ypw_f", "ys", "out0", "cpw", "out1", "ystr", "ystr2"]))]
REPL["r0c"] = [(F, gen0(pro=["zr0", "bw", "bh", "skip16", "u", "v", "ypw", "ys", "out0", "cpw", "out1a", "ystr", "ystr2"], locals_="    Sint32 bw, bh, y, x, skip;\n    Uint32 ypw, cpw;\n"))]
# retail loads arg->f00 into r17 and copies it (mr r3, r17; addi r4, r17, 32): a value that stays
# live after out0's copy and interferes with it.
PRO["p"] = "    p = arg->f00;\n"
PRO["out0p"] = "    out0 = p;\n"
PRO["out1p"] = "    out1 = p + 8;\n"
L3 = "    Sint32 bw, bh, y, x, skip, fw, fh;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
P0 = ["fw", "fh", "zr0", "bw_f", "bh_f", "skip16_f", "u", "v", "ypw_f", "ys", "p", "out0p", "cpw", "out1p", "ystr", "ystr2"]
REPL["r0p"] = [(F, gen0(pro=P0, locals_=L3))]
REPL["r0p2"] = [(F, gen0(pro=["fw", "fh", "zr0", "bw_f", "bh_f", "skip16_f", "u", "v", "ypw_f", "ys", "p", "cpw", "out0p", "out1p", "ystr", "ystr2"], locals_=L3))]
REPL["r0p3"] = [(F, gen0(pro=["fw", "fh", "zr0", "bw_f", "bh_f", "skip16_f", "p", "u", "v", "ypw_f", "ys", "cpw", "out0p", "out1p", "ystr", "ystr2"], locals_=L3))]
# y in memory (diagnostic: is a spilled y all that separates the r0 model from retail's frame?)
L3v = "    Sint32 bw, bh, x, skip, fw, fh;\n    volatile Sint32 y;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
REPL["r0p_vy"] = [(F, gen0(pro=P0, locals_=L3v))]
# retail's colouring read as declaration order (first declared = coloured first)
ORD_R = ["out0", "out1", "ys", "pu0", "pv0", "t9", "u", "v", "ut", "vt", "pu1", "pv1", "t28", "ystr2", "ystr"] + ["t%d" % i for i in range(25, 14, -1)] + ["q", "ga", "ga2"]
REPL["r0p_or"] = [(F, gen0(order=ORD_R, pro=P0, locals_=L3))]
REPL["r0p_vy_or"] = [(F, gen0(order=ORD_R, pro=P0, locals_=L3v))]
# retail reloads the cpw * 2 step once for both pointers and adds it as the first operand
# (add r29, r9, r11; add r30, r9, r10)
def lp(s, a, b):
    return s.replace(a, b)
G_vy_or = gen0(order=ORD_R, pro=P0, locals_=L3v)
REPL["vy_or_rev"] = [(F, lp(G_vy_or, "        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = cpw + v;\n        pu1 = cpw + u;\n"))]
REPL["vy_or_c2"] = [(F, lp(lp(G_vy_or, "        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        c2 = cpw;\n        pv1 = v + c2;\n        pu1 = u + c2;\n"), "    Uint32 *p;\n", "    Uint32 *p;\n    Uint32 c2;\n"))]
REPL["vy_or_idx"] = [(F, lp(G_vy_or, "        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = &v[cpw];\n        pu1 = &u[cpw];\n"))]
REPL["vy_or_p0"] = [(F, lp(G_vy_or, "        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = pv0 + cpw;\n        pu1 = pu0 + cpw;\n"))]
REPL["vy_or_int"] = [(F, lp(G_vy_or, "        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = (Uint16 *)((Uint32)v + cpw * 2);\n        pu1 = (Uint16 *)((Uint32)u + cpw * 2);\n"))]
REPL["vy_or_int2"] = [(F, lp(G_vy_or, "        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = (Uint16 *)(cpw * 2 + (Uint32)v);\n        pu1 = (Uint16 *)(cpw * 2 + (Uint32)u);\n"))]
REPL["vy_or_int3"] = [(F, lp(G_vy_or, "        pv1 = v + cpw;\n        pu1 = u + cpw;\n", "        pv1 = (Uint16 *)((Uint8 *)v + cpw * 2);\n        pu1 = (Uint16 *)((Uint8 *)u + cpw * 2);\n"))]
# the source's named-register body (r9, r15..r25, r28) with zero, and then the GQR word too, on
# the physical r0
F_z = F.replace("    register Sint32 zero;\n", "").replace("    zero = 0;\n", "    asm {\n        li r0, 0\n    }\n")
F_z = re.sub(r"\bzero\b", "r0", F_z)
REPL["named_zr0"] = [(F, F_z)]
SAVE_OLD = F[F.index("    asm {\n        mfspr g, GQR4\n"):F.index("        mtspr GQR4, q\n    }\n") + len("        mtspr GQR4, q\n    }\n")]
REST_OLD = F[F.index("    g2 = lbl_805DEFA0;\n"):F.index("        mtspr GQR4, g2\n    }\n") + len("        mtspr GQR4, g2\n    }\n")]
F_zg = F_z.replace(SAVE_OLD, SAVE_R0).replace(REST_OLD, REST_R0).replace("    register Uint32 g, q, g2;\n", "    register Uint32 q;\n    register Uint32 *ga, *ga2;\n")
REPL["named_zgr0"] = [(F, F_zg)]
REPL["named_zgr0_po"] = [(F, "#pragma peephole off\n" + F_zg + "#pragma peephole reset\n")]
# (after W60C5h) ystr / ystr2 set inside the row loop: LICM hoists them into the preheader, where
# the peephole does not forward them, so the peephole can stay on (the C GQR store folds)
LOOP_Y = LOOP.replace("    for (y = 0; y < bh; y++) {\n", "    for (y = 0; y < bh; y++) {\n        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n")
def gen1(order, pro, locals_, body, save, rest, skipstep="skip", peep=False):
    s = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
    s += "".join("    register %s%s;\n" % (TY[n], n) for n in order)
    s += locals_
    s += "    ut = tbl + 0x100;\n    vt = tbl + 0x200;\n" + save
    s += "".join(PRO[p] for p in pro)
    s += LOOP_Y % (body, skipstep, skipstep)
    s += rest + "}\n"
    return ("#pragma peephole off\n" + s + "#pragma peephole reset\n") if peep else s
P0Y = [p for p in P0 if p not in ("ystr", "ystr2")]
REPL["y_r0p"] = [(F, gen1(CUR0 + TEMPS, P0Y, L3, BODY_R0, SAVE_R0, REST_R0))]
REPL["y_r0p_or"] = [(F, gen1(ORD_R, P0Y, L3, BODY_R0, SAVE_R0, REST_R0))]
SAVE_C = """    asm {
        mfspr g, GQR4
    }
    lbl_805DEFA0 = g;
    asm {
        li q, 4
        oris q, q, 4
        mtspr GQR4, q
    }
"""
REST_C = """    g2 = lbl_805DEFA0;
    asm {
        mtspr GQR4, g2
    }
"""
PRO["zc"] = "    zero = 0;\n"
P1Y = [("zc" if p == "zr0" else p) for p in P0Y]
ORD_RZ = ORD_R[:ORD_R.index("q")] + ["zero", "g", "q", "g2"]
REPL["y_k29"] = [(F, gen1(ORD_RZ, P1Y, L3, BODY_T, SAVE_C, REST_C))]
