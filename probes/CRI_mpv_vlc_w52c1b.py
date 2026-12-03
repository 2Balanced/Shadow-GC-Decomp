import re
src = open('src/CRI/mpv_vlc.c', newline='').read().replace('\r\n', '\n')
a = src.index("    if (work != NULL) {\n")
b = src.index("\n    }\n", a) + 7
BLK = src[a:b]
pairs = re.findall(r"        (lbl_\w+) = work \+ (0x[0-9A-F]+);\n        fn_80402208\(\1, (\w+), (0x[0-9A-F]+)\);\n", BLK)
assert len(pairs) == 13, len(pairs)
def gen(fmt, base300=None, split=7):
    out = "    if (work != NULL) {\n"
    for k, (g, off, s, n) in enumerate(pairs):
        o = int(off, 16)
        if base300 and k >= split:
            expr = "q - 0x%X" % (0x300 - o) if o != 0x300 else "q"
        else:
            expr = "work + 0x%X" % o
        out += fmt.format(g=g, e=expr, s=s, n=n)
    return out + "    }\n"
F1 = "        {{\n            u8 *d = {e};\n            {g} = d;\n            fn_80402208(d, {s}, {n});\n        }}\n"
F2 = "        {{\n            u8 *d;\n            {g} = d = {e};\n            fn_80402208(d, {s}, {n});\n        }}\n"
F3 = "        {{\n            u8 *d = {e};\n            {g} = d;\n            fn_80402208({g}, {s}, {n});\n        }}\n"
DQ = "    u8 *q;\n"
FN = "void fn_803DE34C(u8 *work) {\n"
REPL = {}
for fk, f in (("F1", F1), ("F2", F2), ("F3", F3)):
    REPL[fk] = [(BLK, gen(f))]
    for sp in (7, 8):
        nb = gen(f, True, sp)
        REPL["%sq%d" % (fk, sp)] = [(BLK, nb.replace("    if (work != NULL) {\n", "    if (work != NULL) {\n        q = work + 0x300;\n")), (FN, FN + DQ)]
SCORE = ["fn_803DE34C"]
