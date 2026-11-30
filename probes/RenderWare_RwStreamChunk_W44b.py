# Wave 44: RwStreamReadChunkHeaderInfo (fn_8047D94C): RwMemNative32 shifting its size parameter in
# place (W44: the inlined copy then keeps the 12 in a register); where the swapped word is declared
# (retail: the size in r4, the word in r5), scored over every function of the file.
import os, itertools
NL = chr(10)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwStreamChunk.c"), encoding="utf-8").read()
def fn(head):
    a = _src.index(head); b = _src.index(NL + "}" + NL, a) + 3
    return _src[a:b]
OLD3 = fn("void *fn_8047D254(void *mem, u32 size) {")
import re
SCORE = sorted(set(re.findall(r"^[A-Za-z][^\n]*?(fn_8047[CD][0-9A-F]+)\(", _src, re.M)))
SW = "*p = (v >> 24) | ((v >> 8) & 0xFF00) | ((v & 0xFF00) << 8) | (v << 24);\n"
H = "void *fn_8047D254(void *mem, u32 size) {\n"
REPL = {
 "vp": [(OLD3, H + "    u32 v;\n    u32 *p = (u32 *)mem;\n\n    for (size >>= 2; size != 0; size--) {\n        v = *p;\n        " + SW + "        p++;\n    }\n    return mem;\n}\n")],
 "pv": [(OLD3, H + "    u32 *p = (u32 *)mem;\n    u32 v;\n\n    for (size >>= 2; size != 0; size--) {\n        v = *p;\n        " + SW + "        p++;\n    }\n    return mem;\n}\n")],
 "blk": [(OLD3, H + "    u32 *p = (u32 *)mem;\n\n    for (size >>= 2; size != 0; size--) {\n        u32 v = *p;\n\n        " + SW + "        p++;\n    }\n    return mem;\n}\n")],
 "nov": [(OLD3, H + "    u32 *p = (u32 *)mem;\n\n    for (size >>= 2; size != 0; size--) {\n        *p = (*p >> 24) | ((*p >> 8) & 0xFF00) | ((*p & 0xFF00) << 8) | (*p << 24);\n        p++;\n    }\n    return mem;\n}\n")],
 "shrstmt": [(OLD3, H + "    u32 v;\n    u32 *p = (u32 *)mem;\n\n    size >>= 2;\n    for (; size != 0; size--) {\n        v = *p;\n        " + SW + "        p++;\n    }\n    return mem;\n}\n")],
 "shrdecl": [(OLD3, H + "    u32 *p = (u32 *)mem;\n\n    size >>= 2;\n    while (size != 0) {\n        u32 v = *p;\n\n        " + SW + "        p++;\n        size--;\n    }\n    return mem;\n}\n")],
 "whiledec": [(OLD3, H + "    u32 v;\n    u32 *p = (u32 *)mem;\n\n    size >>= 2;\n    while (size-- != 0) {\n        v = *p;\n        " + SW + "        p++;\n    }\n    return mem;\n}\n")],
 "memwalk": [(OLD3, H + "    u32 v;\n    void *start = mem;\n\n    for (size >>= 2; size != 0; size--) {\n        v = *(u32 *)mem;\n        *(u32 *)mem = (v >> 24) | ((v >> 8) & 0xFF00) | ((v & 0xFF00) << 8) | (v << 24);\n        mem = (u32 *)mem + 1;\n    }\n    return start;\n}\n")],
}
