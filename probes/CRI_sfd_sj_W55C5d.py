"""fn_803EFD90: io passed into the release inline (wave 55, C5)."""
SCORE = ["fn_803EFD90"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
R = OLD[OLD.index("static inline void SfdSjRelease"):OLD.index("static inline s32 SfdSjCprmBad")]
BODY = """    if (%s == 5 && io->u.s.cprm.sj != NULL) {
        io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
        io->u.s.cprm.sj = NULL;
    }
}
"""
REPL = {"base": []}
def mk(sig, test, calls, pre=""):
    s = pre + "static inline void SfdSjRelease(%s) {\n" % sig + BODY % test + "\nvoid fn_803EFD90(SfdSjHn *hn) {\n" + "".join("    %s;\n" % c for c in calls) + "}\n\n"
    return [(R, s)]
REPL["eio"] = mk("SfdTrnEnt *e, SfdTrnIo *io", "e->type", ["SfdSjRelease(&hn->ent[%d], &hn->ent[%d].io)" % (i, i) for i in range(3)])
REPL["hio"] = mk("SfdSjHn *hn, s32 i, SfdTrnIo *io", "hn->ent[i].type", ["SfdSjRelease(hn, %d, &hn->ent[%d].io)" % (i, i) for i in range(3)])
REPL["tio"] = mk("s32 type, SfdTrnIo *io", "type", ["SfdSjRelease(hn->ent[%d].type, &hn->ent[%d].io)" % (i, i) for i in range(3)])
REPL["iot"] = mk("SfdTrnIo *io, s32 type", "type", ["SfdSjRelease(&hn->ent[%d].io, hn->ent[%d].type)" % (i, i) for i in range(3)])
REPL["ioh"] = mk("SfdTrnIo *io, SfdSjHn *hn, s32 i", "hn->ent[i].type", ["SfdSjRelease(&hn->ent[%d].io, hn, %d)" % (i, i) for i in range(3)])
REPL["ioe"] = mk("SfdTrnIo *io, SfdTrnEnt *e", "e->type", ["SfdSjRelease(&hn->ent[%d].io, &hn->ent[%d])" % (i, i) for i in range(3)])
REPL["iohP"] = [(R, "#pragma opt_propagation off\n" + REPL["ioh"][0][1] + "#pragma opt_propagation reset\n")]
REPL["hioP"] = [(R, "#pragma opt_propagation off\n" + REPL["hio"][0][1] + "#pragma opt_propagation reset\n")]
REL = """    io = (SfdTrnIo *)((u8 *)hn + off);
    if (hn->ent[%d].type == 5 && io->u.s.cprm.sj != NULL) {
        io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
        io->u.s.cprm.sj = NULL;
    }
"""
def ko(offs, decl, P=True):
    b = "void fn_803EFD90(SfdSjHn *hn) {\n" + decl + "".join("    off = %s;\n" % o + REL % i for i, o in enumerate(offs)) + "}\n\n"
    s = R[:R.index("void fn_803EFD90")] + (("#pragma opt_propagation off\n" + b + "#pragma opt_propagation reset\n\n") if P else b)
    return [(R, s)]
D1 = "    SfdTrnIo *io;\n    s32 off;\n\n"
D2 = "    s32 off;\n    SfdTrnIo *io;\n\n"
O1 = ["0x1320", "0x1394", "0x1408"]
O2 = ["0x1310 + 0x10 + %d * 0x74" % i for i in range(3)]
REPL["k1"] = ko(O1, D1); REPL["k2"] = ko(O1, D2); REPL["k3"] = ko(O2, D1); REPL["k4"] = ko(O1, D1, False)
REPL["k5"] = ko(["0x1320 + %d * sizeof(SfdTrnEnt)" % i for i in range(3)], D2)
def ks(offs, P=True, blk=True):
    b = "void fn_803EFD90(SfdSjHn *hn) {\n"
    for i, o in enumerate(offs):
        r = REL % i
        if blk:
            b += "    {\n        s32 off = %s;\n        SfdTrnIo *io;\n" % o + "".join("    " + l + "\n" for l in r.splitlines()) + "    }\n"
        else:
            b += r.replace("io", "io%d" % i).replace("off", "off%d" % i).replace("ent[%d]" % i, "ent[%d]" % i)
    if not blk:
        b = b.replace("{\n", "{\n" + "".join("    SfdTrnIo *io%d;\n    s32 off%d = %s;\n" % (i, i, o) for i, o in enumerate(offs)) + "\n", 1)
    b += "}\n\n"
    s = R[:R.index("void fn_803EFD90")] + (("#pragma opt_propagation off\n" + b + "#pragma opt_propagation reset\n\n") if P else b)
    return [(R, s)]
REPL["s1"] = ks(O1); REPL["s2"] = ks(O1, True, False); REPL["s3"] = ks(O1, False)
