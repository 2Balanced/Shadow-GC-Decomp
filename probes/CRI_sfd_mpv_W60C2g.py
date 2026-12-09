# wave 60 C2, focused round: fn_803F770C with code = 0 in retail's place (after the c1.len check,
# 15 rows; src keeps the 2-row form with code = 0 ahead of the check). Base = src with that one
# move. code lacks one permanent neighbour: v102, the check's c1.len load coalesced into r4.
# schedtrace (pass 0, head block): input #0 li v40,0  #1 lwz r3  #2 mr r4,v102  #3 li r5,206
# #4 bl; cycle 0: lwz (urgent, ALAP 0), then mr r4 over li v40 by the opcode class (0 vs 4, equal
# height 1, nothing freed); cycle 1: li v40, li r5. So li code can precede mr r4 only with a greater
# height or by freeing a successor, i.e. with a use inside the head block (a copy coalesced away
# keeps the final code), or with no mr r4 (r4's value not a copy).
SCORE = ["fn_803F770C"]
NL = chr(10)
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
HEAD0 = "    code = 0;\n    if (si.c1.len == 0) {\n        return 0;\n    }\n    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n"
assert _T.count(HEAD0) == 1
CHK = "    if (si.c1.len == 0) {\n        return 0;\n    }\n"
CALL = "    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n"


def H(mid, call=CALL, pre="", extra=()):
    return [(HEAD0, pre + CHK + mid + call)] + list(extra)


FNDECL = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"
assert _T.count(FNDECL) == 1


def INL(text):
    return (FNDECL, text + FNDECL)


ZR = """static inline u32 SfdMpvZero(void) {
    u32 z = 0;
    return z;
}

"""
CLR = """static inline void SfdMpvClr(u32 *c) {
    *c = 0;
}

"""
REPL = {
    "g_nc": H("    code = 0;\n"),
    # code = 0 through an identity wrap / an inline with a local (a temporary copied into code)
    "g_res": H("    code = SfdMpvResult(0);\n"),
    "g_zr": H("    code = SfdMpvZero();\n", extra=[INL(ZR)]),
    "g_clr": H("    SfdMpvClr(&code);\n", extra=[INL(CLR)]),
    # a zero shared with another (dead or later) variable: li; mr when the zero is a temporary
    "g_cc": H("    code = c = 0;\n"),
    "g_cc2": H("    c = 0;\n    code = c;\n"),
    "g_ct": H("    code = t = 0;\n"),
    "g_ci": H("    code = i = 0;\n"),
    "g_cn2": H("    code = n2 = 0;\n"),
    "g_cpos": H("    pos = NULL;\n    code = 0;\n"),
}
# g_nc, g_res, g_zr, g_clr, g_cc, g_cc2, g_ct, g_ci, g_cn2, g_cpos all 15 (identical head block:
# every zero is a plain li into code; the other variables' zeros are dead and dropped).
# second round (diagnostics of the rule, and the r4 argument's form): the length through an
# identity wrap; the length reloaded (no mr r4: a load, busy unit); code used in the head block
# (a successor gives li code height 2).
REPL = {
    "g_lw": H("    code = 0;\n", call="    pos = fn_803D7038(si.c1.data, SfdMpvResult(si.c1.len), 0xCE);\n"),
    "g_rl": H("    code = 0;\n", call="    pos = fn_803D7038(si.c1.data, *(volatile s32 *)&si.c1.len, 0xCE);\n"),
    "g_use": H("    code = 0;\n", call="    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE | code);\n"),
    "g_use2": H("    code = 0;\n", call="    pos = fn_803D7038(si.c1.data, si.c1.len + code, 0xCE);\n"),
}
# g_lw 15 (the wrap is propagated), g_rl 18 (475; schedtrace: with r4 a load, the unit is busy and
# li code takes cycle 0's second slot, retail's place: the rule confirmed), g_use 15, g_use2 15
# (code's zero is folded into the argument, no use left).
# third round: the head zero as a later lifetime of code (code's first web the entry's zero stored
# to *pcode), so a repeated zero may become a copy (li; mr) whose li has a successor; the head zero
# beside another variable's zero (pos, n1).
TOP = "    *len = 0;\n    *pcode = 0;\n    *more = 0;\n    if ((err = fn_803EF8B8(hn, sj, &si)) != 0) {\n"
assert _T.count(TOP) == 1
REPL = {
    "g_top": H("    code = 0;\n", extra=[(TOP, TOP.replace("*pcode = 0;", "*pcode = code = 0;"))]),
    "g_top2": H("    code = 0;\n", extra=[(TOP, TOP.replace("    *pcode = 0;\n", "    code = 0;\n    *pcode = code;\n"))]),
    "g_pz": H("    code = 0;\n    pos = NULL;\n"),
    "g_nz": H("    n1 = 0;\n    code = n1;\n"),
}
# g_top 15, g_top2 15, g_pz 15, g_nz 15 (the head zero stays a plain li; no copy appears).
# Result (18 shapes): the head block's pass-0 order is fixed by rule d. li code has height 1 and
# no in-block successor, mr r4,v102 has height 1 and class 0, so mr r4 wins cycle 0's second slot
# whenever r4's value is a copy. li code goes first only with a use in the block (every zero folds
# into the use: g_use/g_use2) or with r4 not a copy (g_rl: a load, 475). Retail has neither in its
# final code, so its 27th neighbour of code is not v102 through this block, or its head block held
# an instruction deleted before the final code; not found. src keeps the 2-row form.
# Checked against real compiles (the coordinator: schedtrace's 750 table may not be the compiler's
# model): the allocator's IR of the real compiles has the head block as lwz r3, mr r4, li code,
# li r5 for g_nc and lwz r3, li code, lwz r4, li r5 for g_rl (object: lwz r3; li r29,0; lwz r4;
# li r5), the same orders schedtrace gave; the conclusion stands on the compiles alone.
