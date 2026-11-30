"""Wave 45 (w1), RpUserData fn_80452434: from/offset order after the to getter and pointer cursors."""
SCORE = ["fn_80452434"]
F = "            from = &source->userData[i];\n"
T = "            to = UserDataListArray(dest, i);\n"
A = "/* Copies one list"
REPL = {
 "fget": [(F, "            from = UserDataListArray(source, i);\n")],
 "fget_after": [(F + T, T + "            from = UserDataListArray(source, i);\n")],
 "fget2": [(A, "static inline const UserDataArray *UserDataListArrayC(const UserDataList *list, s32 index) {\n    return &list->userData[index];\n}\n\n" + A), (F, "            from = (UserDataArray *)UserDataListArrayC(source, i);\n")],
 "fa_get": [(A, "static inline UserDataArray *UserDataListArrays(const UserDataList *list) {\n    return list->userData;\n}\n\n" + A), (F, "            from = &UserDataListArrays(source)[i];\n")],
 "fa_loc": [(F, "            from = &fromArrays[i];\n"), ("        for (i = 0; i < dest->numElements; i++) {\n            from", "        fromArrays = source->userData;\n        for (i = 0; i < dest->numElements; i++) {\n            from")],
 "fa_loc_first": [(F, "            from = &fromArrays[i];\n"), ("    UserDataListDestroy(dest);\n    dest->numElements", "    fromArrays = source->userData;\n    UserDataListDestroy(dest);\n    dest->numElements")],
}
