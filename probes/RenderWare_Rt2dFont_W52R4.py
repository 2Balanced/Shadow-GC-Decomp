"""Wave 52 (R4): fn_804737E4, the font-path search as a static inline function with its own
counter (retail's `li r4,0 ... mr r28,r4`: the file's zero a copy of the counter's, which wave 51
found only in expanded inline loops)."""
import itertools, os
SCORE = ["fn_804737E4"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"), encoding="utf-8").read().replace("\r\n", "\n")
LOOP = """        i = 0;
        p = lbl_805E1950.fontPath;
        file = 0;
        do {
            c = *(const u8 *)p;
            if (c == ';' || (RwChar)c == 0) {
                path[i] = 0;
                lbl_805F15B4->stringFuncs.rwstrcat(path, name);
                lbl_805F15B4->stringFuncs.rwstrcat(path, ".met");
                file = fn_8047A178(path, "r");
                i = 0;
            } else {
                path[i] = c;
                i++;
            }
            p++;
        } while ((RwChar)c != 0 && file == 0);
"""
assert LOOP in _o
ANCH = "Rt2dFont *fn_804737E4(const RwChar *name) {"
DECLS = "    const RwChar *p;\n    void *file;\n    s32 i;\n    s32 c;\n"
assert DECLS in _o
BODY = LOOP.replace("\n        ", "\n    ")[4:]
INITS = {"ipf": "    i = 0;\n    p = lbl_805E1950.fontPath;\n    file = 0;\n",
         "pif": "    p = lbl_805E1950.fontPath;\n    i = 0;\n    file = 0;\n",
         "ifp": "    i = 0;\n    file = 0;\n    p = lbl_805E1950.fontPath;\n",
         "fip": "    file = 0;\n    i = 0;\n    p = lbl_805E1950.fontPath;\n"}
BODY_NOINIT = BODY[BODY.index("    do {"):]
D = {"p": "    const RwChar *p;\n", "f": "    void *file;\n", "i": "    s32 i;\n", "c": "    s32 c;\n"}
REPL = {"cur": []}
for perm in itertools.permutations("pfic"):
    for ik, init in INITS.items():
        fn = ("static inline void *FontFindMetrics(const RwChar *name, RwChar *path) {\n" + "".join(D[x] for x in perm)
              + "\n" + init + BODY_NOINIT + "    return file;\n}\n\n")
        REPL["%s_%s" % ("".join(perm), ik)] = [(ANCH, fn + ANCH), (LOOP, "        file = FontFindMetrics(name, path);\n"),
                                              (DECLS, "    void *file;\n    s32 i;\n")]
