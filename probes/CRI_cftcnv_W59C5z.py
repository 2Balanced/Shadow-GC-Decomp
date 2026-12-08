"""cftcnv wave 59 (C5): fn_804091B4's GQR save and restore: an asm `lis` on a register variable is
lost (the allocator rematerialises the def and drops it: invalid code), so the address half stays a
named register or the store/load is C."""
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
A2 = """    asm {
        lis r3, lbl_805DEFA0@ha
        lwz r0, lbl_805DEFA0@l(r3)
        mtspr GQR4, r0
    }
}
"""
D = "    register Sint32 zero;\n    Sint32 bw, bh, y, x, skip;\n"
DV = "    register Sint32 zero;\n    register Uint32 g, q, g2;\n    Sint32 bw, bh, y, x, skip;\n"
A1_R6 = A1.replace("mfspr r0", "mfspr g").replace("li r7, 4", "li q, 4").replace("oris r7, r7, 4", "oris q, q, 4").replace("stw r0,", "stw g,").replace("mtspr GQR4, r7", "mtspr GQR4, q")
A2_R3 = A2.replace("lwz r0,", "lwz g2,").replace("mtspr GQR4, r0", "mtspr GQR4, g2")
A1_C = """    asm {
        mfspr g, GQR4
    }
    lbl_805DEFA0 = g;
    asm {
        li q, 4
        oris q, q, 4
        mtspr GQR4, q
    }
"""
A1_C2 = """    asm {
        mfspr g, GQR4
        li q, 4
    }
    lbl_805DEFA0 = g;
    asm {
        oris q, q, 4
        mtspr GQR4, q
    }
"""
A2_C = """    g2 = lbl_805DEFA0;
    asm {
        mtspr GQR4, g2
    }
}
"""
REPL = {"base": []}
REPL["r6_r3"] = [(A1, A1_R6), (A2, A2_R3), (D, DV)]
REPL["c_r3"] = [(A1, A1_C), (A2, A2_R3), (D, DV)]
REPL["c_c"] = [(A1, A1_C), (A2, A2_C), (D, DV)]
REPL["c2_c"] = [(A1, A1_C2), (A2, A2_C), (D, DV)]
REPL["r6_c"] = [(A1, A1_R6), (A2, A2_C), (D, DV)]
