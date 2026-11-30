ALTS = {
    'clr': ('''        lsc_ClearStms(lsc);''', ['''        for (i = 0; i < 16; i++) {
            lsc->stms[i].stat = 0;
        }''', '''        lsc_ClearStms(lsc, 0);''', '''        lsc_ClearStms(lsc->stms);''']),
    'decl': ('''    Lsc *lsc;

    if (sj == NULL)''', ['''    Lsc *lsc;
    s32 i;

    if (sj == NULL)''']),
    'fn': ('''static inline void lsc_ClearStms(Lsc *lsc) {
    s32 i;

    for (i = 0; i < 16; i++) {
        lsc->stms[i].stat = 0;
    }
}''', ['''static inline void lsc_ClearStms(Lsc *lsc, s32 v) {
    s32 i;

    for (i = 0; i < 16; i++) {
        lsc->stms[i].stat = v;
    }
}''', '''static inline void lsc_ClearStms(LscStm *stms) {
    s32 i;

    for (i = 0; i < 16; i++) {
        stms[i].stat = 0;
    }
}''', '''static inline void lsc_ClearStms(Lsc *lsc) {
    s32 i = 0;

    for (; i < 16; i++) {
        lsc->stms[i].stat = 0;
    }
}''']),
}
