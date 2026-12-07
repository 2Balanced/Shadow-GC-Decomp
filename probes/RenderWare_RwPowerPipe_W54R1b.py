"""Wave 54 (R1): fn_8049C1E0: the cluster products as declared locals (numbered below the
temporary size's later web instead of above it)."""
SCORE = ["fn_8049C1E0"]
DECL = "            RwUInt32 sortSize;\n"
S2 = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
def v(decl_after, decl_before, stmt):
    return [(DECL, decl_before + DECL + decl_after), (S2, stmt)]
P = "            RwUInt32 prod;\n"
P2 = "            RwUInt32 p36;\n            RwUInt32 p16;\n"
P3 = "            RwUInt32 p16;\n            RwUInt32 p36;\n"
SP = "            prod = pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16;\n            tempSize = pipeline->numNodes * 20 + prod + tempSize;\n"
SP2 = "            p36 = pipeline->numNodes * numClusters * 36;\n            p16 = pipeline->numNodes * numClusters * 16;\n            tempSize = pipeline->numNodes * 20 + (p36 + p16) + tempSize;\n"
SP3 = "            prod = pipeline->numNodes * numClusters * 36;\n            tempSize = pipeline->numNodes * 20 + prod +\n                       pipeline->numNodes * numClusters * 16 + tempSize;\n"
REPL = {}
for nm, (d, s) in {"p": (P, SP), "p2": (P2, SP2), "p3": (P3, SP2), "q": (P, SP3)}.items():
    REPL[nm + "a"] = v(d, "", s)
    REPL[nm + "b"] = v("", d, s)
