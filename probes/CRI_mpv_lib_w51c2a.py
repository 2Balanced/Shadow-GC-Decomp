A = "void MpvLibBssOrder(void) {"
S1 = """void MpvLibRodataOrder(s32 *out) {
    out[0] = (s32)lbl_805183C0;
    out[1] = lbl_80518414[0];
    out[2] = lbl_80518458[0];
}

"""
S2 = """void MpvLibRodataOrder(s32 *out) {
    out[0] = lbl_805183C0[0];
    out[1] = lbl_80518414[0];
    out[2] = lbl_80518458[0];
    out[3] = lbl_80518464;
}

"""
REPL = {
    "r1": [(A, S1 + A)],
    "r2": [(A, S2 + A)],
}
SCORE = ["fn_803DA4D8"]
