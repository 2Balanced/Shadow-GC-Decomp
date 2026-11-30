"""Wave 44 (w5): fn_80499C38: the mip flag spelled as in fn_8049A518 (a conditional GX_TRUE /
GX_FALSE) in the inline set-up's two GXInitTexObj calls."""
SCORE = ["fn_80499C38", "fn_8049A518"]
A = "                       sDlAddressModes[(texture->filterAddressing >> 12) & 0xF], (format >> 15) & 1,\n                       tlut);\n        filter = texture->filterAddressing & 0xFF;"
B = "                     sDlAddressModes[(texture->filterAddressing >> 12) & 0xF], (format >> 15) & 1);\n"
T = "(format & 0x8000) ? GX_TRUE : GX_FALSE"
REPL = {
    "plain": [(B, B.replace("(format >> 15) & 1", T))],
    "ci_both": [(B, B.replace("(format >> 15) & 1", T)), (A, A.replace("(format >> 15) & 1", T)), (A, A.replace("(format >> 15) & 1", T))],
    "ci_inl": [(B, B.replace("(format >> 15) & 1", T)), (A, A.replace("(format >> 15) & 1", T))],
    "base": [],
}
