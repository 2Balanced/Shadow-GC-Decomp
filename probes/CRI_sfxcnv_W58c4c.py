# Wave 58 (C4): fn_803CFF44's handle/destination swap. Colouring simulations want five more
# never-pushed (coalesced) neighbours on hn and frm: values held in a local and passed as a call
# argument are coalesced into the argument register. Here: the table makers' arguments held in
# locals (MakeTable's calls, the table check's fn_803D1460).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
def call(fn, a="hn->ahn"):
    return "        %s(%s, frm->alpha, hn->tbl0);\n" % (fn, a)
CASES = {"bd": ("    case 0xB:\n    case 0xD:\n", "fn_803D1ACC", "hn->zhn", "void *"),
         "2": ("    case 2:\n", "fn_803D14F0", "hn->ahn", "SfxAHn *"),
         "4": ("    case 4:\n", "fn_803D14AC", "hn->ahn", "SfxAHn *"),
         "5": ("    case 5:\n", "fn_803D1468", "hn->ahn", "SfxAHn *")}
def loc3(key):
    lab, fn, a, t = CASES[key]
    old = lab + call(fn, a)
    assert SRC.count(old) == 1, key
    new = lab + """        {
            %sah = %s;
            int alpha = frm->alpha;
            unsigned char *tbl = hn->tbl0;
            %s(ah, alpha, tbl);
        }
""" % (t, a, fn)
    return (old, new)
def loc1(key, which):
    lab, fn, a, t = CASES[key]
    old = lab + call(fn, a)
    args = [a, "frm->alpha", "hn->tbl0"]
    decl = {0: t + "ah = " + a, 1: "int alpha = frm->alpha", 2: "unsigned char *tbl = hn->tbl0"}[which]
    args[which] = ["ah", "alpha", "tbl"][which]
    new = lab + "        {\n            %s;\n            %s(%s);\n        }\n" % (decl, fn, ", ".join(args))
    return (old, new)
REPL = {}
REPL["base"] = []
REPL["l3_2"] = [loc3("2")]
REPL["l3_all"] = [loc3(k) for k in CASES]
for w in (0, 1, 2):
    REPL["l1_2_%d" % w] = [loc1("2", w)]
    REPL["l1_all_%d" % w] = [loc1(k, w) for k in CASES]
ISN = "            if (fn_803D1460(hn->ahn) != 1) {\n"
assert SRC.count(ISN) == 1
REPL["isn"] = [(ISN, "            SfxAHn *ah = hn->ahn;\n            if (fn_803D1460(ah) != 1) {\n")]
SCORE = ["fn_803CFF44"]
