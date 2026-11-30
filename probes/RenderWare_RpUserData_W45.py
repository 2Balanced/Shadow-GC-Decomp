"""Wave 45 (w1), RenderWare/RpUserData fn_80452434: explicit byte offsets next to the counters
(wave 44 lever), in the inlined destroy and in the copy loop."""
SCORE = ["fn_80452434"]
D_OLD = """        s32 i;

        for (i = 0; i < list->numElements; i++) {
            UserDataArrayDestroy(&list->userData[i]);
        }"""
D_OFF = {
 "d_off": """        s32 i;
        u32 offset;

        for (i = 0, offset = 0; i < list->numElements; offset += sizeof(UserDataArray), i++) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }""",
 "d_offs32": """        s32 i;
        s32 offset;

        for (i = 0, offset = 0; i < list->numElements; offset += sizeof(UserDataArray), i++) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }""",
 "d_off_first": """        u32 offset;
        s32 i;

        for (i = 0, offset = 0; i < list->numElements; offset += sizeof(UserDataArray), i++) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }""",
 "d_off_i": """        s32 i;
        u32 offset;

        for (i = 0, offset = 0; i < list->numElements; i++, offset += sizeof(UserDataArray)) {
            UserDataArrayDestroy((UserDataArray *)((u8 *)list->userData + offset));
        }""",
}
C_OLD = """        for (i = 0; i < dest->numElements; i++) {
            from = &source->userData[i];
            to = &dest->userData[i];"""
C_NEW = {
 "c_off": ("    u32 size;\n", "    u32 size;\n    u32 offset;\n", """        fromArrays = source->userData;
        for (i = 0, offset = 0; i < dest->numElements; offset += sizeof(UserDataArray), i++) {
            from = (UserDataArray *)((u8 *)fromArrays + offset);
            to = (UserDataArray *)((u8 *)dest->userData + offset);"""),
 "c_off_after_i": ("    s32 i;\n", "    s32 i;\n    u32 offset;\n", """        fromArrays = source->userData;
        for (i = 0, offset = 0; i < dest->numElements; offset += sizeof(UserDataArray), i++) {
            from = (UserDataArray *)((u8 *)fromArrays + offset);
            to = (UserDataArray *)((u8 *)dest->userData + offset);"""),
 "c_off_first": ("    UserDataArray *fromArrays;\n", "    u32 offset;\n    UserDataArray *fromArrays;\n", """        fromArrays = source->userData;
        for (i = 0, offset = 0; i < dest->numElements; offset += sizeof(UserDataArray), i++) {
            from = (UserDataArray *)((u8 *)fromArrays + offset);
            to = (UserDataArray *)((u8 *)dest->userData + offset);"""),
 "c_off_ns": ("    u32 size;\n", "    u32 size;\n    u32 offset;\n", """        for (i = 0, offset = 0; i < dest->numElements; offset += sizeof(UserDataArray), i++) {
            from = (UserDataArray *)((u8 *)source->userData + offset);
            to = (UserDataArray *)((u8 *)dest->userData + offset);"""),
}
REPL = {}
for dk, dv in list(D_OFF.items()) + [("d0", None)]:
    for ck, cv in list(C_NEW.items()) + [("c0", None)]:
        r = []
        if dv:
            r.append((D_OLD, dv))
        if cv:
            r.append((cv[0] + "    char **fromStrings;" if False else "XX", "XX"))
            r.pop()
            r.append((C_OLD, cv[2]))
            r.append(("void fn_80452434(UserDataList *dest, const UserDataList *source) {\n" , "void fn_80452434(UserDataList *dest, const UserDataList *source) {\n"))
        if dv or cv:
            REPL[dk + "_" + ck] = (r, cv)
_R = {}
for k, (r, cv) in REPL.items():
    lst = list(r)
    if cv:
        # declaration edit inside fn_80452434 only: anchored on the function head
        head = "void fn_80452434(UserDataList *dest, const UserDataList *source) {\n    UserDataArray *fromArrays;\n    UserDataArray *from;\n    UserDataArray *to;\n    s32 i;\n    s32 j;\n    char **fromStrings;\n    char **toStrings;\n    u32 size;\n"
        lst.append((head, head.replace(cv[0], cv[1], 1)))
    _R[k] = [x for x in lst if x[0] != x[1]]
REPL = _R
