"""fn_803EF790/fn_803EF558 at optimization levels 1-3 (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790", "fn_803EF558"]
F1 = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
F2 = "s32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjGetN(hn, i, n);\n}\n"
assert F1 in OLD and F2 in OLD
REPL = {}
for lv in ("1", "2", "3"):
    REPL["L" + lv] = [(F, "#pragma optimization_level %s\n%s#pragma optimization_level reset\n" % (lv, F)) for F in (F1, F2)]
