"""Wave 50 (R2): fn_80450448 (the skinned vertex format). Retail forms the format's address and
the attribute before the value type's branch (li 2 / blt / li 3) in every fn_8046FF34 call: the
type is a conditional expression among the arguments, not an inline call evaluated first."""
import os

SCORE = ["fn_80450448", "fn_8045066C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8").read()
_a = _src.index("u32 fn_80450448(u32 *object) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]
REPL = {
    "cur": [],
    "tern_ge": [(FN, FN.replace("RwCpp14ValueType(value)", "(value >= 0xFF ? 3 : 2)"))],
    "tern_lt": [(FN, FN.replace("RwCpp14ValueType(value)", "(value < 0xFF ? 2 : 3)"))],
    "macro": [(FN, "#define SKINVALUETYPE(v) ((v) >= 0xFF ? 3 : 2)\n" + FN.replace("RwCpp14ValueType(value)", "SKINVALUETYPE(value)"))],
}

I0 = _src[_src.index("static inline u32 RwCpp14ValueType(u32 value) {"):_src.index("u32 fn_8044EEAC(")]
REPL.update({
    "inl_tern": [(I0, "static inline u32 RwCpp14ValueType(u32 value) {\n    return value >= 0xFF ? 3 : 2;\n}\n\n")],
    "inl_tern_lt": [(I0, "static inline u32 RwCpp14ValueType(u32 value) {\n    return value < 0xFF ? 2 : 3;\n}\n\n")],
    "inl_ifret": [(I0, "static inline u32 RwCpp14ValueType(u32 value) {\n    if (value >= 0xFF) {\n        return 3;\n    }\n    return 2;\n}\n\n")],
    "inl_ifelse": [(I0, "static inline u32 RwCpp14ValueType(u32 value) {\n    u32 type;\n    if (value < 0xFF) {\n        type = 2;\n    } else {\n        type = 3;\n    }\n    return type;\n}\n\n")],
})

WR = ("static inline void SkinSetValueType(u32 *format, u32 attr, u32 value) {\n"
      "    u32 type = 2;\n    if (value >= 0xFF) {\n        type = 3;\n    }\n"
      "    fn_8046FF34(format, attr, type);\n}\n\n")
def wrap(fn):
    import re
    return re.sub(r"fn_8046FF34\(skinVertexFormat, ([^,]+), RwCpp14ValueType\(value\)\);",
                  r"SkinSetValueType(skinVertexFormat, \1, value);", fn)
REPL.update({
    "wrap": [(FN, WR + wrap(FN))],
})
