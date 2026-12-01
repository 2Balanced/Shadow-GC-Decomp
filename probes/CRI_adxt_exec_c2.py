OLD = """        rna = adxt->rna;
        sjd = adxt->sjd;
        n = fn_803C4954(rna);
        m = fn_803C4934(rna);
        len = adxt->f48 * 2;
        lim = (len < 0x4000) ? len : 0x4000;
        if (n >= lim || m <= fn_803B666C(sjd) || fn_803B7460(adxt->sjd) == 3) {
            if (adxt->f70 == 0) {
                if (adxt->f72 == 0) {
                    fn_803C4974(rna, 1);
                    adxt->f9c = 0;
                    adxt->fa0 = lbl_805A5864;
                }
                adxt->stat = 3;
            }
            adxt->f71 = 1;
        }
"""
HELP = """inline void adxt_exec_prep(ADXT adxt) {
    void *rna = adxt->rna;
    void *sjd = adxt->sjd;
    s32 n;
    s32 m;
    s32 lim;
    s32 len;

    n = fn_803C4954(rna);
    m = fn_803C4934(rna);
    len = adxt->f48 * 2;
    lim = (len < 0x4000) ? len : 0x4000;
    if (n >= lim || m <= fn_803B666C(sjd) || fn_803B7460(adxt->sjd) == 3) {
        if (adxt->f70 == 0) {
            if (adxt->f72 == 0) {
                fn_803C4974(rna, 1);
                adxt->f9c = 0;
                adxt->fa0 = lbl_805A5864;
            }
            adxt->stat = 3;
        }
        adxt->f71 = 1;
    }
}

void adxt_ExecHndl(ADXT adxt) {"""
DECL = "    void *rna = adxt->rna;\n    void *sjd = adxt->sjd;\n    s32 n;\n    s32 m;\n    s32 lim;\n    s32 len;\n"
def mk(decl):
    return [(OLD, "        adxt_exec_prep(adxt);\n"), ("void adxt_ExecHndl(ADXT adxt) {", HELP.replace(DECL, decl))]
REPL = {
 "p1": mk(DECL),
 "p2": mk("    void *sjd;\n    void *rna;\n    s32 n;\n    s32 m;\n    s32 lim;\n    s32 len;\n    rna = adxt->rna;\n    sjd = adxt->sjd;\n"),
 "p3": mk("    s32 n;\n    s32 m;\n    s32 lim;\n    s32 len;\n    void *sjd;\n    void *rna;\n    rna = adxt->rna;\n    sjd = adxt->sjd;\n"),
 "p4": mk("    s32 len;\n    s32 lim;\n    s32 m;\n    s32 n;\n    void *sjd;\n    void *rna;\n    rna = adxt->rna;\n    sjd = adxt->sjd;\n"),
 "p5": mk("    void *sjd;\n    void *rna;\n    s32 len;\n    s32 lim;\n    s32 m;\n    s32 n;\n    rna = adxt->rna;\n    sjd = adxt->sjd;\n"),
}
SCORE = ["adxt_ExecHndl"]
