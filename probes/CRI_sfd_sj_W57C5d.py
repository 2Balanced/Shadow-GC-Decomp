"""fn_803EF790 at level 4: does a redefinition of the base block the io fold? (mechanism test, wave 57, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EF790"]
i0 = OLD.index("static inline s32 SfdSjPutN(")
BODY = OLD[i0:OLD.index("\n}\n", i0) + 3]
REPL = {}
# h reassigned inside the rest branch, used at the end for x44
B1 = BODY.replace("            err = fn_803F1478(hn, 0xFF00040B);\n        }\n", "            err = fn_803F1478(hn, 0xFF00040B);\n        }\n        h = hn;\n    } else {\n        h = hn;\n").replace("    hn->x44 = 1;\n", "    h->x44 = 1;\n")
assert B1 != BODY
REPL["redef"] = [(BODY, B1)]
# one pointer variable p: entry pointer moved onto io in place
B2 = BODY.replace("    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &h->ent[0].io;\n    SfdSj *sj = io->u.s.cprm.sj;\n",
 "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &h->ent[0].io;\n    SfdSj *sj = io->u.s.cprm.sj;\n    s32 used = h->ent[0].used;\n").replace("h->ent[0].used == 0", "used == 0")
REPL["usedfirst"] = [(BODY, B2)]
