ALTS = {}
ALTS["r"] = ("""    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    s32 ret = 0;
    if (h->ent[0].used == 0) {
        ret = fn_803FDD44(hn, h->ent[0].req, 0xC, a, b);
    }""", [
"""    s32 ret = 0;
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    if (h->ent[0].used == 0) {
        ret = fn_803FDD44(hn, h->ent[0].req, 0xC, a, b);
    }""",
"""    s32 ret;
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    ret = 0;
    if (h->ent[0].used == 0) {
        ret = fn_803FDD44(hn, h->ent[0].req, 0xC, a, b);
    }""",
"""    s32 ret = 0;
    if (hn->ent[i].used == 0) {
        ret = fn_803FDD44(hn, hn->ent[i].req, 0xC, a, b);
    }""",
"""    s32 ret;
    if (hn->ent[i].used == 0) {
        ret = fn_803FDD44(hn, hn->ent[i].req, 0xC, a, b);
    } else {
        ret = 0;
    }""",
"""    SfdTrnEnt *ent = &hn->ent[i];
    s32 ret = 0;
    if (ent->used == 0) {
        ret = fn_803FDD44(hn, ent->req, 0xC, a, b);
    }""",
"""    s32 ret = 0;
    SfdTrnEnt *ent = &hn->ent[i];
    if (ent->used == 0) {
        ret = fn_803FDD44(hn, ent->req, 0xC, a, b);
    }""",
])
