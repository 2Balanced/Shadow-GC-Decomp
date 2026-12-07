"""Wave 56 (R1): fn_8049C1E0, the block size's statements ahead of the temporary size's (so its
products are created first) and sum forms written into the temporary size."""
NL = chr(10)
SCORE = ["fn_8049C1E0"]
TS = ("            tempSize = sortSize + tempSize;" + NL +
      "            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +" + NL +
      "                       pipeline->numNodes * numClusters * 16 + tempSize;" + NL)
BS = ("            blockSize = numClusters * 8;" + NL +
      "            blockSize += numClusters * 12;" + NL +
      "            blockSize += pipeline->numNodes * numClusters * 4;" + NL +
      "            blockSize += pipeline->numNodes * (numClusters + 1) * 4;" + NL)
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
REPL = {
 "base": [],
 "bfirst": [(TS + BS, BS + TS)],
 "bfirst_pe": [(TS + BS, BS + TS), (CMP, CMP2)],
 "pe": [(CMP, CMP2)],
}
