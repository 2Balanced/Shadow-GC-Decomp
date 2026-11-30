ALTS = {}
ALTS["e"] = ("""    SfdTrnEnt *ent = &hn->ent[i];
    s32 lock[2];
    fn_803F1358(lock);
    ent->io.u.s.lo = a;
    ent->io.u.s.hi = b;""", [
"""    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    s32 lock[2];
    fn_803F1358(lock);
    h->ent[0].io.u.s.lo = a;
    h->ent[0].io.u.s.hi = b;""",
"""    SfdTrnEnt *ent = hn->ent + i;
    s32 lock[2];
    fn_803F1358(lock);
    ent->io.u.s.lo = a;
    ent->io.u.s.hi = b;""",
"""    SfdTrnIo *io = &hn->ent[i].io;
    s32 lock[2];
    fn_803F1358(lock);
    io->u.s.lo = a;
    io->u.s.hi = b;""",
"""    u32 *p = &hn->ent[i].io.u.s.lo;
    s32 lock[2];
    fn_803F1358(lock);
    p[0] = a;
    p[1] = b;""",
"""    SfdTrnEnt *ent;
    s32 lock[2];
    ent = &hn->ent[i];
    fn_803F1358(lock);
    ent->io.u.s.lo = a;
    ent->io.u.s.hi = b;""",
])
