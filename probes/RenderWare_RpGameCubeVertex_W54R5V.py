"""Wave 54 (R5): fn_80465ED4 - the copy loop's element size from the statement macro
RW_ELEMENT_SIZE (a named local, not an inline result), into a new local or a later web of a dead
one (bytes, headerBytes)."""
import itertools, re
SCORE = ["fn_80465ED4"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80465ED4(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
MACDEF = src[src.index("#define RW_ELEMENT_SIZE("):src.index("#define RW_ELEMENT_EQUAL(")]
L = "        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"
assert L in F
DEST = "        u8 *dest = (u8 *)result[i * 2];\n"
M = "        RW_ELEMENT_SIZE(%s, *(u32 *)(inputs + i * 0x18 + 4))\n"
USE = "memcpy(dest, source, size);\n                dest += size;\n            }\n            source += size;"
assert USE in F
REPL = {}
for var in ("size", "bytes", "headerBytes"):
    use = USE.replace("size", var)
    for pos in ("top", "after"):
        f = F
        if var == "size":
            if pos == "top":
                f = f.replace(L, "        u32 size;\n" + M % "size")
            else:
                f = f.replace(L, "        u32 size;\n").replace(DEST, DEST + M % "size")
        else:
            if pos == "top":
                f = f.replace(L, M % var)
            else:
                f = f.replace(L, "").replace(DEST, DEST + M % var)
            f = f.replace(USE, use)
        REPL["%s_%s" % (var, pos)] = [(F, MACDEF + f)]
REPL["size_fn"] = [(F, MACDEF + F.replace(L, M % "size").replace("    u32 *result;\n", "    u32 *result;\n    u32 size;\n"))]
REPL["size_fn0"] = [(F, MACDEF + F.replace(L, M % "size").replace("    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;\n", "    u32 size;\n    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;\n"))]
