"""Wave 45 (w1), RpUserData: one destroy helper for both fn_80452434 and fn_80452744."""
SCORE = ["fn_80452434", "fn_80452744"]
CUR = """        u32 offset;
        s32 i;

        for (i = 0, offset = 0; i < list->numElements; offset += sizeof(UserDataArray), i++) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }"""
V = {
 "orig": """        s32 i;

        for (i = 0; i < list->numElements; i++) {
            UserDataArrayDestroy(&list->userData[i]);
        }""",
 "s32first": CUR.replace("u32 offset", "s32 offset"),
 "noblock": None,
 "arr": """        UserDataArray *arrays = list->userData;
        s32 i;

        for (i = 0; i < list->numElements; i++) {
            UserDataArrayDestroy(&arrays[i]);
        }""",
 "off_after": """        s32 i;
        u32 offset;

        for (i = 0, offset = 0; i < list->numElements; offset += sizeof(UserDataArray), i++) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }""",
 "off_first_i_first_step": """        u32 offset;
        s32 i;

        for (i = 0, offset = 0; i < list->numElements; i++, offset += sizeof(UserDataArray)) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }""",
 "off_init_first": """        u32 offset;
        s32 i;

        for (offset = 0, i = 0; i < list->numElements; offset += sizeof(UserDataArray), i++) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }""",
}
REPL = {k: [(CUR, v)] for k, v in V.items() if v}
REPL["dtor_param"] = [("    UserDataListDestroy(list);\n    return object;", "    UserDataListDestroy((UserDataList *)(object + offset));\n    return object;")]
REPL["dtor_block"] = [("    UserDataList *list = (UserDataList *)(object + offset);\n\n    UserDataListDestroy(list);", "    UserDataListDestroy((UserDataList *)(object + offset));")]
