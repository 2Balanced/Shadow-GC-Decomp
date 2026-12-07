"""Wave 56 (R5): fn_804A6F8C - the list lookups' switch writes wide locals (loads straight into
them, no coalesced copies) and the narrowing to the index type comes after the switch."""
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def body(T):
    a = src.index("static inline void GcnListTriangle%s(" % ("8" if T == "u8" else "16"))
    b = src.index("\n}\n", a) + 3
    return src[a:b]
B8, B16 = body("u8"), body("u16")
def var(B, T, mode):
    s = B.replace("    %s v2;\n    %s v1;\n" % (T, T), "    u32 w2;\n    u32 w1;\n" if mode[0] == "a" else "    u32 w1;\n    u32 w2;\n")
    s = s.replace("        v1 = INDEX", "        w1 = INDEX").replace("        v2 = INDEX", "        w2 = INDEX")
    if mode[1] == "cast":
        s = s.replace("v1 *", "(%s)w1 *" % T).replace("v2 *", "(%s)w2 *" % T)
    elif mode[1] == "loc":
        s = s.replace("#undef INDEX\n", "#undef INDEX\n    {\n    %s v1 = w1;\n    %s v2 = w2;\n" % (T, T)).replace("\n}\n", "\n    }\n}\n")
    elif mode[1] == "loc2":
        s = s.replace("#undef INDEX\n", "#undef INDEX\n    {\n    %s v2 = w2;\n    %s v1 = w1;\n" % (T, T)).replace("\n}\n", "\n    }\n}\n")
    return s
REPL = {}
for m0 in ("a", "b"):
    for m1 in ("cast", "loc", "loc2"):
        REPL["e_%s_%s" % (m0, m1)] = [(B8, var(B8, "u8", (m0, m1))), (B16, var(B16, "u16", (m0, m1)))]
