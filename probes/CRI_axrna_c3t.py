SYMBOLS = {}
BODIES = {}
OLD = """    pan = MIN(pan, 15);
    pan = MAX(pan, -15);
    if (pan == hn->pan[ch]) {
        return;
    }
    hn->pan[ch] = pan;
    fn_803CDB50();
    if (hn->vc[ch] != 0) {
        fn_8038A380(hn->vc[ch], axrna_pan_tbl[pan + 15]);
    }
    fn_803CDB30();
"""
H1 = """static void axrna_pan1(AxrnaHn *hn, int ch, int pan) {
    if (pan == hn->pan[ch]) {
        return;
    }
    hn->pan[ch] = pan;
    fn_803CDB50();
    if (hn->vc[ch] != 0) {
        fn_8038A380(hn->vc[ch], axrna_pan_tbl[pan + 15]);
    }
    fn_803CDB30();
}

/* Pan of one channel"""
H2 = """static int axrna_lim_pan(int pan) {
    pan = MIN(pan, 15);
    pan = MAX(pan, -15);
    return pan;
}

/* Pan of one channel"""
H3 = """static void axrna_vc_pan(void *vc, int pan) {
    fn_803CDB50();
    if (vc != 0) {
        fn_8038A380(vc, axrna_pan_tbl[pan + 15]);
    }
    fn_803CDB30();
}

/* Pan of one channel"""
REPL = {}
REPL["t1"] = [("/* Pan of one channel", H1), (OLD, "    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n    axrna_pan1(hn, ch, pan);\n")]
REPL["t2"] = [("/* Pan of one channel", H2), (OLD, OLD.replace("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    pan = axrna_lim_pan(pan);\n"))]
REPL["t3"] = [("/* Pan of one channel", H1), (OLD, "    axrna_pan1(hn, ch, MAX(MIN(pan, 15), -15));\n")]
REPL["t4"] = [("/* Pan of one channel", H3), (OLD, "    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n    if (pan == hn->pan[ch]) {\n        return;\n    }\n    hn->pan[ch] = pan;\n    axrna_vc_pan(hn->vc[ch], pan);\n")]
REPL["t5"] = [("/* Pan of one channel", H1 + "\n" + H2.replace("/* Pan of one channel", "")), (OLD, "    axrna_pan1(hn, ch, axrna_lim_pan(pan));\n")]
SCORE = ["fn_803CDBA0", "fn_803CEA60"]
