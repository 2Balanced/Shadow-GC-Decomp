"""cftcnv wave 61 (C5): a block boundary inside fn_8040977C's asm body (rows 58..63, between
extrwi r10 and slwi r12) through an empty constant-count loop between two asm statements:
GC/2.7's forward peephole (0x501850) works per pcode block, and the loop GC/2.7 deletes leaves
its block boundary behind (no code).  Probes the position and the loop's form."""
SCORE = ["fn_8040977C"]
A = "                ps_merge11 f1, f0, f3\n                slwi r12, r10, 2\n"
def split(pos, loop):
    lines = {"63": ("                ps_merge11 f1, f0, f3\n                slwi r12, r10, 2\n",
                    "                ps_merge11 f1, f0, f3\n            }\n%s            asm {\n                slwi r12, r10, 2\n" % loop)}
    return [lines[pos]]
REPL = {"base": []}
for nm, loop in {"k1": "            for (k = 0; k < 1; k++) {}\n", "k10": "            for (k = 0; k < 10; k++) {}\n"}.items():
    REPL["s63_" + nm] = split("63", loop) + [("    Sint32 bw, bh, x, skip;\n    Uint32 ypw, cpw;\n    c = &lbl_805DEFA0;", "    Sint32 bw, bh, x, skip, k;\n    Uint32 ypw, cpw;\n    c = &lbl_805DEFA0;")]
# no c: the GQR word through the static itself (the pool base then serves the save, the tables
# and the restore, as one node)
NOC = [("    Uint32 *c;\n", ""), ("    c = &lbl_805DEFA0;\n", ""), ("    *c = g;\n", "    lbl_805DEFA0 = g;\n"),
       ("    g2 = *c;\n", "    g2 = lbl_805DEFA0;\n")]
REPL["s63_k1_noc"] = REPL["s63_k1"] + NOC
# zero from an asm statement under optimizewithasm off (is the li still rematerialised?)
ZASM = [("    zero = 0;\n    y = 0;\n    bw = (Sint32)dst->f0C / 4;\n", "    asm {\n        li zero, 0\n    }\n    y = 0;\n    bw = (Sint32)dst->f0C / 4;\n")]
REPL["s63_k1_noc_zasm"] = REPL["s63_k1_noc"] + ZASM
# on s63_k1_noc (optimizewithasm off): arg->f00 through a local that out0 and out1 are taken from
# (retail's lwz r9 + mr r31, r9 + addi r30, r9, 32), and q set in the first GQR asm statement
# (retail: mfspr, li q, the reload, oris, stw, mtspr)
OTMP = [("    Sint32 bw, bh, x, skip, k;\n", "    Sint32 bw, bh, x, skip, k;\n    Uint32 *p;\n"),
        ("    u = dst->f04;\n    out0 = arg->f00;\n", "    u = dst->f04;\n    p = arg->f00;\n    out0 = p;\n"),
        ("    out1 = out0 + 8;\n    crr = ", "    out1 = p + 8;\n    crr = ")]
C2 = [("""    asm {
        mfspr g, GQR4
    }
    *c = g;
    asm {
        li q, 4
        oris q, q, 4
""", """    asm {
        mfspr g, GQR4
        li q, 4
    }
    *c = g;
    asm {
        oris q, q, 4
""")]
REPL["noc_otmp"] = REPL["s63_k1"] + C2[:0] + OTMP + NOC
REPL["noc_c2"] = REPL["s63_k1"] + C2 + NOC
# Loop weights (build/t/costs.py): under optimizewithasm off the row-loop body and the first part
# of the inner body weigh 8, the part after the empty loop 512; zero (one li: rematerialisable,
# cost = uses - defs = 2 * 8 - 1 = 15) is spilled first.  A second empty loop at the head of the
# inner body puts the dcbz uses in a heavy block.
S0 = [("        for (x = 0; x < bw; x++) {\n            asm {\n                lwz r25, 0x0(ys)\n",
       "        for (x = 0; x < bw; x++) {\n            for (k = 0; k < 1; k++) {}\n            asm {\n                lwz r25, 0x0(ys)\n")]
REPL["noc_s0"] = REPL["s63_k1_noc"] + S0
# Results (rows of fn_8040977C, pprobe; base 166): s63_k1 153, s63_k10 153 (the loop's bound does
# not matter: the block boundary does), s63_k1_noc 153, s63_k1_noc_zasm 161 (an asm li zero is
# rematerialised like C's), noc_otmp 153, noc_c2 162, noc_s0 151 (a head loop: zero's spill cost
# 1023, not spilled).
