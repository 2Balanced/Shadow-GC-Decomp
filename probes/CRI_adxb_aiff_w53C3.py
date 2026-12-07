"""Wave 53 (C3): fn_803B90A4, variable webs (separate raw/swapped size, header vs loop names,
opt_lifetimes off)."""
import itertools
SCORE = ["fn_803B90A4"]
A = "u8 *fn_803B90A4(u8 *hdr, s32 *sfreq, s32 *nch, s32 *nbits, s32 *nsmpl) {\n"
DECL = "    u16 mant;\n"
H1 = "    size = AIFF_RD32(hdr + 4);\n    size = AIFF_SWAP32(size);\n"
L1 = "        size = AIFF_RD32(p + 4);\n        size = AIFF_SWAP32(size);\n"
HT = "    tag = AIFF_RD32(hdr);\n"
HTC = "    if (tag != 0x4D524F46) {\n"
OPTS = {
 "rawh": [(DECL, DECL + "    u32 raw;\n"), (H1, "    raw = AIFF_RD32(hdr + 4);\n    size = AIFF_SWAP32(raw);\n")],
 "rawl": [(DECL, DECL + "    u32 raw2;\n"), (L1, "        raw2 = AIFF_RD32(p + 4);\n        size = AIFF_SWAP32(raw2);\n")],
 "htag": [(DECL, DECL + "    u32 form;\n"), (HT, "    form = AIFF_RD32(hdr);\n"), (HTC, "    if (form != 0x4D524F46) {\n")],
 "lo": [(A, "#pragma opt_lifetimes off\n" + A), ("    return data;\n}\n", "    return data;\n}\n#pragma opt_lifetimes reset\n")],
}
REPL = {}
keys = list(OPTS)
for k in range(1, len(keys) + 1):
    for c in itertools.combinations(keys, k):
        r = []
        for x in c:
            r += OPTS[x]
        REPL["_".join(c)] = r
R32 = "#define AIFF_RD32(p) ((p)[0] | ((p)[1] << 8) | ((p)[2] << 16) | ((p)[3] << 24))"
R32S = {
 "a": R32,
 "b": "#define AIFF_RD32(p) (((p)[3] << 24) | ((p)[2] << 16) | ((p)[1] << 8) | (p)[0])",
 "c": "#define AIFF_RD32(p) (((p)[0] | ((p)[1] << 8)) | (((p)[2] << 16) | ((p)[3] << 24)))",
 "g": "#define AIFF_RD32(p) ((((p)[1] << 8) | (p)[0]) | ((p)[2] << 16) | ((p)[3] << 24))",
 "h": "#define AIFF_RD32(p) (((p)[1] << 8) | (p)[0] | ((p)[2] << 16) | ((p)[3] << 24))",
}
POF = [(A, "#pragma opt_propagation off\n" + A), ("    return data;\n}\n", "    return data;\n}\n#pragma opt_propagation reset\n")]
for k, v in R32S.items():
    REPL["po_" + k] = [(R32, v)] + POF
    REPL["po_rawl_lo_" + k] = [(R32, v)] + POF + OPTS["rawl"] + OPTS["lo"]
RB = "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (p)[0])"
RBV = {
 "r0": RB,
 "r1": "#define AIFF_RD16B(p) ((p)[0] | ((u16)(p)[1] << 8))",
 "ra": "#define AIFF_RD16B(p) (((u32)(u16)(p)[1] << 8) | (p)[0])",
 "rb": "#define AIFF_RD16B(p) ((u16)(((p)[1] << 8) | (p)[0]))",
 "rc": "#define AIFF_RD16B(p) (((s16)(p)[1] << 8) | (p)[0])",
 "rd": "#define AIFF_RD16B(p) (((p)[1] << 8) + (p)[0])",
 "rf": "#define AIFF_RD16B(p) (((u16)((p)[1] << 8)) | (p)[0])",
 "rk": "#define AIFF_RD16B(p) (((int)(p)[1] << 8) | (int)(p)[0])",
 "rl": "#define AIFF_RD16B(p) ((((p)[1] & 0xFFFF) << 8) | (p)[0])",
 "rm": "#define AIFF_RD16B(p) (((p)[1] << 8) | (p)[0])",
}
ENDO = "    end = p + (size - 4);\n"
ENDV = {
 "x0": ENDO,
 "x1": "    size -= 4;\n    end = p + size;\n",
 "x2": "    end = p + size - 4;\n",
 "x3": "    end = (size - 4) + p;\n",
 "x4": "    end = p;\n    end += size - 4;\n",
}
for (rk, rv), (xk, xv) in itertools.product(RBV.items(), ENDV.items()):
    REPL["q_" + rk + xk] = [(RB, rv), (ENDO, xv)] + POF
FV = {
 "f1": "static inline u16 AIFF_RD16B(u8 *p) { u16 hi = p[1]; return (hi << 8) | p[0]; }",
 "f2": "static inline u16 AIFF_RD16B(u8 *p) { return (p[1] << 8) | p[0]; }",
 "f3": "static inline u16 AIFF_RD16B(u8 *p) { u16 v = p[1]; v <<= 8; v |= p[0]; return v; }",
 "f4": "static inline s32 AIFF_RD16B(u8 *p) { u16 v = p[1]; return (v << 8) | p[0]; }",
 "f5": "static inline u16 aiff_hl(u16 hi, u16 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f6": "static inline u16 aiff_hl(u16 hi, u8 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f7": "static inline s32 aiff_hl(u16 hi, u8 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f8": "static inline s32 aiff_hl(s32 hi, s32 lo) { return ((hi << 8) & 0xFFFF00) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f9": "#define AIFF_RD16B(p) ((((p)[1] << 8) & 0xFFFF00) | (p)[0])",
 "f10": "static inline u16 aiff_hl(u16 hi, u8 lo) { u16 v = hi << 8; return v | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f11": "static inline s32 aiff_hl(s32 hi, s32 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f12": "static inline s32 aiff_hl(u16 hi, u16 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f13": "static inline u16 aiff_hl(s16 hi, u8 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f14": "static inline s32 aiff_hl(u8 lo, u16 hi) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[0], (p)[1])",
}
X2 = (ENDO, ENDV["x2"])
for k, v in FV.items():
    REPL["w_" + k] = [(RB, v), X2] + POF
GV = {
 "g1": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (u16)(p)[0])",
 "g2": "#define AIFF_RD16B(p) ((u16)((u16)(p)[1] << 8) | (p)[0])",
 "g3": "#define AIFF_RD16B(p) ((((u16)(p)[1] << 8) & 0xFFFF) | (p)[0])",
 "g4": "#define AIFF_RD16B(p) ((((u32)(p)[1] << 8) & 0xFFFF00) | (p)[0])",
 "g5": "#define AIFF_RD16B(p) (((u16)(p)[1] * 256) | (p)[0])",
 "g6": "#define AIFF_RD16B(p) ((p)[0] + ((u16)(p)[1] << 8))",
 "g7": "static inline s32 AIFF_RD16B(u8 *p) { s32 v = (u16)p[1]; v <<= 8; return v | p[0]; }",
 "g8": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) + (p)[0])",
 "g9": "#define AIFF_RD16B(p) ((u16)(((u16)(p)[1] << 8) | (p)[0]))",
 "g10": "#define AIFF_RD16B(p) ((s32)((u16)(p)[1] << 8) | (s32)(p)[0])",
 "g11": "#define AIFF_RD16B(p) (((u16)*((p) + 1) << 8) | *(p))",
 "g12": "#define AIFF_RD16B(p) ((((s32)(p)[1] << 8) & 0xFFFF00) | (p)[0])",
}
for k, v in GV.items():
    REPL["v_" + k] = [(RB, v), X2] + POF
HV = {
 "h1": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) ^ (p)[0])",
 "h3": "static inline s32 AIFF_RD16B(u8 *p) { s32 v = (u16)p[1] << 8; v |= p[0]; return v; }",
 "h4": "static inline u32 AIFF_RD16B(u8 *p) { u32 v = (u16)p[1] << 8; return v | p[0]; }",
 "h5": "static inline u16 AIFF_RD16B(u8 *p) { u16 v = (u16)p[1] << 8; return v | p[0]; }",
 "h6": "static inline s32 AIFF_RD16B(u8 *p) { s32 lo = p[0]; return ((u16)p[1] << 8) | lo; }",
 "h7": "static inline s32 AIFF_RD16B(u8 *p) { s32 hi = (u16)p[1] << 8; s32 lo = p[0]; return hi | lo; }",
 "h8": "static inline s32 AIFF_RD16B(u8 *p) { s32 lo = p[0]; s32 hi = (u16)p[1] << 8; return hi | lo; }",
 "h9": "static inline s32 AIFF_RD16B(u8 *p) { s32 hi = (u16)p[1]; hi <<= 8; return hi | p[0]; }",
}
for k, v in HV.items():
    REPL["v_" + k] = [(RB, v), X2] + POF
IV = {
 "i1": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | ((p)[0] & 0xFF))",
 "i2": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (u8)(p)[0])",
 "i3": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | ((u16)(p)[0] & 0xFF))",
 "i4": "#define AIFF_RD16B(p) ((((p)[1] << 8) & 0xFF00) | ((p)[0] & 0xFF))",
 "i5": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | ((s32)(p)[0] & 0xFF))",
 "i6": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | ((u32)(p)[0] & 0xFF))",
 "i7": "#define AIFF_RD16B(p) (((u16)((p)[1] << 8)) | ((p)[0] & 0xFF))",
 "i8": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | ((u16)(p)[0] & 0xFFu))",
}
for k, v in IV.items():
    REPL["v_" + k] = [(RB, v), X2] + POF
JV = {
 "j1": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (u8)((s8 *)(p))[0])",
 "j2": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (((s8 *)(p))[0] & 0xFF))",
 "j3": "#define AIFF_RD16B(p) (((u16)((s8 *)(p))[1] << 8) | (((s8 *)(p))[0] & 0xFF))",
 "j4": "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (u16)(u8)((s8 *)(p))[0])",
 "j5": "#define AIFF_RD16B(p) ((u16)(((s8 *)(p))[1] << 8) | (u8)((s8 *)(p))[0])",
}
for k, v in JV.items():
    REPL["v_" + k] = [(RB, v), X2] + POF
for prag in ["opt_common_subs off", "opt_loop_invariants off", "opt_dead_assignments off", "opt_lifetimes off", "opt_strength_reduction off", "peephole off", "opt_pointer_analysis on", "opt_dead_code off", "opt_unroll_loops off"]:
    nm = prag.split()[0]
    REPL["k_" + nm] = [X2] + POF + [(A, "#pragma %s\n" % prag + A), ("    return data;\n}\n#pragma opt_propagation reset\n", "    return data;\n}\n#pragma opt_propagation reset\n#pragma %s reset\n" % nm)]
G6 = (RB, GV["g6"])
SS = "                size = AIFF_RD32(p);\n                size = AIFF_SWAP32(size);\n"
SWI = "static inline s32 aiff_swap32(u32 x) { return AIFF_SWAP32(x); }\n"
RDI = "static inline s32 aiff_rd32s(u8 *p) { u32 v = AIFF_RD32(p); return AIFF_SWAP32(v); }\n"
SV = {
 "s1": [(SS, "                size = AIFF_SWAP32(AIFF_RD32(p));\n")],
 "s2": [(A, RDI + A), (SS, "                size = aiff_rd32s(p);\n")],
 "s3": [(A, SWI + A), (SS, "                size = aiff_swap32(AIFF_RD32(p));\n")],
 "s4": [(A, SWI + A), (SS, "                size = AIFF_RD32(p);\n                size = aiff_swap32(size);\n")],
}
for k, v in SV.items():
    REPL["s_" + k] = [G6, X2] + POF + v
