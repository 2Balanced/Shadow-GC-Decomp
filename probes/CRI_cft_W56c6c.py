# Wave 56 (C6): fn_80409E1C. W56c6b found opt_propagation off puts the three constant bases in
# retail's r11/r10/r9 (the row offset's init is then `li r0,0; slwi r4,r0,4` from the index, early
# in pass 0), 11 rows. Retail's init is one `li r4,0`: forms where the offset starts as a copy of
# the index (a coalesced mr leaves the index's li in its early place).
import os
import re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
L = "    for (i = 0; i < 256; i++) {\n"
assert L in F


def rows(fn, oname="o", style="paren"):
    def sub(m):
        tbl, k = m.group(1), int(m.group(2))
        if style == "paren":
            off = oname if k == 0 else "(%s + %d)" % (oname, 4 * k)
        else:
            off = oname if k == 0 else "%s + %d" % (oname, 4 * k)
        return "*(Float32 *)((char *)%s + %s)" % (tbl, off)
    return re.sub(r"(lbl_805E04(?:10|0C|08))\[i\]\[(\d)\]", sub, fn)


REPL = {}
for st in ["paren", "flat"]:
    for init in ["copy", "zero", "mul"]:
        f = rows(F, style=st)
        f = f.replace("    Sint32 i;\n", "    Sint32 i;\n    Sint32 o;\n")
        if init == "copy":
            f = f.replace(L, "    i = 0;\n    o = i;\n    for (; i < 256; i++) {\n")
        elif init == "zero":
            f = f.replace(L, "    o = 0;\n    for (i = 0; i < 256; i++) {\n")
        else:
            f = f.replace(L, "    i = 0;\n    o = i * 16;\n    for (; i < 256; i++) {\n")
        f = f.replace("128.0f);\n    }\n}\n", "128.0f);\n        o += 16;\n    }\n}\n")
        assert "o += 16" in f
        REPL["%s_%s_p" % (st, init)] = [(F, P0 + f + P1)]
        REPL["%s_%s" % (st, init)] = [(F, f)]
SCORE = ["fn_80409E1C"]
