"""Wave 51 (R1): fn_80450448: the index type as an enum-typed conditional among the arguments
(retail: format and attribute set, then li 2 / blt / li 3)."""
import os
SCORE = ["fn_80450448", "fn_8044F4D0"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
_a = _src.index("u32 fn_80450448(u32 *object) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]
_b = _src.index("u32 fn_8044F4D0(u32 *object, u32 *table) {")
FN2 = _src[_b:_src.index("\n}\n", _b) + 3]
PROTO = "void fn_8046FF34(u32 *format, u32 attr, u32 type);\n"
ENUM = "typedef enum SkinIndexType {\n    SKIN_INDEX_NONE = 0,\n    SKIN_INDEX_DIRECT = 1,\n    SKIN_INDEX8 = 2,\n    SKIN_INDEX16 = 3\n} SkinIndexType;\n"
REPL = {}
for name, expr in {"ge": "((value) >= 0xFF ? SKIN_INDEX16 : SKIN_INDEX8)", "lt": "((value) < 0xFF ? SKIN_INDEX8 : SKIN_INDEX16)",
                   "gt": "((value) > 0xFE ? SKIN_INDEX16 : SKIN_INDEX8)"}.items():
    for pt in ("enum", "u32"):
        proto = PROTO if pt == "u32" else "void fn_8046FF34(u32 *format, u32 attr, SkinIndexType type);\n"
        REPL[name + "_" + pt] = [(PROTO, ENUM + proto), (FN, FN.replace("RwCpp14ValueType(value)", expr)), (FN2, FN2.replace("RwCpp14ValueType(value)", expr))]
