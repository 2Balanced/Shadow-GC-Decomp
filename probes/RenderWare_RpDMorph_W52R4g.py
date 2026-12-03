"""Wave 52 (R4): fn_80444088, the count's type and the byte size's spelling at the copy and
clear calls (a conversion copy into the size_t parameter is one more neighbour for the
destination, which wave 47 found one short of retail's r31)."""
SCORE = ["fn_80444088"]
D = "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    u32 count;\n"
C = "memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));"
S = "memset(dstData->m_values, 0, count * sizeof(float));"
REPL = {"cur": []}
for t in ("s32", "int", "unsigned long", "RwInt32", "u16"):
    REPL["t_" + t.replace(" ", "_")] = [(D, D.replace("u32 count", t + " count"))]
for k, (c, s) in {"x4": ("count * 4", "count * 4"), "s32x": ("(s32)count * sizeof(float)", "(s32)count * sizeof(float)"),
                  "s32x4": ("(s32)(count * sizeof(float))", "(s32)(count * sizeof(float))"),
                  "intx": ("(int)(count * sizeof(float))", "(int)(count * sizeof(float))")}.items():
    REPL["e_" + k] = [(C, C.replace("count * sizeof(float)", c)), (S, S.replace("count * sizeof(float)", s))]
    REPL["es_" + k] = [(D, D.replace("u32 count", "s32 count")), (C, C.replace("count * sizeof(float)", c)), (S, S.replace("count * sizeof(float)", s))]
