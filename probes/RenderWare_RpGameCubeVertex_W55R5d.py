"""Wave 55 (R5): fn_80466194 - colsim: the result must be numbered below the loop counters, the
vertex loop's v/d/size and the first compare's b (renumber 34.5..45.5), so retail declared them
ahead of it: hoist those declarations to the top, the result declared after them."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
HEAD = """    u32 total = streams * vertices;
    u32 headerBytes = streams << 3;
    u32 *result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);
    u32 offset;
    u32 i;
    if (result == NULL) return NULL;
"""
BLK = """        u32 v;
        u8 *d;
        u32 size;
"""
BB = """                    u8 *b = *(u8 **)d + offset * size;
                    u8 *a = *(u8 **)d + v * size;
                    s32 same;
"""
BB2 = """                    u8 *a;
                    s32 same;
                    b = *(u8 **)d + offset * size;
                    a = *(u8 **)d + v * size;
"""
for s in (HEAD, BLK, BB):
    assert F.count(s) == 1
G = F.replace(BLK, "").replace(BB, BB2)
DECL = {"total": "    u32 total = streams * vertices;\n", "hb": "    u32 headerBytes = streams << 3;\n",
        "res": "    u32 *result;\n", "off": "    u32 offset;\n", "i": "    u32 i;\n",
        "v": "    u32 v;\n", "d": "    u8 *d;\n", "size": "    u32 size;\n", "b": "    u8 *b;\n"}
ALLOC = "    result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);\n    if (result == NULL) return NULL;\n"
ORDERS = {
 "A": "total hb off i v d size b res",
 "B": "off i v d size b total hb res",
 "D": "v d size b total hb off i res",
 "E": "total hb i off v d size b res",
 "F": "total hb off i b size d v res",
 "G": "off i total hb v d size b res",
 "H": "total off i v d size b hb res",
 "J": "total hb off i v d size b res",
 "K": "total hb v d size b off i res",
}
REPL = {}
for k, o in ORDERS.items():
    head = "".join(DECL[x] for x in o.split()) + ALLOC
    REPL[k] = [(F, G.replace(HEAD, head))]
