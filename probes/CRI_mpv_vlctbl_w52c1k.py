import re, itertools
src = open('src/CRI/mpv_vlctbl.c', newline='').read().replace('\r\n', '\n')
a = src.index("void fn_803DD014(void) {")
b = src.index("\n}\n", a) + 3
F = src[a:b]
HEAD = "void fn_803DD014(void) {\n    s32 i;\n    s32 j;\n    s16 c;\n    s16 *p;\n"
def blocks(order, ctype="s16", outer=""):
    body = F[len(HEAD):]
    decl = {"i": "        s32 i;\n", "j": "        s32 j;\n", "c": "        %s c;\n" % ctype}
    d = "".join(decl[x] for x in order)
    parts = body.split("    for (i = ")
    out = parts[0]
    for pt in parts[1:]:
        end = pt.index("\n    }\n") + len("\n    }\n")
        grp = "    for (i = " + pt[:end]
        grp = "".join("    " + l + "\n" for l in grp.rstrip("\n").split("\n"))
        out += "    {\n" + d + grp + "    }\n" + pt[end:]
    # first fill loop with its own j
    out = out.replace("    for (j = 0; j < 24; j++) {\n        *p++ = 0x7F;\n    }\n", "    {\n        s32 j;\n        for (j = 0; j < 24; j++) {\n            *p++ = 0x7F;\n        }\n    }\n")
    return "void fn_803DD014(void) {\n" + outer + "    s16 *p;\n" + out
REPL = {}
for perm in itertools.permutations("ijc"):
    for ct in ("s16", "s32"):
        REPL["b" + "".join(perm) + ct] = [(F, blocks(perm, ct))]
SCORE = ["fn_803DD014"]
