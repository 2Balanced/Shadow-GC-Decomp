"""fn_803EF790 at level 4: is the io fold all-or-nothing? (mechanism test, wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
REPL = {}
REPL["valuse"] = [(BODY, BODY.replace("    hn->x44 = 1;\n", "    hn->x44 = 1;\n    fn_803FB7E0(io);\n"))]
REPL["valuse_early"] = [(BODY, BODY.replace("    if (h->ent[0].used == 0 || sj == NULL) {\n        return 0;\n    }\n", "    if (h->ent[0].used == 0 || sj == NULL) {\n        fn_803FB7E0(io);\n        return 0;\n    }\n"))]
REPL["bigdisp"] = [(BODY, BODY.replace("    hn->x44 = 1;\n", "    hn->x44 = ((s32 *)io)[0x2000];\n"))]
