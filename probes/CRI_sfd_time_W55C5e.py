"""fn_803FC4F0: retail reloads f_0FFC for the call (wave 55, C5)."""
SCORE = ["fn_803FC4F0"]
OLD = open("src/CRI/sfd_time.c", encoding="utf-8").read().replace("\r\n", "\n")
FB = OLD[OLD.index("s32 fn_803FC4F0("):]
FB = FB[:FB.index("\n}\n") + 3]
A = "        } else if (hn->f_0FFC < 0) {\n"
B = "        } else if (fn_804021BC(t, unit, hn->f_0FFC, lib->f_190[10]) != 0) {\n"
assert A in FB and B in FB
REPL = {"base": []}
FORMS = ["(&hn->f_0FE0)[7]", "((s32 *)hn)[0x3FF]", "*(s32 *)((u8 *)hn + 0xFFC)", "*(&hn->f_0FFC + 0)", "((s32 *)&hn->f_0FFC)[0]"]
for i, f in enumerate(FORMS):
    REPL["t%d" % i] = [(FB, FB.replace(A, A.replace("hn->f_0FFC", f)))]
    REPL["c%d" % i] = [(FB, FB.replace(B, B.replace("hn->f_0FFC", f)))]
REPL = {"base": []}
TAIL = B + "            res = 1;\n        } else {\n            res = 0;\n        }\n"
assert TAIL in FB
AV = A.replace("hn->f_0FFC", "*(volatile s32 *)&hn->f_0FFC")
HD = "s32 fn_803FC4F0(SfdHn *hn, s32 t, s32 unit) {\n    SfdLib *lib;\n"
for vn, a in (("v", AV), ("n", A)):
    REPL["blk" + vn] = [(FB, FB.replace(A, a).replace(TAIL, "        } else {\n            s32 c = hn->f_0FFC;\n            if (fn_804021BC(t, unit, c, lib->f_190[10]) != 0) {\n                res = 1;\n            } else {\n                res = 0;\n            }\n        }\n"))]
    REPL["top" + vn] = [(FB, FB.replace(HD, HD + "    s32 c;\n").replace(A, a).replace(TAIL, "        } else {\n            c = hn->f_0FFC;\n            if (fn_804021BC(t, unit, c, lib->f_190[10]) != 0) {\n                res = 1;\n            } else {\n                res = 0;\n            }\n        }\n"))]
    REPL["cm" + vn] = [(FB, FB.replace(HD, HD + "    s32 c;\n").replace(A, a).replace(B, "        } else if ((c = hn->f_0FFC, fn_804021BC(t, unit, c, lib->f_190[10])) != 0) {\n"))]
for k in list(REPL):
    if k != "base":
        REPL[k + "P"] = [(REPL[k][0][0], "#pragma opt_propagation off\n" + REPL[k][0][1] + "#pragma opt_propagation reset\n")]
