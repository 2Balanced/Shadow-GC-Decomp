"""Wave 55 (R5): fn_80466194 with every local declared at the top (RenderWare's style), so the
declaration order alone sets the numbering colsim asks for (total between the link walk's locals,
the result below the loop values). D0 = build/t/varD.c's numbering written flat."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]

DECL = {
    "total": "    u32 total;\n", "hb": "    u32 headerBytes;\n", "off": "    u32 offset;\n",
    "i": "    u32 i;\n", "v": "    u32 v;\n", "j": "    u32 j;\n", "size": "    u32 size;\n",
    "b": "    u8 *b;\n", "res": "    u32 *result;\n", "a": "    u8 *a;\n", "same": "    s32 same;\n",
    "same2": "    s32 same2;\n", "equal": "    s32 equal;\n", "b2": "    u8 *b2;\n",
    "walk": "    u8 *walk;\n", "link": "    s8 link;\n", "ls": "    u32 linkSize;\n",
    "data": "    u8 *data;\n", "a2": "    u8 *a2;\n",
}
BODY = """    total = streams * vertices;
    headerBytes = streams << 3;
    result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);
    if (result == NULL) return NULL;
    memset(result, 0, headerBytes);
    offset = headerBytes;
    for (i = 0; i < total; i++) {
        (result + streams * 2)[i] = 0xFFFFFFFF;
    }
    for (i = 0; i < streams; i++) {
        result[i * 2] = (u32)result + offset;
        result[i * 2 + 1] = vertices;
        offset += vertices * 4;
    }
    for (i = 0; i < streams; i++) {
        RW_ELEMENT_SIZE(size, *(u32 *)(((u8 *)descriptors + i * 0x18) + 4))
        for (v = 0; v < vertices; v++) {
            if (((s32 *)result[i * 2])[v] != -1) continue;
            for (j = v; j < vertices; j++) {
                if (v == j) continue;
                b = *(u8 **)((u8 *)descriptors + i * 0x18) + j * size;
                a = *(u8 **)((u8 *)descriptors + i * 0x18) + v * size;
                RW_ELEMENT_EQUAL(same, *(u32 *)(((u8 *)descriptors + i * 0x18) + 4), a, b)
                if (!same) continue;
                equal = 1;
                link = ((s8 *)descriptors + i * 0x18)[8];
                linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                walk = ((u8 *)descriptors + i * 0x18);
                while (link >= 0) {
                    data = *(u8 **)((u8 *)descriptors + link * 0x18);
                    a2 = data + v * linkSize;
                    b2 = data + j * linkSize;
                    RW_ELEMENT_EQUAL(same2, *(u32 *)((u8 *)descriptors + link * 0x18 + 4), a2, b2)
                    if (!same2) {
                        equal = 0;
                        break;
                    }
                    link = ((s8 *)walk)[9];
                    walk++;
                    linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                }
                if (equal) {
                    ((u32 *)result[i * 2])[j] = v;
                    result[i * 2 + 1]--;
                }
            }
        }
    }
    return result;
}
"""
HEAD = "u32 *fn_80466194(u32 *descriptors, u32 streams, u32 vertices) {\n"
D0 = "total hb off i v j size b res a same same2 equal b2 walk link ls data a2"


def mk(order):
    assert sorted(order.split()) == sorted(DECL), order
    return [(F, HEAD + "".join(DECL[x] for x in order.split()) + BODY)]


def moved(order, name, before):
    o = order.split()
    o.remove(name)
    o.insert(o.index(before), name)
    return " ".join(o)


REPL = {"D0": mk(D0)}
for k, before in {"ls": "ls", "data": "data", "a2": "a2", "link": "link"}.items():
    REPL["total_before_" + k] = mk(moved(D0, "total", before))
REPL["total_last"] = mk(D0.replace("total ", "") + " total")

# sweep: the result and the total each at every place after the first compare's b
SWEEP = {}
base = D0.replace(" res", "").replace("total ", "").split()
for ri in range(base.index("b") + 1, len(base) + 1):
    o1 = base[:ri] + ["res"] + base[ri:]
    for ti in range(o1.index("res"), len(o1) + 1):
        o2 = o1[:ti] + ["total"] + o1[ti:]
        SWEEP["r%02d_t%02d" % (ri, ti)] = mk(" ".join(o2))
import os
if os.environ.get("W55K_SWEEP"):
    REPL = SWEEP

# coordinate sweep: every local moved to every place of the order in build/t/order.txt
if os.environ.get("W55K_MOVE"):
    cur = open("build/t/order.txt").read().split()
    REPL = {"cur": mk(" ".join(cur))}
    for nm in cur:
        rest = [x for x in cur if x != nm]
        for p in range(len(rest) + 1):
            o = rest[:p] + [nm] + rest[p:]
            if o != cur:
                REPL["mv_%s_%02d" % (nm, p)] = mk(" ".join(o))
