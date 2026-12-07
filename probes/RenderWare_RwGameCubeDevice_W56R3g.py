"""Wave 56 (R3): fn_80493C84: arms the IR optimizer leaves complex (so `format` is the hoisted arm) that code generation may emit as one li 2."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
ARMS = {
    "hi64": "(s32)((u64)(u32)format >> 32) + 2",
    "hi64b": "(s32)(((u64)(u32)format >> 32) + 2)",
    "lo64": "(s32)((u64)(u32)format << 32) + 2",
    "lo64b": "(s32)(((u64)(u32)format << 32) + 2)",
    "sh2": "(s32)(((u32)format >> 31) >> 1) + 2",
    "uge": "((u32)format >= 0) + 1",
    "ult": "((u32)format < 0) + 2",
    "hi64c": "(s32)(((s64)2 + (u64)(u32)format) >> 32) + 2",
    "or2": "format | 2",
}
REPL = {k: [(T, "        used = (lbl_805F164C->gx.aa != 0) ? " + a + " : format;\n")] for k, a in ARMS.items()}
