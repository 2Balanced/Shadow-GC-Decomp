"""Wave 54 (R5): fn_80466194 - the link walk written in place (no rwLinksEqual definition: ours spends
9 more @N temporaries than retail between fn_80465ED4's and fn_80466194's jump tables, exactly that
definition's cost)."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
DEF = src[src.index("static inline s32 rwLinksEqual("):src.index("/* descriptors is an array of 0x18-byte")]
CALL = """                    if (rwLinksEqual((u8 *)descriptors, descriptor, v, j)) {
                        ((u32 *)header[0])[j] = v;
                        header[1]--;
                    }
"""
assert CALL in src
WALKS = {
 "w0": """                    {
                        s32 equal = 1;
                        u8 *walk = descriptor;
                        s8 link = walk[8];
                        u32 linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                        while (link >= 0) {
                            u8 *other = (u8 *)descriptors + link * 0x18;
                            u8 *data = *(u8 **)other;
                            if (!rwElementEqual(*(u32 *)(other + 4), data + v * linkSize, data + j * linkSize)) {
                                equal = 0;
                                break;
                            }
                            link = walk[9];
                            walk++;
                            linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                        }
                        if (equal) {
                            ((u32 *)header[0])[j] = v;
                            header[1]--;
                        }
                    }
""",
}
W1 = WALKS["w0"].replace("""                        u8 *walk = descriptor;
                        s8 link = walk[8];
                        u32 linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
""", """                        s8 link = descriptor[8];
                        u32 linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                        u8 *walk = descriptor;
""")
WALKS["w1"] = W1
WALKS["w2"] = W1.replace("                        u8 *walk = descriptor;\n", "").replace("                        s32 equal = 1;\n", "                        s32 equal = 1;\n                        u8 *walk;\n").replace(
    "                        while (link >= 0) {\n", "                        walk = descriptor;\n                        while (link >= 0) {\n")
REPL = {}
for k, w in WALKS.items():
    REPL[k] = [(DEF, ""), (CALL, w)]
    REPL[k + "_sw"] = [(DEF, ""), (CALL, w.replace("data + v * linkSize, data + j * linkSize", "data + j * linkSize, data + v * linkSize"))]
REPL["base"] = [("u32 fn_8046693C(", "u32 fn_8046693C(")]
