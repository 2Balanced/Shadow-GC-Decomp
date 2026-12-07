"""Wave 55 (R3): fn_8047E990: W55R3f's f1 with the right error's fused term second and the
identity flag's zero assigned late (retail's li r5,0 / mr r0,r5)."""
exec(open("probes/RenderWare_RwMatrix_W55R3f.py").read().split("REPL = {}")[0])
RB = rightblk("right->")
RB2 = RB.replace("rightError = (right->x - 1.0f) * (right->x - 1.0f) + sqy + sqz;", "rightError = sqy + (right->x - 1.0f) * (right->x - 1.0f) + sqz;")
BODY = PTR + XYZ + DECL + "\n" + RB2 + UPL + ATL + TAIL
I0 = "    RwBool isIdentity = 0;\n"
I1 = "    RwBool isIdentity;\n"
CHKL = "    check = isNormal && isOrthogonal;\n"
MEAS1 = "    isNormal = tolerance->x >= fn_8047E7A8(matrix);\n"
TOLL = "    if (tolerance == 0) {\n"
BASE = [(FN, INLV + HEAD + BODY + FN), (OLDIF, NEWCALL)]
REPL = {
 "g2": BASE,
 "g1": BASE + [(I0, I1), (CHKL, "    isIdentity = 0;\n" + CHKL)],
 "g3": BASE + [(I0, I1), (CHKL, CHKL + "    isIdentity = 0;\n")],
 "g4": BASE + [(I0, I1), (MEAS1, "    isIdentity = 0;\n" + MEAS1)],
 "g5": BASE + [(I0, I1), (TOLL, "    isIdentity = 0;\n" + TOLL)],
}
