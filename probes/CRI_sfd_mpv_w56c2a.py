SCORE = ["fn_803F6DB8"]
I0 = """static inline s32 SfdMpvIsEnd(SfdMpvHn *hn, s32 len, s32 code, s32 flag) {
    if (flag == 0) {
        if (code == 0x80) {
            return 1;
        }
        if (len <= 4 && fn_803EF280(hn, hn->x1FC8) == 1) {
            return 1;
        }
    }
    return 0;
}"""
I1 = """static inline s32 SfdMpvIsEnd(SfdMpvHn *hn, s32 len, s32 code) {
    if (code == 0x80) {
        return 1;
    }
    if (len <= 4 && fn_803EF280(hn, hn->x1FC8) == 1) {
        return 1;
    }
    return 0;
}"""
C0 = "    if (SfdMpvIsEnd(hn, len, code, flag) != 0) {\n"
C1 = "    if (flag == 0 && SfdMpvIsEnd(hn, len, code) != 0) {\n"
C2 = "    if (flag == 0 && SfdMpvIsEnd(hn, len, code)) {\n"
REPL = {"base": [], "e1": [(I0, I1), (C0, C1)], "e2": [(I0, I1), (C0, C2)]}
