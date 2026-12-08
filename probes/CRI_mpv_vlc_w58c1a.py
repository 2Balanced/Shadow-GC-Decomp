# Wave 58 C1: keep p = work + 0x300 through a copy that add propagation cannot fold (wave 57 C5:
# a use that is a move keeps the pointer, and coalescing removes the copy), with opt_propagation
# off so that the front end keeps the copies.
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
def tail(b):
    return ("""        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);
        lbl_805CA8EC = B - 0x100;
        fn_80402208(lbl_805CA8EC, lbl_805C9CC8, 0x20);
        lbl_805CA8FC = B - 0x200;
        fn_80402208(lbl_805CA8FC, lbl_805CA208, 0x40);
        lbl_805CA8F8 = B - 0x240;
        fn_80402208(lbl_805CA8F8, lbl_805CA1C8, 0x10);
        lbl_805CA904 = B - 0x280;
        fn_80402208(lbl_805CA904, lbl_805CA388, 0x10);
        lbl_805CA900 = B - 0x300;
        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);
""").replace("B", b)
FN = "void fn_803DE34C(u8 *work) {\n"
END = "        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);\n    }\n}\n"
A280 = "        lbl_805CA8F0 = work + 0x280;\n"
def d(*names):
    return [(FN, FN + "".join("    u8 *%s;\n" % n for n in names))]
def pr(ps):
    return [(FN, "".join("#pragma %s off\n" % p for p in ps) + FN), (END, END + "".join("#pragma %s reset\n" % p for p in ps))]
FORMS = {
    "q": (("p", "q"), A280 + "        p = work + 0x300;\n        q = p;\n", "q"),
    "qr": (("p", "q", "r"), A280 + "        p = work + 0x300;\n        q = p;\n        r = q;\n", "r"),
    "qp": (("p", "q"), A280 + "        p = work + 0x300;\n        q = p;\n        p = q;\n", "p"),
    "q0": (("p", "q"), "        p = work + 0x300;\n" + A280 + "        q = p;\n", "q"),
}
REPL = {}
for fk, (names, head, b) in FORMS.items():
    for pk, ps in {"np": [], "pr": ["opt_propagation"], "pl": ["opt_propagation", "opt_lifetimes"]}.items():
        REPL[fk + "_" + pk] = d(*names) + [(OLD, head + tail(b))] + pr(ps)
SCORE = ["fn_803DE34C"]
