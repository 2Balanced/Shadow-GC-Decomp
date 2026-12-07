"""Wave 56 (R4): fn_8048E300 (the box walk that sets the leaves' index)."""
SCORE = ["fn_8048E300"]
import re as _re
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
OLD = _re.search(r"void fn_8048E300\(rwPalQuantNode \*node, s32 \*pos, s32 level, const rwPalQuantBox \*box,\n *u8 index\) \{\n.*?\n}\n", _s, _re.S).group(0)
def v(*pairs, pre="", post=""):
    fn = OLD
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(OLD, pre + fn + post)]
REPL = {"cur": []}
T1 = """    a0 = (1 << level) + pos[0] - box->col0[0];
    a1 = (1 << level) + pos[1] - box->col0[1];
    a2 = (1 << level) + pos[2] - box->col0[2];
    a3 = (1 << level) + pos[3] - box->col0[3];
"""
assert T1 in OLD
T1p = "".join("    a%d = pos[%d] + (1 << level) - box->col0[%d];\n" % (k, k, k) for k in range(4))
REPL["ps"] = v((T1, T1p))
