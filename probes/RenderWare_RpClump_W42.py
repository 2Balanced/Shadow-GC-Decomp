"""Wave 42, RenderWare/RpClump: fn_80455F18 (geometry list read): counter/offset declaration order."""
SCORE = ["fn_80455F18"]
IN_OLD = """    u32 offset = 0;
    { s32 i; for (i = 0; i < (s32)owner[1]; i++) {
        fn_8045985C((u32 *)*(u32 *)(owner[0] + offset));
        offset += 4;
    } }
"""
IN_NEW = """    s32 i;
    u32 offset = 0;

    for (i = 0; i < (s32)owner[1]; i++) {
        fn_8045985C((u32 *)*(u32 *)(owner[0] + offset));
        offset += 4;
    }
"""
MAIN_OLD = """    { u32 offset = 0;
    { s32 i; for (i = 0; i < (s32)count; i++) {"""
MAIN_NEW = """    { s32 i;
    u32 offset = 0;
    { for (i = 0; i < (s32)count; i++) {"""
REPL = {"in": [(IN_OLD, IN_NEW)], "main": [(MAIN_OLD, MAIN_NEW)], "both": [(IN_OLD, IN_NEW), (MAIN_OLD, MAIN_NEW)]}
IN2 = """    s32 i;

    for (i = 0; i < (s32)owner[1]; i++) {
        fn_8045985C(((u32 **)owner[0])[i]);
    }
"""
MAIN2_OLD = """    { u32 offset = 0;
    { s32 i; for (i = 0; i < (s32)count; i++) {
        if (fn_8047CF50(stream, 15, NULL, &version) == 0) {
            RwCpp18ClearStreamOwner(owner);
            return NULL;
        }
        if (version >= 0x00035000 && version <= 0x00037002) {
            void *entry = fn_804599C8(stream);
            *(u32 *)(owner[0] + offset) = (u32)entry;"""
MAIN2_NEW = """    { { s32 i; for (i = 0; i < (s32)count; i++) {
        if (fn_8047CF50(stream, 15, NULL, &version) == 0) {
            RwCpp18ClearStreamOwner(owner);
            return NULL;
        }
        if (version >= 0x00035000 && version <= 0x00037002) {
            void *entry = fn_804599C8(stream);
            ((void **)owner[0])[i] = entry;"""
REPL = {"iv": [(IN_OLD, IN2), (MAIN2_OLD, MAIN2_NEW), ("            owner[1]++;\n        } else {\n            RwCpp18ClearStreamOwner(owner);\n            return NULL;\n        }\n        offset += 4;\n", "            owner[1]++;\n        } else {\n            RwCpp18ClearStreamOwner(owner);\n            return NULL;\n        }\n")]}
