"""Wave 54 (R1): fn_8049C1E0: the temporary size's later value through a copy (chained and
embedded assignments, a second name), to make it a back-end temporary merged into the variable."""
SCORE = ["fn_8049C1E0"]
TD = "            RwUInt32 tempSize;\n"
M1 = "            tempSize = sortSize + tempSize;\n"
S2 = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
E = """pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize"""
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
REPL = {
 "chain": [(TD, TD + "            RwUInt32 t2;\n"), (S2, "            tempSize = t2 = " + E + ";\n")],
 "chainb": [(TD, "            RwUInt32 t2;\n" + TD), (S2, "            t2 = tempSize = " + E + ";\n")],
 "comma": [(S2, "            tempSize = (numOutputs, " + E + ");\n")],
 "copy": [(TD, TD + "            RwUInt32 t2;\n"), (S2, "            t2 = " + E + ";\n            tempSize = t2;\n")],
 "copyb": [(TD, "            RwUInt32 t2;\n" + TD), (S2, "            t2 = " + E + ";\n            tempSize = t2;\n")],
 "m1chain": [(TD, TD + "            RwUInt32 t2;\n"), (M1, "            tempSize = t2 = sortSize + tempSize;\n")],
 "m1copy": [(TD, TD + "            RwUInt32 t2;\n"), (M1, "            t2 = sortSize + tempSize;\n"), (S2, S2.replace("+ tempSize;", "+ t2;"))],
 "m1copyb": [(TD, "            RwUInt32 t2;\n" + TD), (M1, "            t2 = sortSize + tempSize;\n"), (S2, S2.replace("+ tempSize;", "+ t2;"))],
 "tern": [(S2, "            tempSize = pipeline->numNodes ? " + E + " : tempSize;\n")],
}
