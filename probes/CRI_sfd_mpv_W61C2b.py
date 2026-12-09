# wave 61 C2: fn_803F770C, a copied zero in the head block (wave 57 R3/C4: the back end's pcode CSE
# turns a repeated `li rN,0` into `mr rN,rM` when the earlier li's register is a compiler temporary:
# an inline's local or a later web of a reused variable). If a temporary's `li X,0` precedes code's
# li, code's def becomes `mr code,X`; in pass 0 li X frees the mr (urgent, cycle 0), and the two mr's
# of cycle 1 tie by class and go in input order (mr code before mr r4), so v102 is live at code's
# def; the allocator coalesces X into code and v102 into r4 and pass 1 puts li r30 after lwz r3.
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
HEAD0 = "    code = 0;\n    if (si.c1.len == 0) {\n        return 0;\n    }\n    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n"
assert _T.count(HEAD0) == 1
CHK = "    if (si.c1.len == 0) {\n        return 0;\n    }\n"
CALL = "    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n"
FN = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"
NXT = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {\n"
assert _T.count(FN) == 1 and _T.count(NXT) == 1


def H(mid, prag=None, inl=""):
    t = _T
    t = t.replace(HEAD0, CHK + mid + CALL, 1)
    if prag:
        d = t.index("\n" + FN) + 1
        n = t.index("\n" + NXT) + 1
        t = t[:d] + "".join("#pragma %s\n" % p for p in prag) + inl + t[d:n] + "".join(
            "#pragma %s reset\n" % p.split()[0] for p in prag) + t[n:]
    elif inl:
        d = t.index("\n" + FN) + 1
        t = t[:d] + inl + t[d:]
    return [(_T, t)]


DA = ["opt_dead_assignments off"]
PR = ["opt_propagation off"]
ZI = """static inline void SfdMpvZeroCode(u32 *c) {
    u32 z = 0;
    *c = z;
}

"""
REPL = {
    "dz_err": H("    err = 0;\n    code = 0;\n", DA),
    "dz_t": H("    t = 0;\n    code = 0;\n", DA),
    "dz_c": H("    c = 0;\n    code = 0;\n", DA),
    "dz_inl": H("    SfdMpvZeroCode(&code);\n", DA, ZI),
    "dz_nc": H("    code = 0;\n", DA),
    "cp_err": H("    err = 0;\n    code = err;\n", PR),
    "np_err": H("    err = 0;\n    code = err;\n"),
}
# dz_err, dz_t, dz_c, dz_inl, dz_nc 15; np_err 15; cp_err 58 (475). Traced (build/t/ptrace.py):
# under opt_dead_assignments off the dead `li X,0` reaches pass 0 and the allocator deletes it,
# but code's li stays a li: the pcode CSE's eligibility test (0x509B00) checks the CURRENT li's
# register against the temporary range [*(0x5EF218), *(0x5EA650)] (46..249 here), and code's head
# zero is code's first web (v43). Both li's must be in the range: the earlier one to be recorded
# (0x509BF0), the later one to be replaced (mr inserted by 0x52A090/insertpcodebefore, li deleted).
# cp_err: the optimizer's peephole after the first value numbering turns li X; mr code,X into li code.
# Second round: code's head zero as a LATER web (code's first web kept by the pragma), X before it.
TOPC = "    sj = hn->x1FC8;\n"
assert _T.count(TOPC) == 1


def H2(mid, top="    code = 0;\n", prag=DA, inl="", pre=""):
    old, new = H(mid, prag, inl)[0]
    new = new.replace(TOPC, TOPC + top, 1) if top else new
    if pre:
        new = new.replace(CHK + mid, pre + CHK + mid, 1)
    return [(old, new)]


REPL = {
    "e_err": H2("    err = 0;\n    code = 0;\n"),
    "e_inl": H2("    SfdMpvZeroCode(&code);\n", inl=ZI),
    "e_cc": H2("    code = 0;\n    code = 0;\n"),
    "e_nc": H2("    code = 0;\n"),
    "e_pre": H2("    err = 0;\n    code = 0;\n", top="", pre="    code = 0;\n"),
}
# e_err 36, e_inl 0 (ZERO), e_cc 36, e_nc 15, e_pre 0 (ZERO). Third round, on e_pre (code's dead
# first web right before the c1.len check, as the 2-row form had it): which variable's dead zero
# can be X (a later web of a reused variable or not), and the two zeros in one statement.
PRE = "    code = 0;\n"
REPL = {
    "f_" + v: H2("    %s = 0;\n    code = 0;\n" % v, top="", pre=PRE)
    for v in ["err", "i", "t", "n1", "c", "lim", "p", "pos", "q", "end"]
}
REPL.update({
    "f_cerr": H2("    code = err = 0;\n", top="", pre=PRE),
    "f_nopre": H2("    err = 0;\n    code = 0;\n", top=""),
    "f_inl_pre": H2("    SfdMpvZeroCode(&code);\n", top="", pre=PRE, inl=ZI),
})
# f_err 0 (ZERO, KEPT in src), f_inl_pre 0, f_q 2 (475), f_i/t/n1/c/lim/p/pos/end 15 (first
# lifetimes: their li is not a temporary), f_cerr 15 (`code = err = 0;`), f_nopre 15 (code's head
# zero is then its first lifetime). Kept: f_err, the least contrived of the three zeros (e_inl,
# e_pre = f_err, f_inl_pre): two dead stores of existing variables, no helper. Flipped to Matching:
# every section retail's size, main.dol OK; the unit has no @N symbols (0 before, 0 after, retail 0).
