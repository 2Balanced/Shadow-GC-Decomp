"""Wave 50 (R1): fn_8049B350 with propagation on: which variable holds the node's index, which
counts the output walk, what the test and the copy loops read."""
import itertools
SCORE = ["fn_8049B350"]
P = ("#pragma opt_propagation off\nRwDlPipelineNode *fn_8049B350(", "RwDlPipelineNode *fn_8049B350(")
IDX = "        diff = node - pipeline->nodes;\n        index = diff;\n        if (index < pipeline->numNodes - 1) {\n            dst = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));\n            dst += index * 32;\n"
OUT = ("            for (k = 0; k < pipeline->numNodes - 1; k++) {\n                for (j = 0; j < pipeline->nodes[k].numOutputs; j++) {\n                    out = pipeline->nodes[k].outputs[j];\n                    if (out >= index) {\n                        if (index == out) {\n                            pipeline->nodes[k].outputs[j] = (RwUInt32)-1;\n                        } else {\n                            pipeline->nodes[k].outputs[j] = out - 1;\n                        }\n")
LOOPI = "            for (i = index; i < pipeline->numNodes - 1; i++) {\n"
DK = "        RwUInt32 k;\n        RwUInt32 j;\n"
REPL = {}
for X in ("k", "x", "diffu"):
    for W in ("k", "X"):
        for T in ("X", "index"):
            for D in ("X", "index"):
                for I in ("X", "index"):
                    w = X if W == "X" else "k"
                    t = X if T == "X" else "index"
                    d = X if D == "X" else "index"
                    ii = X if I == "X" else "index"
                    r = [P, (DK, DK + "        RwUInt32 x;\n        RwUInt32 diffu;\n"),
                         (IDX, "        %s = node - pipeline->nodes;\n        index = %s;\n        if (%s < pipeline->numNodes - 1) {\n            dst = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));\n            dst += %s * 32;\n" % (X, X, t, d)),
                         (LOOPI, LOOPI.replace("i = index", "i = " + ii))]
                    if w != "k":
                        r.append((OUT, OUT.replace("[k]", "[%s]" % w).replace("for (k = 0; k <", "for (%s = 0; %s <" % (w, w)).replace("; k++)", "; %s++)" % w)))
                    REPL["X%s_W%s_T%s_D%s_I%s" % (X, W, T, D, I)] = r
