"""Wave 45 (w2): fn_80471300 (the wide map), the fill loop bounded by the count, hill climb over the
declaration orders (build/t/climb.py) with the code loop's pointer and copy propagation variants."""
import os
SCORE = ["fn_80471300"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"), encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_80471300(Rt2dFont *font) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
F0 = "        for (i = 0; i < range + 1; i++) {\n"
L = {"l": "    s32 lowest;\n", "n": "    s32 num;\n", "g": "    Rt2dGlobals *globals;\n", "h": "    s32 highest;\n",
     "f": "    s32 found;\n", "r": "    s32 range;\n", "t": "    s16 *table;\n", "c": "    s32 *codes;\n", "i": "    s32 i;\n"}
DECL = "".join(L[k] for k in "lnghfrtci")
assert DECL in FN
PRAG = os.environ.get("W45_PRAG", "")
def make(o):
    fn = FN.replace(DECL, "".join(L[k] for k in o), 1).replace(F0, "        for (i = 0; i < num; i++) {\n", 1)
    if PRAG:
        fn = "#pragma %s off\n" % PRAG + fn + "#pragma %s reset\n" % PRAG
    return _src.replace(FN, fn, 1)
START = ["lnghfrtci", "nlgfhrtci", "rnlghftci"]
NUMMODE = os.environ.get("W45_NUM", "")
_make0 = make
def make(o):
    t = _make0(o)
    if NUMMODE:
        fn = t[t.index("Rt2dFont *fn_80471300(Rt2dFont *font) {"):]
        fn = fn[:fn.index("\n}\n") + 3]
        f2 = fn.replace("        num = range + 1;\n", "").replace("num * 2", "(range + 1) * 2").replace("i < num;", "i < range + 1;").replace("font->wideCount = num;", "font->wideCount = range + 1;").replace("    s32 num;\n", "")
        t = t.replace(fn, f2, 1)
    return t
