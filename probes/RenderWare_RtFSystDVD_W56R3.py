"""Wave 56 (R3): fn_8047AC10: the dead adde's register (colsim: the 64-bit sum's low part or its 0 created after the -32)."""
SCORE = ["fn_8047AC10"]
T = "            s32 end = (file->length + 31) & ~31;\n"
V = {
    "swap": "            s32 end = ~31 & (file->length + 31);\n",
    "swap_c": "            s32 end = ~31 & (31 + file->length);\n",
    "c_add": "            s32 end = (31 + file->length) & ~31;\n",
    "m32": "            s32 end = (file->length + 31) & -32;\n",
    "swap_m32": "            s32 end = -32 & (file->length + 31);\n",
    "ll": "            s32 end = (file->length + 31) & ~31LL;\n",
    "swap_ll": "            s32 end = ~31LL & (file->length + 31);\n",
}
REPL = {k: [(T, v)] for k, v in V.items()}
