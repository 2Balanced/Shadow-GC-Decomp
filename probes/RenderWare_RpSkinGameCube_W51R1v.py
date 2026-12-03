"""Wave 51 (R1): fn_80450938: explicit mesh offset stepped before the list cursor, started as a
copy of the counter's zero, under propagation pragmas."""
SCORE = ["fn_80450938"]
BODY0 = "    for (i = 0; i < geometry->mesh->numMeshes; i++) {\n        mesh = &((R2Mesh *)(geometry->mesh + 1))[i];\n"
E1 = "        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,\n                    ((R2Mesh *)(geometry->mesh + 1))[i].numIndices, 0,\n"
E2 = "        data += listSize;\n        lists++;\n    }\n"
DECL = "    u32 end;\n"
SIG = "#pragma opt_dead_assignments off\nR2ResEntry *fn_80450938("
END = "    fn_80394F2C();\n    return entry;\n}\n#pragma opt_dead_assignments reset\n"
INITS = {
 "ci": "    for (i = 0, offset = i; i < geometry->mesh->numMeshes; i++) {\n",
 "z": "    for (i = 0, offset = 0; i < geometry->mesh->numMeshes; i++) {\n",
 "pre": "    i = 0;\n    offset = i;\n    for (; i < geometry->mesh->numMeshes; i++) {\n",
 "mul": "    for (i = 0, offset = i * sizeof(R2Mesh); i < geometry->mesh->numMeshes; i++) {\n",
}
REPL = {}
for k, ini in INITS.items():
    for pr in ("", "opt_propagation", "opt_copy_propagation"):
        base = [(BODY0, ini + "        mesh = (R2Mesh *)((u8 *)(geometry->mesh + 1) + offset);\n"),
                (E1, "        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,\n                    ((R2Mesh *)((u8 *)(geometry->mesh + 1) + offset))->numIndices, 0,\n"),
                (E2, "        data += listSize;\n        offset += sizeof(R2Mesh);\n        lists++;\n    }\n"),
                (DECL, DECL + "    u32 offset;\n")]
        if pr:
            base += [(SIG, "#pragma %s off\n" % pr + SIG), (END, END + "#pragma %s reset\n" % pr)]
        REPL[k + "_" + (pr or "none")] = base
        REPL[k + "_" + (pr or "none") + "_top"] = [b if b[0] != DECL else ("    SkinArrays arrays;\n", "    SkinArrays arrays;\n    u32 offset;\n") for b in base]
