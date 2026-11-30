"""Wave 45 (w1), RpUserData fn_80452434's copy loop: to/from as inline getter results."""
SCORE = ["fn_80452434"]
HELP = """static inline UserDataArray *UserDataListArray(const UserDataList *list, s32 index) {
    return &list->userData[index];
}

/* Copies one list"""
A = "/* Copies one list"
F = "            from = &source->userData[i];\n"
T = "            to = &dest->userData[i];\n"
REPL = {
 "to": [(A, HELP), (T, "            to = UserDataListArray(dest, i);\n")],
 "from": [(A, HELP), (F, "            from = UserDataListArray(source, i);\n")],
 "both": [(A, HELP), (F, "            from = UserDataListArray(source, i);\n"), (T, "            to = UserDataListArray(dest, i);\n")],
 "swap": [(F + T, T + F)],
 "to_swap": [(A, HELP), (F + T, "            to = UserDataListArray(dest, i);\n" + F)],
 "fa": [(F, "            from = &fromArrays[i];\n"), ("        for (i = 0; i < dest->numElements; i++) {\n            from", "        fromArrays = source->userData;\n        for (i = 0; i < dest->numElements; i++) {\n            from")],
}
