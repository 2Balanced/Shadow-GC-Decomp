"""Wave 45 (w1), RpHAnim fn_80445E08 / fn_8044621C: the sine weights' spelling and the arc cosine's
word temporaries as named unions (stack order)."""
SCORE = ["fn_80445E08", "fn_8044621C"]
SL = """        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta) * recip;
        alpha = HAnimSin(alpha) * recip;
"""
V = {
 "a": """        recip = HAnimSin(theta);
        recip = 1.0f / recip;
        beta = HAnimSin(beta) * recip;
        alpha = HAnimSin(alpha) * recip;
""",
 "b": """        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta);
        alpha = HAnimSin(alpha);
        beta *= recip;
        alpha *= recip;
""",
 "c": """        recip = 1.0f / HAnimSin(theta);
        beta = recip * HAnimSin(beta);
        alpha = recip * HAnimSin(alpha);
""",
 "d": """        recip = 1.0f / HAnimSin(theta);
        beta = HAnimSin(beta);
        beta *= recip;
        alpha = HAnimSin(alpha);
        alpha *= recip;
""",
}
DECL_OLD = """    s32 hx;
    s32 ix;
    float z;
"""
GX_OLD = """    {
        HAnimFloatWord u;
        u.value = x;
        hx = u.word;
    }
"""
DF_OLD = """        {
            HAnimFloatWord u;
            u.value = df;
            idf = u.word;
        }
        {
            HAnimFloatWord u;
            u.word = idf & 0xFFFFF000;
            df = u.value;
        }
"""
NU = [(DECL_OLD, "    HAnimFloatWord low;\n    HAnimFloatWord root;\n    HAnimFloatWord word;\n" + DECL_OLD),
      (GX_OLD, "    word.value = x;\n    hx = word.word;\n"),
      (DF_OLD, "        root.value = df;\n        idf = root.word;\n        low.word = idf & 0xFFFFF000;\n        df = low.value;\n")]
NU2 = [(DECL_OLD, "    HAnimFloatWord word;\n    HAnimFloatWord root;\n    HAnimFloatWord low;\n" + DECL_OLD)] + NU[1:]
SW = [(DECL_OLD, "    s32 ix;\n    s32 hx;\n    float z;\n")]
REPL = {}
for k, v in V.items():
    REPL[k] = [(SL, v), (SL, v)]
REPL["nu"] = NU
REPL["nu2"] = NU2
REPL["sw"] = SW
NUSW = [(NU[0][0], NU[0][1].replace("    s32 hx;\n    s32 ix;\n", "    s32 ix;\n    s32 hx;\n"))] + NU[1:]
REPL = {
 "b_nu_sw": [(SL, V["b"]), (SL, V["b"])] + NUSW,
 "d_nu_sw": [(SL, V["d"]), (SL, V["d"])] + NUSW,
 "b_sw": [(SL, V["b"]), (SL, V["b"])] + SW,
 "nu_sw": NUSW,
}
