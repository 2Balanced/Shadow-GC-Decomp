import itertools
ORIG = open("build/t/enc_orig.txt").read()
BODY = ORIG.split("    if (enc->stat == 1) {\n")[1].split("    } else if (enc->stat == 2) {\n")[0]
# BODY is the start branch, indented 8
def dedent(s):
    return "".join((l[4:] if l.startswith("    ") else l) + "\n" for l in s.split("\n") if l != "")
inner = dedent(BODY).replace("            return;", "        return;").replace("        return;\n", "        return;\n")
DECLS = ["SjChunk ck;", "s16 k2;", "s16 k1;", "SJ sjo;", "s32 i;", "s32 n;", "AdxEncPred *pred;"]
def make(order, outer_decls):
    d = "".join("    " + DECLS[j] + "\n" for j in order)
    inl = "static inline void adxenc_Begin(AdxEncObj *enc) {\n" + d + "\n" + inner + "}\n\n"
    fn = ("void fn_803BD6E4(AdxEncObj *enc) {\n    if (enc->stat == 1) {\n        adxenc_Begin(enc);\n"
          "    } else if (enc->stat == 2) {\n        fn_803BD874(enc);\n    }\n}\n")
    return inl + fn
REPL = {}
orders = {"o0": [0,1,2,3,4,5,6], "o1": [0,1,2,4,3,5,6], "o2": [6,5,4,3,2,1,0], "o3": [0,1,2,6,5,3,4], "o4": [3,4,0,1,2,5,6], "o5": [4,3,0,1,2,5,6]}
for k, o in orders.items():
    for combo in [(), ("opt_common_subs",), ("opt_lifetimes",)]:
        txt = make(o, None)
        if combo:
            txt = "".join("#pragma %s off\n" % p for p in combo) + txt + "".join("#pragma %s reset\n" % p for p in combo)
        REPL[k + "_" + "_".join(p[4:] for p in combo)] = [(ORIG, txt)]
SCORE = ["fn_803BD6E4"]
REPL = {}
for perm in itertools.permutations([3, 4, 5, 6]):
    for pos in ("first", "last"):
        o = ([0, 1, 2] + list(perm)) if pos == "first" else (list(perm) + [0, 1, 2])
        REPL["p" + "".join(map(str, o))] = [(ORIG, make(o, None))]
REPL = {}
for o in ([0,2,1,6,3,4,5], [2,1,0,6,3,4,5], [0,1,2,6,3,4,5], [1,2,0,6,3,4,5], [2,0,1,6,3,4,5], [1,0,2,6,3,4,5]):
    REPL["q" + "".join(map(str, o))] = [(ORIG, make(o, None))]
