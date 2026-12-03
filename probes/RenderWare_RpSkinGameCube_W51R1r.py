"""Wave 51 (R1): fn_80450938 (opt_dead_assignments off): the mesh offset's zero as a copy of the
counter's (retail mr r24,r22): the counter as a later web of i, implicit indexing."""
SCORE = ["fn_80450938"]
SIG = "R2ResEntry *fn_80450938(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {"
END = "    fn_80394F2C();\n    return entry;\n}\n"
PRE = [(SIG, "#pragma opt_dead_assignments off\n" + SIG), (END, END + "#pragma opt_dead_assignments reset\n")]
OLD = """    for (k = 0, offset = 0; k < geometry->mesh->numMeshes; k++) {
        mesh = (R2Mesh *)((u8 *)(geometry->mesh + 1) + offset);
        listSize = fn_8046B094(desc, 1, mesh->numIndices);
        fn_8046B0E0((u8 *)lists, k, listSize, data);
        slots = fn_8045066C(skin, mesh, k);
        SkinMeshIndexLists(geometry, indices, slots, mesh->indices);
        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,
                    ((R2Mesh *)((u8 *)(geometry->mesh + 1) + offset))->numIndices, 0,
                    fn_8046ACBC(desc), 1, primitive, 0);
        lbl_805F15B4->memFree(slots);
        data += listSize;
        offset += sizeof(R2Mesh);
        lists++;
    }
"""
IMPL = """    for (K = 0; K < geometry->mesh->numMeshes; K++) {
        mesh = &((R2Mesh *)(geometry->mesh + 1))[K];
        listSize = fn_8046B094(desc, 1, mesh->numIndices);
        fn_8046B0E0((u8 *)lists, K, listSize, data);
        slots = fn_8045066C(skin, mesh, K);
        SkinMeshIndexLists(geometry, indices, slots, mesh->indices);
        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,
                    ((R2Mesh *)(geometry->mesh + 1))[K].numIndices, 0,
                    fn_8046ACBC(desc), 1, primitive, 0);
        lbl_805F15B4->memFree(slots);
        data += listSize;
        lists++;
    }
"""
EXPL_I = OLD.replace("for (k = 0, offset = 0; k <", "for (i = 0, offset = 0; i <").replace("k++)", "i++)").replace("lists, k, listSize", "lists, i, listSize").replace("mesh, k);", "mesh, i);")
REPL = {
 "base": PRE,
 "expl_i": PRE + [(OLD, EXPL_I)],
 "impl_k": PRE + [(OLD, IMPL.replace("K", "k"))],
 "impl_i": PRE + [(OLD, IMPL.replace("K", "i"))],
}
