"""Wave 55 (R5): fn_80466194 - declared integer types of the element sizes, the counters and the
compare results (the int/long conversion lever that closed fn_80465ED4)."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
DECLS = {
 "size": "        u32 size;\n",
 "v": "        u32 v;\n",
 "same": "                    s32 same;\n",
 "same2": "                    s32 same2;\n",
 "equal": "                    s32 equal = 1;\n",
 "linkSize": "                    u32 linkSize = ",
 "total": "    u32 total = ",
 "hdr": "    u32 headerBytes = ",
 "offset": "    u32 offset;\n",
 "i": "    u32 i;\n",
}
TYPES = ["s32", "int", "unsigned int", "u32", "u16", "u8", "s16"]
REPL = {"base": []}
for k, d in DECLS.items():
    assert F.count(d) == 1, k
    cur = d.strip().split()[0]
    for t in TYPES:
        if t == cur:
            continue
        nd = d.replace(cur + " ", t + " ", 1)
        REPL["%s_%s" % (k, t.replace(" ", ""))] = [(F, F.replace(d, nd))]
