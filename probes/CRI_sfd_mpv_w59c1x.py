# Wave 59 C1 (for CRI/mps fn_803D4F90): what turns fn_803F82D4's first long compare into an
# unconditional branch over a dead block (retail: li r0,0x80; cmpwi r0,0x80; b next; bl; b epi)?
# Measured: base and code2 0; ret0 1 (the dead block is a bare `b epilogue`, its li r3 dropped);
# noret 10 (no dead block); int 9 (folded).
A = """    if (a != 0x80) {
        return fn_803F1478(NULL, 0xFF000F1A);
    }"""
REPL = {
    "base": [],
    "code2": [(A, A.replace("0xFF000F1A", "0xFF000F1B"))],
    "noret": [(A, "    if (a != 0x80) {\n        fn_803F1478(NULL, 0xFF000F1A);\n    }")],
    "int": [("    s32 a = 0x80;", "    int a = 0x80;")],
    "eq81": [(A, A.replace("a != 0x80", "a == 0x81"))],
    "ret0": [(A, "    if (a != 0x80) {\n        return 0;\n    }")],
}
SCORE = ["fn_803F82D4"]
