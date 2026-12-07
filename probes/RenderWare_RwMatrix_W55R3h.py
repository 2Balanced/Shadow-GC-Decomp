"""Wave 55 (R3): fn_8047E990: W55R3g's g1 with the right error's terms in other spellings, to
get retail's fused (x - 1)^2 + y^2 and the unfused z^2."""
exec(open('probes/RenderWare_RwMatrix_W55R3g.py').read().split('REPL = {' + chr(10) + ' ' + chr(34) + 'g2')[0])
FORMS = {
 "R1": "        f32 sqy = Y * Y;\n        f32 sqz = Z * Z;\n\n        rightError = (X - 1.0f) * (X - 1.0f) + sqy + sqz;\n",
 "R2": "        f32 sqy = Y * Y;\n        f32 sqz = Z * Z;\n\n        rightError = sqy + (X - 1.0f) * (X - 1.0f) + sqz;\n",
 "R3": "        f32 sqz = Z * Z;\n\n        rightError = (X - 1.0f) * (X - 1.0f) + Y * Y + sqz;\n",
 "R4": "        f32 sqz = Z * Z;\n\n        rightError = (X - 1.0f) * (X - 1.0f) + Y * Y;\n        rightError = sqz + rightError;\n",
 "R5": "        f32 sqz = Z * Z;\n\n        rightError = (X - 1.0f) * (X - 1.0f) + Y * Y;\n        rightError = rightError + sqz;\n",
 "R6": "        f32 sqy = Y * Y;\n        f32 sqz = Z * Z;\n\n        rightError = (X - 1.0f) * (X - 1.0f) + sqy;\n        rightError = sqz + rightError;\n",
}
REPL = {}
for fn, f in FORMS.items():
    for acc in ("P", "L"):
        if acc == "P":
            blk = "    {\n" + f.replace("X", "right->x").replace("Y", "right->y").replace("Z", "right->z") + "    }\n"
        else:
            blk = "    x = right->x;\n    y = right->y;\n    z = right->z;\n    {\n" + f.replace("X", "x").replace("Y", "y").replace("Z", "z") + "    }\n"
        body = PTR + XYZ + DECL + "\n" + blk + UPL + ATL + TAIL
        REPL[fn + acc] = [(FN, INLV + HEAD + body + FN), (OLDIF, NEWCALL), (I0, I1), (CHKL, "    isIdentity = 0;\n" + CHKL)]
