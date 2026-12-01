O = "    s32 i;\n    s32 j;\n\n    for (i = 0, j = start; i < num; i++, j++) {\n        stm = &lbl_805AA61C[j];\n"
H = "    s32 i;\n    s32 j;\n\n    for (i = 0, j = start; i < num; i++, j++) {\n        stm = (AdxStmObj *)((char *)lbl_805AA61C + j * sizeof(AdxStmObj));\n"
REPL = {
 "h2": [(O, H.replace("i++, j++", "j++, i++"))],
 "h3": [(O, H.replace("j * sizeof(AdxStmObj)", "j * 0x60"))],
 "h4": [(O, "    s32 i;\n\n    for (i = 0; i < num; i++) {\n        stm = (AdxStmObj *)((char *)lbl_805AA61C + (start + i) * sizeof(AdxStmObj));\n")],
 "h5": [(O, "    s32 i;\n\n    for (i = 0; i < num; i++) {\n        stm = (AdxStmObj *)((u32)lbl_805AA61C + (start + i) * sizeof(AdxStmObj));\n")],
 "h6": [(O, "    s32 i;\n\n    for (i = 0; i < num; i++) {\n        stm = (AdxStmObj *)((char *)lbl_805AA61C + (start + i) * 0x60);\n")],
}
SCORE = ["fn_803C0764"]
