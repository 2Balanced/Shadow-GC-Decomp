"""Wave 55 (C3): fn_803B67C0 with the hoisted 0x80000000 as a named local under opt_propagation off."""
SCORE = ["fn_803B67C0"]
MS = "extern void *memset(void *dst, int val, u32 n);\n"
A = "void fn_803B67C0(AdxsjdObj *sjd) {\n"
E = "            sjd->fa4 -= m;\n        }\n        fn_803BC1F8();\n    }\n}\n"
D = "    ADXB adxb;\n    s32 i;\n    s32 n;\n    s32 m;\n    s32 len;\n\n    /* Silence"
L1 = "        n = sjd->fa0 * 2;\n        for (i = 0; i < sjd->nch; i++) {\n            sjd->sjo[i]->vtbl->f18(sjd->sjo[i], 0, 0x7FFFFFFF, &ck);\n"
L2 = "        n = sjd->fa4 * 2;\n        for (i = 0; i < sjd->nch; i++) {\n            sjd->sjo[i]->vtbl->f18(sjd->sjo[i], 1, 0x7FFFFFFF, &ck2);\n"
def big(v):
    return [(L1, L1.replace("        n = ", "        %s = 0x80000000;\n        n = " % v).replace("0x7FFFFFFF", v + " - 1")),
            (L2, L2.replace("        n = ", "        %s = 0x80000000;\n        n = " % v).replace("0x7FFFFFFF", v + " - 1"))]
def prag(ps):
    a = "".join("#pragma %s off\n" % p for p in ps)
    b = "".join("#pragma %s reset\n" % p for p in ps)
    return [(A, a + A), (E, E + b)]
DECLS = {
 "dm": D,
 "db0": "    s32 big;\n" + D[:-len("\n    /* Silence")] + "\n    /* Silence",
 "db1": D.replace("    s32 i;\n", "    s32 big;\n    s32 i;\n"),
 "db2": D.replace("    s32 n;\n", "    s32 big;\n    s32 n;\n"),
 "db3": D.replace("    s32 m;\n", "    s32 big;\n    s32 m;\n"),
 "db4": D.replace("    s32 len;\n", "    s32 big;\n    s32 len;\n"),
 "db5": D.replace("    s32 len;\n", "    s32 len;\n    s32 big;\n"),
}
REPL = {}
for dk, dv in DECLS.items():
    v = "m" if dk == "dm" else "big"
    for pk, ps in {"p": ["opt_propagation"], "pl": ["opt_propagation", "opt_lifetimes"]}.items():
        for ms in ["", "s"]:
            REPL[dk + pk + ms] = [(D, dv)] + prag(ps) + big(v) + ([(MS, "extern void *memset(void *dst, int val, s32 n);\n")] if ms else [])
