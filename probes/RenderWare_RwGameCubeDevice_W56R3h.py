"""Wave 56 (R3): fn_80493C84: arms that are not leaves when the conditional is lowered but that code generation folds to one li 2 (W56R3g lo64 = 0 rows)."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
ARMS = {
    "lo64": "(s32)((u64)(u32)format << 32) + 2",
    "s64sh": "(s32)((s64)format << 32) + 2",
    "s64or": "(s32)(((s64)format << 32) | 2)",
    "u64c2": "(s32)((u64)2 << 32 >> 32)",
    "s64two": "(s32)(s64)2",
    "lo64z": "(s32)((u64)format << 32) + 2",
    "u64v": "(s32)(((u64)(u32)format << 32) >> 32 << 32) + 2",
    "s64m": "(s32)((s64)format * 0x100000000LL) + 2",
}
REPL = {k: [(T, "        used = (lbl_805F164C->gx.aa != 0) ? " + a + " : format;\n")] for k, a in ARMS.items()}
