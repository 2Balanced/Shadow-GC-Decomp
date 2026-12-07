"""Wave 53 (R5): fn_804A6F8C - the list-triangle inlines in fn_804A6CDC's new form (u32 v1/v2, narrow locals) and scoped pragmas."""
import itertools
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def inl(s, form):
    for name, T in (("GcnListTriangle8", "u8"), ("GcnListTriangle16", "u16")):
        a = s.index("static inline void %s(" % name)
        b = s.index("\n}\n", a) + 3
        f = s[a:b]
        if form == "n":
            g = f.replace("    u32 v0 = INDEX(i);\n    %s v2;\n    %s v1;\n" % (T, T),
                          "    %s n1;\n    %s n2;\n    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n" % (T, T))
            g = g.replace("#undef INDEX\n", "#undef INDEX\n    n1 = v1;\n    n2 = v2;\n")
            for k in ("pos", "uv"):
                g = g.replace("%s + v1 *" % k, "%s + n1 *" % k).replace("%s + v2 *" % k, "%s + n2 *" % k)
        elif form == "w":
            g = f.replace("    u32 v0 = INDEX(i);\n    %s v2;\n    %s v1;\n" % (T, T),
                          "    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n")
        elif form == "o":
            g = f.replace("    %s v2;\n    %s v1;\n" % (T, T), "    %s v1;\n    %s v2;\n" % (T, T))
        else:
            g = f
        s = s[:a] + g + s[b:]
    return s
REPL = {}
a = src.index("void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {")
for form, pr in itertools.product(("x", "n", "w", "o"), (None, "opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs")):
    s = inl(src, form)
    if pr:
        a = s.index("void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {")
        b = s.index("\n}\n", a) + 3
        s = s[:a] + "#pragma %s off\n" % pr + s[a:b] + "#pragma %s reset\n" % pr + s[b:]
    REPL["%s_%s" % (form, pr or "none")] = [(src, s)]
