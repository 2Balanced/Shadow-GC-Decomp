import re
SRC = open("src/CRI/sfd_mpv.c", "rb").read().decode().replace("\r\n", "\n")
FNS = ["fn_803F3B80", "fn_803F3CF4", "fn_803F4084", "fn_803F5134", "fn_803F5858",
       "fn_803F5F78", "fn_803F6A70", "fn_803F7368", "fn_803F770C"]
SCORE = FNS
def span(fn):
    m = re.search(r"^[A-Za-z].*\b%s\([^;{]*\) \{\n" % fn, SRC, re.M)
    a = m.start()
    b = SRC.index("\n}\n", m.end()) + 3
    return SRC[a:b]
REPL = {}
for fn in FNS:
    body = span(fn)
    for lv in (1, 2, 3):
        REPL["%s_L%d" % (fn[-4:], lv)] = [(body, "#pragma optimization_level %d\n" % lv + body + "#pragma optimization_level reset\n")]
