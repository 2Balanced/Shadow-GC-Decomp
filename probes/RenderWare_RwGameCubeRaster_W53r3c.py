"""Wave 53 (R3): fn_8049572C 32-bit row set-up: the offset's zero as an inline function's result
(a copy the allocator deletes: the li frees it in the first scheduling pass)."""
SCORE = ["fn_8049572C"]
FN = "void fn_8049572C(u8 *dst"
A = "            offset = 0;\n"
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n"
INL = {
    "z0": "static inline RwInt32 RasterZero(void) {\n    return 0;\n}\n\n",
    "zl": "static inline RwInt32 RasterZero(void) {\n    RwInt32 z = 0;\n    return z;\n}\n\n",
}
CALL = {"z0": "            offset = RasterZero();\n", "zl": "            offset = RasterZero();\n"}
INL["id"] = "static inline RwInt32 RasterId(RwInt32 v) {\n    return v;\n}\n\n"
CALL["id"] = "            offset = RasterId(0);\n"
INL["idw"] = "static inline RwInt32 RasterId(RwInt32 v) {\n    v = v;\n    return v;\n}\n\n"
CALL["idw"] = "            offset = RasterId(0);\n"
REPL = {}
for k in INL:
    for mk, m in (("ln", RLN), ("nl", RNL)):
        REPL[k + "_" + mk] = [(FN, INL[k] + FN), (A, CALL[k]), (RLN, m)]
