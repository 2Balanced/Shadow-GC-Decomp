"""Wave 55 (R1): fn_8049C1E0 from W55R1g l_debl_c1 (20 rows): colsim --greedy finds every retail
register with the block size numbered above the cluster products (183.3) and the private-size load
just above the node definition (137.3). Struct fields are numbered in field order in one band, so
the private size and the products (or their sum) become fields ahead of the block size."""
import os, itertools
SCORE = ["fn_8049C1E0"]
NL = chr(10)
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwPowerPipe_W55R1g.py"), encoding="utf-8").read())
V = REPL["l_debl_c1"][0][1]
SD = "            struct { RwDlNodeDefinition *def; RwUInt32 blockSize; } sz;" + NL
PRIV_OLD = ("                if (sz.def->pipelineNodePrivateDataSize != 0) {" + NL +
            "                    sz.blockSize += sz.def->pipelineNodePrivateDataSize;" + NL)
PRIV_NEW = ("                sz.priv = sz.def->pipelineNodePrivateDataSize;" + NL +
            "                if (sz.priv != 0) {" + NL +
            "                    sz.blockSize += sz.priv;" + NL)
TS_OLD = ("            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +" + NL +
          "                       pipeline->numNodes * numClusters * 16 + tempSize;" + NL)
TS = {
 "n": None,
 "c": ("            sz.chase = pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16;" + NL +
       "            tempSize = pipeline->numNodes * 20 + sz.chase + tempSize;" + NL, ["chase"]),
 "p": ("            sz.p36 = pipeline->numNodes * numClusters * 36;" + NL +
       "            sz.p16 = pipeline->numNodes * numClusters * 16;" + NL +
       "            tempSize = pipeline->numNodes * 20 + sz.p36 + sz.p16 + tempSize;" + NL, ["p36", "p16"]),
 "pc": ("            sz.p36 = pipeline->numNodes * numClusters * 36;" + NL +
        "            sz.p16 = pipeline->numNodes * numClusters * 16;" + NL +
        "            sz.chase = sz.p36 + sz.p16;" + NL +
        "            tempSize = pipeline->numNodes * 20 + sz.chase + tempSize;" + NL, ["p36", "p16", "chase"]),
}
assert SD in V and PRIV_OLD in V and TS_OLD in V
REPL = {}
for pk in (0, 1):
    for tk, tv in TS.items():
        extra = (["priv"] if pk else []) + (tv[1] if tv else [])
        if not extra:
            continue
        t0 = V
        if pk:
            t0 = t0.replace(PRIV_OLD, PRIV_NEW)
        if tv:
            t0 = t0.replace(TS_OLD, tv[0])
        perms = list(itertools.permutations(extra))[:6]
        for pi, perm in enumerate(perms):
            for bl in ("last", "mid"):
                order = ["def"] + list(perm) + ["blockSize"] if bl == "last" else ["def", "blockSize"] + list(perm)
                if bl == "mid" and pi > 0:
                    continue
                fields = "".join(("RwDlNodeDefinition *%s; " if f == "def" else "RwUInt32 %s; ") % f for f in order)
                t = t0.replace(SD, "            struct { %s} sz;" % fields + NL)
                REPL["p%d_%s_%d_%s" % (pk, tk, pi, bl)] = [(FN, t)]
# the block size's first statement moved ahead of the temporary size's sums (fields numbered in
# reverse order of first appearance?)
B0 = "            sz.blockSize = numClusters * 8;" + NL
ANCH = "            tempSize = sortSize + tempSize;" + NL
ANCH2 = "            tempSize = RwDlOutputSizes(pipeline, tempSize);" + NL
REPL2 = {}
for k, v in list(REPL.items()):
    t = v[0][1]
    if B0 not in t:
        continue
    t1 = t.replace(B0, "").replace(ANCH, B0 + ANCH)
    REPL2[k + "_b1"] = [(FN, t1)]
    t2 = t.replace(B0, "").replace(ANCH2, B0 + ANCH2)
    REPL2[k + "_b2"] = [(FN, t2)]
REPL = REPL2
