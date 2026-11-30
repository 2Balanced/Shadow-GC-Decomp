"""Wave 44: fn_8043FF5C (typed rewrite): the tempo's three bytes, the message's four parts and
the variable-length reader's locals."""
SCORE = ["fn_8043FF5C"]
REPL = {"base": []}
T = "(float)((cursor[2] << 16) + ((cursor[3] << 8) + cursor[4]))"
for n, e in (("t_v2", "(float)(((cursor[3] << 8) + cursor[4]) + (cursor[2] << 16))"),
             ("t_v3", "(float)((cursor[3] << 8) + cursor[4] + (cursor[2] << 16))"),
             ("t_v4", "(float)(cursor[4] + (cursor[3] << 8) + (cursor[2] << 16))"),
             ("t_v5", "(float)((cursor[2] << 16) + (cursor[3] << 8) + cursor[4])"),
             ("t_v6", "(float)((cursor[2] << 16) + (cursor[4] + (cursor[3] << 8)))")):
    REPL[n] = [(T, e)]
M = "#define GCAX_MESSAGE(status, a, b, flags) (((status) << 24) + (((a) << 16) + ((b) << 8) + ((flags) & 0xFF)))"
for n, e in (("m_u8", "(((status) << 24) + (((a) << 16) + ((b) << 8) + (u8)(flags)))"),
             ("m_int", "(((status) << 24) + (((a) << 16) + ((b) << 8) + (int)((flags) & 0xFF)))"),
             ("m_paren", "(((status) << 24) + ((((a) << 16) + ((b) << 8)) + ((flags) & 0xFF)))"),
             ("m_flat", "(((status) << 24) + ((a) << 16) + ((b) << 8) + ((flags) & 0xFF))"),
             ("m_u32", "(((u32)(status) << 24) + (((u32)(a) << 16) + ((u32)(b) << 8) + ((flags) & 0xFF)))")):
    REPL[n] = [(M, "#define GCAX_MESSAGE(status, a, b, flags) " + e)]
D = "    u8 *read = *cursor;\n    u8 *scan = *cursor;\n    int length;\n    int value;\n    int i;\n"
import itertools
L = ["    u8 *read = *cursor;\n", "    u8 *scan = *cursor;\n", "    int length;\n", "    int value;\n", "    int i;\n"]
for k, perm in enumerate(itertools.permutations(range(5))):
    if k == 0: continue
    REPL["d_" + "".join(map(str, perm))] = [(D, "".join(L[i] for i in perm))]
