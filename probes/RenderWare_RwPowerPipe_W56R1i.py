"""Wave 56 (R1): fn_8049C1E0, colsim (full retail want map, build/t/hyp13.py) needs, in push order:
tempSize < def, tempSize < blockSize, tempSize < the chase products < blockSize, sortSize < blockSize.
Here: the block size started from zero (`+=` of a temporary), def at function scope ahead of
tempSize, tempSize declared last."""
NL = chr(10)
SCORE = ["fn_8049C1E0"]
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
B0 = "            blockSize = numClusters * 8;" + NL
DT = "            RwUInt32 tempSize;" + NL
DS = "            RwUInt32 sortSize;" + NL
DEFL = "                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;" + NL
DEFL2 = "                def = pipeline->nodes[i].nodeDef;" + NL
V = {
 "z1": [(B0, "            blockSize = 0;" + NL + "            blockSize += numClusters * 8;" + NL)],
 "z2": [("            RwUInt32 blockSize;" + NL, "            RwUInt32 blockSize = 0;" + NL),
        (B0, "            blockSize += numClusters * 8;" + NL)],
 "dt": [(DT, ""), (DS, DS + "            RwDlNodeDefinition *def;" + NL + DT), (DEFL, DEFL2)],
 "dt2": [(DT, ""), ("            RwUInt32 numOutputs = 0;" + NL, "            RwDlNodeDefinition *def;" + NL + "            RwUInt32 numOutputs = 0;" + NL), (DS, DS + DT), (DEFL, DEFL2)],
}
V["z1dt"] = V["z1"] + V["dt"]
V["z2dt"] = V["z2"] + V["dt"]
REPL = {}
for k, v in V.items():
    REPL[k] = v + [(CMP, CMP2)]
    REPL[k + "_c"] = list(v)
