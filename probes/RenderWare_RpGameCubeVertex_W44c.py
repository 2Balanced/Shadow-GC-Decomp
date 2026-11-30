"""Wave 44 (w3): rwElementSize's spelling (one return through a local) and its effect on the
three open functions."""
SCORE = ["fn_80465ED4", "fn_80466194", "fn_80465CDC"]
OLD = """static inline u32 rwElementSize(u32 type) {
    switch (type) {
    case 1: return 1;
    case 2: return 2;
    case 3: return 3;
    case 4: return 4;
    case 6: return 4;
    case 7: return 8;
    case 8: return 12;
    case 9: return 16;
    case 10: return 4;
    default: return 0;
    }
}
"""
def sw(pre, post, ty="u32", init=""):
    cases = [(1, 1), (2, 2), (3, 3), (4, 4), (6, 4), (7, 8), (8, 12), (9, 16), (10, 4)]
    return [(OLD, pre + " u32 rwElementSize(u32 type) {\n    %s size%s;\n    switch (type) {\n" % (ty, init)
             + "".join("    case %d: size = %d; break;\n" % c for c in cases) + post + "    }\n    return size;\n}\n")]
REPL = {"cur": [], "local": sw("static inline", "    default: size = 0; break;\n"),
        "local_init": sw("static inline", "    default: break;\n", init=" = 0"),
        "local_s32": sw("static inline", "    default: size = 0; break;\n", ty="s32"),
        "static_only": [(OLD, OLD.replace("static inline", "static"))],
        "local_static": sw("static", "    default: size = 0; break;\n")}
