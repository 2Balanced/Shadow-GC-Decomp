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
TAIL = """        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);
        lbl_805CA8EC = p - 0x100;
        fn_80402208(lbl_805CA8EC, lbl_805C9CC8, 0x20);
        lbl_805CA8FC = p - 0x200;
        fn_80402208(lbl_805CA8FC, lbl_805CA208, 0x40);
        lbl_805CA8F8 = p - 0x240;
        fn_80402208(lbl_805CA8F8, lbl_805CA1C8, 0x10);
        lbl_805CA904 = p - 0x280;
        fn_80402208(lbl_805CA904, lbl_805CA388, 0x10);
        lbl_805CA900 = p - 0x300;
        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);
"""
FN = "void fn_803DE34C(u8 *work) {\n"
D = [(FN, FN + "    u8 *p;\n")]
REPL = {
 "a": D + [(OLD, "        lbl_805CA8F0 = work + 0x280;\n        p = (u8 *)lbl_805CA8F0 + 0x80;\n" + TAIL)],
 "b": D + [(OLD, "        lbl_805CA8F0 = work + 0x280;\n        p = (u8 *)lbl_805CA8E0;\n" + TAIL)],
 "c": D + [(OLD, "        p = (u8 *)lbl_805CA8E0;\n        lbl_805CA8F0 = work + 0x280;\n" + TAIL)],
 "d": D + [(OLD, "        lbl_805CA8F0 = work + 0x280;\n        p = (u8 *)lbl_805CA8F0;\n        p += 0x80;\n" + TAIL)],
}
SCORE = ["fn_803DE34C"]
S3 = "        lbl_805CA8E0 = work + 0x300;\n"
C3 = "        fn_80402208(lbl_805CA8E0, lbl_80518480, 0x8);\n"
NOB = [(OLD, "        lbl_805CA8F0 = work + 0x280;\n" + TAIL)]
REPL.update({
 "e": D + [(S3, S3 + "        p = (u8 *)lbl_805CA8E0;\n")] + NOB,
 "f": D + [(S3, "        p = work + 0x300;\n        lbl_805CA8E0 = p;\n")] + NOB,
 "g": D + [(S3, S3), (C3, "        p = (u8 *)lbl_805CA8E0;\n" + C3.replace("lbl_805CA8E0,", "p,"))] + NOB,
 "h": D + [(S3, "        lbl_805CA8E0 = p = work + 0x300;\n")] + NOB,
 "i": D + [(C3, C3 + "        p = (u8 *)lbl_805CA8E0;\n")] + NOB,
})
