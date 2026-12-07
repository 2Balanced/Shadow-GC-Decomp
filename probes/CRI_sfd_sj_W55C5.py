"""Wave 55 (C5): sfd_sj's open functions."""
SCORE = ["fn_803EFBD8"]
REPL = {"base": []}
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
A = "    io = &hn->ent[idx].io;\n    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n"
assert A in OLD
REPL["h1"] = [(A, "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = &h->ent[0].io;\n")]
REPL["h2"] = [(A, "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n")] + [("    if (h->ent[0].type != 4) {\n        return fn_803F1478(hn, 0xFF000409);\n    }\n", "    if (h->ent[0].type != 4) {\n        return fn_803F1478(hn, 0xFF000409);\n    }\n    io = &h->ent[0].io;\n")]
FB = OLD[OLD.index("s32 fn_803EFBD8("):]
FB = FB[:FB.index("\n}\n") + 3]
NX = "void fn_803EFBA4("
def body(decl, setup, typ, used):
    return ("s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {\n    s32 used;\n" + decl + "    s32 idx;\n    s32 lock[2];\n"
            "    if (SfdSjCprmBad(cprm) != 0) {\n        return fn_803F1478(hn, 0xFF000408);\n    }\n"
            "    idx = SfdSjEntIdx(hn);\n" + setup +
            "    if (%s != 4) {\n        return fn_803F1478(hn, 0xFF000409);\n    }\n" % typ +
            "    used = (cprm->sj != NULL);\n    fn_803F1358(lock);\n    %s = used;\n" % used +
            "    io->u.s.cprm = *cprm;\n    io->u.s.lo = 0;\n    io->u.s.hi = 0;\n    io->cnt0 = 0;\n    io->cnt1 = 0;\n"
            "    fn_803FB7E0(io->x28);\n    fn_803F1338(lock);\n    return 0;\n}\n")
V = {
 "S1": ("    SfdTrnIo *io;\n    SfdTrnEnt *ent;\n", "    ent = &hn->ent[idx];\n    io = &ent->io;\n", "ent->type", "ent->used"),
 "S1b": ("    SfdTrnEnt *ent;\n    SfdTrnIo *io;\n", "    ent = &hn->ent[idx];\n    io = &ent->io;\n", "ent->type", "ent->used"),
 "S2": ("    SfdTrnIo *io;\n    SfdTrnEnt *ent;\n", "    io = &hn->ent[idx].io;\n    ent = &hn->ent[idx];\n", "ent->type", "ent->used"),
 "S3": ("    SfdTrnIo *io;\n    SfdSjHn *h;\n", "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n    io = (SfdTrnIo *)((u8 *)h + 0x1320);\n", "h->ent[0].type", "h->ent[0].used"),
 "S4": ("    SfdTrnIo *io;\n    SfdTrnEnt *ent;\n", "    ent = &hn->ent[idx];\n", "ent->type", "ent->used"),
}
for k, (d, s, ty, us) in V.items():
    b = body(d, s, ty, us)
    if k == "S4":
        b = b.replace("    used = (cprm->sj", "    io = &ent->io;\n    used = (cprm->sj")
    REPL[k] = [(FB, b)]
    REPL[k + "p"] = [(FB, "#pragma opt_propagation off\n" + b + "#pragma opt_propagation reset\n")]
    REPL[k + "pl"] = [(FB, "#pragma opt_propagation off\n#pragma opt_lifetimes off\n" + b + "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")]
REPL = {"base": []}
IO1 = "    io = (SfdTrnIo *)(0x1320 + (u8 *)hn + idx * sizeof(SfdTrnEnt));\n"
HH = "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n"
REPL["c1"] = [(A, IO1 + HH)]
REPL["c2"] = [(A, HH + IO1)]
REPL["c3"] = [(A, "    io = (SfdTrnIo *)(0x1320 + ((u8 *)hn + idx * sizeof(SfdTrnEnt)));\n" + HH)]
REPL["c4"] = [(A, "    io = (SfdTrnIo *)(0x1320 + (u8 *)hn + idx * 0x74);\n" + HH)]
REPL["c5"] = [(A, "    io = (SfdTrnIo *)((u8 *)hn + idx * sizeof(SfdTrnEnt) + 0x1320);\n" + HH)]
