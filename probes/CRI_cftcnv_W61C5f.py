"""cftcnv wave 61 (C5): fn_804091B4 in fn_8040977C's W61C5d model: every GPR of the block body a
register variable (t9, t15..t25, t28; none named, K = 29), empty constant loops as block
boundaries (at the head of the inner body: the dcbz uses in a heavy block, so zero is not the
first spill; between extrwi r9 and slwi r18; before slwi r17, r23), skip holding the * 16, and
arg->f00 through a local (retail's mr r3, r17).  gen(order, ...) builds the function."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_804091B4"]
a = SRC.index("void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
TEMPS = ["t9"] + ["t%d" % i for i in range(15, 26)] + ["t28"]
i0 = F.index("            asm {\n                lwz r16, 0x0(ys)")
i1 = F.index("            }\n        }\n        ys += ypw * 3;")
BODY = F[i0:i1 + len("            }\n")]
I = "                "
KL = "            for (k = 0; k < 1; k++) {}\n"
def cut(body, before, after):
    o = I + before + "\n" + I + after + "\n"
    assert o in body, before
    return body.replace(o, I + before + "\n            }\n" + KL + "            asm {\n" + I + after + "\n")
BODY_S = cut(cut(BODY, "extrwi r9, r16, 8, 8", "slwi r18, r9, 4"), "lfsx f4, tbl, r18", "slwi r17, r23, 4")
BODY_T = KL + re.sub(r"\br(9|1[5-9]|2[0-5]|28)\b", lambda m: "t" + m.group(1), BODY_S)
TY = {"out0": "Uint32 *", "out1": "Uint32 *", "ys": "Uint32 *", "pu0": "Uint16 *", "pv0": "Uint16 *",
      "pv1": "Uint16 *", "pu1": "Uint16 *", "u": "Uint16 *", "v": "Uint16 *", "ut": "CftEnt *",
      "vt": "CftEnt *", "ystr": "Sint32 ", "ystr2": "Sint32 ", "zero": "Sint32 ", "g": "Uint32 ",
      "q": "Uint32 ", "g2": "Uint32 "}
for t in TEMPS:
    TY[t] = "Sint32 "
HEAD = F[F.index("    ut = tbl + 0x100;\n"):F.index("    for (y = 0; y < bh; y++) {\n")]
HEAD_P = HEAD.replace("    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n", "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n") \
             .replace("    out0 = arg->f00;\n", "    p = arg->f00;\n    out0 = p;\n").replace("    out1 = out0 + 8;\n", "    out1 = p + 8;\n")
assert HEAD_P.count("p = arg") == 1 and "/ 4 * 16" in HEAD_P and "p + 8" in HEAD_P
LOOP = F[F.index("    for (y = 0; y < bh; y++) {\n"):i0]
TAIL = F[i1 + len("            }\n"):].replace("        out0 += skip * 16;\n        out1 += skip * 16;\n", "        out0 += skip;\n        out1 += skip;\n")
assert "out0 += skip;" in TAIL
LOC = "    Sint32 bw, bh, y, x, skip, k;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
def gen(order, head=HEAD_P, body=BODY_T, tail=TAIL, loop=LOOP, locals_=LOC):
    s = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
    s += "".join("    register %s%s;\n" % (TY[n], n) for n in order)
    return s + locals_ + head + loop + body + tail
ORD_R = ["out0", "out1", "ys", "pu0", "pv0", "t9", "u", "v", "ut", "vt", "pu1", "pv1", "t28", "ystr2", "ystr"] + ["t%d" % i for i in range(25, 14, -1)]
CUR = ["out0", "out1", "ys", "pu0", "pv0", "pv1", "pu1", "u", "v", "ut", "vt", "ystr", "ystr2", "zero"]
REPL = {"base": []}
REPL["or_zgq"] = [(F, gen(ORD_R + ["zero", "g", "q", "g2"]))]
REPL["z_or_gq"] = [(F, gen(["zero"] + ORD_R + ["g", "q", "g2"]))]
REPL["cur_t_gq"] = [(F, gen(CUR + TEMPS + ["g", "q", "g2"]))]
# a declaration order found offline: build/t/anneal.py (simulated annealing over the orders on the
# traced final-round graph of or_zgq with y's node dropped, as retail spills y; colsim's colouring)
ANN1 = ['g', 't19', 'out0', 'out1', 't18', 'ys', 'pu0', 't17', 't16', 'g2', 'zero', 'pv0', 't25', 't9', 'u', 'v', 'ut', 'vt', 'pu1', 'pv1', 't28', 'ystr2', 'ystr', 't15', 'q', 't24', 't23', 't22', 't21', 't20']
REPL["ann1"] = [(F, gen(ANN1))]
# Results (rows of fn_804091B4, pprobe; base 133): or_zgq 230, z_or_gq 230, cur_t_gq 229, ann1 232.
# Round 0 spills bh, bw and the shift products; y (one li, cost 41) is coloured r14 in round 1
# where retail spills it, so the simulated order (which assumed y spilled) does not carry over.
