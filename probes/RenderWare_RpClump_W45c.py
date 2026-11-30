"""Wave 45 (w1), RpClump: RpAtomicDestroy's frame local (r27 in RpClumpClone's expansion)."""
SCORE = ["fn_80457090", "fn_80456FD8", "fn_80457468", "fn_80457698"]
OLD = """        fields[6] = 0;
        { u32 *child = (u32 *)fields[1];
        if (child != NULL && fn_804622F0(object) != 0) {
            fn_8048722C(child);
        }
     }}"""
TOP = "inline u32 fn_80456FD8(u8 *object) {\n    u32 *fields = (u32 *)object;\n"
REPL = {
 "top_after": [(OLD, """        fields[6] = 0;
        child = (u32 *)fields[1];
        if (child != NULL && fn_804622F0(object) != 0) {
            fn_8048722C(child);
        }
    }"""), (TOP, TOP + "    u32 *child;\n")],
 "top_before": [(OLD, """        fields[6] = 0;
        child = (u32 *)fields[1];
        if (child != NULL && fn_804622F0(object) != 0) {
            fn_8048722C(child);
        }
    }"""), (TOP, "inline u32 fn_80456FD8(u8 *object) {\n    u32 *child;\n    u32 *fields = (u32 *)object;\n")],
 "reload": [(OLD, """        fields[6] = 0;
        if (fields[1] != 0 && fn_804622F0(object) != 0) {
            fn_8048722C((u32 *)fields[1]);
        }
    }""")],
 "nested": [(OLD, """        fields[6] = 0;
        { u32 *child = (u32 *)fields[1];
        if (child != NULL) {
            if (fn_804622F0(object) != 0) {
                fn_8048722C(child);
            }
        }
     }}""")],
 "inl_get": [("inline u32 fn_80456FD8(u8 *object) {", "static inline u32 *AtomicFrame(u8 *object) {\n    return ((u32 **)object)[1];\n}\n\ninline u32 fn_80456FD8(u8 *object) {"),
             (OLD, """        fields[6] = 0;
        { u32 *child = AtomicFrame(object);
        if (child != NULL && fn_804622F0(object) != 0) {
            fn_8048722C(child);
        }
     }}""")],
}
