"""Wave 54 (C3): fn_803B67C0, memset's length copy and the loop counters."""
SCORE = ["fn_803B67C0"]
MS = "extern void *memset(void *dst, int val, u32 n);\n"
MC = "                memset(ck.data, 0, len);\n"
A = "void fn_803B67C0(AdxsjdObj *sjd) {\n"
E = "            sjd->fa4 -= m;\n        }\n        fn_803BC1F8();\n    }\n}\n"
LO = [(A, "#pragma opt_lifetimes off\n" + A), (E, E + "#pragma opt_lifetimes reset\n")]
REPL = {
 "s32": [(MS, "extern void *memset(void *dst, int val, s32 n);\n")],
 "int": [(MS, "extern void *memset(void *dst, int val, int n);\n")],
 "ul": [(MS, "extern void *memset(void *dst, int val, unsigned long n);\n")],
 "cast": [(MC, "                memset(ck.data, 0, (u32)len);\n")],
 "ulen": [("    s32 len;\n\n    /* Silence", "    u32 len;\n\n    /* Silence")],
}
for k in list(REPL):
    REPL[k + "_lo"] = REPL[k] + LO
REPL["lo"] = LO
