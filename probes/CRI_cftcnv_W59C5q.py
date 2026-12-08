"""cftcnv wave 59 (C5): fn_8040977C, GC/2.7 takes every register an asm statement names out of the
allocator's set (K=16 here); retail colours variables into r3, r5, r6 and r0, so its GQR blocks
name variables, not registers."""
SCORE = ["fn_8040977C"]
A1 = """    asm {
        mfspr r0, GQR4
        li r6, 4
        lwz r5, c
        oris r6, r6, 4
        stw r0, 0(r5)
        mtspr GQR4, r6
    }
"""
A2 = """    asm {
        lwz r3, c
        lwz r0, 0(r3)
        mtspr GQR4, r0
    }
}
"""
D = "    register Float32 alpha;\n"
A1V = """    asm {
        mfspr g, GQR4
        li q, 4
        lwz cp, c
        oris q, q, 4
        stw g, 0(cp)
        mtspr GQR4, q
    }
"""
A2V = """    asm {
        lwz cp, c
        lwz g, 0(cp)
        mtspr GQR4, g
    }
}
"""
A2V2 = """    asm {
        lwz cp2, c
        lwz g2, 0(cp2)
        mtspr GQR4, g2
    }
}
"""
REPL = {"base": []}
REPL["v1"] = [(A1, A1V), (A2, A2V), (D, D + "    register Uint32 g, q;\n    register Uint32 *cp;\n")]
REPL["v2"] = [(A1, A1V), (A2, A2V2), (D, D + "    register Uint32 g, q;\n    register Uint32 *cp;\n    register Uint32 g2;\n    register Uint32 *cp2;\n")]
REPL["v1_top"] = [(A1, A1V), (A2, A2V), ("    register Uint32 *out0;\n    register Uint32 *out1;\n    register Uint32 *ys;\n    register Uint16 *pu0;\n    register Uint16 *pv0;\n    register Uint16 *pu1;", "    register Uint32 g, q;\n    register Uint32 *cp;\n    register Uint32 *out0;\n    register Uint32 *out1;\n    register Uint32 *ys;\n    register Uint16 *pu0;\n    register Uint16 *pv0;\n    register Uint16 *pu1;")]
REPL["v1_cpg"] = [(A1, A1V.replace("        lwz cp, c\n", "").replace("0(cp)", "0(c)")), (A2, A2V.replace("        lwz cp, c\n", "").replace("0(cp)", "0(c)")), (D, D + "    register Uint32 g, q;\n")]
