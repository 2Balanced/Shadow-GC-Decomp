SCORE = ["fn_803F1CB0"]
import re
SRC = open("src/CRI/sfd_mps.c", encoding="utf-8").read().replace("\r\n", "\n")
i = SRC.index("    info = SfdMpsFrmInfo(hn);\n    if (info != NULL) {\n        w = SfdMpsWorkOf(hn);")
j = SRC.index("\n}\n", i)
T0 = SRC[i:j]
REPL = {}
def blk(init):
    t = T0.replace("        w = SfdMpsWorkOf(hn);\n", "        SfdMpsWork *const wk = %s;\n" % init)
    head, rest = t.split("SfdMpsWork *const wk", 1)
    rest = rest.replace("w->", "wk->")
    return head + "SfdMpsWork *const wk" + rest
REPL["c1"] = [(T0, blk("SfdMpsWorkOf(hn)"))]
REPL["c2"] = [(T0, blk("hn->work"))]
