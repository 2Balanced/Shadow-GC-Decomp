"""Wave 44: the order of GameSystem's statics. Retail's .sbss has the function-local statics in the
order list (fn_801E2178), index (fn_801E2878), manager (fn_801E2128), screen (fn_801E265C), frame
time (fn_801E1BD4), then the three instance pointers (screen, index, list) and lbl_805EF9E8.
Compared by layout with build/t/order.py (not scored by pprobe)."""
SECTIONS = [".sbss", ".bss", ".text"]
TPL = "/* The file index (name inferred). */\n"
INST = "template <class T> struct Instance {\n    static T *s_instance;\n};\ntemplate <class T> T *Instance<T>::s_instance;\n\n"
P1 = [
  ("    static UnkFileIndex_801E2878 *s_instance;\n    if (s_instance == 0) {\n        s_instance = fn_801E2878();\n    }\n    return s_instance;\n",
   "    if (Instance<UnkFileIndex_801E2878>::s_instance == 0) {\n        Instance<UnkFileIndex_801E2878>::s_instance = fn_801E2878();\n    }\n    return Instance<UnkFileIndex_801E2878>::s_instance;\n"),
  ("    static NowLoadingScreen *s_instance;\n    if (s_instance == 0) {\n        static NowLoadingScreen s_screen;\n        s_instance = &s_screen;\n    }\n    return s_instance;\n",
   "    if (Instance<NowLoadingScreen>::s_instance == 0) {\n        static NowLoadingScreen s_screen;\n        Instance<NowLoadingScreen>::s_instance = &s_screen;\n    }\n    return Instance<NowLoadingScreen>::s_instance;\n"),
  ("    static UnkThreadList_801E2178 *s_instance;\n    if (s_instance == 0) {\n        static UnkThreadList_801E2178 s_list;\n        s_instance = &s_list;\n    }\n    return s_instance;\n",
   "    if (Instance<UnkThreadList_801E2178>::s_instance == 0) {\n        static UnkThreadList_801E2178 s_list;\n        Instance<UnkThreadList_801E2178>::s_instance = &s_list;\n    }\n    return Instance<UnkThreadList_801E2178>::s_instance;\n"),
  (TPL, INST + TPL),
]
REPL = {
  "inst": P1,
}

# The getters as inline functions defined ahead of the unit's own functions, in retail's order.
G_INDEX = "/* The file index (name inferred). */\nextern \"C\" UnkFileIndex_801E2878 *fn_801E2878(void) {\n    static UnkFileIndex_801E2878 s_index;\n    return &s_index;\n}\n\n"
G_INDEXI = "extern \"C\" UnkFileIndex_801E2878 *fn_801E2844(void) {\n    static UnkFileIndex_801E2878 *s_instance;\n    if (s_instance == 0) {\n        s_instance = fn_801E2878();\n    }\n    return s_instance;\n}\n\n"
G_SCREEN = "/* The loading screen (name inferred). */\nextern \"C\" NowLoadingScreen *fn_801E265C(void) {\n    static NowLoadingScreen *s_instance;\n    if (s_instance == 0) {\n        static NowLoadingScreen s_screen;\n        s_instance = &s_screen;\n    }\n    return s_instance;\n}\n\n"
G_LIST = "extern \"C\" UnkThreadList_801E2178 *fn_801E2178(void) {\n    static UnkThreadList_801E2178 *s_instance;\n    if (s_instance == 0) {\n        static UnkThreadList_801E2178 s_list;\n        s_instance = &s_list;\n    }\n    return s_instance;\n}\n\n"
G_MGR = "/* The system manager (name inferred). */\nextern \"C\" UnkSystemManager_801E2128 *fn_801E2128(void) {\n    if (lbl_805EF338 == 0) {\n        static s8 s_constructed;\n        static UnkSystemManager_801E2128 s_manager;\n        if (!s_constructed) {\n            fn_801E59B8(&s_manager);\n            s_constructed = true;\n        }\n        lbl_805EF338 = &s_manager;\n    }\n    return lbl_805EF338;\n}\n\n"
ANCH = "/* Clears the byte at 0x8 of an object of another unit (name inferred). */\n"
def inl(t, inst=False):
    t = t.replace("extern \"C\" ", "extern \"C\" inline ")
    if inst:
        for old, new in P1[:3]:
            t = t.replace(old, new)
    return t
def moved(order, inst=False, pre=""):
    r = [(g, "") for g in (G_INDEX, G_INDEXI, G_SCREEN, G_LIST, G_MGR)]
    r.append((ANCH, pre + (INST if inst else "") + "".join(inl(g, inst) for g in order) + ANCH))
    return r
REPL["inl"] = moved([G_LIST, G_INDEX, G_INDEXI, G_MGR, G_SCREEN])
REPL["inl_inst"] = moved([G_LIST, G_INDEX, G_INDEXI, G_MGR, G_SCREEN], True)

# The getters in the shape the level=1 inlining rule suggests: each is an inline function that
# calls an inline creator (so it is not expanded in its callers), the creator holding the object.
N_LIST = """inline UnkThreadList_801E2178 *CreateThreadList() {
    static UnkThreadList_801E2178 s_list;
    return &s_list;
}

extern "C" inline UnkThreadList_801E2178 *fn_801E2178(void) {
    if (Instance<UnkThreadList_801E2178>::s_instance == 0) {
        Instance<UnkThreadList_801E2178>::s_instance = CreateThreadList();
    }
    return Instance<UnkThreadList_801E2178>::s_instance;
}

"""
N_INDEX = """/* The file index (name inferred). */
extern "C" inline UnkFileIndex_801E2878 *fn_801E2878(void) {
    static UnkFileIndex_801E2878 s_index;
    return &s_index;
}

extern "C" inline UnkFileIndex_801E2878 *fn_801E2844(void) {
    if (Instance<UnkFileIndex_801E2878>::s_instance == 0) {
        Instance<UnkFileIndex_801E2878>::s_instance = fn_801E2878();
    }
    return Instance<UnkFileIndex_801E2878>::s_instance;
}

"""
N_MGR = """inline UnkSystemManager_801E2128 *CreateSystemManager() {
    static s8 s_constructed;
    static UnkSystemManager_801E2128 s_manager;
    if (!s_constructed) {
        fn_801E59B8(&s_manager);
        s_constructed = true;
    }
    return &s_manager;
}

/* The system manager (name inferred). */
extern "C" inline UnkSystemManager_801E2128 *fn_801E2128(void) {
    if (lbl_805EF338 == 0) {
        lbl_805EF338 = CreateSystemManager();
    }
    return lbl_805EF338;
}

"""
N_SCREEN = """inline NowLoadingScreen *CreateNowLoadingScreen() {
    static NowLoadingScreen s_screen;
    return &s_screen;
}

/* The loading screen (name inferred). */
extern "C" inline NowLoadingScreen *fn_801E265C(void) {
    if (Instance<NowLoadingScreen>::s_instance == 0) {
        Instance<NowLoadingScreen>::s_instance = CreateNowLoadingScreen();
    }
    return Instance<NowLoadingScreen>::s_instance;
}

"""
EX = "extern \"C\" bool fn_801E2718(const char *path) {"
def tpl(exists_inline=True, order=(N_LIST, N_INDEX, N_MGR, N_SCREEN)):
    r = [(g, "") for g in (G_INDEX, G_INDEXI, G_SCREEN, G_LIST, G_MGR)]
    r.append((ANCH, INST + "".join(order) + ANCH))
    if exists_inline:
        r.append((EX, "extern \"C\" inline bool fn_801E2718(const char *path) {"))
    return r
REPL["tpl"] = tpl()
REPL["tpl_ex"] = tpl(False)

# lbl_805EF9E8 (another unit's instance pointer, defined here) behind the three instance pointers.
L = "/* Shared with the system manager's unit (name and meaning unknown). */\nu32 lbl_805EF9E8[2];\n"
END = "    fn_80336FF8(&lbl_8057D6A0.field_0x83[0x88 - 0x83], lbl_805EE1DC);\n}\n"
REPL["tpl_end"] = tpl() + [(L, ""), (END, END + "\n" + L)]
REPL["tpl_end_ptr"] = tpl() + [(L, ""), (END, END + "\nvoid *lbl_805EF9E8;\n")]
# as the instance pointer of a class of its own, instantiated ahead of the others
REPL["tpl_first"] = tpl() + [(L, "struct UnkObject_801E606C;\n"), (INST + N_LIST, INST + "template struct Instance<UnkObject_801E606C>;\n\n" + N_LIST)]

SCORE = ["fn_801E1BD4", "fn_801E1EB8", "fn_801E2128", "fn_801E2178", "fn_801E21E4", "fn_801E2234", "fn_801E265C",
         "fn_801E2718", "fn_801E2844", "fn_801E2878"]
