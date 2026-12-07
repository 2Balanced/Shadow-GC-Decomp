"""Wave 54 (R4): fn_80444088 needs one neighbour more on dst; kept call-result copies inside
R1DMorphAtomicCreateValues (coalesced, still neighbours). Scores both callers."""
SCORE = ["fn_80444088", "fn_804443A0"]
E = "        error[1] = fn_8047DC28(0x80000013, bytes);\n"
A = "    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);\n"
B = "    u32 bytes = fn_80443A54(atomic->m_geometry) * sizeof(float);\n"
REPL = {
 "e": [(E, "        u32 code = fn_8047DC28(0x80000013, bytes);\n        error[1] = code;\n".replace("        u32 code", "        u32 code") )],
 "a": [(A, "    float *values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);\n    data->m_values = values;\n")],
 "b": [(B, "    u32 count = fn_80443A54(atomic->m_geometry);\n    u32 bytes = count * sizeof(float);\n")],
}
# 'e' needs the declaration at block start
REPL["e"] = [("        u32 error[2];\n        error[0] = 0x122;\n" + E,
              "        u32 error[2];\n        u32 code;\n        error[0] = 0x122;\n        code = fn_8047DC28(0x80000013, bytes);\n        error[1] = code;\n")]
P0 = "#pragma opt_propagation off\n"
S = "static inline R1Atomic *R1DMorphAtomicCreateValues("
for k in list(REPL):
    REPL[k + "_pp"] = REPL[k] + [(S, P0 + S), ("    memset(data->m_values, 0, bytes);\n    return atomic;\n}\n", "    memset(data->m_values, 0, bytes);\n    return atomic;\n}\n#pragma opt_propagation reset\n")]
REPL["ea"] = REPL["e"] + REPL["a"]
REPL["eb"] = REPL["e"] + REPL["b"]
REPL["none"] = [(B, B)]
