"""Wave 44 (w5): fn_8049C1E0: the dependency chase's 36 bytes per node and cluster as a local of
its own (retail keeps that product in the saved r22 and the temporary size in r7: the product is
the value coloured last, as a variable of the function is)."""
D = "            RwUInt32 tempSize;\n            RwUInt32 blockSize;\n"
S = "            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16 + tempSize;\n"
def st(pos):
    c = "            chase = pipeline->numNodes * numClusters * 36;\n"
    u = "            tempSize = pipeline->numNodes * 20 + chase +\n                       pipeline->numNodes * numClusters * 16 + tempSize;\n"
    return c + u if pos == 0 else None
ALTS = {
    "decl": (D, ["            RwUInt32 chase;\n" + D, D + "            RwUInt32 chase;\n", "            RwUInt32 tempSize;\n            RwUInt32 chase;\n            RwUInt32 blockSize;\n"]),
    "use": (S, ["            chase = pipeline->numNodes * numClusters * 36;\n            tempSize = pipeline->numNodes * 20 + chase +\n                       pipeline->numNodes * numClusters * 16 + tempSize;\n",
                "            chase = pipeline->numNodes * numClusters;\n            tempSize = pipeline->numNodes * 20 + chase * 36 +\n                       chase * 16 + tempSize;\n",
                "            chase = pipeline->numNodes * numClusters * 36;\n            chase += pipeline->numNodes * numClusters * 16;\n            tempSize = pipeline->numNodes * 20 + chase + tempSize;\n"]),
}
ALTS_MODE = "cross"
