"""Wave 52 (R4): fn_8047832C with walking copies of the string, the indices and the base (retail
`mr r20,string; mr r26,indices; clrlwi r27,base,16` at the loop: copies between declared variables
stay copies), the frame buffer read once, the length tested unsigned."""
import itertools, os
SCORE = ["fn_8047832C"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read().replace("\r\n", "\n")
A = _o.index("s32 fn_8047832C(")
FN = _o[A:_o.index("\n}\n", A) + 3]
FB2 = "    height = RWSRCGLOBAL(curCamera)->frameBuffer->height;\n    width = RWSRCGLOBAL(curCamera)->frameBuffer->width;\n"
FB1 = "    {\n        RwRaster *fb = RWSRCGLOBAL(curCamera)->frameBuffer;\n\n        height = fb->height;\n        width = fb->width;\n    }\n"
assert FB2 in FN
INIT = "    vertex = vertices;\n    count = 0;\n    numVertices = 0;\n    offset = 0;\n    for (i = 0; i < length; i++, string++) {\n        s32 c = *string;\n"
assert INIT in FN
DECL = "    s32 offset;\n"
def make(fb, bt, order, lenu):
    f = FN
    if fb:
        f = f.replace(FB2, FB1)
    decl = DECL + "    const char *str;\n    u16 *idx;\n    %s b;\n" % bt
    f = f.replace(DECL, decl, 1)
    st = {"v": "    vertex = vertices;\n", "x": "    idx = indices;\n", "s": "    str = string;\n", "b": "    b = base;\n"}
    cond = "(u32)i < (u32)length" if lenu else "i < length"
    init = "".join(st[c] for c in order) + "    count = 0;\n    numVertices = 0;\n    offset = 0;\n    for (i = 0; %s; i++, str++) {\n        s32 c = *str;\n" % cond
    f = f.replace(INIT, init)
    f = f.replace("        indices[0] = base;\n        indices[1] = base + 1;\n        indices[2] = base + 2;\n        indices[3] = base;\n        indices[4] = base + 2;\n        indices[5] = base + 3;\n        base += 4;\n        indices += 6;\n",
                  "        idx[0] = b;\n        idx[1] = b + 1;\n        idx[2] = b + 2;\n        idx[3] = b;\n        idx[4] = b + 2;\n        idx[5] = b + 3;\n        b += 4;\n        idx += 6;\n")
    return [(FN, f)]
REPL = {"cur": []}
for fb in (0, 1):
    for bt in ("s32", "u32", "u16"):
        for lenu in (0, 1):
            REPL["fb%d_%s_l%d" % (fb, bt, lenu)] = make(fb, bt, "vxsb", lenu)
for order in itertools.permutations("vxsb"):
    REPL["ord_" + "".join(order)] = make(1, "s32", "".join(order), 1)
