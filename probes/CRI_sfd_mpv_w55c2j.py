SCORE = ["fn_803F42F4"]
_T = open("src/CRI/sfd_mpv.c").read()
_a = _T.index("s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {")
_b = _T.index("\n}\n", _a) + 3
FO = _T[_a:_b]
AND_O = "            if (fn_803D7224(p) & mask) {\n"
AND_N = "            if ((t = fn_803D7224(p)) & mask) {\n"
DECL_O = "    s32 nz;\n"
DECL_N = "    u32 t;\n    s32 nz;\n"
SK_O = """        skip = si.c1.len + si.c2.len - 3;
        skip = (skip > 0) ? skip : 0;
"""
SK = {
 "s0": SK_O,
 "s1": """        skip = si.c1.len + (si.c2.len - 3);
        skip = (skip > 0) ? skip : 0;
""",
 "s2": """        lim = si.c1.len + (si.c2.len - 3);
        skip = (lim > 0) ? lim : 0;
""",
 "s3": """        skip = si.c1.len + (si.c2.len - 3);
        if (skip < 0) {
            skip = 0;
        }
""",
 "s4": """        skip = ((skip = si.c1.len + (si.c2.len - 3)) > 0) ? skip : 0;
""",
 "s5": """        n1 = si.c1.len + (si.c2.len - 3);
        skip = (n1 > 0) ? n1 : 0;
""",
}
REPL = {}
for k, v in SK.items():
    for a in ("", "t"):
        f = FO.replace(SK_O, v)
        if a:
            f = f.replace(AND_O, AND_N).replace(DECL_O, DECL_N)
        REPL[k + a] = [(FO, f)]
REPL = {}
SK2 = {
 "b1": "        skip = si.c2.len + (si.c1.len - 3);\n        skip = (skip > 0) ? skip : 0;\n",
 "b2": "        skip = (si.c1.len + si.c2.len) - 3;\n        skip = (skip > 0) ? skip : 0;\n",
 "b3": "        skip = si.c1.len + (si.c2.len - 3);\n        skip = SfdMpvResult((skip > 0) ? skip : 0);\n",
 "b4": "        skip = si.c2.len + (si.c1.len - 3);\n        skip = SfdMpvResult((skip > 0) ? skip : 0);\n",
 "b5": "        skip = SfdMpvResult(si.c2.len + (si.c1.len - 3));\n        skip = (skip > 0) ? skip : 0;\n",
}
ANDS = {"": None, "m": "            if (mask & fn_803D7224(p)) {\n", "u": "            if ((u32)fn_803D7224(p) & mask) {\n"}
for k, v in SK2.items():
    for a, an in ANDS.items():
        f = FO.replace(SK_O, v)
        if an:
            f = f.replace(AND_O, an)
        REPL[k + a] = [(FO, f)]
REPL = {}
SUMS = {
 "e1": "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n",
 "e2": "        skip = si.c1.len;\n        skip += si.c2.len;\n        skip -= 3;\n",
 "e3": "        skip = si.c2.len + si.c1.len - 3;\n",
 "e4": "        skip = -3 + si.c1.len + si.c2.len;\n",
 "e5": "        skip = si.c1.len - 3 + si.c2.len;\n",
 "e6": "        skip = si.c2.len + (si.c1.len - 3);\n",
}
MAXS = {
 "a": "        skip = (skip > 0) ? skip : 0;\n",
 "b": "        skip = (skip < 0) ? 0 : skip;\n",
 "c": "        skip = (skip >= 0) ? skip : 0;\n",
}
for k, v in SUMS.items():
    for m, mv in MAXS.items():
        REPL[k + m] = [(FO, FO.replace(SK_O, v + mv))]
