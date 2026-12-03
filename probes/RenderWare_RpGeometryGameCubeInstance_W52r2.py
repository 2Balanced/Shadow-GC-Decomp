"""Wave 52 (R2): fn_8046C0D4 from R5's inline-loop shape (build/t/geo_e.c = W51r5e base_e):
colsim wants the inline counter (v66) numbered between data and instSize, or instSize above it."""
SCORE = ["fn_8046C0D4"]
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
E = open("build/t/geo_e.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def R(*pairs):
    f = E
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(orig, f)]
T0 = "    instSize = size;\n"
T1 = "    fn_80394F2C();\n    return entry;\n"
REPL = {
 "base": R(),
 "blk": R(("    s32 instSize;\n    u32 k;\n", "    u32 k;\n"), (T0, "    {\n    s32 instSize;\n    instSize = size;\n"), (T1, "    }\n" + T1)),
 "blk_end": R(("    s32 instSize;\n    u32 k;\n", "    u32 k;\n"), (T0, "    {\n    s32 instSize;\n    instSize = size;\n"), (T1, T1 + "    }\n")),
 "blk_u32": R(("    s32 instSize;\n    u32 k;\n", "    u32 k;\n"), (T0, "    {\n    u32 instSize;\n    instSize = size;\n"), (T1, "    }\n" + T1)),
 "blk_k": R(("    s32 instSize;\n    u32 k;\n", "    s32 instSize;\n"), ("    k = 0;\n    GeometryMeshLists(", "    {\n    u32 k;\n    k = 0;\n    GeometryMeshLists("), ("&listSize, k);\n", "&listSize, k);\n    }\n")),
 "blk_k0": R(("    s32 instSize;\n    u32 k;\n", "    s32 instSize;\n"), ("    k = 0;\n    GeometryMeshLists(", "    {\n    u32 k = 0;\n    GeometryMeshLists("), ("&listSize, k);\n", "&listSize, k);\n    }\n")),
 "nok": R(("    s32 instSize;\n    u32 k;\n", "    s32 instSize;\n"), ("    k = 0;\n", ""), ("&listSize, k);", "&listSize, 0);")),
}
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4("
INL1 = "static inline s32 InstanceSize(u32 s) {\n    return s;\n}\n\n"
INL2 = "static inline s32 InstanceSize(u32 s) {\n    s32 r;\n    r = s;\n    return r;\n}\n\n"
INL3 = "static inline void InstanceSize(s32 *r, u32 s) {\n    *r = s;\n}\n\n"
INL4 = "static inline s32 InstanceSize(s32 s) {\n    return s;\n}\n\n"
REPL.update({
 "cp1": R((A, INL1 + A), (T0, "    instSize = InstanceSize(size);\n")),
 "cp2": R((A, INL2 + A), (T0, "    instSize = InstanceSize(size);\n")),
 "cp3": R((A, INL3 + A), (T0, "    InstanceSize(&instSize, size);\n")),
 "cp4": R((A, INL4 + A), (T0, "    instSize = InstanceSize(size);\n")),
 "cp1m": R((A, INL1 + A), ("    memset(instData, 0, size);\n", "    memset(instData, 0, size);\n    instSize = InstanceSize(size);\n"), (T0, "")),
})
# The tail from the size copy on as one inline: the counter and the size copy as its last two
# by-value parameters (numbered in order, ahead of the inline's own offset and mesh indices).
FA = E.index(A)
FB = E.index("#pragma opt_dead_assignments reset", FA)
F = E[FA:FB]
G0 = E.index("static inline void GeometryMeshLists(")
GML = E[G0:FA]
TAILS = F.index(T0)
TAILE = F.index(T1)
def tail_inl(params_kz, locs, ksig, caller_k):
    body = F[TAILS:TAILE]
    body = body.replace("    instSize = size;\n", "")
    body = body.replace("    k = 0;\n", "")
    loop0 = body.index("    GeometryMeshLists(")
    loop1 = body.index("\n", loop0) + 1
    LOOPB = GML[GML.index("    for (offset = 0;"):GML.rindex("}\n")]
    LOOPB = LOOPB.replace("*lists", "(*lists)").replace("(*(*lists))", "(*lists)").replace("*data", "(*data)").replace("*listSize", "(*listSize)")
    body = body[:loop0] + LOOPB + body[loop1:]
    for v in ("instData", "header", "lists", "data", "end"):
        body = re.sub(r"\b%s\b" % v, "(*%s)" % v, body)
    body = body.replace("(*(*lists))", "(*lists)").replace("(*(*data))", "(*data)")
    body = re.sub(r"\(\*\((\*\w+)\)\)", r"(\1)", body)
    body = body.replace("&arrays", "arrays").replace("RPMESHES(geom->mesh) + offset", "RPMESHES(geom->mesh) + offset")
    sig = ("RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeArrays *arrays, u16 **indices, RwResEntry *entry, "
           "u8 **instData, RwGameCubeInstHeader **header, RwGameCubeDisplayList **lists, u8 **data, u32 *end, u32 *size, "
           "u32 headerSize, u32 listsSize, u32 primitive, u32 *listSize, %s" % params_kz)
    body = body.replace("memset((*instData), 0, size)", "memset((*instData), 0, *size)")
    inl = "static inline void InstanceLists(%s) {\n%s\n%s}\n\n" % (sig, locs, body)
    call = "    InstanceLists(geom, desc, &arrays, indices, entry, &instData, &header, &lists, &data, &end, &size, headerSize, listsSize, primitive, &listSize, %s);\n" % caller_k
    nf = F[:TAILS] + caller_k_pre + call + "    fn_80394F2C();\n    return entry;\n}\n"
    nf = nf.replace("    s32 instSize;\n", "")
    return inl, nf
import re
caller_k_pre = "    k = 0;\n"
def TV(params_kz, locs, args):
    inl, nf = tail_inl(params_kz, locs, None, args)
    return [(orig, E[:FA] + inl + nf + E[FB:])]
REPL.update({
 "t_kz": TV("u32 k, s32 instSize", "    u32 offset;\n    u16 *meshIndices;\n", "k, size"),
 "t_zk": TV("s32 instSize, u32 k", "    u32 offset;\n    u16 *meshIndices;\n", "size, k"),
})
import itertools
LD = {"k": "    u32 k;\n", "z": "    s32 instSize;\n", "o": "    u32 offset;\n", "m": "    u16 *meshIndices;\n"}
def TL(order, zfirst=True, kinit="for (k = 0, offset = 0;"):
    inl, nf = tail_inl("u32 dummy", "".join(LD[c] for c in order), None, "0")
    inl = inl.replace(", u32 dummy)", ")").replace("for (offset = 0;", kinit)
    if zfirst:
        inl = inl.replace("    (*instData) = (u8 *)(entry + 1);\n", "    instSize = *size;\n    (*instData) = (u8 *)(entry + 1);\n", 1)
    else:
        inl = inl.replace("    memset((*instData), 0, *size);\n", "    instSize = *size;\n    memset((*instData), 0, *size);\n", 1)
    nf = nf.replace(", 0);\n    fn_80394F2C", ");\n    fn_80394F2C").replace("    k = 0;\n", "").replace("    u32 k;\n", "")
    return [(orig, E[:FA] + inl + nf + E[FB:])]
for p in itertools.permutations("kzom"):
    REPL["L_" + "".join(p)] = TL("".join(p))
REPL["L_kzom_b"] = TL("kzom", False)
