"""Wave 49 (agent g2): Settle's counter as an up-counting loop the compiler turns into its own
count-down temporary, and the AcceptHit address as a named local, after the list's destructor
became an inline call of 0x80026FB4."""
SCORE = ["Settle__FRC5Vec3fRC5Vec3ff"]
FOR = "    for (i = 3; i > 0; i--) {\n"
REPL = {
    "base": [],
    "up": [(FOR, "    for (i = 0; i < 3; i++) {\n")],
    "up_local": [(FOR, "    for (int k = 0; k < 3; k++) {\n")],
    "up_u": [(FOR, "    for (unsigned k = 0; k < 3; k++) {\n")],
    "dn_local": [(FOR, "    for (int k = 3; k > 0; k--) {\n")],
    "while": [(FOR, "    i = 3;\n    while (i-- > 0) {\n")],
    "dowhile": [(FOR, "    i = 3;\n    do {\n"), ("        if (clear) {\n            break;\n        }\n    }\n    return point;", "        if (clear) {\n            break;\n        }\n    } while (--i > 0);\n    return point;")],
}
