"""Wave 52 (R3): fn_80488088: retail colours the mask stride (v42 here) before the cases' cursors
(v35/v36); locals are numbered in reverse textual order, so the stride is declared after them
(inside the row loop, after the switch; loop-invariant motion hoists the load)."""
SCORE = ["fn_80488088"]
DS = "        s32 maskStride;\n"
AS = "        maskStride = mask->stride;\n"
INC = "            maskRow += maskStride;\n            imageRow += image->stride;\n"
REPL = {
    "after": [(DS, ""), (AS, ""), (INC, "            {\n                s32 maskStride = mask->stride;\n\n                maskRow += maskStride;\n            }\n            imageRow += image->stride;\n")],
    "after2": [(DS, ""), (AS, ""), (INC, "            {\n                s32 maskStride = mask->stride;\n\n                maskRow += maskStride;\n                imageRow += image->stride;\n            }\n")],
    "direct": [(DS, ""), (AS, ""), (INC, "            maskRow += mask->stride;\n            imageRow += image->stride;\n")],
}
