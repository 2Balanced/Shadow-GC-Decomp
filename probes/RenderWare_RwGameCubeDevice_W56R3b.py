"""Wave 56 (R3): fn_80493C84: a constant arm the front end cannot see as constant (the back end folds it)."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
ARMS = {
    "and0": "2 + (format & 0)",
    "mul0": "2 + format * 0",
    "or0": "(format & 0) | 2",
    "xor": "(format ^ format) + 2",
    "sub": "2 + (format - format)",
    "shr": "2 + ((RwUInt32)format >> 32)",
    "eq": "(format == format) + 1",
    "neg": "-(-2)",
    "cast": "(RwInt32)(RwUInt8)0x102",
}
REPL = {}
for k, a in ARMS.items():
    REPL[k] = [(T, "        used = (lbl_805F164C->gx.aa != 0) ? " + a + " : format;\n")]
    REPL[k + "_n"] = [(T, "        used = (lbl_805F164C->gx.aa == 0) ? format : " + a + ";\n")]
