# Wave 49 (agent c4): fn_803DE34C, the work + 0x300 base of the last five copies.
OFFS = [(0x280, 'lbl_805CA8F0', 'lbl_805C9D48', 0x20), (0x200, 'lbl_805CA8EC', 'lbl_805C9CC8', 0x20),
        (0x100, 'lbl_805CA8FC', 'lbl_805CA208', 0x40), (0xC0, 'lbl_805CA8F8', 'lbl_805CA1C8', 0x10),
        (0x80, 'lbl_805CA904', 'lbl_805CA388', 0x10), (0, 'lbl_805CA900', 'lbl_805CA308', 0x20)]


def mk(e, pre=""):
    s = pre
    for o, g, src, n in OFFS:
        s += "        %s = %s;\n        fn_80402208(%s, %s, 0x%X);\n" % (g, e(o), g, src, n)
    return s


OLD = mk(lambda o: "work + 0x%X" % o)
FN = "void fn_803DE34C(u8 *work) {\n"
END = "        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);\n    }\n}\n"
REPL = {}
for nm, e, decl in [
    ("p", lambda o: "work + 0x280" if o == 0x280 else "p - 0x%X" % (0x300 - o), "    u8 *p;\n"),
    ("pall", lambda o: "p - 0x%X" % (0x300 - o), "    u8 *p;\n"),
]:
    for prag in ["opt_propagation", "opt_propagation+opt_common_subs", ""]:
        pre = post = ""
        for pp in prag.split("+") if prag else []:
            pre += "#pragma %s off\n" % pp
            post += "#pragma %s reset\n" % pp
        REPL["%s_%s" % (nm, prag or "none")] = [
            (OLD, mk(e, "        p = work + 0x300;\n")),
            (FN, pre + FN + decl),
            (END, END + post),
        ]
SCORE = ["fn_803DE34C"]
