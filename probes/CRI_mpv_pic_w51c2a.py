OLD = """    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, blk);
"""
def R(s): return [(OLD, s)]
REPL = {
    "a1": R("""    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, (u8 *)h + 0x44);
"""),
    "a2": R("""    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)((MpvHandle *)(u8 *)h, (void *)blk);
"""),
    "a3": R("""    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, blk);
"""),
    "a4": R("""    {
        MpvBlockFunc f = (MpvBlockFunc)h->idctFunc;
        PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
        PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
        flag[5] = f(h, blk);
    }
"""),
    "a5": R("""    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, &PIC_AT(h, u8, 0x44));
"""),
    "a6": R("""    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, (blk));
    flag += 0;
"""),
    "a7": R("""    PIC_AT(blk, u8 *, 0x28) = (u8 *)&h->unk384[0x358 - 0x384];
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, blk);
"""),
    "a8": R("""    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    *(flag + 5) = ((u8 (*)(void *, void *))h->idctFunc)(h, blk);
"""),
}
SCORE = ["fn_803D548C"]
