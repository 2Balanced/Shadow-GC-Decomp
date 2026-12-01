"""Wave 47 (r2, round 2): 32-bit case: the row offset held in another variable of the case (a later web)."""
SCORE = ["fn_8049572C", "fn_804959C0"]
import re
src = open("src/RenderWare/RwGameCubeRaster.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def case32(fn):
    a = src.index(fn); b = src.index("    case 32: {", a); c = src.index("    case 24:", b)
    return src[b:c]
REPL = {}
for fk, fn in (("a", "void fn_8049572C("), ("b", "void fn_804959C0(")):
    old = case32(fn)
    for vn in ("at", "x", "y"):
        if vn == "x" or vn == "y":
            continue
        new = old.replace("        RwInt32 offset;\n", "")
        new = re.sub(r"\boffset\b", vn, new.replace("at = ", "AT = ").replace("(at", "(AT").replace("at +", "AT +").replace("+ at", "+ AT"))
        new = re.sub(r"\bat\b", "at", new).replace("AT", "pos")
        new = new.replace("        RwInt32 at;\n", "        RwInt32 at;\n        RwInt32 pos;\n")
        REPL[fk + vn] = [(old, new)]
    # for-header init
    new = old.replace("            offset = 0;\n", "").replace("            for (x = 0; x < width; x++) {", "            for (offset = 0, x = 0; x < width; x++) {")
    REPL[fk + "for"] = [(old, new)]
