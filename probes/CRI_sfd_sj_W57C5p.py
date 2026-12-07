"""fn_803EF558 at level 4: io saved and restored in the error branch under opt_propagation off,
n == 0 returning 0 (fn_803EF790's form) (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF558"]
i0 = OLD.index("static inline s32 SfdSjGetN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjGetN(hn, i, n);\n}\n"
A = "    SfdTrnIo *io = &h->ent[0].io;\n"
R1 = "            err = fn_803F1478(hn, 0xFF00040B);\n        }\n"
Z = "    if (n == 0) {\n        return err;\n    }\n"
D = "    s32 rest;\n"
E = "    s32 err = 0;\n"
assert A in BODY and F in OLD and R1 in BODY and Z in BODY and D in BODY and E in BODY
base = BODY.replace(A, A + "    SfdTrnIo *save = io;\n").replace(R1, R1 + "        io = save;\n").replace(Z, Z.replace("return err;", "return 0;"))
FF = (F, "#pragma opt_propagation off\n" + F + "#pragma opt_propagation reset\n")
REPL = {
 "restfirst": [(BODY, base.replace(D, "").replace(E, D + E)), FF],
 "base": [(BODY, base), FF],
}
CK = "    SfdChunk ck1;\n    SfdChunk ck2;\n    SfdChunk c1;\n    SfdChunk c2;\n"
assert CK in BODY
rf = base.replace(D, "").replace(E, D + E)
REPL["rf_cfirst"] = [(BODY, rf.replace(CK, "    SfdChunk c1;\n    SfdChunk c2;\n    SfdChunk ck1;\n    SfdChunk ck2;\n")), FF]
RF = REPL["rf_cfirst"][0][1]
S = "        sj = io->u.s.cprm.sj;\n        SfdSjGetAll(sj, 1, &c1, &c2);\n"
assert S in RF
REPL["q_arg"] = [(BODY, RF.replace(S, "        SfdSjGetAll(io->u.s.cprm.sj, 1, &c1, &c2);\n")), FF]
REPL["q_blk"] = [(BODY, RF.replace(S, "        SfdSj *sj2 = io->u.s.cprm.sj;\n        SfdSjGetAll(sj2, 1, &c1, &c2);\n")), FF]
for pos, anchor in (("top", "    s32 rest;\n"), ("aft_err", "    s32 err = 0;\n"), ("aft_sj", "    SfdSj *sj = io->u.s.cprm.sj;\n"), ("aft_c2", "    SfdChunk ck2;\n")):
    assert anchor in RF, pos
    REPL["q_" + pos] = [(BODY, RF.replace(S, "        sj2 = io->u.s.cprm.sj;\n        SfdSjGetAll(sj2, 1, &c1, &c2);\n").replace(anchor, anchor + "    SfdSj *sj2;\n", 1)), FF]
for prag in ("opt_lifetimes", "opt_dead_assignments", "opt_common_subs", "opt_strength_reduction", "opt_loop_invariants"):
    REPL["P_" + prag[4:]] = [(BODY, RF), (F, "#pragma opt_propagation off\n#pragma %s off\n" % prag + F + "#pragma %s reset\n#pragma opt_propagation reset\n" % prag)]
