"""Wave 54 (C3): fn_803B90A4 SSND size as a late temporary (after hi/lo fix)."""
SCORE = ["fn_803B90A4"]
SS = "                size = AIFF_RD32(p);\n                size = AIFF_SWAP32(size);\n                p += 4;\n                data = p + size;\n"
A = "u8 *fn_803B90A4("
SWI = "static inline s32 aiff_swap32(u32 x) { return AIFF_SWAP32(x); }\n"
RDI = "static inline s32 aiff_rd32s(u8 *p) { u32 v = AIFF_RD32(p); return AIFF_SWAP32(v); }\n"
RDJ = "static inline u32 aiff_rd32(u8 *p) { return AIFF_RD32(p); }\n"
REPL = {
 "s1": [(SS, "                size = AIFF_SWAP32(AIFF_RD32(p));\n                p += 4;\n                data = p + size;\n")],
 "s2": [(SS, "                size = AIFF_RD32(p);\n                p += 4;\n                data = p + AIFF_SWAP32(size);\n")],
 "s3": [(SS, "                p += 4;\n                data = p + AIFF_SWAP32(AIFF_RD32(p - 4));\n")],
 "s4": [(A, RDI + A), (SS, "                size = aiff_rd32s(p);\n                p += 4;\n                data = p + size;\n")],
 "s5": [(A, RDI + A), (SS, "                p += 4;\n                data = p + aiff_rd32s(p - 4);\n")],
 "s6": [(A, RDJ + A), (SS, "                size = aiff_rd32(p);\n                size = AIFF_SWAP32(size);\n                p += 4;\n                data = p + size;\n")],
 "s7": [(A, SWI + A), (SS, "                size = AIFF_RD32(p);\n                size = aiff_swap32(size);\n                p += 4;\n                data = p + size;\n")],
 "s8": [(SS, "                type = AIFF_RD32(p);\n                size = AIFF_SWAP32(type);\n                p += 4;\n                data = p + size;\n")],
 "s9": [(SS, "                tag = AIFF_RD32(p);\n                size = AIFF_SWAP32(tag);\n                p += 4;\n                data = p + size;\n")],
 "s10": [(SS, "                tag = AIFF_RD32(p);\n                tag = AIFF_SWAP32(tag);\n                p += 4;\n                data = p + tag;\n")],
 "s11": [(SS, "                data = p + 4;\n                data += AIFF_SWAP32(AIFF_RD32(p));\n                p += 4;\n")],
 "s12": [(SS, "                size = AIFF_RD32(p);\n                p += 4;\n                size = AIFF_SWAP32(size);\n                data = p + size;\n")],
 "s13": [(SS, "                size = AIFF_RD32(p);\n                size = AIFF_SWAP32(size);\n                data = p + 4 + size;\n                p += 4;\n")],
}
END = "    return data;\n}\n#pragma opt_propagation reset\n"
for prag in ["opt_common_subs off", "opt_loop_invariants off", "opt_dead_assignments off", "opt_lifetimes off", "opt_strength_reduction off", "opt_pointer_analysis on", "opt_dead_code off"]:
    nm = prag.split()[0]
    for sk in ["", "s3", "s2", "s1"]:
        REPL["k_%s_%s" % (nm, sk)] = (REPL[sk] if sk else []) + [(A, "#pragma %s\n" % prag + A), (END, END + "#pragma %s reset\n" % nm)]
