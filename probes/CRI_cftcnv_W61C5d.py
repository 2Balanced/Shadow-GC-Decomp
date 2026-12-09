"""cftcnv wave 61 (C5): fn_8040977C with every GPR of the block body a register variable (t8, t10,
t12, t15..t17, t23..t25: retail uses r8, r10 and r12 for the prologue's temporaries too, so they
were never named), the block boundary at row 63 (W61C5c) and the GQR word through the static
(no c).  gen(order, ...) builds the function."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_8040977C"]
a = SRC.index("void fn_8040977C(CftDst *dst, CftArg *arg) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
TEMPS = ["t8", "t10", "t12", "t15", "t16", "t17", "t23", "t24", "t25"]
i0 = F.index("            asm {\n                lwz r25")
i1 = F.index("            }\n        }\n        ys += ypw * 3;")
BODY = F[i0:i1 + len("            }\n")]
BODY = BODY.replace("                ps_merge11 f1, f0, f3\n                slwi r12, r10, 2\n",
                    "                ps_merge11 f1, f0, f3\n            }\n            for (k = 0; k < 1; k++) {}\n            asm {\n                slwi r12, r10, 2\n")
BODY_T = re.sub(r"\br(8|10|12|15|16|17|23|24|25)\b", lambda m: "t" + m.group(1), BODY)
TY = {"out0": "Uint32 *", "out1": "Uint32 *", "ys": "Uint32 *", "pu0": "Uint16 *", "pv0": "Uint16 *",
      "pu1": "Uint16 *", "pv1": "Uint16 *", "u": "Uint16 *", "v": "Uint16 *", "ytab": "Float32 *",
      "crr": "Float32 *", "cbb": "Float32 *", "crg": "Float32 *", "cbg": "Float32 *", "ystr": "Sint32 ",
      "ystr2": "Sint32 ", "zero": "Sint32 ", "y": "Sint32 ", "g": "Uint32 ", "q": "Uint32 ", "g2": "Uint32 "}
for t in TEMPS:
    TY[t] = "Sint32 "
CUR = ["out0", "out1", "ys", "pu0", "pv0", "pu1", "pv1", "u", "v", "ytab", "crr", "cbb", "crg", "cbg",
       "ystr", "ystr2", "zero", "y", "g", "q", "g2"]
PRO = F[F.index("    alpha = 255.0f;\n"):F.index("    for (; y < bh; y++) {\n")]
PRO = PRO.replace("    *c = g;\n", "    lbl_805DEFA0 = g;\n")
LOOP = F[F.index("    for (; y < bh; y++) {\n"):i0]
TAIL = F[i1 + len("            }\n"):].replace("    g2 = *c;\n", "    g2 = lbl_805DEFA0;\n")
def gen(order=CUR + TEMPS, locals_="    Sint32 bw, bh, x, skip, k;\n    Uint32 ypw, cpw;\n", body=BODY_T, pro=PRO, pre="", tail=TAIL, loop=LOOP):
    s = "void fn_8040977C(CftDst *dst, CftArg *arg) {\n"
    s += "".join("    register %s%s;\n" % (TY[n], n) for n in order)
    s += "    register Float32 alpha;\n" + locals_ + pre + pro + loop + body + tail
    return s
REPL = {"base": [], "t_cur": [(F, gen())], "t_first": [(F, gen(TEMPS + CUR))]}
MODEL = ["ystr2", "ystr", "cbg", "crg", "cbb", "t8", "crr", "t10", "ytab", "t12", "out0", "out1", "zero",
         "ys", "pu0", "pv0", "t25", "t24", "t23", "y", "u", "v", "pu1", "pv1", "t17", "t16", "t15"]
GQ = ["g", "q", "g2"]
REPL["model_gq"] = [(F, gen(MODEL + GQ))]
REPL["gq_model"] = [(F, gen(GQ + MODEL))]
REPL["rmodel_gq"] = [(F, gen(list(reversed(MODEL)) + GQ))]
# with a second empty loop at the head of the inner body (W61C5c noc_s0: the dcbz uses in a heavy
# block, so zero is not the first spill)
BODY_T0 = "            for (k = 0; k < 1; k++) {}\n" + BODY_T
REPL["s0_model_gq"] = [(F, gen(MODEL + GQ, body=BODY_T0))]
REPL["s0_cur_t"] = [(F, gen(CUR + TEMPS, body=BODY_T0))]
# on s0_model_gq (50 rows): retail computes skip * 16 (slwi r12, r0, 4) and then the step's * 4
# (slwi r8, r12, 2): skip holds the * 16; and retail loads arg->f00 into r9 and copies it
# (mr r31, r9; addi r30, r9, 32)
SK_A = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n"
SK_B = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n"
PRO_SK = PRO.replace(SK_A, SK_B)
TAIL_SK = TAIL.replace("        out0 += skip * 16;\n        out1 += skip * 16;\n", "        out0 += skip;\n        out1 += skip;\n")
def withp(pro):
    return pro.replace("    out0 = arg->f00;\n", "    p = arg->f00;\n    out0 = p;\n").replace("    out1 = out0 + 8;\n", "    out1 = p + 8;\n")
LP = "    Sint32 bw, bh, x, skip, k;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
REPL["s0m_sk"] = [(F, gen(MODEL + GQ, body=BODY_T0, pro=PRO_SK, tail=TAIL_SK))]
REPL["s0m_p"] = [(F, gen(MODEL + GQ, body=BODY_T0, pro=withp(PRO), locals_=LP))]
REPL["s0m_sk_p"] = [(F, gen(MODEL + GQ, body=BODY_T0, pro=withp(PRO_SK), tail=TAIL_SK, locals_=LP))]
# on s0m_sk_p (48): retail adds the cpw * 2 step as the first operand (add r18, r0, r20): u and v
# (and y), which only C code uses, as plain locals (numbered as temporaries, not register variables)
M_NOUV = [n for n in MODEL if n not in ("u", "v")]
M_NOUVY = [n for n in M_NOUV if n != "y"]
LPUV = LP + "    Uint16 *u, *v;\n"
LPUVY = LP.replace("x, skip, k;", "x, skip, k, y;") + "    Uint16 *u, *v;\n"
REPL["s0m_skp_uv"] = [(F, gen(M_NOUV + GQ, body=BODY_T0, pro=withp(PRO_SK), tail=TAIL_SK, locals_=LPUV))]
REPL["s0m_skp_uvy"] = [(F, gen(M_NOUVY + GQ, body=BODY_T0, pro=withp(PRO_SK), tail=TAIL_SK, locals_=LPUVY))]
# q set in the first GQR asm statement (retail: mfspr, li q, the reload, oris, stw, mtspr, q in r6)
PRO_C2 = withp(PRO_SK).replace("""    asm {
        mfspr g, GQR4
    }
    lbl_805DEFA0 = g;
    asm {
        li q, 4
        oris q, q, 4
""", """    asm {
        mfspr g, GQR4
        li q, 4
    }
    lbl_805DEFA0 = g;
    asm {
        oris q, q, 4
""")
assert PRO_C2 != withp(PRO_SK)
REPL["s0m_skp_c2"] = [(F, gen(MODEL + GQ, body=BODY_T0, pro=PRO_C2, tail=TAIL_SK, locals_=LP))]
PRO_C3 = withp(PRO_SK).replace("""    asm {
        mfspr g, GQR4
    }
    lbl_805DEFA0 = g;
    asm {
        li q, 4
        oris q, q, 4
        mtspr GQR4, q
    }
""", """    asm {
        mfspr g, GQR4
        li q, 4
        oris q, q, 4
    }
    lbl_805DEFA0 = g;
    asm {
        mtspr GQR4, q
    }
""")
assert PRO_C3 != withp(PRO_SK)
REPL["s0m_skp_c3"] = [(F, gen(MODEL + GQ, body=BODY_T0, pro=PRO_C3, tail=TAIL_SK, locals_=LP))]
# Results (rows of fn_8040977C, pprobe; base 166): t_cur 243, t_first 233, model_gq 209, gq_model
# 209, rmodel_gq 237, s0_model_gq 50, s0_cur_t 185, s0m_sk 47, s0m_p 51, s0m_sk_p 48 (APPLIED:
# retail's mr/addi from one register for out0/out1), s0m_skp_uv 191, s0m_skp_uvy 188, s0m_skp_c2
# 53, s0m_skp_c3 53.  Left at 48: retail also spills cpw * 4 (0x18; ours keeps it in r14, so
# stmw r14), q in r6, the pv1/pu1 add operand order, the prologue's li r29/r22 placement.
