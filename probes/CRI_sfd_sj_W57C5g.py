"""fn_803EF790 at level 4: the counter reached through its address (an addi use keeps io) (wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
C = "    if (io->cnt0 >= 0) {\n        io->cnt0 += n;\n    }\n"
assert C in BODY
INL = "static inline void SfdSjCntAdd(s32 *cnt, s32 n) {\n    if (*cnt >= 0) {\n        *cnt += n;\n    }\n}\n\n"
REPL = {
 "ptr": [(BODY, BODY.replace(C, "    cnt = &io->cnt0;\n    if (*cnt >= 0) {\n        *cnt += n;\n    }\n").replace("    s32 rest;\n", "    s32 rest;\n    s32 *cnt;\n"))],
 "inl": [(BODY, INL + BODY.replace(C, "    SfdSjCntAdd(&io->cnt0, n);\n"))],
}
