# Wave 44: the quad builder (fn_8047832C): retail walks copies of the string, the indices and the
# base (mr r20,r27; mr r26,r25; clrlwi r27,r23,16 ahead of the loop) and tests the length unsigned.
import os, itertools
SCORE = ["fn_8047832C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read()
_a = _src.index("s32 fn_8047832C(const char *string")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
D_OLD = "    s32 offset;\n\n    fn_80478AE8(&desc, &height);"
assert D_OLD in OLD
I_OLD = "    vertex = vertices;\n    count = 0;\n    numVertices = 0;\n    offset = 0;\n    for (i = 0; i < length; i++, string++) {\n        s32 c = *string;"
assert I_OLD in OLD
IDX_OLD = "        indices[0] = base;\n        indices[1] = base + 1;\n        indices[2] = base + 2;\n        indices[3] = base;\n        indices[4] = base + 2;\n        indices[5] = base + 3;\n        base += 4;\n        indices += 6;\n"
assert IDX_OLD in OLD
IDX_NEW = IDX_OLD.replace("indices", "index").replace("base", "b")
def var(copies, loop, order):
    DD = {"s": "    const char *s;\n", "x": "    u16 *index;\n", "b": "    u16 b;\n"}
    decl = "    s32 offset;\n" + "".join(DD[k] for k in order if k in copies) + "\n    fn_80478AE8(&desc, &height);"
    AS = {"s": "    s = string;\n", "x": "    index = indices;\n", "b": "    b = base;\n"}
    S = "s" if "s" in copies else "string"
    head = {"s": "for (i = 0; i < length; i++, %s++) {" % S, "u": "for (i = 0; (u32)i < (u32)length; i++, %s++) {" % S,
            "ul": "for (i = 0; i < (u32)length; i++, %s++) {" % S}[loop]
    init = "    vertex = vertices;\n" + "".join(AS[k] for k in order if k in copies) + "    count = 0;\n    numVertices = 0;\n    offset = 0;\n    " + head + "\n        s32 c = *%s;" % S
    new = OLD.replace(D_OLD, decl).replace(I_OLD, init)
    idx = IDX_OLD
    if "x" in copies: idx = idx.replace("indices", "index")
    if "b" in copies: idx = idx.replace("base", "b")
    return new.replace(IDX_OLD, idx)
REPL = {}
for copies in ("sxb", "sx", "s", "xb", "b", ""):
    for loop in ("s", "u", "ul"):
        for order in (("sxb", "bxs", "xsb") if len(copies) > 1 else ("sxb",)):
            REPL["%s_%s_%s" % (copies or "none", loop, order)] = [(OLD, var(copies, loop, order))]
