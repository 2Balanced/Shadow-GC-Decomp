"""Wave 56 (R1): fn_8049C1E0, colsim's 183.x slot for the block size is where the first block-size
statement's temporary is created: the first term through inline functions of several shapes."""
NL = chr(10)
SCORE = ["fn_8049C1E0"]
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
B0 = "            blockSize = numClusters * 8;" + NL
FN = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {"
INL = {
 "i1": ("static inline RwUInt32 RwDlSize8(RwUInt32 n) { return n * 8; }", "RwDlSize8(numClusters)"),
 "i2": ("static inline RwUInt32 RwDlSize8(RwUInt32 n) { RwUInt32 s = n * 8; return s; }", "RwDlSize8(numClusters)"),
 "i3": ("static inline RwUInt32 RwDlSize8(RwUInt32 n) { RwUInt32 s; s = n * 8; return s; }", "RwDlSize8(numClusters)"),
 "i4": ("static inline RwUInt32 RwDlSize8(RwDlPipeline *p, RwUInt32 n) { return n * 8; }", "RwDlSize8(pipeline, numClusters)"),
 "i5": ("static inline RwUInt32 RwDlSize8(RwUInt32 n) { n *= 8; return n; }", "RwDlSize8(numClusters)"),
 "i6": ("static inline RwUInt32 RwDlSize8(RwUInt32 n) { return n * 4 * 2; }", "RwDlSize8(numClusters)"),
}
REPL = {}
for k, (d, call) in INL.items():
    for c in (0, 1):
        r = [(FN, d + NL + NL + FN), (B0, "            blockSize = " + call + ";" + NL)]
        if c:
            r.append((CMP, CMP2))
        REPL[k + ("_pe" if c else "")] = r
