"""cftcnv wave 59 (C5): fn_804091B4's GQR save and restore on register variables instead of named
registers (GC/2.7 takes named registers out of the allocator's set for the whole function)."""
SCORE = ["fn_804091B4"]
A1 = """    asm {
        mfspr r0, GQR4
        li r7, 4
        lis r6, lbl_805DEFA0@ha
        oris r7, r7, 4
        stw r0, lbl_805DEFA0@l(r6)
        mtspr GQR4, r7
    }
"""
A1V = """    asm {
        mfspr g, GQR4
        li q, 4
        lis h, lbl_805DEFA0@ha
        oris q, q, 4
        stw g, lbl_805DEFA0@l(h)
        mtspr GQR4, q
    }
"""
A2 = """    asm {
        lis r3, lbl_805DEFA0@ha
        lwz r0, lbl_805DEFA0@l(r3)
        mtspr GQR4, r0
    }
}
"""
A2V = """    asm {
        lis h2, lbl_805DEFA0@ha
        lwz g2, lbl_805DEFA0@l(h2)
        mtspr GQR4, g2
    }
}
"""
D = "    register Sint32 zero;\n    Sint32 bw, bh, y, x, skip;\n"
REPL = {"base": []}
REPL["both_end"] = [(A1, A1V), (A2, A2V), (D, "    register Sint32 zero;\n    register Uint32 g, q, g2;\n    register Uint32 *h, *h2;\n    Sint32 bw, bh, y, x, skip;\n")]
REPL["both_top"] = [(A1, A1V), (A2, A2V), ("    register Uint32 *out0;\n    register Uint32 *out1;\n    register Uint32 *ys;\n    register Uint16 *pu0;\n    register Uint16 *pv0;\n    register Uint16 *pv1;", "    register Uint32 g, q, g2;\n    register Uint32 *h, *h2;\n    register Uint32 *out0;\n    register Uint32 *out1;\n    register Uint32 *ys;\n    register Uint16 *pu0;\n    register Uint16 *pv0;\n    register Uint16 *pv1;")]
REPL["first_end"] = [(A1, A1V), (D, "    register Sint32 zero;\n    register Uint32 g, q;\n    register Uint32 *h;\n    Sint32 bw, bh, y, x, skip;\n")]
REPL["last_end"] = [(A2, A2V), (D, "    register Sint32 zero;\n    register Uint32 g2;\n    register Uint32 *h2;\n    Sint32 bw, bh, y, x, skip;\n")]
