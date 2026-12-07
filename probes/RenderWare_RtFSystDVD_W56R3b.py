"""Wave 56 (R3): fn_8047AC10: the rounded end with other 64-bit mask/sum types (high mask 0 or -1, unsigned sums)."""
SCORE = ["fn_8047AC10"]
T = "            s32 end = (file->length + 31) & ~31;\n"
V = {
    "u64all": "(s32)((u64)(file->length + 31) & ~31ULL)",
    "u64sum": "(s32)(((u64)file->length + 31) & ~31)",
    "m_e0": "(s32)((file->length + 31) & 0xFFFFFFE0)",
    "m_u64": "(s32)((file->length + 31) & ~(u64)31)",
    "c_s64": "(s32)((file->length + (s64)31) & ~31)",
    "u31": "(s32)((file->length + 31u) & ~31u)",
    "m_e0ll": "(s32)((file->length + 31) & 0xFFFFFFE0LL)",
    "u64m_e0": "(s32)(((u64)file->length + 31) & 0xFFFFFFE0)",
}
REPL = {k: [(T, "            s32 end = " + v + ";\n")] for k, v in V.items()}
