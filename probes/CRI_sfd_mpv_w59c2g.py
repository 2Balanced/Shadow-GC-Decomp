# wave 59 C2: fn_803F3CF4's 16 pair addresses as a loop (retail: 8 virtual registers, each defined twice).
import os
SCORE = ["fn_803F3CF4"]
OLD = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "tail_old.txt"), encoding="utf-8").read()
H = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {\n"
L = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {\n    s32 i;\n"
F0 = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {"
F1 = "void fn_803F3CB0(void *obj, s32 code) {"
def prag(p):
    return [(F0, "#pragma %s\n" % p + F0), (F1, "#pragma %s reset\n" % p.split()[0] + F1)]
V = {
 "for": "    for (i = 0; i < 16; i++) {\n        w->frm[i].pair = &w->bufs.pair[i + 1];\n    }\n",
 "while": "    i = 0;\n    while (i < 16) {\n        w->frm[i].pair = &w->bufs.pair[i + 1];\n        i++;\n    }\n",
 "for1": "    for (i = 1; i <= 16; i++) {\n        w->frm[i - 1].pair = &w->bufs.pair[i];\n    }\n",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(H, L), (OLD, v)]
    REPL[k + "_life"] = [(H, L), (OLD, v)] + prag("opt_lifetimes off")
REPL["base_life"] = prag("opt_lifetimes off")
LI = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {\n    int i;\n"
REPL = {}
for k, v in V.items():
    REPL[k + "_int"] = [(H, LI), (OLD, v)]
D = {
 "do1": "    i = 1;\n    do {\n        w->frm[i - 1].pair = &w->bufs.pair[i];\n        i++;\n    } while (i <= 16);\n",
 "do0": "    i = 0;\n    do {\n        w->frm[i].pair = &w->bufs.pair[i + 1];\n    } while (++i < 16);\n",
}
for k, v in D.items():
    REPL[k] = [(H, L), (OLD, v)]
    REPL[k + "_int"] = [(H, LI), (OLD, v)]
