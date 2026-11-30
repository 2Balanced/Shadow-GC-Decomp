"""Wave 45 (w1), RpTriStrip fn_8045EF64: the constant 1 of the mesh count in r3 (retail), r6 (ours)."""
SCORE = ["fn_8045EF64"]
A = """            header->flags = 0;
            header->numMeshes = 1;
            mesh = (RpMesh *)(header + 1);
            indices = (u16 *)(mesh + numMeshes);
"""
B = """            mesh->numIndices = 0;
            mesh->material = sorted[0]->material;
            mesh->indices = indices;
            triangle = sorted;
            i = 0;
"""
REPL = {
 "tri_first": [(A, "            triangle = sorted;\n" + A), (B, B.replace("            triangle = sorted;\n", ""))],
 "tri_after_hdr": [(A, A + "            triangle = sorted;\n"), (B, B.replace("            triangle = sorted;\n", ""))],
 "i_first": [(A, "            i = 0;\n            triangle = sorted;\n" + A), (B, B.replace("            triangle = sorted;\n            i = 0;\n", ""))],
 "nm_first": [(A, A.replace("            header->flags = 0;\n            header->numMeshes = 1;\n", "            header->numMeshes = 1;\n            header->flags = 0;\n"))],
 "nm_late": [(A, A.replace("            header->numMeshes = 1;\n", "")), ("            header->firstMeshOffset = 0;\n", "            header->numMeshes = 1;\n            header->firstMeshOffset = 0;\n")],
 "mesh_first": [(A, "            mesh = (RpMesh *)(header + 1);\n            indices = (u16 *)(mesh + numMeshes);\n            header->flags = 0;\n            header->numMeshes = 1;\n")],
 "tri_decl": [(B, B.replace("            triangle = sorted;\n", "")), ("            RpMesh *mesh;\n            u16 *indices;\n", "            RpMesh *mesh;\n            u16 *indices;\n            RpBuildMeshTriangle **cursor = sorted;\n"), ("                if ((*triangle)->material != mesh->material) {", "                if ((*cursor)->material != mesh->material) {")],
}
