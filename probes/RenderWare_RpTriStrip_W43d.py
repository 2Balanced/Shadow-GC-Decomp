r'''RenderWare/RpTriStrip.c (wave 43): fn_8045E904 (the strip builder): declaration orders.'''
import itertools
D0 = '''    RpBuildMeshTriangle **sorted;
    RpMesh **meshes;
    TriStripGroup *groups;
    TriStripList *stripHead;
    u32 numMaterials;
    u32 numGroups;
    u16 numMeshes = 0;
    u32 i;
'''
DECL = {
    "s": "    RpBuildMeshTriangle **sorted;\n",
    "m": "    RpMesh **meshes;\n",
    "g": "    TriStripGroup *groups;\n",
    "h": "    TriStripList *stripHead;\n",
    "a": "    u32 numMaterials;\n",
    "n": "    u32 numGroups;\n",
    "c": "    u16 numMeshes = 0;\n",
    "i": "    u32 i;\n",
}
REPL = {}
for order in ["scmghani", "scmgnahi", "scmgahni", "csmghani", "scmghina", "smgcnahi", "scmgnhai", "isc mgnha".replace(" ", "")]:
    REPL["d_" + order] = [(D0, "".join(DECL[k] for k in order))]
SCORE = ["fn_8045E904"]
G0 = '''        RpBuildMeshTriangle **next = sorted;
        TriStripGroup *group = groups;
        u32 g;
        stripHead = NULL;
        for (g = 0; g < numGroups; g++, group++) {
            RpBuildMeshTriangle *copy = RwMalloc(group->numTriangles * sizeof(RpBuildMeshTriangle), 0x00010502);
            TriStripList *strip;
            for (i = 0; i < group->numTriangles; i++) {
                copy[i] = **next++;
            }
            fn_8045D898(copy, group->numTriangles, &stripHead, mode);'''
G1 = '''        RpBuildMeshTriangle **next = sorted;
        u32 g;
        stripHead = NULL;
        for (g = 0; g < numGroups; g++) {
            RpBuildMeshTriangle *copy = RwMalloc(groups[g].numTriangles * sizeof(RpBuildMeshTriangle), 0x00010502);
            TriStripList *strip;
            for (i = 0; i < groups[g].numTriangles; i++) {
                copy[i] = **next++;
            }
            fn_8045D898(copy, groups[g].numTriangles, &stripHead, mode);'''
M0 = "                mesh->material = group->material;\n"
M1 = "                mesh->material = groups[g].material;\n"
G2 = G1.replace("RpBuildMeshTriangle **next = sorted;", "u32 k = 0;").replace("copy[i] = **next++;", "copy[i] = *sorted[k++];")
G3 = G0.replace("RpBuildMeshTriangle **next = sorted;", "u32 k = 0;").replace("copy[i] = **next++;", "copy[i] = *sorted[k++];")
G4 = G0.replace("""            for (i = 0; i < group->numTriangles; i++) {
                copy[i] = **next++;
            }""", """            for (i = 0; i < group->numTriangles; next++, i++) {
                copy[i] = **next;
            }""")
G5 = G0.replace("""        u32 g;
        stripHead = NULL;
        for (g = 0; g < numGroups; g++, group++) {""", """        u32 g;
        for (stripHead = NULL, g = 0; g < numGroups; g++, group++) {""")
G6 = G0.replace("""        u32 g;
        stripHead = NULL;
        for (g = 0; g < numGroups; g++, group++) {""", """        u32 g = 0;
        stripHead = NULL;
        for (; g < numGroups; g++, group++) {""")
REPL["grp_idx"] = [(G0, G1), (M0, M1)]
REPL["grp_idx_k"] = [(G0, G2), (M0, M1)]
REPL["ptr_k"] = [(G0, G3)]
REPL["inc_order"] = [(G0, G4)]
REPL["head_in_for"] = [(G0, G5)]
REPL["g_init"] = [(G0, G6)]
for order in itertools.permutations("scmg"):
    o = "".join(order) + "hani"
    REPL["gi_" + o] = [(G0, G1), (M0, M1), (D0, "".join(DECL[k] for k in o))]
for o in ["scmgahni", "scmganhi", "scmgnahi", "scmgniha", "ascmgnhi", "nascmghi"]:
    REPL["gi_" + o] = [(G0, G1), (M0, M1), (D0, "".join(DECL[k] for k in o))]
