"""Wave 52 (R5): fn_80465CDC - which inline parameters are written (remap vs dst numbering)."""
import itertools
SCORE = ["fn_80465CDC"]
S1 = "        *index = *src;\n"
S2 = "        src++;\n        *dst = *index - below;\n        dst++;\n"
V = {
 "dj": [(S2, "        src++;\n        dst[j] = *index - below;\n")],
 "sj": [(S1, "        *index = src[j];\n"), (S2, "        *dst = *index - below;\n        dst++;\n")],
 "sjdj": [(S1, "        *index = src[j];\n"), (S2, "        dst[j] = *index - below;\n")],
 "dpp": [(S2, "        src++;\n        *dst++ = *index - below;\n")],
 "spp": [(S1, "        *index = *src++;\n"), (S2, "        *dst = *index - below;\n        dst++;\n")],
 "rw": [("    u32 j;\n    for (j = 0;", "    u32 j;\n    remap = remap;\n    for (j = 0;")],
 "rw2": [("    u32 j;\n    for (j = 0;", "    u32 j;\n    remap = (const s32 *)remap;\n    for (j = 0;")],
}
REPL = dict(V)
