"""Wave 51 (R1): fn_80450938: where the list cursor steps (retail after the data step)."""
SCORE = ["fn_80450938"]
A = "        lbl_805F15B4->memFree(slots);\n        data += listSize;\n        lists++;\n    }\n"
REPL = {
 "swap": [(A, "        lbl_805F15B4->memFree(slots);\n        lists++;\n        data += listSize;\n    }\n")],
 "pre": [(A, "        lists++;\n        lbl_805F15B4->memFree(slots);\n        data += listSize;\n    }\n")],
 "plus1": [(A, "        lbl_805F15B4->memFree(slots);\n        data += listSize;\n        lists += 1;\n    }\n")],
 "forinc": [(A, "        lbl_805F15B4->memFree(slots);\n        data += listSize;\n    }\n"), ("    for (i = 0; i < geometry->mesh->numMeshes; i++) {\n        mesh = &", "    for (i = 0; i < geometry->mesh->numMeshes; i++, lists++) {\n        mesh = &")],
 "forinc2": [(A, "        lbl_805F15B4->memFree(slots);\n        data += listSize;\n    }\n"), ("    for (i = 0; i < geometry->mesh->numMeshes; i++) {\n        mesh = &", "    for (i = 0; i < geometry->mesh->numMeshes; lists++, i++) {\n        mesh = &")],
}
B = "        fn_8046B0E0((u8 *)lists, i, listSize, data);\n"
C = "        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,\n"
REPL["idx"] = [(A, "        lbl_805F15B4->memFree(slots);\n        data += listSize;\n    }\n"), (B, "        fn_8046B0E0((u8 *)&lists[i], i, listSize, data);\n"), (C, "        fn_8046E594(desc, (u8 *)&lists[i], (u32 *)indices,\n")]
REPL["idx2"] = [(A, "        lbl_805F15B4->memFree(slots);\n        data += listSize;\n    }\n"), (B, "        fn_8046B0E0((u8 *)(lists + i), i, listSize, data);\n"), (C, "        fn_8046E594(desc, (u8 *)(lists + i), (u32 *)indices,\n")]
