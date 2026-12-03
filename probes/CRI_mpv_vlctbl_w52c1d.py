import re
src = open('src/CRI/mpv_vlctbl.c', newline='').read().replace('\r\n', '\n')
a = src.index("void fn_803DD014(void) {")
b = src.index("\n}\n", a) + 3
F = src[a:b]
pat = re.compile(r"        c = \(([^;]*)\);\n        for \(j = 0; j < (\d+); j\+\+\) \{\n            \*p\+\+ = c;\n        \}\n")
def inner(fmt):
    return pat.sub(lambda m: "        for (j = 0; j < %s; j++) {\n%s        }\n" % (m.group(2), fmt % m.group(1)), F)
V = {
    "cin": "            c = (%s);\n            *p++ = c;\n",
    "cast": "            *p++ = (s16)(%s);\n",
    "plain": "            *p++ = (%s);\n",
}
REPL = {}
for k, fmt in V.items():
    nf = inner(fmt)
    assert nf != F
    REPL[k] = [(F, nf)]
    REPL[k + "_cs32"] = [(F, nf.replace("    s16 c;\n", "    s32 c;\n"))]
SCORE = ["fn_803DD014"]
