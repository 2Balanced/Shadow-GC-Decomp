"""cftcnv wave 59 (C5): fn_8040977C's GQR save as C around asm mfspr/mtspr (retail's lwz r5,0x10(r1)
and lwz r3,0x10(r1) read as reloads of a spilled c)."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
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
        lwz cp2, c
        lwz g2, 0(cp2)
        mtspr GQR4, g2
    }
}
"""
A1C = """    asm {
        mfspr g, GQR4
    }
    *c = g;
    asm {
        li q, 4
        oris q, q, 4
        mtspr GQR4, q
    }
"""
A1C2 = """    asm {
        mfspr g, GQR4
        li q, 4
    }
    *c = g;
    asm {
        oris q, q, 4
        mtspr GQR4, q
    }
"""
A2C = """    g2 = *c;
    asm {
        mtspr GQR4, g2
    }
}
"""
D = "    register Float32 alpha;\n    Uint32 *c;\n"
DV = "    register Float32 alpha;\n    register Uint32 g, q, g2;\n    register Uint32 *cp, *cp2;\n    Uint32 *c;\n"
DC = "    register Float32 alpha;\n    register Uint32 g, q, g2;\n    Uint32 *c;\n"
REPL = {"base": []}
REPL["v_v"] = [(A1, A1V), (A2, A2V), (D, DV)]
REPL["c_v"] = [(A1, A1C), (A2, A2V), (D, DV)]
REPL["c_c"] = [(A1, A1C), (A2, A2C), (D, DC)]
REPL["c2_c"] = [(A1, A1C2), (A2, A2C), (D, DC)]
REPL["v_c"] = [(A1, A1V), (A2, A2C), (D, DV)]
REPL["c_c_gv"] = [(A1, A1C.replace("        mfspr g, GQR4\n    }\n    *c = g;\n", "        mfspr g, GQR4\n    }\n    *c = g;\n")), (A2, A2C), (D, DC.replace("    Uint32 *c;\n", "    Uint32 *c = &lbl_805DEFA0;\n")), ("    c = &lbl_805DEFA0;\n", "")]
