"""Wave 51 (R1): fn_8044F4D0: keep the stream index 1 out of constant propagation (retail
indexes table[index * 2 + 1] with index in r28 = 1)."""
SCORE = ["fn_8044F4D0"]
A = "    { u32 index = 1;\n    if ((object[2] & 0x10) != 0) {\n"
V = {
 "inc": "    { u32 index = 0;\n    index++;\n    if ((object[2] & 0x10) != 0) {\n",
 "s32": "    { s32 index = 1;\n    if ((object[2] & 0x10) != 0) {\n",
 "vol": "    { u32 index = 1;\n    if ((object[2] & 0x10) != 0) {\n",
}
REPL = {k: [(A, v)] for k, v in V.items()}
REPL["ptr"] = [(A, "    { u32 index = 1;\n    if ((object[2] & 0x10) != 0) {\n"),
               ("            value = table[index * 2 + 1];\n            fn_8046FF34(skinVertexFormat, 0x19,", "            value = (table + index * 2)[1];\n            fn_8046FF34(skinVertexFormat, 0x19,"),
               ("            value = table[index * 2 + 1];\n            fn_8046FF34(skinVertexFormat, 0xA,", "            value = (table + index * 2)[1];\n            fn_8046FF34(skinVertexFormat, 0xA,")]
REPL["entry"] = [("            value = table[index * 2 + 1];\n            fn_8046FF34(skinVertexFormat, 0x19,", "            value = table[index * 2 + 1];\n            fn_8046FF34(skinVertexFormat, 0x19,")]
for k in list(REPL):
    REPL[k + "_np"] = REPL[k] + [("u32 fn_8044F4D0(u32 *object, u32 *table) {", "#pragma opt_propagation off\nu32 fn_8044F4D0(u32 *object, u32 *table) {"), ("    fn_8047046C(skinVertexFormat, index & 0xFF);\n    return (u32)skinVertexFormat;\n } }}\n", "    fn_8047046C(skinVertexFormat, index & 0xFF);\n    return (u32)skinVertexFormat;\n } }}\n#pragma opt_propagation reset\n")]
