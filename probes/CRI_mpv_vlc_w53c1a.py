OLD = """        lbl_805CA8EC = work + 0x200;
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
NEW = """        lbl_805CA8EC = work - 0x100;
        fn_80402208(lbl_805CA8EC, lbl_805C9CC8, 0x20);
        lbl_805CA8FC = work - 0x200;
        fn_80402208(lbl_805CA8FC, lbl_805CA208, 0x40);
        lbl_805CA8F8 = work - 0x240;
        fn_80402208(lbl_805CA8F8, lbl_805CA1C8, 0x10);
        lbl_805CA904 = work - 0x280;
        fn_80402208(lbl_805CA904, lbl_805CA388, 0x10);
        lbl_805CA900 = work - 0x300;
        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);
"""
A280 = "        lbl_805CA8F0 = work + 0x280;\n"
C280 = "        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n"
REPL = {
 "w1": [(OLD, NEW), (A280 + C280, A280 + "        work += 0x300;\n" + C280)],
 "w2": [(OLD, NEW), (A280 + C280, A280 + C280 + "        work += 0x300;\n")],
 "w3": [(OLD, NEW), (A280, "        lbl_805CA8F0 = work + 0x280;\n        work = work + 0x300;\n")],
 "w4": [(OLD, NEW), (A280 + C280, "        lbl_805CA8F0 = (work += 0x300) - 0x80;\n" + C280)],
}
SCORE = ["fn_803DE34C"]
