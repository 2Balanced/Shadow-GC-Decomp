"""fn_803EF790 at optimization_level 1: len as an inline parameter (wave 56, C5)."""
import itertools
exec(open("probes/CRI_sfd_sj_W56C5f.py", encoding="utf-8").read())
B2 = BODY.replace("    len = n;\n", "")
D5 = {k: v for k, v in DECL.items() if k != "len"}
REPL = {"base": []}
for perm in itertools.permutations(list(D5)):
    for form in ("A", "B", "C"):
        if form == "A":
            hd = "static inline s32 SfdSjPutN9(SfdSjHn *hn, s32 i, s32 n, s32 len) {\n"
            f = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN9(hn, i, n, n);\n}\n"
        elif form == "B":
            hd = "static inline s32 SfdSjPutN9(SfdSjHn *hn, s32 i, s32 n, s32 len) {\n"
            f = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    s32 len = n;\n    return SfdSjPutN9(hn, i, n, len);\n}\n"
        else:
            hd = "static inline s32 SfdSjPutN9(SfdSjHn *hn, s32 i, s32 len, s32 n) {\n"
            f = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN9(hn, i, n, n);\n}\n"
        inl = hd + "".join(D5[k] for k in perm) + B2
        REPL[form + "_" + "_".join(perm)] = [(FN, inl + "#pragma optimization_level 1\n" + f + "#pragma optimization_level 4\n")]
