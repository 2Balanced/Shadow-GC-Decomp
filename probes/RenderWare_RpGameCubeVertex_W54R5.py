"""Wave 54 (R5): fn_80465ED4 - colsim wants the weld map offset (v50) numbered above the element size
(v57) and nothing else moved: the offset as an explicit local of an inline that holds the inner loop,
dest/source reached through pointers to the caller's locals (resolved to the locals)."""
SCORE = ["fn_80465ED4"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80465ED4(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
INNER = """        { for (j = 0; j < vertices; j++) {
            if (((s32 *)descriptors[i * 2])[j] == -1) {
                memcpy(dest, source, size);
                dest += size;
            }
            source += size;
        }}
"""
assert INNER in F
REPL = {}
def inl(decl, sig, body_off, call):
    return ("static inline void rwCopyKept(%s) {\n%s" % (sig, decl) +
            "    for (*pj = 0; *pj < vertices; (*pj)++) {\n"
            "        if (*(s32 *)((u8 *)*map + off) == -1) {\n"
            "            memcpy(*pdest, *psource, size);\n"
            "            *pdest += size;\n"
            "        }\n"
            "        *psource += size;\n"
            "        off += 4;\n"
            "    }\n}\n\n", call)
SIGS = {
 "A": "u8 **pdest, u8 **psource, u32 *pj, u32 *map, u32 size, u32 vertices",
 "B": "u8 **pdest, u8 **psource, u32 *pj, u32 *map, u32 vertices, u32 size",
 "C": "u32 size, u8 **pdest, u8 **psource, u32 *pj, u32 *map, u32 vertices",
}
CALLS = {
 "A": "rwCopyKept(&dest, &source, &j, &descriptors[i * 2], size, vertices);",
 "B": "rwCopyKept(&dest, &source, &j, &descriptors[i * 2], vertices, size);",
 "C": "rwCopyKept(size, &dest, &source, &j, &descriptors[i * 2], vertices);",
}
for k in SIGS:
    for dk, decl in (("loc", "    u32 off = 0;\n"), ("loc2", "    u32 off;\n    off = 0;\n")):
        defn, call = inl(decl, SIGS[k], None, CALLS[k])
        f = F.replace(INNER, "        " + call + "\n")
        REPL["%s_%s" % (k, dk)] = [(F, defn + f)]
    # offset as a parameter, passed 0
    sig = SIGS[k].replace("u32 *map", "u32 *map, u32 off")
    defn, _ = inl("", sig, None, "")
    c = CALLS[k].replace("&descriptors[i * 2]", "&descriptors[i * 2], 0")
    REPL["%s_par" % k] = [(F, defn + F.replace(INNER, "        " + c + "\n"))]
    sig = SIGS[k].replace("u8 **pdest", "u32 off, u8 **pdest")
    defn, _ = inl("", sig, None, "")
    c = CALLS[k].replace("(", "(0, ", 1)
    REPL["%s_par0" % k] = [(F, defn + F.replace(INNER, "        " + c + "\n"))]
