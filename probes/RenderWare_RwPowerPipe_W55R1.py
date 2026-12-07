"""Wave 55 (R1): fn_8049C1E0: the temporary size's later webs as a loop-invariant expression
hoisted out of the block-size loop (a hoisted invariant is a back-end temporary numbered after
the cluster products, which is where colsim wants v44)."""
SCORE = ["fn_8049C1E0"]
S2 = """            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
LOOPEND = """                blockSize += def->numClustersOfInterest * sizeof(RwUInt32);
            }
"""
DECL = "            RwUInt32 sortSize;\n"
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
E = "pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16 + (sortSize + tempSize)"
REPL = {
 "base": [],
 "h1": [(S2, ""), (DECL, DECL + "            RwUInt32 chase;\n"),
        (LOOPEND, "                blockSize += def->numClustersOfInterest * sizeof(RwUInt32);\n                chase = " + E + ";\n            }\n"),
        (CMP, CMP.replace("tempSize", "chase"))],
 "h2": [(S2, "            tempSize = sortSize + tempSize;\n"), (DECL, DECL + "            RwUInt32 chase;\n"),
        (LOOPEND, "                blockSize += def->numClustersOfInterest * sizeof(RwUInt32);\n                chase = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16 + tempSize;\n            }\n"),
        (CMP, CMP.replace("tempSize", "chase"))],
 "h3": [(S2, ""), (DECL, DECL + "            RwUInt32 chase;\n"),
        (LOOPEND, "                chase = " + E + ";\n" + LOOPEND),
        (CMP, CMP.replace("tempSize", "chase"))],
}
