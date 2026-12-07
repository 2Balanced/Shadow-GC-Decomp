SCORE = ["fn_803EF03C"]
OLD = """    s64 hi = t >> 32;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi += c;
    return (hi << 32) | v;"""
REPL = {"base": []}
REPL["a"] = [(OLD, """    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi += c;
    return (hi << 32) | v;""")]
REPL["b"] = [(OLD, """    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return (((t >> 32) + c) << 32) | v;""")]
REPL["c"] = [(OLD, """    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return ((s64)((s32)(t >> 32) + c) << 32) | v;""")]
REPL["d"] = [(OLD, """    s32 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return ((t >> 32) + c << 32) | v;""")]
REPL["e"] = [(OLD, """    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    t >>= 32;
    t += c;
    return (t << 32) | v;""")]
REPL["f"] = [(OLD, """    if (v < (u32)t) {
        t += 0x100000000LL;
    }
    return (t & 0xFFFFFFFF00000000LL) | v;""")]
PRE = """    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
"""
TAILS = {
 "t1": "    hi = t >> 32;\n    hi += c;\n    return v | (hi << 32);",
 "t2": "    hi = t >> 32;\n    hi += c;\n    hi <<= 32;\n    return hi | v;",
 "t3": "    hi = t >> 32;\n    hi += c;\n    hi <<= 32;\n    hi |= v;\n    return hi;",
 "t4": "    hi = (t >> 32) + c;\n    return (hi << 32) + v;",
 "t5": "    hi = t >> 32;\n    hi += c;\n    return (hi << 32) | (s64)v;",
 "t6": "    hi = t >> 32;\n    hi += c;\n    return (hi << 32) | (u64)v;",
 "t7": "    hi = t >> 32;\n    hi += c;\n    hi = (hi << 32) | v;\n    return hi;",
 "t8": "    hi = (t >> 32) + c;\n    return hi << 32 | v;",
}
for k, tl in TAILS.items():
    REPL[k] = [(OLD, PRE + tl)]
SCORE = ["fn_803EF03C", "fn_803EFBD8"]
B0 = """    io = &hn->ent[idx].io;
    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));
"""
REPL["h1"] = [(B0, """    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));
    io = &h->ent[0].io;
""")]
REPL["h2"] = [(B0, """    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));
    io = &h->ent->io;
""")]
X = "&((SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt)))->ent[0].io"
HH = "    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));\n"
REPL["h3"] = [(B0, "    io = %s;\n" % X + HH)]
REPL["h4"] = [(B0, HH + "    io = %s;\n" % X)]
GI = "static inline SfdTrnIo *SfdSjIoOf(SfdSjHn *h) {\n    SfdTrnIo *q = &h->ent[0].io;\n    return q;\n}\n\n"
FB = "s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {\n"
REPL["h5"] = [(FB, GI + FB), (B0, HH + "    io = SfdSjIoOf(h);\n")]
REPL["h6"] = [(B0, HH + "    io = (SfdTrnIo *)h;\n    io = (SfdTrnIo *)((u8 *)io + 0x1320);\n")]
REPL["h7"] = [(B0, "    io = (SfdTrnIo *)(h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt)));\n    io = (SfdTrnIo *)((u8 *)io + 0x1320);\n")]
S0 = """    io->u.s.cprm = *cprm;
    io->u.s.lo = 0;
    io->u.s.hi = 0;
    io->cnt0 = 0;
    io->cnt1 = 0;
    fn_803FB7E0(io->x28);
"""
IN = """static inline void SfdSjIoInit(SfdTrnIo *io, SfdSjCprm *cprm) {
    io = (SfdTrnIo *)io;
    io->u.s.cprm = *cprm;
    io->u.s.lo = 0;
    io->u.s.hi = 0;
    io->cnt0 = 0;
    io->cnt1 = 0;
    fn_803FB7E0(io->x28);
}

"""
REPL["w1"] = [(FB, IN + FB), (S0, "    SfdSjIoInit(io, cprm);\n")]
REPL["w2"] = [(FB, IN + FB), (S0, "    SfdSjIoInit(io, cprm);\n"), (B0, HH + "    io = &h->ent[0].io;\n")]
REPL["w3"] = [(FB, IN + FB), (S0, "    SfdSjIoInit(&h->ent[0].io, cprm);\n"), (B0, HH)]
