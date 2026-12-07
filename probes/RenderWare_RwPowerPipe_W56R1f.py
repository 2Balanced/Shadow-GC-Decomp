"""Wave 56 (R1): fn_8049C1E0, the chase products as declared locals (numbered below the block
size when declared after it), with propagation off so they stay variables."""
NL = chr(10)
SCORE = ["fn_8049C1E0"]
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
TS = ("            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +" + NL +
      "                       pipeline->numNodes * numClusters * 16 + tempSize;" + NL)
DS = "            RwUInt32 sortSize;" + NL
FN = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {"
END = "fail:" + NL + "    fn_8049BA30(pipeline, pipeline);" + NL + "    return NULL;" + NL + "}" + NL
p36 = "pipeline->numNodes * numClusters * 36"; p16 = "pipeline->numNodes * numClusters * 16"
TSV = {
 "ab": ("            a = %s;" % p36 + NL + "            b = %s;" % p16 + NL +
        "            tempSize = pipeline->numNodes * 20 + a + b + tempSize;" + NL, ["a", "b"]),
 "abc": ("            a = %s;" % p36 + NL + "            b = %s;" % p16 + NL + "            chase = a + b;" + NL +
        "            tempSize = pipeline->numNodes * 20 + chase + tempSize;" + NL, ["a", "b", "chase"]),
 "abc2": ("            a = %s;" % p36 + NL + "            b = %s;" % p16 + NL + "            a += b;" + NL +
        "            tempSize = pipeline->numNodes * 20 + a + tempSize;" + NL, ["a", "b"]),
 "c": ("            chase = %s + %s;" % (p36, p16) + NL +
        "            tempSize = pipeline->numNodes * 20 + chase + tempSize;" + NL, ["chase"]),
}
REPL = {}
import itertools
for k, (ts, names) in TSV.items():
    for perm in itertools.permutations(names):
        decl = "".join("            RwUInt32 %s;" % n + NL for n in perm)
        for where in ("end", "beforebs"):
            if where == "end":
                r = [(DS, DS + decl)]
            else:
                r = [("            RwUInt32 blockSize;" + NL, decl + "            RwUInt32 blockSize;" + NL)]
            for pr in ("none", "prop"):
                rr = list(r) + [(TS, ts), (CMP, CMP2)]
                if pr == "prop":
                    rr += [(FN, "#pragma opt_propagation off" + NL + FN), (END, END + "#pragma opt_propagation reset" + NL)]
                REPL["%s_%s_%s_%s" % (k, "".join(perm), where, pr)] = rr
