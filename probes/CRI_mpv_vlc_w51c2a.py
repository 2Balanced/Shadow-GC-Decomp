OLD = """        lbl_805CA8F0 = work + 0x280;
        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);
        lbl_805CA8EC = work + 0x200;
        fn_80402208(lbl_805CA8EC, lbl_805C9CC8, 0x20);
        lbl_805CA8FC = work + 0x100;
        fn_80402208(lbl_805CA8FC, lbl_805CA208, 0x40);
        lbl_805CA8F8 = work + 0xC0;
        fn_80402208(lbl_805CA8F8, lbl_805CA1C8, 0x10);
        lbl_805CA904 = work + 0x80;
        fn_80402208(lbl_805CA904, lbl_805CA388, 0x10);
        lbl_805CA900 = work + 0x0;
        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);
"""
NEW = """        P = work + 0x300;
        lbl_805CA8F0 = P - 0x80;
        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);
        lbl_805CA8EC = P - 0x100;
        fn_80402208(lbl_805CA8EC, lbl_805C9CC8, 0x20);
        lbl_805CA8FC = P - 0x200;
        fn_80402208(lbl_805CA8FC, lbl_805CA208, 0x40);
        lbl_805CA8F8 = P - 0x240;
        fn_80402208(lbl_805CA8F8, lbl_805CA1C8, 0x10);
        lbl_805CA904 = P - 0x280;
        fn_80402208(lbl_805CA904, lbl_805CA388, 0x10);
        lbl_805CA900 = P - 0x300;
        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);
"""
FN = "void fn_803DE34C(u8 *work) {\n"
D = "    u8 *p;\n"
REPL = {
    "v1": [(OLD, NEW.replace("P", "p")), (FN, FN + D)],
    "v2": [(OLD, NEW.replace("P", "p")), (FN, "#pragma opt_propagation off\n" + FN + D), ("\n/* The decoder's own check at MPV_Init", "#pragma opt_propagation reset\n\n/* The decoder's own check at MPV_Init")],
    "v3": [(OLD, NEW.replace("P", "p")), (FN, "#pragma opt_common_subs off\n" + FN + D), ("\n/* The decoder's own check at MPV_Init", "#pragma opt_common_subs reset\n\n/* The decoder's own check at MPV_Init")],
    "v4": [(OLD, NEW.replace("P = work + 0x300;", "p = lbl_805CA8E0;").replace("P", "p")), (FN, FN + D)],
    "v5": [(OLD, NEW.replace("        P = work + 0x300;\n", "").replace("P", "(work + 0x300)")), (FN, FN)],
    "v6": [(OLD, NEW.replace("P = work + 0x300;", "p = &work[0x300];").replace("P", "p")), (FN, FN + D)],
}
SCORE = ["fn_803DE34C"]
H = "static inline u8 *VlcWorkAt(u8 *work, s32 off) {\n    return work + off;\n}\n\nstatic inline u8 *VlcWork300(u8 *work) {\n    return work + 0x300;\n}\n\n"
REPL["i1"] = [(OLD, NEW.replace("P = work + 0x300;", "p = VlcWorkAt(work, 0x300);").replace("P", "p")), (FN, H + FN + D)]
REPL["i2"] = [(OLD, NEW.replace("P = work + 0x300;", "p = VlcWork300(work);").replace("P", "p")), (FN, H + FN + D)]
REPL["i3"] = [(OLD, NEW.replace("        P = work + 0x300;\n", "").replace("P", "VlcWork300(work)")), (FN, H + FN)]
REPL["i4"] = [(OLD, NEW.replace("        P = work + 0x300;\n", "").replace("P", "p")), (FN, H + FN + "    u8 *p;\n"), ("        lbl_805CA8E0 = work + 0x300;", "        lbl_805CA8E0 = p = VlcWork300(work);")]
REPL["i5"] = [(OLD, NEW.replace("        P = work + 0x300;\n", "").replace("P", "p")), (FN, H + FN + "    u8 *p;\n"), ("        lbl_805CA8E0 = work + 0x300;", "        p = VlcWork300(work);\n        lbl_805CA8E0 = work + 0x300;")]
N2 = NEW.replace("        P = work + 0x300;\n", "").replace("P", "p")
L280 = "        lbl_805CA8F0 = p - 0x80;\n"
REPL["j1"] = [(OLD, N2.replace(L280, "        lbl_805CA8F0 = (p = VlcWork300(work)) - 0x80;\n")), (FN, H + FN + D)]
REPL["j2"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        lbl_805CA8F0 = VlcWork300(work) - 0x80;\n")), (FN, H + FN + D)]
REPL["j3"] = [(OLD, N2.replace(L280, "        p = work + 0x300;\n        lbl_805CA8F0 = VlcWork300(work) - 0x80;\n")), (FN, H + FN + D)]
REPL["j4"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        lbl_805CA8F0 = work + 0x300 - 0x80;\n")), (FN, H + FN + D)]
REPL["j5"] = [(OLD, N2.replace(L280, "        p = VlcWorkAt(work, 0x300);\n        lbl_805CA8F0 = VlcWorkAt(work, 0x300) - 0x80;\n")), (FN, H + FN + D)]
REPL["j6"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        lbl_805CA8F0 = p - 0x80;\n")), (FN, H + FN + D), ("        lbl_805CA8E0 = work + 0x300;", "        lbl_805CA8E0 = VlcWork300(work);")]
REPL["k1"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        lbl_805CA8F0 = work + 0x280;\n")), (FN, H + FN + D)]
REPL["k2"] = [(OLD, N2.replace(L280, "        lbl_805CA8F0 = work + 0x280;\n        p = VlcWork300(work);\n")), (FN, H + FN + D)]
REPL["k3"] = [(OLD, N2.replace(L280, "        lbl_805CA8F0 = work + 0x280;\n").replace("        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n", "        p = VlcWork300(work);\n        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n")), (FN, H + FN + D)]
REPL["k4"] = [(OLD, N2.replace(L280, "        p = work + 0x300;\n        lbl_805CA8F0 = work + 0x280;\n")), (FN, H + FN + D)]
D2 = "    u8 *p;\n    u8 *q;\n"
REPL["l1"] = [(OLD, N2.replace(L280, "        p = work + 0x300;\n        q = work + 0x300;\n        lbl_805CA8F0 = work + 0x280;\n")), (FN, H + FN + D2)]
REPL["l2"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        q = work + 0x300;\n        lbl_805CA8F0 = work + 0x280;\n")), (FN, H + FN + D2)]
REPL["l3"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        lbl_805CA8F0 = (q = work + 0x300) - 0x80;\n")), (FN, H + FN + D2)]
REPL["l4"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        q = work + 0x300;\n        lbl_805CA8F0 = q - 0x80;\n")), (FN, H + FN + D2)]
REPL["l5"] = [(OLD, N2.replace(L280, "        q = work + 0x300;\n        p = VlcWork300(work);\n        lbl_805CA8F0 = q - 0x80;\n")), (FN, H + FN + D2)]
REPL["l6"] = [(OLD, N2.replace(L280, "        q = work + 0x300;\n        p = q;\n        lbl_805CA8F0 = q - 0x80;\n")), (FN, H + FN + D2)]
REPL["l7"] = [(OLD, N2.replace(L280, "        p = VlcWork300(work);\n        lbl_805CA8F0 = VlcWork300(work) + -0x80;\n")), (FN, H + FN + D2)]
