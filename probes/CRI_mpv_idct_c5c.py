O1 = "    pos.offC = (h->mbCol << 3) + (h->mbRow << 3) * h->strideC;\n"
O2 = "    pos.offY = (h->mbCol << 4) + (h->mbRow << 4) * sY;\n"
REPL = {
    "s1": [(O1, "    pos.offC = h->mbCol << 3;\n    pos.offC += (h->mbRow << 3) * h->strideC;\n")],
    "s2": [(O1 + O2, "    pos.offC = h->mbCol << 3;\n    pos.offY = h->mbCol << 4;\n    pos.offC += (h->mbRow << 3) * h->strideC;\n    pos.offY += (h->mbRow << 4) * sY;\n")],
    "s3": [(O1, "    pos.offC = (h->mbRow << 3) * h->strideC + (h->mbCol << 3);\n")],
    "s4": [(O1 + O2, O1 + "    pos.offY = h->mbCol << 4;\n    pos.offY += (h->mbRow << 4) * sY;\n")],
    "s5": [(O1, "    pos.offC = h->mbCol << 3;\n    pos.offC = pos.offC + (h->mbRow << 3) * h->strideC;\n")],
}
SCORE = ["fn_803DF8FC"]
D = "    s32 sY = h->strideY;\n"
REPL.update({
    "l1": [(D, D + "    s32 c8;\n"), (O1, "    c8 = h->mbCol << 3;\n    pos.offC = c8 + (h->mbRow << 3) * h->strideC;\n")],
    "l2": [(D, "    s32 c8;\n" + D), (O1, "    c8 = h->mbCol << 3;\n    pos.offC = c8 + (h->mbRow << 3) * h->strideC;\n")],
    "l3": [(D, D + "    s32 col;\n"), (O1 + O2, "    col = h->mbCol;\n" + (O1 + O2).replace("h->mbCol", "col"))],
    "l4": [(D, "    s32 col;\n" + D), (O1 + O2, "    col = h->mbCol;\n" + (O1 + O2).replace("h->mbCol", "col"))],
})
P = ("#pragma opt_dead_assignments off\n", "#pragma opt_dead_assignments off\n#pragma opt_propagation off\n")
PR = ("#pragma opt_dead_assignments reset\n", "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n")
for k in ["l1", "l2", "l3", "l4"]:
    REPL[k + "p"] = REPL[k] + [P, PR]
BOTH = "    col = h->mbCol;\n    c8 = col << 3;\n    pos.offC = c8 + (h->mbRow << 3) * h->strideC;\n" + O2.replace("h->mbCol", "col")
REPL.update({
    "k1": [(D, D + "    s32 col;\n    s32 c8;\n"), (O1 + O2, BOTH), P, PR],
    "k2": [(D, "    s32 col;\n    s32 c8;\n" + D), (O1 + O2, BOTH), P, PR],
    "k3": [(D, "    s32 col;\n" + D + "    s32 c8;\n"), (O1 + O2, BOTH), P, PR],
    "k4": [(D, D + "    s32 col;\n    s32 c8;\n"), (O1 + O2, BOTH)],
})
import itertools
BOTH2 = "    row = h->mbRow;\n" + BOTH.replace("h->mbRow", "row")
for i, perm in enumerate(itertools.permutations(["row", "col", "c8"])):
    decl = "".join("    s32 %s;\n" % x for x in perm)
    REPL["q%d" % i] = [(D, D + decl), (O1 + O2, BOTH2), P, PR]
    REPL["qa%d" % i] = [(D, decl + D), (O1 + O2, BOTH2), P, PR]
