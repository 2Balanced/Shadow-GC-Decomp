SCORE = ["fn_803FC4F0"]
OLD = open("src/CRI/sfd_time.c", encoding="utf-8").read().replace("\r\n", "\n")
A = "        } else if (hn->f_0FFC < 0) {\n"
assert OLD.count(A) == 1
REPL = {"base": []}
REPL["vol"] = [(A, "        } else if (*(volatile s32 *)&hn->f_0FFC < 0) {\n")]
B = "        } else if (fn_804021BC(t, unit, hn->f_0FFC, lib->f_190[10]) != 0) {\n"
REPL["vol2"] = [(B, B.replace("hn->f_0FFC", "*(volatile s32 *)&hn->f_0FFC"))] 
REPL["vol3"] = REPL["vol"] + [(B + "            res = 1;\n        } else {\n            res = 0;\n        }\n    } else {\n        base += rate * k / lib->f_190[10];\n        ft = 10000.0f * t / unit;", B.replace("hn->f_0FFC", "*(volatile s32 *)&hn->f_0FFC") + "            res = 1;\n        } else {\n            res = 0;\n        }\n    } else {\n        base += rate * k / lib->f_190[10];\n        ft = 10000.0f * t / unit;")]
FIRST = "static inline s32 HnTimeOver(SfdHn *hn) {\n"
assert FIRST in OLD
G2 = "static inline s32 HnCnt2(SfdHn *hn) {\n    s32 c = hn->f_0FFC;\n    return c;\n}\n\n"
G3 = "static inline s32 HnCnt3(SfdHn *hn) {\n    return hn->f_0FFC;\n}\n\n"
G4 = "static inline s32 HnCnt4(SfdHn *hn) {\n    s32 c;\n    c = hn->f_0FFC;\n    return c;\n}\n\n"
REPL["i2"] = REPL["vol"] + [(FIRST, G2 + FIRST), (B, B.replace("hn->f_0FFC,", "HnCnt2(hn),"))]
REPL["i3"] = REPL["vol"] + [(FIRST, G3 + FIRST), (B, B.replace("hn->f_0FFC,", "HnCnt3(hn),"))]
REPL["i4"] = REPL["vol"] + [(FIRST, G4 + FIRST), (B, B.replace("hn->f_0FFC,", "HnCnt4(hn),"))]
REPL["l1"] = REPL["vol"] + [(B, "        } else if (cnt = hn->f_0FFC, fn_804021BC(t, unit, cnt, lib->f_190[10]) != 0) {\n"), ("s32 fn_803FC4F0(SfdHn *hn, s32 t, s32 unit) {\n", "s32 fn_803FC4F0(SfdHn *hn, s32 t, s32 unit) {\n    s32 cnt;\n")]
REPL["l2"] = REPL["vol"] + [(B, "        } else if (cnt = hn->f_0FFC, fn_804021BC(t, unit, cnt, lib->f_190[10]) != 0) {\n"), ("    f32 tol;\n\n    if (hn->flag[14] != 0) {\n        return 1;\n    }\n    lib = &lbl_805CABA8;\n    rate = hn->f_0FC0;", "    f32 tol;\n    s32 cnt;\n\n    if (hn->flag[14] != 0) {\n        return 1;\n    }\n    lib = &lbl_805CABA8;\n    rate = hn->f_0FC0;")]
REPL["a1"] = REPL["vol"] + [(B, B.replace("hn->f_0FFC,", "hn->f_0FFC + 0,"))]
REPL["a2"] = REPL["vol"] + [(B, B.replace("hn->f_0FFC,", "(s32)(u32)hn->f_0FFC,"))]
