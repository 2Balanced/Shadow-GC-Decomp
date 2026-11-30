r'''RenderWare/RpTriStrip.c (wave 43): fn_8045EF64: mesh count signedness and declaration order.'''
OLD = "        size = numMeshes * sizeof(RpMesh) + buildMesh->numTriangles * 3 * sizeof(u16) + sizeof(RpMeshHeader);\n"
NEW = "        size = sizeof(RpMeshHeader) + numMeshes * sizeof(RpMesh) + buildMesh->numTriangles * 3 * sizeof(u16);\n"
D0 = "        u32 numMeshes;\n"
D1 = "        s32 numMeshes;\n"
B0 = '''            RpMesh *mesh;
            u16 *indices;
            RpBuildMeshTriangle **triangle;
'''
B1 = '''            RpBuildMeshTriangle **triangle;
            u32 j;
            RpMesh *mesh;
            u16 *indices;
'''
L0 = '''            triangle = sorted;
            i = 0;
'''
L1 = '''            triangle = sorted;
            j = 0;
'''
W0 = "            } while (++i < buildMesh->numTriangles);\n"
W1 = "            } while (++j < buildMesh->numTriangles);\n"
REPL = {
    "s": [(OLD, NEW), (D0, D1)],
    "s_decl": [(OLD, NEW), (D0, D1), (B0, B1), (L0, L1), (W0, W1)],
    "u_decl": [(OLD, NEW), (B0, B1), (L0, L1), (W0, W1)],
}
SCORE = ["fn_8045EF64"]
B2 = '''            RpBuildMeshTriangle **triangle;
            u32 j = 0;
            RpMesh *mesh;
            u16 *indices;
'''
L2 = '''            triangle = sorted;
'''
F0 = "            header->flags = 0;\n"
F1 = "            j = 0;\n            header->flags = 0;\n"
REPL["j_init"] = [(OLD, NEW), (D0, D1), (B0, B2), (L0, L2), (W0, W1)]
REPL["j_first"] = [(OLD, NEW), (D0, D1), (B0, B1), (L0, L2), (W0, W1), (F0, F1)]
TOP0 = '''    RpBuildMeshTriangle **sorted;
    u32 i;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted != NULL) {'''
TOP1 = '''    RpBuildMeshTriangle **sorted;
    RpBuildMeshTriangle **triangle;
    u32 i;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted != NULL) {'''
B3 = '''            RpMesh *mesh;
            u16 *indices;
'''
REPL["top_tri"] = [(OLD, NEW), (D0, D1), (TOP0, TOP1), (B0, B3)]
TOP2 = '''    RpBuildMeshTriangle **triangle;
    RpBuildMeshTriangle **sorted;
    u32 i;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted != NULL) {'''
REPL["top_tri2"] = [(OLD, NEW), (D0, D1), (TOP0, TOP2), (B0, B3)]
B4 = '''            RpBuildMeshTriangle **triangle;
            RpMesh *mesh;
            u16 *indices;
'''
REPL["blk_tri_i"] = [(OLD, NEW), (D0, D1), (B0, B4)]
TOPJ1 = '''    RpBuildMeshTriangle **sorted;
    RpBuildMeshTriangle **triangle;
    u32 i;
    u32 j;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted != NULL) {'''
TOPJ2 = '''    RpBuildMeshTriangle **sorted;
    u32 i;
    u32 j;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted != NULL) {'''
TOPJ3 = '''    RpBuildMeshTriangle **sorted;
    u32 j;
    u32 i;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted != NULL) {'''
B5 = '''            u32 j;
            RpBuildMeshTriangle **triangle;
            RpMesh *mesh;
            u16 *indices;
'''
REPL["fj1"] = [(OLD, NEW), (D0, D1), (TOP0, TOPJ1), (B0, B3), (L0, L1), (W0, W1)]
REPL["fj2"] = [(OLD, NEW), (D0, D1), (TOP0, TOPJ2), (B0, B4), (L0, L1), (W0, W1)]
REPL["fj3"] = [(OLD, NEW), (D0, D1), (TOP0, TOPJ3), (B0, B4), (L0, L1), (W0, W1)]
REPL["bj"] = [(OLD, NEW), (D0, D1), (B0, B5), (L0, L1), (W0, W1)]
for dname, dec in (("bi", B4), ("bj", B1)):
    var = "i" if dname == "bi" else "j"
    W = W0 if var == "i" else W1
    for pname, start, end in (("P1", "%s = 0;\n            triangle = sorted;\n" % var, ""),
                              ("P2", "triangle = sorted;\n            %s = 0;\n" % var, ""),
                              ("P3", "triangle = sorted;\n", "            %s = 0;\n" % var),
                              ("P4", "%s = 0;\n" % var, "            triangle = sorted;\n")):
        REPL[dname + pname] = [(OLD, NEW), (D0, D1), (B0, dec), (L0, end), (W0, W),
                               (F0, "            " + start + F0)]
FILL0 = '''        for (i = 0; i < buildMesh->numTriangles; i++) {
            sorted[i] = &buildMesh->meshTriangles[i];
        }
'''
FILL1 = '''        triangle = sorted;
        for (i = 0; i < buildMesh->numTriangles; i++) {
            *triangle++ = &buildMesh->meshTriangles[i];
        }
'''
FILL2 = '''        triangle = sorted;
        for (i = 0; i < buildMesh->numTriangles; i++) {
            *triangle = &buildMesh->meshTriangles[i];
            triangle++;
        }
'''
REPL["fill1"] = [(OLD, NEW), (D0, D1), (TOP0, TOP1), (B0, B3), (FILL0, FILL1)]
REPL["fill2"] = [(OLD, NEW), (D0, D1), (TOP0, TOP1), (B0, B3), (FILL0, FILL2)]
REPL["fill1b"] = [(OLD, NEW), (D0, D1), (TOP0, TOP2), (B0, B3), (FILL0, FILL1)]
import itertools
HB0 = '''            header->flags = 0;
            header->numMeshes = 1;
            mesh = (RpMesh *)(header + 1);
            indices = (u16 *)(mesh + numMeshes);
'''
ST = {"A": "            header->flags = 0;\n", "B": "            header->numMeshes = 1;\n",
      "C": "            mesh = (RpMesh *)(header + 1);\n", "D": "            indices = (u16 *)(mesh + numMeshes);\n",
      "T": "            triangle = sorted;\n"}
L3 = '''            triangle = sorted;
            i = 0;
'''
for perm in itertools.permutations("ABCDT"):
    if perm.index("C") > perm.index("D"):
        continue
    s = "".join(ST[k] for k in perm)
    REPL["o_" + "".join(perm)] = [(OLD, NEW), (D0, D1), (TOP0, TOP1), (B0, B3), (FILL0, FILL1), (L3, "            i = 0;\n"), (HB0, s)]
