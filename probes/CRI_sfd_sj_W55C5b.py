"""sfd_sj: io = h + 0x1320 kept in its own register through a kept offset local (wave 55, C5)."""
SCORE = ["fn_803EFBD8"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
FB = OLD[OLD.index("s32 fn_803EFBD8("):]
FB = FB[:FB.index("\n}\n") + 3]
A = "    io = &hn->ent[idx].io;\n    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n"
assert A in FB
REPL = {"base": []}
def P(b):
    return "#pragma opt_propagation off\n" + b + "#pragma opt_propagation reset\n"
for dn in ("a", "b"):
    dec = "    s32 off;\n" 
    b = FB.replace("    s32 used;\n", "    s32 used;\n" + dec if dn == "a" else "    s32 used;\n").replace("    s32 lock[2];\n", "    s32 lock[2];\n" + ("" if dn == "a" else dec))
    b1 = b.replace(A, "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    off = 0x1320;\n    io = (SfdTrnIo *)((u8 *)h + off);\n")
    REPL["k" + dn] = [(FB, P(b1))]
    b2 = b.replace(A, "    off = 0x1320;\n    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = (SfdTrnIo *)((u8 *)h + off);\n")
    REPL["j" + dn] = [(FB, P(b2))]
    b3 = b.replace(A, "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n").replace("    used = (cprm->sj != NULL);\n", "    off = 0x1320;\n    io = (SfdTrnIo *)((u8 *)h + off);\n    used = (cprm->sj != NULL);\n")
    REPL["m" + dn] = [(FB, P(b3))]
