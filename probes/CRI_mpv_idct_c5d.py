S1 = "    src = &h->frame.bwd;\n"
L1 = "        pos.offC = h->mbCol * 8 + h->mbRow * 8 * dst->strideC;\n        pos.offY = h->mbCol * 16 + h->mbRow * 16 * dst->strideY;\n"
L2 = "        pos.offC = (h->mbCol << 3) + (h->mbRow << 3) * dst->strideC;\n        pos.offY = (h->mbCol << 4) + (h->mbRow << 4) * dst->strideY;\n"
REPL = {
    "a": [(S1, "    src = dst + 1;\n")],
    "b": [(S1, "    src = &dst[1];\n"), (L1, L2)],
    "c": [(S1, "    src = dst + 1;\n"), (L1, L2)],
    "d": [(L1, L2)],
}
SCORE = ["fn_803DEC08"]
import itertools
C = [(S1, "    src = dst + 1;\n")]
W = "    while (h->mbNext < end) {\n" + L1
P = ("void fn_803DEC08(MpvHandle *h, s32 n) {\n", "#pragma opt_dead_assignments off\n#pragma opt_propagation off\nvoid fn_803DEC08(MpvHandle *h, s32 n) {\n")
PR = ("/* Inverse DCT of the blocks, added", "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n\n/* Inverse DCT of the blocks, added")
BODY = "        row = h->mbRow;\n        col = h->mbCol;\n        c8 = col << 3;\n        pos.offC = c8 + (row << 3) * dst->strideC;\n        pos.offY = (col << 4) + (row << 4) * dst->strideY;\n"
for i, perm in enumerate(itertools.permutations(["row", "col", "c8"])):
    decl = "".join("        s32 %s;\n" % x for x in perm)
    REPL["p%d" % i] = C + [(W, "    while (h->mbNext < end) {\n" + decl + BODY), P, PR]
    REPL["n%d" % i] = C + [(W, "    while (h->mbNext < end) {\n" + decl + BODY)]
    REPL["o%d" % i] = C + [(W, "    while (h->mbNext < end) {\n" + decl + BODY), P[:1] + (P[1].replace("#pragma opt_dead_assignments off\n", ""),), (PR[0], PR[1].replace("#pragma opt_dead_assignments reset\n", ""))]
REPL.update({
    "r1": C + [(L1, "        pos.offC = (h->mbRow << 3) * dst->strideC + (h->mbCol << 3);\n        pos.offY = (h->mbCol << 4) + (h->mbRow << 4) * dst->strideY;\n")],
    "r2": C + [(L1, "        pos.offC = (h->mbRow << 3) * dst->strideC + (h->mbCol << 3);\n        pos.offY = (h->mbRow << 4) * dst->strideY + (h->mbCol << 4);\n")],
    "r3": C + [(L1, "        pos.offC = (h->mbCol << 3) + dst->strideC * (h->mbRow << 3);\n        pos.offY = (h->mbCol << 4) + (h->mbRow << 4) * dst->strideY;\n")],
})
BODY2 = "        row = h->mbRow;\n        col = h->mbCol;\n        r8 = row << 3;\n        c8 = col << 3;\n        pos.offC = c8 + r8 * dst->strideC;\n        pos.offY = (col << 4) + (row << 4) * dst->strideY;\n"
BODY3 = "        row = h->mbRow;\n        r8 = row << 3;\n        col = h->mbCol;\n        c8 = col << 3;\n        pos.offC = c8 + r8 * dst->strideC;\n        pos.offY = (col << 4) + (row << 4) * dst->strideY;\n"
for i, perm in enumerate(itertools.permutations(["row", "col", "c8", "r8"])):
    decl = "".join("        s32 %s;\n" % x for x in perm)
    REPL["t%d" % i] = C + [(W, "    while (h->mbNext < end) {\n" + decl + BODY2), P, PR]
    REPL["u%d" % i] = C + [(W, "    while (h->mbNext < end) {\n" + decl + BODY3), P, PR]
