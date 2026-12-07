"""Wave 53 (R5): fn_80465ED4 - the copy loop (whole, or its inner loop) as an inline so size is numbered inside the expansion."""
import itertools
SCORE = ["fn_80465ED4"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80465ED4(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
LOOP = F[F.index("    { u32 i; for (i = 0; i < streams; i++) {\n        u32 j;"):F.index("    return result;\n}")]
REPL = {}
# S1: whole loop as an inline
decls = {
 "ijsd": ("u32 i;", "u32 j;", "u32 size;", "u8 *source;", "u8 *dest;"),
}
import itertools as it
names = ["i", "j", "size", "source", "dest"]
types = {"i": "u32 i;", "j": "u32 j;", "size": "u32 size;", "source": "u8 *source;", "dest": "u8 *dest;"}
for perm in it.permutations(names):
    if perm.index("source") > perm.index("dest"):
        continue
    d = "".join("    %s\n" % types[n] for n in perm)
    inl = ("static inline void rwCopyStreams(u32 *descriptors, u8 *inputs, u32 *result, u32 streams, u32 vertices) {\n" + d +
           "    for (i = 0; i < streams; i++) {\n"
           "        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));\n"
           "        source = *(u8 **)(inputs + i * 0x18);\n"
           "        dest = (u8 *)result[i * 2];\n"
           "        for (j = 0; j < vertices; j++) {\n"
           "            if (((s32 *)descriptors[i * 2])[j] == -1) {\n"
           "                memcpy(dest, source, size);\n"
           "                dest += size;\n"
           "            }\n"
           "            source += size;\n"
           "        }\n"
           "        result[i * 2 + 1] = descriptors[i * 2 + 1];\n"
           "    }\n}\n\n")
    f = F.replace(LOOP, "    rwCopyStreams(descriptors, inputs, result, streams, vertices);\n")
    REPL["W_" + "_".join(perm)] = [(F, inl + f)]
# S2: inner loop as an inline (size computed inside from the type)
for perm in it.permutations(["j", "size"]):
    d = "".join("    %s\n" % types[n] for n in perm)
    inl = ("static inline void rwCopyStream(u8 *dest, u8 *source, u32 *descriptors, u32 i, u32 type, u32 vertices) {\n" + d +
           "    size = rwElementSize(type);\n"
           "    for (j = 0; j < vertices; j++) {\n"
           "        if (((s32 *)descriptors[i * 2])[j] == -1) {\n"
           "            memcpy(dest, source, size);\n"
           "            dest += size;\n"
           "        }\n"
           "        source += size;\n"
           "    }\n}\n\n")
    body = ("    { u32 i; for (i = 0; i < streams; i++) {\n"
            "        rwCopyStream((u8 *)result[i * 2], *(u8 **)(inputs + i * 0x18), descriptors, i, *(u32 *)(inputs + i * 0x18 + 4), vertices);\n"
            "        result[i * 2 + 1] = descriptors[i * 2 + 1];\n"
            "    }}\n")
    REPL["I_" + "_".join(perm)] = [(F, inl + F.replace(LOOP, body))]
