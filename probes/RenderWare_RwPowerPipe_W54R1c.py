"""Wave 54 (R1): fn_8049C1E0: the temporary size's later web through type conversions (a
conversion between int and long types is a node of its own)."""
SCORE = ["fn_8049C1E0"]
TD = "            RwUInt32 tempSize;\n"
S2 = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
REPL = {
 "ti": [(TD, "            RwInt32 tempSize;\n")],
 "tl": [(TD, "            unsigned long tempSize;\n")],
 "tsl": [(TD, "            long tempSize;\n")],
 "cast1": [(S2, S2.replace("tempSize = pipeline", "tempSize = (RwInt32)(pipeline").replace("+ tempSize;", "+ tempSize);"))],
 "cast2": [(S2, S2.replace("tempSize = pipeline", "tempSize = (unsigned long)(pipeline").replace("+ tempSize;", "+ tempSize);"))],
 "tlcmp": [(TD, "            unsigned long tempSize;\n")],
 "tot": [(TD, TD + "            RwInt32 total;\n"), (S2, S2.replace("tempSize = pipeline", "total = pipeline")), (CMP, "            if (total + blockSize > lockSize) size = total + blockSize;\n")],
 "totl": [(TD, TD + "            unsigned long total;\n"), (S2, S2.replace("tempSize = pipeline", "total = pipeline")), (CMP, "            if (total + blockSize > lockSize) size = total + blockSize;\n")],
}
