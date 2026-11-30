"""Wave 45 (w1), RpSkinGameCube fn_8044F4D0 / fn_80450448: the component type of the vertex
format as an expression in the argument (retail sets the other arguments first)."""
SCORE = ["fn_8044F4D0", "fn_80450448", "fn_8044EEAC"]
OLD = """static inline u32 RwCpp14ValueType(u32 value) {
    u32 type = 2;
    if (value >= 0xFF) {
        type = 3;
    }
    return type;
}
"""
REPL = {
 "m_lt": [(OLD, "#define RwCpp14ValueType(value) ((value) < 0xFF ? 2 : 3)\n")],
 "m_ge": [(OLD, "#define RwCpp14ValueType(value) ((value) >= 0xFF ? 3 : 2)\n")],
 "i_lt": [(OLD, "static inline u32 RwCpp14ValueType(u32 value) {\n    return value < 0xFF ? 2 : 3;\n}\n")],
 "i_ge": [(OLD, "static inline u32 RwCpp14ValueType(u32 value) {\n    return value >= 0xFF ? 3 : 2;\n}\n")],
 "m_lt_s": [(OLD, "#define RwCpp14ValueType(value) ((u32)(value) < 0xFF ? 2 : 3)\n")],
}
import os
_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "RenderWare", "RpSkinGameCube.c")
_s = open(_p, "rb").read().decode().replace("\r\n", "\n")
import re
def allcalls(src, fn):
    return re.sub(r"fn_8046FF34\(skinVertexFormat, ([^;]*?), RwCpp14ValueType\(value\)\);", lambda m: fn(m.group(1)), src)
H1 = OLD + """
static inline void RwCpp14SetType(u32 *format, u32 attr, u32 value) {
    if (value < 0xFF) {
        fn_8046FF34(format, attr, 2);
    } else {
        fn_8046FF34(format, attr, 3);
    }
}
"""
H2 = OLD + """
static inline void RwCpp14SetType(u32 *format, u32 attr, u32 value) {
    if (value >= 0xFF) {
        fn_8046FF34(format, attr, 3);
    } else {
        fn_8046FF34(format, attr, 2);
    }
}
"""
NEWS = allcalls(_s, lambda a: "RwCpp14SetType(skinVertexFormat, %s, value);" % a)
NEWI = allcalls(_s, lambda a: "if (value < 0xFF) {\n        fn_8046FF34(skinVertexFormat, %s, 2);\n    } else {\n        fn_8046FF34(skinVertexFormat, %s, 3);\n    }" % (a, a))
REPL = {
 "base": [],
 "h1": [(_s, NEWS.replace(OLD, H1))],
 "h2": [(_s, NEWS.replace(OLD, H2))],
 "inl": [(_s, NEWI)],
}
SCORE = ["fn_80450448"]
REPL = {"m_lt": [(OLD, "#define RwCpp14ValueType(value) ((value) < 0xFF ? 2 : 3)\n")]}
