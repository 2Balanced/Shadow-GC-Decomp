"""Wave 55 (R1): fn_8049C1E0: a scalar-replaced local struct's field is numbered with the
optimizer's values (v139 for the temporary size, above every declared local): the block-size
loop's node definition (colsim: v39 above v44.5) as such a field, alone and with the sizes."""
SCORE = ["fn_8049C1E0"]
NL = chr(10)
LOOP = ("            for (i = 0; i < pipeline->numNodes; i++) {" + NL +
        "                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;" + NL +
        "                if (def->pipelineNodePrivateDataSize != 0) {" + NL +
        "                    blockSize += def->pipelineNodePrivateDataSize;" + NL +
        "                }" + NL +
        "                blockSize += def->numClustersOfInterest * sizeof(RwUInt32);" + NL +
        "            }" + NL)
def loop(decl_in, pfx):
    s = ("            for (i = 0; i < pipeline->numNodes; i++) {" + NL + decl_in +
         "                %sdef = pipeline->nodes[i].nodeDef;" % pfx + NL +
         "                if (%sdef->pipelineNodePrivateDataSize != 0) {" % pfx + NL +
         "                    blockSize += %sdef->pipelineNodePrivateDataSize;" % pfx + NL +
         "                }" + NL +
         "                blockSize += %sdef->numClustersOfInterest * sizeof(RwUInt32);" % pfx + NL +
         "            }" + NL)
    return s
SORTDECL = "            RwUInt32 sortSize;" + NL
REPL = {"base": []}
REPL["d_blk"] = [(LOOP, loop("                struct { RwDlNodeDefinition *def; } d;" + NL, "d."))]
REPL["d_fn"] = [(LOOP, loop("", "d.")), (SORTDECL, SORTDECL + "            struct { RwDlNodeDefinition *def; } d;" + NL)]
REPL["d_fn0"] = [(LOOP, loop("", "d.")), ("            RwDlTopSortData *sortDst;" + NL, "            struct { RwDlNodeDefinition *def; } d;" + NL + "            RwDlTopSortData *sortDst;" + NL)]
REPL["d_arr"] = [(LOOP, loop("                RwDlNodeDefinition *d[1];" + NL, "d[0]").replace("d[0]def", "d[0]"))]
import re as _re
def _fieldify(pairs, names, decl):
    out = []
    for old, new in pairs:
        out.append((old, new))
    return out
# combine d_blk with the sizes as struct fields (whole-function substitution)
import os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), "..", "src", "RenderWare", "RwPowerPipe.c"), encoding="utf-8").read()
_a = _src.index("RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {")
_b = _src.index("fail:" + NL + "    fn_8049BA30(pipeline, pipeline);", _a)
FN = _src[_a:_b]
for combo in (["blockSize"], ["tempSize"], ["tempSize", "blockSize"], ["blockSize", "tempSize"]):
    for dform in ("blk", "fn"):
        t = FN
        for n in combo:
            t = t.replace("            RwUInt32 %s;" % n + NL, "", 1)
            t = _re.sub(r"\b%s\b" % n, "sz.%s" % n, t)
        fields = "".join("RwUInt32 %s; " % c for c in combo)
        dd = "struct { RwDlNodeDefinition *def; } d;" + NL
        t = t.replace(SORTDECL, SORTDECL + "            struct { %s} sz;" % fields + NL + ("            " + dd if dform == "fn" else ""), 1)
        lp = LOOP
        for n in combo:
            lp = lp.replace(n, "sz." + n)
        t = t.replace(lp, loop("                " + dd if dform == "blk" else "", "d.").replace("blockSize", "sz.blockSize" if "blockSize" in combo else "blockSize"))
        REPL["d%s_%s" % (dform, "_".join(c[:2] for c in combo))] = [(FN, t)]
