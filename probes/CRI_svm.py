ALTS = {
    'clr': ('''    for (i = 0; i < 6; i++) {
        lbl_805C00D8[i] = 0;
    }''', ['''    s32 *cnt = lbl_805C00D8;
    for (i = 0; i < 6; i++) {
        cnt[i] = 0;
    }''', '''    for (i = 0; i < 6; i++) {
        *(lbl_805C00D8 + i) = 0;
    }''', '''    svm_ClearCnt(lbl_805C00D8);''']),
}
