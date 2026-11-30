"""Wave 44 (w3): diagnostics only (not candidates): what puts fn_8046C0D4's loop counter above
the mesh's indices in the register order."""
SCORE = ["fn_8046C0D4"]
CALL = "        fn_8046B0E0((void **)lists, i, listSize, data);\n"
IDX = "        meshIndices = RPMESHES(geom->mesh)[i].indices;\n        GeometryIndices(geom, indices, meshIndices);\n"
REPL = {
    "cur": [],
    "d_noarg": [(CALL, "        fn_8046B0E0((void **)lists, 0, listSize, data);\n")],
    "d_moreuse": [(IDX, IDX + "        indices[20] = meshIndices;\n        indices[21] = meshIndices;\n        indices[22] = meshIndices;\n")],
    "d_idx_first": [(CALL, ""), (IDX, IDX + CALL)],
    "d_idx_top": [("        listSize = fn_8046B094(desc, 1, RPMESHES(geom->mesh)[i].numIndices);\n" + CALL + IDX,
                   IDX + "        listSize = fn_8046B094(desc, 1, RPMESHES(geom->mesh)[i].numIndices);\n" + CALL)],
}
