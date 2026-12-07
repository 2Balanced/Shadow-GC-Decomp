"""Wave 56 (R1): fn_8049C1E0, colsim wants the block size numbered right after the temporary
size's statement (183.5, where `blockSize = numClusters * 8` would create a back-end temporary):
types and casts that might make the first statement compute into a temporary and copy it."""
NL = chr(10)
SCORE = ["fn_8049C1E0"]
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
D = "            RwUInt32 blockSize;" + NL
B0 = "            blockSize = numClusters * 8;" + NL
NC = "            RwUInt32 numClusters;" + NL
V = {
 "bs_i": [(D, "            RwInt32 blockSize;" + NL)],
 "bs_ul": [(D, "            unsigned long blockSize;" + NL)],
 "bs_l": [(D, "            long blockSize;" + NL)],
 "nc_i": [(NC, "            RwInt32 numClusters;" + NL)],
 "nc_i_bs_i": [(NC, "            RwInt32 numClusters;" + NL), (D, "            RwInt32 blockSize;" + NL)],
 "nc_ul": [(NC, "            unsigned long numClusters;" + NL)],
 "cast_i": [(B0, "            blockSize = (RwInt32)(numClusters * 8);" + NL)],
 "cast_i2": [(B0, "            blockSize = (RwInt32)numClusters * 8;" + NL)],
 "cast_ul": [(B0, "            blockSize = (unsigned long)numClusters * 8;" + NL)],
 "cast_s": [(B0, "            blockSize = numClusters * sizeof(RwUInt32) * 2;" + NL)],
 "cast_u8": [(B0, "            blockSize = numClusters * (RwUInt32)8;" + NL)],
 "shift": [(B0, "            blockSize = numClusters << 3;" + NL)],
}
REPL = {}
for k, v in V.items():
    REPL[k] = v + [(CMP, CMP2)]
    REPL[k + "_c"] = list(v)
