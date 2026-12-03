"""Wave 52 (R2): fn_80450938 - retail steps the list cursor after the strength-reduced mesh offset."""
SCORE = ["fn_80450938"]
orig = open("src/RenderWare/RpSkinGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = orig.index("R2ResEntry *fn_80450938(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {\n")
B = orig.index("#pragma opt_dead_assignments reset", A)
F = orig[A:B]
def R(*pairs):
    f = F
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(F, f)]
M0 = "        mesh = &((R2Mesh *)(geometry->mesh + 1))[i];\n"
N0 = "                    ((R2Mesh *)(geometry->mesh + 1))[i].numIndices, 0,\n"
L0 = "        data += listSize;\n        lists++;\n"
REPL = {
 "base": [],
 "lk": R(("fn_8046B0E0((u8 *)lists, i,", "fn_8046B0E0((u8 *)&lists[i], i,"), ("fn_8046E594(desc, (u8 *)lists,", "fn_8046E594(desc, (u8 *)&lists[i],"), (L0, "        data += listSize;\n")),
 "off": R(("    R2Mesh *mesh;\n", "    R2Mesh *mesh;\n    u32 offset;\n"), ("    for (i = 0; i < geometry->mesh->numMeshes; i++) {\n        mesh =", "    for (i = 0, offset = 0; i < geometry->mesh->numMeshes; i++) {\n        mesh ="),
         (M0, "        mesh = (R2Mesh *)((u8 *)(geometry->mesh + 1) + offset);\n"), (N0, "                    ((R2Mesh *)((u8 *)(geometry->mesh + 1) + offset))->numIndices, 0,\n"),
         (L0, "        data += listSize;\n        offset += sizeof(R2Mesh);\n        lists++;\n")),
 "mp": R(("    R2Mesh *mesh;\n", "    R2Mesh *mesh;\n    R2Mesh *meshes;\n"), ("    lists = (R2DisplayList *)(instData + headerSize);\n", "    meshes = (R2Mesh *)(geometry->mesh + 1);\n    lists = (R2DisplayList *)(instData + headerSize);\n")),
 "ordl": R((L0, "        lists++;\n        data += listSize;\n")),
}
import itertools
TAIL = open("build/t/skin_tail.txt").read()
T0 = F.index("    instSize = size;\n")
T1 = F.index("    fn_80394F2C();\n")
LD = {"k": "    u32 k;\n", "z": "    s32 instSize;\n", "o": "    u32 offset;\n"}
def TV(order, pragma_full=False):
    inl = TAIL.replace("@@LOCALS@@\n", "".join(LD[c] for c in order) + "\n")
    f = F[:T0] + ("    SkinInstanceData(geometry, skin, desc, &arrays, indices, entry, &instData, &header, &lists, &data, &end,\n"
                  "                     &size, headerSize, listsSize, primitive, &listSize, &slots, &mesh);\n") + F[T1:]
    f = f.replace("    s32 instSize;\n", "")
    o = orig.replace(F, f)
    o = o.replace("/* fn_8046C0D4 for a skinned geometry", inl + "/* fn_8046C0D4 for a skinned geometry", 1)
    return [(orig, o)]
REPL = {"t_" + "".join(p): TV("".join(p)) for p in itertools.permutations("kzo")}
S = "static inline void SkinInstanceData("
REPL = {"ims_" + "".join(p): [(orig, TV("".join(p))[0][1].replace(S, "#pragma inline_max_size(4096)\n" + S))] for p in ("kzo", "zko")}
LOOP0 = F.index("    for (i = 0; i < geometry->mesh->numMeshes; i++) {\n        mesh =")
LOOP1 = F.index("    fn_8046F208(")
LB = TAIL[TAIL.index("    for (k = 0, offset = 0;"):TAIL.index("    fn_8046F208(")]
LINL = ("static inline void SkinMeshLists(R2Geometry *geometry, R2Skin *skin, u32 desc, u16 **indices,\n"
        "                                 R2DisplayList **lists, u8 **data, u32 primitive, u32 *listSize, u16 **slots,\n"
        "                                 R2Mesh **mesh) {\n@@L@@\n" + LB + "}\n\n")
def LV(order):
    inl = LINL.replace("@@L@@\n", "".join(LD[c] for c in order) + "\n")
    f = F[:LOOP0] + "    SkinMeshLists(geometry, skin, desc, indices, &lists, &data, primitive, &listSize, &slots, &mesh);\n" + F[LOOP1:]
    o = orig.replace(F, f).replace("/* fn_8046C0D4 for a skinned geometry", inl + "/* fn_8046C0D4 for a skinned geometry", 1)
    return [(orig, o)]
REPL["l_ko"] = LV("ko"); REPL["l_ok"] = LV("ok")
def LP(locs, call, kinit="for (offset = 0;", extra=""):
    inl = LINL.replace("R2Mesh **mesh) {", "R2Mesh **mesh, u32 k) {").replace("@@L@@\n", locs + "\n").replace("for (k = 0, offset = 0;", kinit)
    f = F[:LOOP0] + extra + "    SkinMeshLists(geometry, skin, desc, indices, &lists, &data, primitive, &listSize, &slots, &mesh, %s);\n" % call + F[LOOP1:]
    o = orig.replace(F, f).replace("/* fn_8046C0D4 for a skinned geometry", inl + "/* fn_8046C0D4 for a skinned geometry", 1)
    return [(orig, o)]
REPL = {
 "p0": LP("    u32 offset;\n", "0"),
 "pi": LP("    u32 offset;\n", "i", extra="    i = 0;\n"),
}
MI0 = "        SkinMeshIndexLists(geometry, indices, *slots, (*mesh)->indices);\n"
MI1 = "        meshIndices = (*mesh)->indices;\n        SkinMeshIndexLists(geometry, indices, *slots, meshIndices);\n"
def LPM(locs):
    (o, f), = LP(locs, "i", extra="    i = 0;\n")
    return [(o, f.replace(MI0, MI1, 1))]
REPL = {"mo": LPM("    u16 *meshIndices;\n    u32 offset;\n"), "om": LPM("    u32 offset;\n    u16 *meshIndices;\n")}
