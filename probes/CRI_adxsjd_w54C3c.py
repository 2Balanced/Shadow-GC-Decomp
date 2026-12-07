"""Wave 54 (C3): fn_803B67C0 under opt_lifetimes off: adxb not a declared local, len declared
earlier (colsim: adxb after the inline's locals, len above i)."""
SCORE = ["fn_803B67C0"]
MS = "extern void *memset(void *dst, int val, u32 n);\n"
A = "void fn_803B67C0(AdxsjdObj *sjd) {\n"
E = "            sjd->fa4 -= m;\n        }\n        fn_803BC1F8();\n    }\n}\n"
LO = [(A, "#pragma opt_lifetimes off\n" + A), (E, E + "#pragma opt_lifetimes reset\n")]
D = "    ADXB adxb;\n    s32 i;\n    s32 n;\n    s32 m;\n    s32 len;\n\n    /* Silence"
ST = """        adxb = sjd->adxb;
        if (fn_803BA8FC(adxb) == 0) {
            fn_803B6C6C(sjd);
        }
        fn_803BA1EC(adxb);
        if (fn_803BA8FC(adxb) == 3) {
            adxsjd_decode_end(sjd);
        }
        if (adxb->f98 == 10 || adxb->f98 == 20 || adxb->f98 == 11 || adxb->f98 == 12 || adxb->f98 == 15) {"""
NOADXB = ST.replace("        adxb = sjd->adxb;\n", "").replace("(adxb)", "(sjd->adxb)").replace("adxb->f98", "sjd->adxb->f98")
DECLS = {
 "d0": D,
 "d_len": "    s32 len;\n    ADXB adxb;\n    s32 i;\n    s32 n;\n    s32 m;\n\n    /* Silence",
 "d_len2": "    ADXB adxb;\n    s32 len;\n    s32 i;\n    s32 n;\n    s32 m;\n\n    /* Silence",
}
REPL = {}
for dk, dv in DECLS.items():
    for ms in ["", "s"]:
        base = [(D, dv)] + LO + ([(MS, "extern void *memset(void *dst, int val, s32 n);\n")] if ms else [])
        REPL[dk + ms] = base
        REPL[dk + ms + "_na"] = base + [(ST, NOADXB)]
