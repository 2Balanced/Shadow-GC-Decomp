"""fn_803EF790 at optimization_level 1, W56C5n's inline with the count copied in the caller (wave 57, C5)."""
exec(open("probes/CRI_sfd_sj_W56C5n.py", encoding="utf-8").read())
FB = "#pragma optimization_level 1\ns32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    s32 len = n;\n    return SfdSjPutN9(hn, i, n, len);\n}\n#pragma optimization_level reset\n"
REPL = {"a": [(FN, HEAD + CALL1 + TAIL + F)], "B": [(FN, HEAD + CALL1 + TAIL + FB)]}
