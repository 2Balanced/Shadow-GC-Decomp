"""fn_803EF790 at level 4: a second definition of io that costs no code (mechanism test, wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
F = "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n    return SfdSjPutN(hn, i, n);\n}\n"
R = "            err = fn_803F1478(hn, 0xFF00040B);\n        }\n"
assert R in BODY
DEFS = {
 "self": "io = io;",
 "cast": "io = (SfdTrnIo *)(u8 *)io;",
 "add0": "io = (SfdTrnIo *)((u8 *)io + 0);",
 "re": "io = &h->ent[0].io;",
}
REPL = {}
for k, d in DEFS.items():
    b = BODY.replace(R, R + "        " + d + "\n")
    REPL[k] = [(BODY, b)]
    for p in ("opt_dead_assignments", "opt_propagation", "opt_common_subs"):
        REPL[k + "_" + p[4:10]] = [(BODY, b), (F, "#pragma %s off\n%s#pragma %s reset\n" % (p, F, p))]
