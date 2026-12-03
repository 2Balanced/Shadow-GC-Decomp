"""Wave 50 (R2): fn_804737E4 (the default font reader). Retail starts the path loop with
`li r4,0; lwz p; mr r28(file),r4`: the file's zero is a copy of the counter's."""
import os

SCORE = ["fn_804737E4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_804737E4(const RwChar *name) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]


def v(*pairs):
    fn = FN
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(FN, fn)]


I0 = "        i = 0;\n        p = lbl_805E1950.fontPath;\n        file = 0;\n"
REPL = {
    "cur": [],
    "chain_fi": v((I0, "        p = lbl_805E1950.fontPath;\n        file = (void *)(i = 0);\n")),
    "chain_if": v((I0, "        i = 0;\n        file = 0;\n        p = lbl_805E1950.fontPath;\n")),
    "file_first": v((I0, "        file = 0;\n        i = 0;\n        p = lbl_805E1950.fontPath;\n")),
    "file_p_i": v((I0, "        file = 0;\n        p = lbl_805E1950.fontPath;\n        i = 0;\n")),
    "p_i_file": v((I0, "        p = lbl_805E1950.fontPath;\n        i = 0;\n        file = 0;\n")),
    "p_file_i": v((I0, "        p = lbl_805E1950.fontPath;\n        file = 0;\n        i = 0;\n")),
    "eq_chain": v((I0, "        p = lbl_805E1950.fontPath;\n        i = 0;\n        file = (void *)i;\n")),
    "file_init": v((I0, "        i = 0;\n        p = lbl_805E1950.fontPath;\n"), ("    void *file;\n", "    void *file = 0;\n")),
}

REPL.update({
    "i_int": v(("    s32 i;\n", "    RwInt32 i;\n")),
    "i_c_int": v(("    s32 i;\n    s32 c;\n", "    RwInt32 i;\n    RwInt32 c;\n")),
    "i_u32": v(("    s32 i;\n", "    u32 i;\n")),
    "i_uint": v(("    s32 i;\n", "    RwUInt32 i;\n")),
    "all_int": v(("    s32 i;\n    s32 c;\n", "    RwInt32 i;\n    RwInt32 c;\n"), ("    s32 length;\n", "    RwInt32 length;\n")),
})

REPL.update({
    "comma1": v((I0, "        i = 0, p = lbl_805E1950.fontPath, file = 0;\n")),
    "comma2": v((I0, "        p = lbl_805E1950.fontPath;\n        i = 0, file = 0;\n")),
    "eqz": v((I0, "        p = lbl_805E1950.fontPath;\n        file = 0;\n        i = (s32)file;\n")),
    "null": v((I0, "        i = 0;\n        p = lbl_805E1950.fontPath;\n        file = NULL;\n")),
})
