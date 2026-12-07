"""Wave 55 (R1): fn_8049C1E0: local-struct fields (scalar-replaced, numbered in the optimizer's band
in field order) for ordered subsets of {def, blockSize, tempSize, sortSize, lockSize}."""
import itertools, os, re
SCORE = ["fn_8049C1E0"]
NL = chr(10)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPowerPipe.c"), encoding="utf-8").read()
_a = _src.index("RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {")
_b = _src.index("fail:" + NL + "    fn_8049BA30(pipeline, pipeline);", _a)
FN = _src[_a:_b]
SORTDECL = "            RwUInt32 sortSize;" + NL
DEFDECL = "                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;" + NL
LOOPHEAD = "            for (i = 0; i < pipeline->numNodes; i++) {" + NL + DEFDECL
TYPES = {"def": "RwDlNodeDefinition *", "blockSize": "RwUInt32 ", "tempSize": "RwUInt32 ",
         "sortSize": "RwUInt32 ", "lockSize": "RwUInt32 "}
# only the block-size loop's def (the first loop with DEFDECL)
_i0 = FN.index(LOOPHEAD)
_i1 = FN.index("            blockSize += (numClusters - 1) * 0x1C + 0x30;", _i0)


def make(order, placement):
    t = FN
    pre, loop, post = t[:_i0], t[_i0:_i1], t[_i1:]
    for n in order:
        if n == "def":
            loop = loop.replace(DEFDECL, "                sz.def = pipeline->nodes[i].nodeDef;" + NL)
            loop = re.sub(r"\bdef\b(?!\s*=)", "sz.def", loop).replace("sz.sz.def", "sz.def")
            continue
        decl = "            RwUInt32 %s;" % n + NL
        pre = pre.replace(decl, "", 1)
        pre = re.sub(r"\b%s\b" % n, "sz." + n, pre)
        loop = re.sub(r"\b%s\b" % n, "sz." + n, loop)
        post = re.sub(r"\b%s\b" % n, "sz." + n, post)
    t = pre + loop + post
    fields = "".join("%s%s; " % (TYPES[n], n) for n in order)
    sd = "            struct { %s} sz;" % fields + NL
    if placement == "last":
        if "sortSize" in order:
            t = t.replace("            RwUInt32 i;" + NL, "            RwUInt32 i;" + NL + sd, 1) if "            RwUInt32 i;" + NL in t else t.replace("            RwInt32 i;" + NL, "            RwInt32 i;" + NL + sd, 1)
        else:
            t = t.replace(SORTDECL, SORTDECL + sd, 1)
    else:
        t = t.replace("            RwDlTopSortData *sortDst;" + NL, sd + "            RwDlTopSortData *sortDst;" + NL, 1)
    return [(FN, t)]


REPL = {"base": []}
names = ["def", "blockSize", "tempSize", "sortSize", "lockSize"]
for k in (1, 2, 3):
    for order in itertools.permutations(names, k):
        for pl in ("last", "first"):
            REPL["%s_%s" % (pl[0], "".join(n[:2] for n in order))] = make(order, pl)
