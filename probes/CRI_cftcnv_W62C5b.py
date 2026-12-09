"""cftcnv wave 62 (C5), round b: fn_8040977C on W62C5a's sh_mid_s (36 rows).  The GQR word through
c kept in MEMORY (a volatile local): the GQR save is then one asm statement in retail's exact
order (mfspr g; li q, 4; lwz t, c; oris; stw g, 0(t); mtspr: build/t/b3.c z2), and every access to
c in round 0 uses r1, which then interferes with every value (alloctrace: r1 is a neighbour of all
live nodes once the IR references it), the one more unit of pressure that spills cpw * 4 too
(build/t/sim0.py --k28: K - 1 gives retail's six spills)."""
import os
_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W62C5a.py")
_ns = {"__file__": _h}
exec(open(_h, encoding="utf-8").read(), _ns)
F, MS, tx = _ns["F"], _ns["MS"], _ns["tx"]
SCORE = ["fn_8040977C"]
SAVE_OLD = """    alpha = 255.0f;
    asm {
        mfspr g, GQR4
    }
    lbl_805DEFA0 = g;
    asm {
        li q, 4
        oris q, q, 4
        mtspr GQR4, q
    }
"""
SAVE_NEW = """    c = &lbl_805DEFA0;
    alpha = 255.0f;
    asm {
        mfspr g, GQR4
        li q, 4
        lwz t, c
        oris q, q, 4
        stw g, 0(t)
        mtspr GQR4, q
    }
"""
DQ = "    register Uint32 q;\n"
LOC = "    Uint32 *p;\n"
V = tx(MS, [(SAVE_OLD, SAVE_NEW), (DQ, DQ + "    register Uint32 *t;\n"), (LOC, LOC + "    Uint32 *volatile c;\n"),
            ("    g2 = lbl_805DEFA0;\n", "    g2 = *c;\n")])
REPL = {"base": [], "ms": [(F, MS)], "v1": [(F, V)]}
TROW = """        crr = lbl_805DEFA4;
        crg = lbl_805DF3A4;
        cbb = lbl_805DF7A4;
        cbg = lbl_805DFBA4;
        ytab = lbl_805DFFC0;
"""
TC = """        crr = tb + 1;
        crg = tb + 0x101;
        cbb = tb + 0x201;
        cbg = tb + 0x301;
        ytab = tb + 0x408;
"""
LOOP = "    for (; y < bh; y++) {\n"
V2 = tx(V, [(TROW, TC), (LOC, LOC + "    Float32 *tb;\n"), (LOOP, "    tb = (Float32 *)c;\n" + LOOP)])
REPL["v2_row"] = [(F, V2)]
V3 = tx(V, [(TROW, ""), (LOC, LOC + "    Float32 *tb;\n"), (LOOP, "    tb = (Float32 *)c;\n" + TC.replace("        ", "    ") + LOOP)])
REPL["v3_pro"] = [(F, V3)]
# v4: v1 with c an ordinary local (not volatile): `lwz t, c` on a register local is a move
# (build/t/b3.c z4: t coalesces with c and c gets a stack home), v5: the same with c a register
# variable.
V4 = V.replace("    Uint32 *volatile c;\n", "    Uint32 *c;\n")
REPL["v4_c"] = [(F, V4)]
V5 = V.replace("    Uint32 *volatile c;\n", "    register Uint32 *c;\n")
REPL["v5_regc"] = [(F, V5)]
# Results (rows of fn_8040977C, pprobe): ms 36 (= W62C5a sh_mid_s), v1 68, v2_row 67, v3_pro 74,
# v4_c 42, v5_regc 42.  The one-statement save gives retail's mfspr, li, lwz, oris, stw, mtspr
# order (v1: c volatile, in memory) but c becomes a local in the first frame slot (8, retail's bh
# slot) and the pool base a separate node: round 0 then has r1 as a neighbour of 53 nodes (the
# reloads of c in the loop nest) and still spills five.  v4/v5: `lwz t, c` on a register local is a
# move (t coalesces with c) and c still gets a home slot at 8; no reload, the save lines up but the
# frame does not.
