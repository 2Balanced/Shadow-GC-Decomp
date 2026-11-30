"""Wave 44 (w5): fn_8049D934: the first loop's stride as a variable of its own, while loops."""
SCORE = ["fn_8049D934"]
DECL = """    u32 j;
    u32 numClusters;
    u32 k;
"""
LOOP = """        for (j = 0; j < numClusters; j++) {
            RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;
"""
END = """                    return 0x1E;
                }
            }
        }
"""
REPL = {}
def offv(name, decl, init, step, acc="*(RxClusterDefinition **)((u8 *)nodeDef->io.clustersOfInterest + off)"):
    REPL[name] = [(DECL, decl), (LOOP, """        for (%s; j < numClusters; %s) {
            RxClusterDefinition *clusterDef = %s;
""" % (init, step, acc))]
D1 = "    u32 j;\n    u32 off;\n    u32 numClusters;\n    u32 k;\n"
D2 = "    u32 off;\n    u32 j;\n    u32 numClusters;\n    u32 k;\n"
D3 = "    u32 j;\n    u32 numClusters;\n    u32 k;\n    u32 off;\n"
for dn, d in (("1", D1), ("2", D2), ("3", D3)):
    offv("off%s_a" % dn, d, "j = 0, off = 0", "off += sizeof(RxClusterRef), j++")
    offv("off%s_b" % dn, d, "j = 0, off = 0", "j++, off += sizeof(RxClusterRef)")
    offv("off%s_c" % dn, d, "off = 0, j = 0", "off += sizeof(RxClusterRef), j++")
REPL["while"] = [(LOOP, """        j = 0;
        while (j < numClusters) {
            RxClusterDefinition *clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;
"""), (END, """                    return 0x1E;
                }
            }
            j++;
        }
""")]
REPL["ptradd"] = [(LOOP, """        for (j = 0; j < numClusters; j++) {
            RxClusterDefinition *clusterDef = (nodeDef->io.clustersOfInterest + j)->clusterDef;
""")]
REPL["kfirst"] = [(LOOP, """        for (j = 0; j < numClusters; j++) {
            RxClusterDefinition *clusterDef;
            k = j + 1;
            clusterDef = nodeDef->io.clustersOfInterest[j].clusterDef;
"""), ("            for (k = j + 1; k < numClusters; k++) {\n                RxClusterDefinition *other", "            for (; k < numClusters; k++) {\n                RxClusterDefinition *other")]
