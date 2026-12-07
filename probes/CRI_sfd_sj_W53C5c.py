SCORE = ["fn_803EF790", "fn_803EF558"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
def fold(sig):
    s = OLD.index(sig)
    e = OLD.index("\n}\n", s) + 3
    return OLD[s:e]
F790 = fold("s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {")
F558 = fold("s32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {")
HDR_OLD = "    SfdTrnIo *io = &hn->ent[i].io;\n"
HDR_NEW = "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &h->ent[0].io;\n"
def mk(f, name, decl_swap=False):
    body = f.replace(HDR_OLD, HDR_NEW).replace("hn->ent[i].used", "h->ent[0].used")
    sig = body.split("{\n", 1)[0]
    inl = "static inline s32 %s(SfdSjHn *hn, s32 i, s32 n) {\n" % name + body.split("{\n", 1)[1]
    if decl_swap:
        inl = inl.replace("    SfdChunk ck1;\n    SfdChunk ck2;\n", "    SfdChunk ck2;\n    SfdChunk ck1;\n")
    return inl + "\n" + sig + "{\n    return %s(hn, i, n);\n}\n" % name
REPL = {"base": []}
REPL["h"] = [(F790, F790.replace(HDR_OLD, HDR_NEW).replace("hn->ent[i].used", "h->ent[0].used")), (F558, F558.replace(HDR_OLD, HDR_NEW).replace("hn->ent[i].used", "h->ent[0].used"))]
REPL["i"] = [(F790, mk(F790, "SfdSjPutN")), (F558, mk(F558, "SfdSjGetN"))]
REPL["j"] = [(F790, mk(F790, "SfdSjPutN", True)), (F558, mk(F558, "SfdSjGetN", True))]
def mk2(f, name, hdr, used):
    body = f.replace(HDR_OLD, hdr).replace("hn->ent[i].used", used)
    sig = body.split("{\n", 1)[0]
    inl = "static inline s32 %s(SfdSjHn *hn, s32 i, s32 n) {\n" % name + body.split("{\n", 1)[1]
    return inl + "\n" + sig + "{\n    return %s(hn, i, n);\n}\n" % name
H2 = "    SfdTrnIo *io = &((SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)))->ent[0].io;\n"
REPL["k"] = [(F790, mk2(F790, "SfdSjPutN", H2, "hn->ent[i].used")), (F558, mk2(F558, "SfdSjGetN", H2, "hn->ent[i].used"))]
REPL["l"] = [(F790, mk2(F790, "SfdSjPutN", H2, "((SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)))->ent[0].used")), (F558, mk2(F558, "SfdSjGetN", H2, "((SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)))->ent[0].used"))]
H3 = "    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = &h->ent[0].io;\n"
REPL["m"] = [(F790, mk2(F790, "SfdSjPutN", H3, "hn->ent[i].used")), (F558, mk2(F558, "SfdSjGetN", H3, "hn->ent[i].used"))]
IOF = """static inline SfdTrnIo *SfdSjIoOf(SfdSjHn *hn, s32 i) {
    return &((SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)))->ent[0].io;
}

"""
H4 = "    SfdTrnIo *io = SfdSjIoOf(hn, i);\n"
U2 = "((SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)))->ent[0].used"
REPL["n"] = [(F790, IOF + mk2(F790, "SfdSjPutN", H4, U2)), (F558, mk2(F558, "SfdSjGetN", H4, U2))]
REPL["o"] = [(F790, IOF + mk2(F790, "SfdSjPutN", H4, "hn->ent[i].used")), (F558, mk2(F558, "SfdSjGetN", H4, "hn->ent[i].used"))]
IOF2 = IOF.replace("return &((SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)))->ent[0].io;", "return &hn->ent[i].io;")
REPL["p"] = [(F790, IOF2 + mk2(F790, "SfdSjPutN", H4, "hn->ent[i].used")), (F558, mk2(F558, "SfdSjGetN", H4, "hn->ent[i].used"))]
H5 = "    u8 *h;\n    SfdTrnIo *io = (SfdTrnIo *)(h = (u8 *)hn + i * sizeof(SfdTrnEnt) + 0x1320);\n"
REPL["q"] = [(F790, mk2(F790, "SfdSjPutN", H5, "((SfdTrnEnt *)(h - 0x10))->used")), (F558, mk2(F558, "SfdSjGetN", H5, "((SfdTrnEnt *)(h - 0x10))->used"))]
H6 = "    SfdTrnEnt *ent;\n    SfdTrnIo *io = &(ent = &hn->ent[i])->io;\n"
REPL["r"] = [(F790, mk2(F790, "SfdSjPutN", H6, "ent->used")), (F558, mk2(F558, "SfdSjGetN", H6, "ent->used"))]
H7 = "    SfdTrnIo *io;\n    SfdSjHn *h;\n    io = &(h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)))->ent[0].io;\n"
REPL["s"] = [(F790, mk2(F790, "SfdSjPutN", H7, "h->ent[0].used")), (F558, mk2(F558, "SfdSjGetN", H7, "h->ent[0].used"))]
H8 = "    u8 *h = (u8 *)hn + i * sizeof(SfdTrnEnt);\n    SfdTrnIo *io = (SfdTrnIo *)(h += 0x1320);\n"
REPL["t"] = [(F790, mk2(F790, "SfdSjPutN", H8, "((SfdTrnEnt *)((u8 *)io - 0x10))->used")), (F558, mk2(F558, "SfdSjGetN", H8, "((SfdTrnEnt *)((u8 *)io - 0x10))->used"))]
REPL["u"] = [(F790, mk2(F790, "SfdSjPutN", H8, "((SfdTrnEnt *)(h - 0x10))->used")), (F558, mk2(F558, "SfdSjGetN", H8, "((SfdTrnEnt *)(h - 0x10))->used"))]
H9 = "    SfdTrnEnt *e = (SfdTrnEnt *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdTrnIo *io = (SfdTrnIo *)((u8 *)e + 0x1320);\n"
REPL["v"] = [(F790, mk2(F790, "SfdSjPutN", H9, "((SfdTrnEnt *)((u8 *)io - 0x10))->used")), (F558, mk2(F558, "SfdSjGetN", H9, "((SfdTrnEnt *)((u8 *)io - 0x10))->used"))]
def prag(v, p):
    out = []
    for old, new in REPL[v]:
        out.append((old, "#pragma %s off\n" % p + new + "#pragma %s reset\n" % p))
    return out
for v in ["i", "t", "m", "q"]:
    for p in ["opt_propagation", "opt_common_subs", "opt_lifetimes"]:
        REPL[v + "_" + p[4:8]] = prag(v, p)
