"""Wave 51 (M7): InitTextCast final loop, after novt (W51c): reuse of function-level counters for q/k."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
FL = "    for (s32 q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n"
E = "[q * 4 + k]"
REPL = {
    "base": [],
    "q_i": [(FL, "    for (i = 0; i < n; i++) {\n        for (s32 k = 0; k < 4; k++) {\n"), ] + [(E, "[i * 4 + k]")] * 8,
    "k_i": [(FL, "    for (s32 q = 0; q < n; q++) {\n        for (i = 0; i < 4; i++) {\n"), ] + [(E, "[q * 4 + i]")] * 8,
    "q_nv": [(FL, "    for (nv = 0; nv < n; nv++) {\n        for (s32 k = 0; k < 4; k++) {\n"), ] + [(E, "[nv * 4 + k]")] * 8,
    "q_top": [("    s32 i;\n", "    s32 i;\n    s32 q;\n"), (FL, "    for (q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n")],
    "q_before_k_fn": [(FL, "    s32 q;\n    s32 k;\n    for (q = 0; q < n; q++) {\n        for (k = 0; k < 4; k++) {\n")],
    "k_before_q_fn": [(FL, "    s32 k;\n    s32 q;\n    for (q = 0; q < n; q++) {\n        for (k = 0; k < 4; k++) {\n")],
}
