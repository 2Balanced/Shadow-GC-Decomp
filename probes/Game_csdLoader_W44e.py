"""Wave 44: LoadFile's last 8 rows (scheduling): the file id's load after the six parameter copies,
and the swapped branch's pointer after the size's load."""
SCORE = ["LoadFile__Q24Chao3CSDFPPvPUlPPvPUlPCvUl"]
N = "        u32 n = ((const u32 *)data)[1];\n        const u8 *p = (const u8 *)data + 8;\n        SwapEndian(&n, 4);\n"
C1 = "    if (*(const u32 *)data == 'CPAF') {\n"
C2 = "    } else if (*(const u32 *)data == 'FAPC') {\n"
T = "    u32 texturesLen;\n"
REPL = {
    "base": [],
    "p_first": [(N, "        const u8 *p = (const u8 *)data + 8;\n        u32 n = ((const u32 *)data)[1];\n        SwapEndian(&n, 4);\n")],
    "p_after_swap": [(N, "        u32 n = ((const u32 *)data)[1];\n        SwapEndian(&n, 4);\n        const u8 *p = (const u8 *)data + 8;\n")],
    "n_p_split": [(N, "        u32 n;\n        const u8 *p;\n        n = ((const u32 *)data)[1];\n        p = (const u8 *)data + 8;\n        SwapEndian(&n, 4);\n")],
    "id_local": [(T, T + "    u32 id = *(const u32 *)data;\n"), (C1, "    if (id == 'CPAF') {\n"), (C2, "    } else if (id == 'FAPC') {\n")],
    "id_local2": [(T, T + "    u32 id;\n    id = *(const u32 *)data;\n"), (C1, "    if (id == 'CPAF') {\n"), (C2, "    } else if (id == 'FAPC') {\n")],
    "head": [(T, T + "    const u32 *head = (const u32 *)data;\n"), (C1, "    if (head[0] == 'CPAF') {\n"), (C2, "    } else if (head[0] == 'FAPC') {\n")],
    "switch": [(C1, "    switch (*(const u32 *)data) {\n    case 'CPAF': {\n"), (C2, "        break;\n    }\n    case 'FAPC': {\n")],
}
H = "#pragma dont_inline on\nvoid LoadFile(void **project, u32 *projectSize, void **textures, u32 *texturesSize, const void *data, u32 size) {\n"
E1 = "        memcpy(*project, data, size);\n    }\n}\n#pragma dont_inline reset\n"
def pr(p, v="off"):
    return [(H, "#pragma %s %s\n" % (p, v) + H), (E1, E1 + "#pragma %s reset\n" % p)]
for p in ["scheduling", "peephole", "opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants"]:
    REPL["p_" + p] = pr(p)
REPL["sig_const"] = [(H, H.replace("const void *data", "const u32 *data"))]
REPL["cmp_u8"] = [(C1, "    if (((const u8 *)data)[0] == 'C' && *(const u32 *)data == 'CPAF') {\n")]
REPL["id_volatile"] = [(T, T + "    volatile u32 id = *(const u32 *)data;\n"), (C1, "    if (id == 'CPAF') {\n"), (C2, "    } else if (id == 'FAPC') {\n")]
REPL["memcmp4"] = [(C1, "    if (*(const s32 *)data == 'CPAF') {\n"), (C2, "    } else if (*(const s32 *)data == 'FAPC') {\n")]
REPL["size_first"] = [(T, T + "    u32 len = size;\n"), ("fn_80360564(size, \"csdLoader.cpp\", 0x200);\n        *projectSize = size;", "fn_80360564(len, \"csdLoader.cpp\", 0x200);\n        *projectSize = len;"), ("memcpy(*project, data, size);", "memcpy(*project, data, len);")]
