"""Wave 47 (r2): fn_8049572C / fn_804959C0 32-bit case: the row offset as a later web of the function-scope
tile counter (the web lever of RpInterpolatorGameCube)."""
SCORE = ["fn_8049572C", "fn_804959C0"]
import re
src = open("src/RenderWare/RwGameCubeRaster.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def case32(fn):
    a = src.index(fn)
    b = src.index("    case 32: {", a)
    c = src.index("    case 24:", b)
    return src[b:c]
REPL = {}
for fk, fn in (("a", "void fn_8049572C("), ("b", "void fn_804959C0(")):
    old = case32(fn)
    new = old.replace("        RwInt32 offset;\n", "")
    new = re.sub(r"\boffset\b", "tile", new)
    REPL[fk] = [(old, new)]
REPL["ab"] = REPL["a"] + REPL["b"]
