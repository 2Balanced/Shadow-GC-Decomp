NL = chr(10)
OLD = """    clr = (double *)((u8 *)h + 0x6A0);
    CLR16(clr, 0); CLR16(clr, 16); CLR16(clr, 32); CLR16(clr, 48);
    CLR16(clr, 64); CLR16(clr, 80); CLR16(clr, 96); CLR16(clr, 112);
    CLR16(clr, 128); CLR16(clr, 144); CLR16(clr, 160); CLR16(clr, 176);
"""
FN = "s32 fn_803D548C(MpvHandle *h) {"
END = """    ((MpvIdctFunc)h->unk2E4)((MpvSub078 *)flag);
    return 0;
}
"""
LATE = "    PIC_AT(h, u8 *, 0x60) = (u8 *)h + 0x6A0;"


def pp(init="    clr = (double *)((u8 *)h + 0x6A0);"):
    s = init + NL
    for g in range(192):
        s += "    *clr++ = 0.0;" + NL
    return s


REPL = {
    "cse": [(OLD, pp()), (FN, "#pragma opt_common_subs off" + NL + FN), (END, END + "#pragma opt_common_subs reset" + NL)],
    "arr": [(OLD, pp("    clr = (double *)&h->unk384[0x6A0 - 0x384];"))],
    "late": [(OLD, pp()), (LATE, "    PIC_AT(h, u8 *, 0x60) = &h->unk384[0x6A0 - 0x384];")],
    "late2": [(OLD, pp()), (LATE, "    PIC_AT(h, u8 *, 0x60) = (u8 *)h + 0x6A0;")],
    "s32": [(OLD, pp("    clr = (double *)((s32)h + 0x6A0);"))],
    "acc": [(OLD, pp("    clr = MpvCoefs(h);")), (FN, "static inline double *MpvCoefs(MpvHandle *h) {" + NL + "    return (double *)((u8 *)h + 0x6A0);" + NL + "}" + NL + NL + FN)],
}
SCORE = ["fn_803D548C"]
