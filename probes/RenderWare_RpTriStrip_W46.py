"""Wave 46 (r1): fn_8045EF64, the constant 1 of the mesh count (retail r3, ours r6)."""
SCORE = ["fn_8045EF64"]
H = """            header->flags = 0;
            header->numMeshes = 1;
"""
REPL = {
 "cast": [(H, H.replace("= 1;", "= (u16)1;"))],
 "i0first": [("            triangle = sorted;\n            i = 0;\n            do {", "            triangle = sorted;\n            do {"), (H, "            i = 0;\n" + H)],
 "i0first2": [("            triangle = sorted;\n            i = 0;\n            do {", "            do {"), (H, "            i = 0;\n            triangle = sorted;\n" + H)],
 "inlhdr": [("/* RpBuildMeshGenerateTriList", "static inline void TriListHeaderInit(RpMeshHeader *header) {\n    header->flags = 0;\n    header->numMeshes = 1;\n}\n\n/* RpBuildMeshGenerateTriList"), (H, "            TriListHeaderInit(header);\n")],
 "numIdxFirst": [(H, ""), ("            mesh->numIndices = 0;\n", H + "            mesh->numIndices = 0;\n")],
 "one_var": [(H, "            header->flags = 0;\n            header->numMeshes = numMeshes - numMeshes + 1;\n")],
 "flagsVar": [(H, "            header->numMeshes = 1;\n            header->flags = 0;\n")],
 "for1while": [("            for (i = 1; i < buildMesh->numTriangles; i++) {", "            i = 1;\n            for (; i < buildMesh->numTriangles; i++) {")],
 "nm_u16": [("        s32 numMeshes;\n", "        s32 numMeshes;\n        u16 one = 1;\n"), (H, "            header->flags = 0;\n            header->numMeshes = one;\n")],
}
