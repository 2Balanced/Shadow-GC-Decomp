SCORE = ["fn_803EF790", "fn_803EF558"]
H0 = """    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdTrnIo *io = &h->ent[0].io;
"""
REPL = {"base": []}
V = {
 "a": """    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    u8 *q = (u8 *)h;
    SfdTrnIo *io = (SfdTrnIo *)(q += 0x1320);
""",
 "b": """    u8 *q = (u8 *)hn + i * sizeof(SfdTrnEnt);
    SfdSjHn *h = (SfdSjHn *)q;
    SfdTrnIo *io = (SfdTrnIo *)(q += 0x1320);
""",
 "c": """    SfdSjHn *h;
    SfdTrnIo *io = (SfdTrnIo *)((u8 *)(h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt))) + 0x1320);
""",
 "d": """    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdTrnIo *io;
    io = (SfdTrnIo *)h;
    io = (SfdTrnIo *)((u8 *)io + 0x1320);
""",
}
for k, v in V.items():
    REPL[k] = [(H0, v), (H0, v)]
