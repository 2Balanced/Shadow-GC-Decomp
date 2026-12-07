SCORE = ["fn_803F4084", "fn_803F83FC"]
_T = open("src/CRI/sfd_mpv.c").read()
_i = _T.index("static inline s32 SfdMpvSetBuf(")
_j = _T.index("\n}\n", _i) + 3
OLD = _T[_i:_j]
V = {
 "c1": OLD.replace("    p = buf + size;\n", "    p = buf;\n    p += size;\n"),
 "c2": OLD.replace("    b->pair[0].p = buf;\n    p = buf + size;\n", "    p = buf;\n    b->pair[0].p = buf;\n    p += size;\n"),
 "c3": OLD.replace("    b->pair[0].p = buf;\n    p = buf + size;\n", "    p = buf;\n    b->pair[0].p = p;\n    p += size;\n"),
 "c4": OLD.replace("    p = buf + size;\n", "    p = buf;\n    p = p + size;\n"),
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
    for pn, p in [("pr", "opt_propagation off"), ("ltpr", "opt_lifetimes off\n#pragma opt_propagation off")]:
        REPL[k + pn] = [(OLD, "#pragma push\n#pragma " + p + "\n" + v + "#pragma pop\n")]
_a = _T.index("s32 fn_803F4084(SfdMpvHn *hn) {")
_b = _T.index("\n}\n", _a) + 3
FO = _T[_a:_b]
REPL = {}
for k, v in V.items():
    for pn, p in [("pr", "opt_propagation off"), ("ltpr", "opt_lifetimes off\n#pragma opt_propagation off"), ("lt", "opt_lifetimes off"), ("cs", "opt_common_subs off"), ("da", "opt_dead_assignments off")]:
        REPL[k + pn] = [(OLD, v), (FO, "#pragma push\n#pragma " + p + "\n" + FO + "#pragma pop\n")]
