"""Wave 56 (R1): fn_8049C1E0, the block size's first terms split over two or three statements
(the first statement's sum lands in the block size directly, so its node starts late)."""
NL = chr(10)
SCORE = ["fn_8049C1E0"]
BS = ("            blockSize = numClusters * 8;" + NL +
      "            blockSize += numClusters * 12;" + NL +
      "            blockSize += pipeline->numNodes * numClusters * 4;" + NL +
      "            blockSize += pipeline->numNodes * (numClusters + 1) * 4;" + NL)
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
c8 = "numClusters * 8"; c12 = "numClusters * 12"; p4 = "pipeline->numNodes * numClusters * 4"
q = "pipeline->numNodes * (numClusters + 1) * 4"
def st(*lines):
    return "".join("            " + l + ";" + NL for l in lines)
F = {
 "f1": st("blockSize = %s + %s" % (c8, c12), "blockSize += " + p4, "blockSize += " + q),
 "f1r": st("blockSize = %s + %s" % (c12, c8), "blockSize += " + p4, "blockSize += " + q),
 "f2": st("blockSize = %s + %s + %s" % (c8, c12, p4), "blockSize += " + q),
 "f2r": st("blockSize = %s + %s + %s" % (c12, c8, p4), "blockSize += " + q),
 "f3": st("blockSize = %s + %s" % (c8, c12), "blockSize += %s + %s" % (p4, q)),
 "f4": st("blockSize = " + c8, "blockSize += %s + %s + %s" % (c12, p4, q)),
 "f5": st("blockSize = " + c8, "blockSize += " + c12, "blockSize += %s + %s" % (p4, q)),
 "f6": st("blockSize = " + c8, "blockSize = blockSize + %s + %s + %s" % (c12, p4, q)),
 "f7": st("blockSize = %s + %s" % (c8, c12), "blockSize = blockSize + %s + %s" % (p4, q)),
 "f8": st("blockSize = %s + %s + %s + %s" % (q, c8, c12, p4)),
}
REPL = {}
for k, v in F.items():
    REPL[k] = [(BS, v), (CMP, CMP2)]
    REPL[k + "_c"] = [(BS, v)]
