"""Wave 53 (R1): fn_80444E7C on all_run (123 rows): colsim wants `first` (v47) numbered above the
declared locals: the blocks' `first` flags as later webs of one function-scope variable."""
SCORE = ["fn_80444E7C"]
_src = open("src/RenderWare/RpDMorphGameCube.c", "rb").read().decode().replace("\r\n", "\n")
F1 = "        s32 first;\n"
F2 = "        s32 first = 1;\n"
TOPD = "    u32 i;\n    u32 run;\n"


def blocks(which):
    a = _src.index("R1Atomic *fn_80444E7C(")
    body = _src[a:]
    s = body
    res = ""
    n1 = n2 = 0
    while True:
        i1 = s.find(F1)
        i2 = s.find(F2)
        cands = [x for x in (i1, i2) if x >= 0]
        if not cands:
            res += s
            break
        i = min(cands)
        if i == i1:
            n1 += 1
            res += s[:i] + ("" if ("d%d" % n1) in which else F1)
            s = s[i + len(F1):]
        else:
            n2 += 1
            if ("i%d" % n2) in which:
                rest = s[i + len(F2):]
                nl = rest.index("\n") + 1
                res += s[:i] + rest[:nl] + "        first = 1;\n"
                s = rest[nl:]
            else:
                res += s[:i] + F2
                s = s[i + len(F2):]
    return [(body, res.replace(TOPD, TOPD + "    s32 first;\n", 1))]


REPL = {}
for name, which in (("ci", {"i1", "i2"}), ("all", {"d1", "d2", "i1", "i2"}), ("i1", {"i1"}), ("i2", {"i2"}),
                    ("d12", {"d1", "d2"}), ("d2i", {"d2", "i1", "i2"})):
    REPL[name] = blocks(which)
