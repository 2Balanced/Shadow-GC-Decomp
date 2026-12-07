"""Wave 57 (R2): fn_804A6F8C - the else branch's zero chain.  Measured with the format block in
GcnSetQuantisation (W57R2g's 'inl', which carries z3); on src it varies the in-body block."""
SCORE = ["fn_804A6F8C"]
Z = "        gqrPos = gqrNbt = gqrUv = 0;\n"
D = "    register u32 gqrPos;\n    register u32 gqrNbt;\n    register u32 gqrUv;\n"
REPL = {
    "base": [],
    "z1": [(Z, "        gqrUv = gqrNbt = gqrPos = 0;\n")],
    "z2": [(Z, "        gqrPos = 0;\n        gqrNbt = gqrPos;\n        gqrUv = gqrPos;\n")],
    "z3": [(Z, "        gqrPos = 0;\n        gqrNbt = 0;\n        gqrUv = 0;\n")],
    "z4": [(Z, "        gqrNbt = gqrUv = gqrPos = 0;\n")],
    "z5": [(Z, "        gqrUv = gqrPos = gqrNbt = 0;\n")],
    "z6": [(Z, "        gqrPos = 0;\n        gqrUv = gqrNbt = gqrPos;\n")],
    "z7": [(Z, "        gqrPos = 0;\n        gqrNbt = gqrUv = gqrPos;\n")],
    "zi": [(Z, ""), (D, "    register u32 gqrPos = 0;\n    register u32 gqrNbt = 0;\n    register u32 gqrUv = 0;\n")],
    "zi2": [(Z, ""), (D, "    register u32 gqrPos = 0;\n    register u32 gqrNbt = gqrPos;\n    register u32 gqrUv = gqrPos;\n")],
}
