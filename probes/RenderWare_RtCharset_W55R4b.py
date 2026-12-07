"""Wave 55 (R4): RtCharsetSetColors. Inline locals are numbered upwards in declaration order;
retail's colouring wants line < font < p < y < c < row < column, so the font pointer becomes a
local of the helper (copied from a parameter) declared between line and p."""
SCORE = ["fn_80478C14"]
import itertools as _it
OLDH = """static inline void CharsetDrawFont(s32 stride, u8 *pixels, const RtCharsetDesc *desc, const u8 *font) {
    u8 *line;
    s32 row;
    s32 column;
    u8 *p;
    s32 y;
    s32 c;
"""
D = {"line": "    u8 *line;\n", "row": "    s32 row;\n", "column": "    s32 column;\n", "p": "    u8 *p;\n", "y": "    s32 y;\n", "c": "    s32 c;\n", "font": "    const u8 *font;\n"}
REPL = {}
orders = set()
base = ["line", "font", "p", "y", "c", "row", "column"]
orders.add(tuple(base))
for i in range(len(base)):
    for j in range(len(base)):
        if i != j:
            o = list(base); x = o.pop(i); o.insert(j, x); orders.add(tuple(o))
for o in orders:
    for ini in ("top", "assign"):
        hdr = "static inline void CharsetDrawFont(s32 stride, u8 *pixels, const RtCharsetDesc *desc, const u8 *fontData) {\n" + "".join(D[n] for n in o)
        rep = [(OLDH, hdr), ("\n    row = 0;\n", "\n    font = fontData;\n    row = 0;\n" if ini == "top" else "\n    row = 0;\n")]
        if ini == "assign":
            rep.append(("    c = 1;\n    do {\n", "    c = 1;\n    font = fontData;\n    do {\n"))
        REPL["%s_%s" % ("".join(n[:2] for n in o), ini)] = rep
_BEST = REPL["lifopycroco_top"]
_OLDC = """    RtCharset *result = 0;
    void *image;
    s32 stride;
    u8 *pixels;
"""
_CD = {"result": "    RtCharset *result = 0;\n", "image": "    void *image;\n", "stride": "    s32 stride;\n", "pixels": "    u8 *pixels;\n"}
for _o in _it.permutations(["result", "image", "stride", "pixels"]):
    _n = "c_" + "".join(x[:2] for x in _o)
    if _o == ("result", "image", "stride", "pixels"):
        continue
    REPL[_n] = _BEST + [(_OLDC, "".join(_CD[x] for x in _o))]
