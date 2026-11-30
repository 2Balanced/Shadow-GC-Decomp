"""Wave 43: fn_804210E4 with '#pragma opt_pointer_analysis on' and the count-down loop in the
inlined swap (W43b best, 8 rows): the byte temporaries declared hi, lo and loaded lo first (the
registers follow the declarations, the loads the assignments), and the forms of the outer loop
(retail puts the loop's preheader, which takes r1+10, after the loop)."""
NL = chr(10)
HOLD = """    for (int i = 0; i < count; i++) {
        int lo = src[0];
        int hi = src[1];
        src += 2;
        dst[0] = hi;
        dst[1] = lo;
        dst += 2;
    }
}

/* Sets whether"""
T = NL + "}" + NL + NL + "/* Sets whether"
F = "    for (; count > 0; count--) {" + NL
B10 = """        u8 hi = src[1];
        u8 lo = src[0];
        src += 2;
        *dst++ = hi;
        *dst++ = lo;
    }"""
BHL = """        u8 hi;
        u8 lo;
        lo = src[0];
        hi = src[1];
        src += 2;
        *dst++ = hi;
        *dst++ = lo;
    }"""
BHL2 = """        u8 hi;
        u8 lo;
        lo = src[0];
        hi = src[1];
        src += 2;
        dst[0] = hi;
        dst[1] = lo;
        dst += 2;
    }"""
BHL3 = """        int hi;
        int lo;
        lo = src[0];
        hi = src[1];
        src += 2;
        dst[0] = hi;
        dst[1] = lo;
        dst += 2;
    }"""
OLD = """        u8 *p0 = (u8 *)&half[0];
        SwapBytes16(p0, p0, 1);
        u8 *p1 = (u8 *)&half[1];
        SwapBytes16(p1, p1, 1);
"""
C1 = "        SwapBytes16((u8 *)&half[0], (u8 *)&half[0], 1);" + NL + "        SwapBytes16((u8 *)&half[1], (u8 *)&half[1], 1);" + NL
SIG = "void fn_804210E4(u16 *dst, const u16 *src, int count) {" + NL
NXT = NL + "UnkMotionNameList_80420C74 *fn_804210AC(void) {"
PRAG = [(SIG, "#pragma opt_pointer_analysis on" + NL + SIG),
        (NXT, NL + "#pragma opt_pointer_analysis reset" + NXT)]
OUTER = "    for (int i = 0; i < count; i++) {" + NL + "        u16 half[2];" + NL
LOOPS = {
    "for": OUTER,
    "dec": "    for (; count > 0; count--) {" + NL + "        u16 half[2];" + NL,
    "while": "    while (count-- > 0) {" + NL + "        u16 half[2];" + NL,
    "rev": "    for (int i = count; i > 0; i--) {" + NL + "        u16 half[2];" + NL,
}
REPL = {}
for bn, b in (("b10", B10), ("bhl", BHL), ("bhl2", BHL2), ("bhl3", BHL3)):
    for ln, lp in LOOPS.items():
        pairs = [(HOLD, F + b + T), (OLD, C1)] + PRAG
        if lp != OUTER:
            pairs.append((OUTER, lp))
        REPL[bn + "_" + ln] = pairs
SCORE = ["fn_804210E4"]

FNBODY = """    for (int i = 0; i < count; i++) {
        u16 half[2];
        half[0] = src[0];
        half[1] = src[1];
        u8 *p0 = (u8 *)&half[0];
        SwapBytes16(p0, p0, 1);
        u8 *p1 = (u8 *)&half[1];
        SwapBytes16(p1, p1, 1);
"""
V1 = """    u16 half[2];
    u8 *p1 = (u8 *)&half[1];
    for (int i = 0; i < count; i++) {
        half[0] = src[0];
        half[1] = src[1];
        SwapBytes16((u8 *)&half[0], (u8 *)&half[0], 1);
        SwapBytes16(p1, p1, 1);
"""
V2 = """    u16 half[2];
    for (int i = 0; i < count; i++) {
        half[0] = src[0];
        half[1] = src[1];
        SwapBytes16((u8 *)&half[0], (u8 *)&half[0], 1);
        SwapBytes16((u8 *)&half[1], (u8 *)&half[1], 1);
"""
V3 = """    u16 half[2];
    u8 *p0 = (u8 *)&half[0];
    u8 *p1 = (u8 *)&half[1];
    for (int i = 0; i < count; i++) {
        half[0] = src[0];
        half[1] = src[1];
        SwapBytes16(p0, p0, 1);
        SwapBytes16(p1, p1, 1);
"""
NULLCHK = """    if (src == 0 || dst == 0) {
        return;
    }
    for (int i = 0; i < count; i++) {
        u16 half[2];"""
for vn, vv in (("v1", V1), ("v2", V2), ("v3", V3)):
    REPL["bhl3_" + vn] = [(HOLD, F + BHL3 + T), (FNBODY, vv)] + PRAG
REPL["bhl3_nest"] = [(HOLD, F + BHL3 + T), (OLD, C1), (NULLCHK, "    if (src != 0 && dst != 0) {\n    for (int i = 0; i < count; i++) {\n        u16 half[2];"), ("        src += 2;\n        dst += 2;\n    }\n}\n", "        src += 2;\n        dst += 2;\n    }\n    }\n}\n")] + PRAG

def PR2(*ps):
    pre = "".join("#pragma %s" % p + NL for p in ps)
    post = "".join("#pragma %s reset" % p.split()[0] + NL for p in ps)
    return [(SIG, "#pragma opt_pointer_analysis on" + NL + pre + SIG),
            (NXT, NL + post + "#pragma opt_pointer_analysis reset" + NXT)]
BEST = [(HOLD, F + BHL3 + T), (OLD, C1)]
for nm, ps in (("li", ("opt_loop_invariants off",)), ("lt", ("opt_lifetimes off",)), ("pr", ("opt_propagation off",)),
               ("cs", ("opt_common_subs off",)), ("sr", ("opt_strength_reduction off",)), ("dc", ("opt_dead_code off",)),
               ("pk", ("opt_pointer_analysis_mode kildall",)), ("pm", ("opt_pointer_analysis_mode multithread",)),
               ("ur", ("opt_unroll_loops off",)), ("sched", ("scheduling off",))):
    REPL["best_" + nm] = BEST + PR2(*ps)

OUTER_FULL = """    for (int i = 0; i < count; i++) {
        u16 half[2];
        half[0] = src[0];
        half[1] = src[1];
        SwapBytes16((u8 *)&half[0], (u8 *)&half[0], 1);
        SwapBytes16((u8 *)&half[1], (u8 *)&half[1], 1);
        dst[0] = half[1];
        dst[1] = half[0];
        src += 2;
        dst += 2;
    }
"""
INNER = """        u16 half[2];
        half[0] = src[0];
        half[1] = src[1];
        SwapBytes16((u8 *)&half[0], (u8 *)&half[0], 1);
        SwapBytes16((u8 *)&half[1], (u8 *)&half[1], 1);
        dst[0] = half[1];
        dst[1] = half[0];
        src += 2;
        dst += 2;
"""
FORMS = {
    "guarddo": "    if (count > 0) {\n        do {\n" + INNER + "        } while (--count > 0);\n    }\n",
    "guarddo2": "    if (count > 0) {\n        int i = 0;\n        do {\n" + INNER + "            i++;\n        } while (i < count);\n    }\n",
    "brk": "    for (int i = 0;; i++) {\n        if (i >= count) {\n            break;\n        }\n" + INNER + "    }\n",
    "wtrue": "    int i = 0;\n    while (true) {\n        if (i >= count) {\n            break;\n        }\n" + INNER + "        i++;\n    }\n",
    "goto": "    int i = 0;\nloop:\n    if (i < count) {\n" + INNER + "        i++;\n        goto loop;\n    }\n",
}
for nm, body in FORMS.items():
    REPL["form_" + nm] = [(HOLD, F + BHL3 + T), (OLD, C1)] + PRAG + [("__OUTER__", "")]
    REPL["form_" + nm] = [(HOLD, F + BHL3 + T), (OLD, C1), ("PLACEHOLDER", "")][:2] + PRAG
    REPL["form_" + nm].append((OUTER_FULL, body))
