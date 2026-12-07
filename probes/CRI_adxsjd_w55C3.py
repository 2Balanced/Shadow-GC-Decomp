"""Wave 55 (C3): fn_803B6C6C with the hoisted 0x80000000 as a named local (big - 1 in the loop)."""
SCORE = ["fn_803B6C6C"]
A = "void fn_803B6C6C(AdxsjdObj *sjd) {\n"
E = "    fn_803BA888(adxb, sjd->ck.data, sjd->ck.len);\n    fn_803BA870(adxb);\n}\n"
IF = "        if (sjd->f9c != 0) {\n            do {\n                sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);\n"
IFB = "        if (sjd->f9c != 0) {\n            big = 0x80000000;\n            do {\n                sji->vtbl->f18(sji, 1, big - 1, &sjd->ck);\n"
D = "    s16 hdrlen;\n    s32 n;\n    s32 len;\n    s32 k;\n"
PO = [(A, "#pragma opt_propagation off\n" + A), (E, E + "#pragma opt_propagation reset\n")]
REPL = {}
for ty in ["s32", "u32"]:
    for pos, dv in {"a": D + "    %s big;\n", "b": "    %s big;\n" + D, "c": "    s16 hdrlen;\n    s32 n;\n    s32 len;\n    %s big;\n    s32 k;\n",
                    "d": "    s16 hdrlen;\n    s32 n;\n    %s big;\n    s32 len;\n    s32 k;\n"}.items():
        for pk, pr in {"": [], "po": PO}.items():
            REPL[ty + pos + pk] = pr + [(D, dv % ty), (IF, IFB)]
REPL["base"] = []
SCORE.append("fn_803B67C0")
REPL["ms"] = [("extern void *memset(void *dst, int val, u32 n);\n", "extern void *memset(void *dst, int val, s32 n);\n")]
