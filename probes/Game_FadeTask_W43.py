"""Wave 43: the fader's constructor (retail keeps the previous render state straight in r26)."""
SCORE = ["__ct__17UnkFader_80044254Fv"]
F = "UnkFader_80044254::UnkFader_80044254() {\n"
END = "UnkFader_80044254::~UnkFader_80044254() {\n"
REPL = {"base": []}
for p in ("opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction", "global_optimizer", "opt_dead_code"):
    REPL[p] = [(F, "#pragma push\n#pragma " + p + " off\n" + F), (END, "#pragma pop\n" + END)]
D = """    u32 size;
    UnkFile_8047A178 *file;
    void *buffer;
    void *state;
    void *previous;
    char *path;
    state = fn_8047A170();
    previous = fn_804799C0(state);
"""
LAST = "    fn_80051830(path);\n    fn_804799B8(state, previous);\n}\n"
REPL["block"] = [(D, "    {\n" + D), (LAST, "    fn_80051830(path);\n    fn_804799B8(state, previous);\n    }\n}\n")]
REPL["prev_init"] = [(D, D.replace("    void *previous;\n", "").replace("    previous = fn_804799C0(state);\n", "    {\n    void *previous = fn_804799C0(state);\n")), (LAST, "    fn_80051830(path);\n    fn_804799B8(state, previous);\n    }\n}\n")]
REPL["state_init_block"] = [(D, D.replace("    void *state;\n", "").replace("    void *previous;\n", "").replace("    state = fn_8047A170();\n    previous = fn_804799C0(state);\n", "    {\n    void *state = fn_8047A170();\n    void *previous = fn_804799C0(state);\n")), (LAST, "    fn_80051830(path);\n    fn_804799B8(state, previous);\n    }\n}\n")]
REPL["prev_volatile_cast"] = [(D, D.replace("    previous = fn_804799C0(state);\n", "    previous = (void *)(u32)fn_804799C0(state);\n"))]
REPL["prev_from_s32"] = [("void *fn_804799C0(void *state);", "s32 fn_804799C0(void *state);"), (D, D.replace("    previous = fn_804799C0(state);\n", "    previous = (void *)fn_804799C0(state);\n"))]
INL = "/* The file system's async flag through an inline getter (name inferred). */\ninline void *GetAsync_(void *state) {\n    return fn_804799C0(state);\n}\n\n"
REPL["inl_get"] = [(F, INL + F), (D, D.replace("    previous = fn_804799C0(state);\n", "    previous = GetAsync_(state);\n"))]
for name, order in (("o_sp", ("size", "file", "buffer", "previous", "state", "path")),
                    ("o_ps", ("size", "file", "buffer", "state", "previous", "path")),
                    ("o_p_first", ("previous", "size", "file", "buffer", "state", "path")),
                    ("o_p_last", ("size", "file", "buffer", "state", "path", "previous"))):
    decl = {"size": "    u32 size;\n", "file": "    UnkFile_8047A178 *file;\n", "buffer": "    void *buffer;\n", "state": "    void *state;\n", "previous": "    void *previous;\n", "path": "    char *path;\n"}
    DD = "".join(decl[n] for n in order) + "    state = fn_8047A170();\n    previous = GetAsync_(state);\n"
    REPL["inl_" + name] = [(F, INL + F), (D, DD)]
INL2 = INL + "/* The default file system through an inline getter (name inferred). */\ninline void *GetFS_(void) {\n    return fn_8047A170();\n}\n\n"
REPL["inl_both"] = [(F, INL2 + F), (D, D.replace("    state = fn_8047A170();\n    previous = fn_804799C0(state);\n", "    state = GetFS_();\n    previous = GetAsync_(state);\n"))]
INL3 = "/* The file system's async flag through an inline getter (name inferred). */\ninline void *GetAsync_(void *state) {\n    void *value = fn_804799C0(state);\n    return value;\n}\n\n"
REPL["inl_named"] = [(F, INL3 + F), (D, D.replace("    previous = fn_804799C0(state);\n", "    previous = GetAsync_(state);\n"))]
REPL["inl_nested"] = [(F, INL + F), (D, D.replace("    void *previous;\n", "").replace("    previous = fn_804799C0(state);\n", "    {\n    void *previous = GetAsync_(state);\n")), (LAST, "    fn_80051830(path);\n    fn_804799B8(state, previous);\n    }\n}\n")]
INL4 = "/* Saves the file system's async flag and clears it (name inferred). */\ninline void *SaveAsync_(void *state) {\n    void *previous = fn_804799C0(state);\n    fn_804799B8(state, 0);\n    return previous;\n}\n\n"
REPL["inl_save"] = [(F, INL4 + F), (D, D.replace("    previous = fn_804799C0(state);\n", "    previous = SaveAsync_(state);\n")), ("    previous = SaveAsync_(state);\n    fn_804799B8(state, 0);\n", "    previous = SaveAsync_(state);\n")]
DB = "void fn_804799B8(void *a, void *b);\n"
DC = "void *fn_804799C0(void *state);\n"
REPL["decl_s32"] = [(DB, "void fn_804799B8(void *a, s32 b);\n"), (DC, "s32 fn_804799C0(void *state);\n"), ("    void *previous;\n", "    s32 previous;\n")]
REPL["decl_u8"] = [(DB, "void fn_804799B8(void *a, u8 b);\n"), (DC, "u8 fn_804799C0(void *state);\n"), ("    void *previous;\n", "    u8 previous;\n")]
REPL["decl_bool"] = [(DB, "void fn_804799B8(void *a, bool b);\n"), (DC, "bool fn_804799C0(void *state);\n"), ("    void *previous;\n", "    bool previous;\n")]
REPL["decl_s32_ret_void"] = [(DB, "void fn_804799B8(void *a, s32 b);\n"), (DC, "s32 fn_804799C0(void *state);\n"), ("    void *previous;\n", "    s32 previous;\n"), ("    fn_804799B8(state, previous);\n", "    fn_804799B8(state, previous);\n")]
REPL["decl_ret_prev"] = [(DB, "s32 fn_804799B8(void *a, s32 b);\n"), (DC, "s32 fn_804799C0(void *state);\n"), ("    void *previous;\n", "    s32 previous;\n")]
