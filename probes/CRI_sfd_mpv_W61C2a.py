# wave 61 C2: fn_803F770C, the head search's length as a LOAD in pass 0 that the back end's value
# numbering after colouring ("AFTER VALUE NUMBERING (POST COLORING)", 0x508C50(proc, 1) called at
# 0x433EED after colorinstructions 0x508530, levels > 1) removes: the IR optimizer must not unite
# it with the check's c1.len load. Base: code = 0 after the c1.len check (retail's place, 15).
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
HEAD0 = "    code = 0;\n    if (si.c1.len == 0) {\n        return 0;\n    }\n    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n"
assert _T.count(HEAD0) == 1
CHK = "    if (si.c1.len == 0) {\n        return 0;\n    }\n"
CALL = "    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n"
DECL = "    u8 *end;\n    sj = hn->x1FC8;\n"
assert _T.count(DECL) == 1


def H(mid="    code = 0;\n", call=CALL, pre="", chk=CHK, decl=None):
    r = [(HEAD0, pre + chk + mid + call)]
    if decl:
        r.append((DECL, "    u8 *end;\n" + decl + "    sj = hn->x1FC8;\n"))
    return r


CI = "    const SfdSjInfo *ci;\n"
CI_INIT = "    const SfdSjInfo *ci = &si;\n"
REPL = {
    "base": H(),
    # the length through a const alias of si (set at the declaration or just before the call)
    "a_len": H(call="    pos = fn_803D7038(si.c1.data, ci->c1.len, 0xCE);\n", decl=CI_INIT),
    "a_both": H(call="    pos = fn_803D7038(ci->c1.data, ci->c1.len, 0xCE);\n", decl=CI_INIT),
    "a_set": H(mid="    code = 0;\n    ci = &si;\n", call="    pos = fn_803D7038(si.c1.data, ci->c1.len, 0xCE);\n", decl=CI),
    # the check through the alias, the call through si
    "a_chk": H(chk="    if (ci->c1.len == 0) {\n        return 0;\n    }\n", decl=CI_INIT),
    # a const pointer to the length field itself
    "a_pl": H(call="    pos = fn_803D7038(si.c1.data, *pl, 0xCE);\n", decl="    const s32 *pl = &si.c1.len;\n"),
}
# a_len 20, a_both 20, a_set 18, a_chk 20, a_pl 18 (all 475): the alias read stays a second load
# in every pass. Traced at each back-end pass entry (build/t/ptrace.py: breakpoints on 0x500420
# global optimizer, 0x508C50 value numbering, 0x507B90 scheduler, 0x500DA0 peephole, 0x508530
# colouring): neither the value numbering inside the optimizer nor the one after colouring unites
# `lwz v103,0x34(r1)` (check) with `lwz r4,0x34(r1)` (argument) although both read si through r1
# in an extended block with no store between; after colouring the check's load is r0, the reload r4,
# and the load stays. Code keeps r29 (the reload goes straight into r4, a physical register code
# already interferes with): no new neighbour either.
