"""Wave 50 (R1): fn_8046C0D4: the mesh offset's zero copied from the counter (retail mr r27,r25):
the second loop counted by the first loop's `i` (a reused counter's zero is copied, RwPowerPipe
fn_8049B350), with the offset as a variable or the mesh indexed."""
SCORE = ["fn_8046C0D4"]
LOOP = "    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {\n"
M = "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))"
BODY_OLD = None
REPL = {
 "i_off0": [(LOOP, "    for (i = 0, offset = 0; i < geom->mesh->numMeshes; i++) {\n"), ("fn_8046B0E0((void **)lists, k,", "fn_8046B0E0((void **)lists, i,")],
 "i_offi": [(LOOP, "    for (i = 0, offset = i; i < geom->mesh->numMeshes; i++) {\n"), ("fn_8046B0E0((void **)lists, k,", "fn_8046B0E0((void **)lists, i,")],
 "k_offk": [(LOOP, "    for (k = 0, offset = k; k < geom->mesh->numMeshes; k++) {\n")],
 "i_idx": [(LOOP, "    for (i = 0; i < geom->mesh->numMeshes; i++) {\n"), ("fn_8046B0E0((void **)lists, k,", "fn_8046B0E0((void **)lists, i,"),
           (M, "(&RPMESHES(geom->mesh)[i])"), ("        offset += sizeof(RpMesh);\n", "")],
 "k_idx": [(LOOP, "    for (k = 0; k < geom->mesh->numMeshes; k++) {\n"),
           (M, "(&RPMESHES(geom->mesh)[k])"), ("        offset += sizeof(RpMesh);\n", "")],
}
