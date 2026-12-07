"""fn_803EF790 at optimization_level 1: an extra coalesced node beside the copied count (wave 57, C5)."""
exec(open("probes/CRI_sfd_sj_W56C5n.py", encoding="utf-8").read())
FB = "#pragma optimization_level 1\ns32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    s32 len = n;\n    return SfdSjPutN9(hn, i, n, len);\n}\n#pragma optimization_level reset\n"
ID = "static inline s32 SfdSjId(s32 x) {\n    return x;\n}\n\n"
REPL = {
 "B": [(FN, HEAD + CALL1 + TAIL + FB)],
 "Bid": [(FN, ID + HEAD + CALL1.replace(", n,", ", SfdSjId(n),") + TAIL + FB)],
}
