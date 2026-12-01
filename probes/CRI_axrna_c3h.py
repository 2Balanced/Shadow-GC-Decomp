SYMBOLS = {"fn_803CF1E0": "void fn_803CF1E0(void) {"}
V = {}
V["idx"] = """    int i;
    if (--axrna_init_cnt != 0) {
        return;
    }
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        if (axrna_hn[i].used == 1) {
            fn_803CE990(&axrna_hn[i]);
        }
    }
    memset(axrna_hn, 0, sizeof(axrna_hn));
    fn_803CF4E0();
"""
V["idx_hn"] = """    int i;
    AxrnaHn *hn;
    if (--axrna_init_cnt != 0) {
        return;
    }
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        hn = &axrna_hn[i];
        if (hn->used == 1) {
            fn_803CE990(hn);
        }
    }
    memset(axrna_hn, 0, sizeof(axrna_hn));
    fn_803CF4E0();
"""
V["idx_u"] = V["idx"].replace("    int i;", "    unsigned long i;")
BODIES = {"fn_803CF1E0": V}
