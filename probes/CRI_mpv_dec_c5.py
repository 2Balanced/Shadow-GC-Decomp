OLD = "        p = (char *)(data + i) + 4;\n"
FN = "s32 fn_803D8570(MpvHandle *h, u8 *data, s32 len) {\n"
REPL = {
    "a": [(OLD, "        p = (char *)(data + i);\n        p += 4;\n")],
    "b": [(OLD, "        p = (char *)&data[i] + 4;\n")],
    "c": [(OLD, "        p = (char *)data + i + 4;\n")],
    "d": [(OLD, "        p = (char *)data + i;\n        p = p + 4;\n")],
    "e": [(OLD, "        p = (char *)(data + i);\n        p += 4;\n"), (FN, "#pragma opt_propagation off\n" + FN)],
    "f": [(OLD, "        p = &((char *)data)[i + 4];\n")],
    "g": [(OLD, "        p = (char *)(data + 4) + i;\n")],
    "h": [(OLD, "        p = (char *)((u32)(data + i) + 4);\n")],
}
SCORE = ["fn_803D8570"]
