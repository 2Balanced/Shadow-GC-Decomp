# Wave 44: RwStreamReadChunkHeaderInfo (fn_8047D94C): retail's inlined copies keep their arguments
# in variables (li r4,12; srwi. r4,r4,2 and the null tests of the locals' addresses). Callees that
# write to their parameters (so the inliner must make temporaries), the caller passing pointer
# variables, and copy propagation / dead code off in the caller.
import os, itertools
NL = chr(10)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwStreamChunk.c"), encoding="utf-8").read()
def fn(head):
    a = _src.index(head); b = _src.index(NL + "}" + NL, a) + 3
    return _src[a:b]
OLD = fn("RwStream *fn_8047D94C(RwStream *stream, R5ChunkHeaderInfo *headerInfo) {")
OLD3 = fn("void *fn_8047D254(void *mem, u32 size) {")
SCORE = ["fn_8047D94C", "fn_8047CDB4", "fn_8047D254", "fn_8047CF50", "fn_8047D5D8", "fn_8047D4D8"]
SWAP = "        v = *p;\n        *p = (v >> 24) | ((v >> 8) & 0xFF00) | ((v & 0xFF00) << 8) | (v << 24);\n        p++;\n"
D254 = {
 "asis": OLD3,
 "shr": "void *fn_8047D254(void *mem, u32 size) {\n    u32 v;\n    u32 *p = (u32 *)mem;\n\n    for (size >>= 2; size != 0; size--) {\n" + SWAP + "    }\n    return mem;\n}\n",
 "shrw": "void *fn_8047D254(void *mem, u32 size) {\n    u32 v;\n    u32 *p = (u32 *)mem;\n\n    size >>= 2;\n    while (size != 0) {\n" + SWAP + "        size--;\n    }\n    return mem;\n}\n",
 "shrn": "void *fn_8047D254(void *mem, u32 size) {\n    u32 v;\n    u32 n;\n    u32 *p = (u32 *)mem;\n\n    size >>= 2;\n    for (n = size; n != 0; n--) {\n" + SWAP + "    }\n    return mem;\n}\n",
}
CALLER = {
 "asis": OLD,
 "ptrs": OLD.replace("    if (!fn_8047CDB4(stream, &type, &length, &version, &build)) {", "    u32 *typePtr = &type;\n    u32 *lengthPtr = &length;\n    u32 *versionPtr = &version;\n    u32 *buildPtr = &build;\n\n    if (!fn_8047CDB4(stream, typePtr, lengthPtr, versionPtr, buildPtr)) {").replace("    u32 *typePtr", "@@").replace("    u32 type;\n    u32 length;\n    u32 version;\n    u32 build;\n\n", "    u32 type;\n    u32 length;\n    u32 version;\n    u32 build;\n").replace("@@", "    u32 *typePtr"),
}
PR = {"none": [], "prop": ["opt_propagation"], "dead": ["opt_dead_code"], "prop+dead": ["opt_propagation", "opt_dead_code"],
      "prop+da": ["opt_propagation", "opt_dead_assignments"], "prop+dead+da": ["opt_propagation", "opt_dead_code", "opt_dead_assignments"],
      "prop+cse": ["opt_propagation", "opt_common_subs"], "prop+life": ["opt_propagation", "opt_lifetimes"]}
REPL = {}
for dk, ck, pk in itertools.product(D254, CALLER, PR):
    new = "".join("#pragma %s off\n" % p for p in PR[pk]) + CALLER[ck] + "".join("#pragma %s reset\n" % p for p in PR[pk])
    rep = [(OLD, new)]
    if dk != "asis": rep.append((OLD3, D254[dk]))
    REPL["%s_%s_%s" % (dk, ck, pk)] = rep
