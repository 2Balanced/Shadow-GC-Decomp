SYMBOLS = {"fn_803CDD00": "void fn_803CDD00(AxrnaHn *hn, int sfreq) {",
           "fn_803CDE64": "void fn_803CDE64(void) {"}
def body(fexpr, decl="    int i;\n    unsigned long f;\n    AxrnaSrc src;\n", hi="f / 32000", lo="(f << 8) / 125", hi2="sfreq / 32000", lo2="(sfreq << 8) / 125"):
    return decl + """    if (hn == 0) {
        return;
    }
    hn->sfreq = sfreq;
    f = %s;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            if (hn->out_mode == 1) {
                if (sfreq == 32000 && hn->src_set == 0) {
                    axrna_set_src_type(hn, 0);
                }
                src.ratio_hi = %s;
                src.ratio_lo = %s;
            } else {
                src.ratio_hi = %s;
                src.ratio_lo = %s;
            }
            src.frac = 0;
            src.last[0] = 0;
            src.last[1] = 0;
            src.last[2] = 0;
            src.last[3] = 0;
            fn_80386284(hn->vc[i], hn->src_type);
            fn_803867AC(hn->vc[i], &src);
        }
        fn_803CDB30();
    }
""" % (fexpr, hi, lo, hi2, lo2)
D = {}
D["a"] = body("(sfreq * 1124 + 1124) / 1125")
D["b"] = body("sfreq * 1124 / 1125")
D["c"] = body("(sfreq * 1124 + 1124) / 1125", decl="    int i;\n    int f;\n    AxrnaSrc src;\n", hi="(unsigned long)f / 32000", lo="((unsigned long)f << 8) / 125")
D["d"] = body("(sfreq * 1124 + 1124) / 1125", hi="(unsigned short)(f / 32000)", lo="(unsigned short)((f << 8) / 125)", hi2="(unsigned short)(sfreq / 32000)", lo2="(unsigned short)((sfreq << 8) / 125)")
E = {}
E["idx"] = """    unsigned long i;
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        if (axrna_hn[i].used == 1) {
            fn_803CDEC0(&axrna_hn[i]);
        }
    }
"""
E["ptr"] = """    unsigned long i;
    AxrnaHn *hn;
    for (i = 0, hn = axrna_hn; i < AXRNA_MAX_HN; i++, hn++) {
        if (hn->used == 1) {
            fn_803CDEC0(hn);
        }
    }
"""
E["ptr2"] = """    unsigned long i;
    AxrnaHn *hn;
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        hn = &axrna_hn[i];
        if (hn->used == 1) {
            fn_803CDEC0(hn);
        }
    }
"""
BODIES = {"fn_803CDD00": D, "fn_803CDE64": E}
XTRA = {"fn_803CDD00": """static void axrna_ratio(AxrnaSrc *src, unsigned long f) {
    src->ratio_hi = f / 32000;
    src->ratio_lo = (f << 8) / 125;
}

static unsigned long axrna_ratio_hi(unsigned long f) {
    return f / 32000;
}

static unsigned long axrna_ratio_lo(unsigned long f) {
    return (f << 8) / 125;
}

"""}
D2 = {}
D2["inl1"] = body("(sfreq * 1124 + 1124) / 1125", hi="axrna_ratio_hi(f)", lo="axrna_ratio_lo(f)")
D2["inl2"] = body("(sfreq * 1124 + 1124) / 1125").replace("""                src.ratio_hi = f / 32000;
                src.ratio_lo = (f << 8) / 125;""", "                axrna_ratio(&src, f);")
BODIES = {"fn_803CDD00": D2}
def body2(fexpr, hi, lo, hi2, lo2, decl="    int i;\n    unsigned long f;\n    AxrnaSrc src;\n"):
    return decl + """    if (hn == 0) {
        return;
    }
    hn->sfreq = sfreq;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            if (hn->out_mode == 1) {
                if (sfreq == 32000 && hn->src_set == 0) {
                    axrna_set_src_type(hn, 0);
                }
                f = %s;
                src.ratio_hi = %s;
                src.ratio_lo = %s;
            } else {
                src.ratio_hi = %s;
                src.ratio_lo = %s;
            }
            src.frac = 0;
            src.last[0] = 0;
            src.last[1] = 0;
            src.last[2] = 0;
            src.last[3] = 0;
            fn_80386284(hn->vc[i], hn->src_type);
            fn_803867AC(hn->vc[i], &src);
        }
        fn_803CDB30();
    }
""" % (fexpr, hi, lo, hi2, lo2)
D3 = {}
D3["in1"] = body2("(sfreq * 1124 + 1124) / 1125", "f / 32000", "(f << 8) / 125", "sfreq / 32000", "(sfreq << 8) / 125")
D3["in2"] = body2("(sfreq * 1124 + 1124) / 1125", "(unsigned short)(f / 32000)", "(unsigned short)((f << 8) / 125)", "sfreq / 32000", "(unsigned short)((sfreq << 8) / 125)")
D3["in3"] = body2("(sfreq + 1) * 1124 / 1125", "(unsigned short)(f / 32000)", "(unsigned short)((f << 8) / 125)", "sfreq / 32000", "(unsigned short)((sfreq << 8) / 125)")
BODIES = {"fn_803CDD00": D3}
D4 = {}
D4["m1"] = body2("(sfreq * 1124 + 1124) / 1125", "f / 32000", "(f << 8) / 125", "sfreq / 32000", "((sfreq << 8) / 125) & 0xFFFF")
D4["m2"] = body2("(sfreq * 1124 + 1124) / 1125", "f / 32000", "(f << 8) / 125", "sfreq / 32000", "(unsigned short)((unsigned long)(sfreq << 8) / 125)")
D4["m3"] = body2("(sfreq * 1124 + 1124) / 1125", "f / 32000", "(f << 8) / 125", "(short)(sfreq / 32000)", "(short)((sfreq << 8) / 125)")
D4["m4"] = body2("(sfreq * 1124 + 1124) / 1125", "f / 32000", "(f << 8) / 125", "sfreq / 32000", "(unsigned short)(sfreq * 256 / 125)")
D4["m5"] = body2("(sfreq * 1124 + 1124) / 1125", "f / 32000", "(f << 8) / 125", "sfreq / 32000", "(sfreq << 8) / 125 % 65536")
BODIES = {"fn_803CDD00": D4}
