# wave 59 C2: fn_803F770C, measured with build/t/deg770.py (code's permanent degree): where code = 0
# sits and the split search's forms in FIND1 only (a FIND1-only copy of the macros).
SCORE = ["fn_803F770C"]
C0 = "    code = 0;\n    SFD_MPV_FIND(si, 0xCE, tmp1"
C0N = "    SFD_MPV_FIND(si, 0xCE, tmp1"
TST = "    if (si.c1.len == 0) {\n        return 0;\n    }\n"
REPL = {"base": [],
        "c0tst": [(C0, C0N), (TST, "    code = 0;\n" + TST)],
        "c0top": [(C0, C0N), ("    sj = hn->x1FC8;\n    *len = 0;\n", "    code = 0;\n    sj = hn->x1FC8;\n    *len = 0;\n")],
        }
