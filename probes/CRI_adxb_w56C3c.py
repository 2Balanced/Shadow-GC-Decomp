"""Wave 56 (C3): fn_803BA2C8's last rows with fn_803BA638's pragma set (CSE, lifetimes, propagation off)."""
SCORE = ["fn_803BA2C8"]
A = "        i = 0;\n        fn_803BC218();\n        pd = adxb->adxpd;\n        for (; i < pd->result * 32; i++) {\n"
P0 = "#pragma opt_lifetimes off\nvoid fn_803BA2C8(ADXB adxb) {\n"
E0 = "            adxb->stat = 3;\n        }\n    }\n}\n#pragma opt_lifetimes reset\n"
FORMS = {
 "i0": A,
 "pd1": "        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++) {\n",
 "pd2": "        pd = adxb->adxpd;\n        i = 0;\n        fn_803BC218();\n        for (; i < pd->result * 32; i++) {\n",
}
PR = {"L": ["opt_lifetimes"], "LC": ["opt_lifetimes", "opt_common_subs"], "LP": ["opt_lifetimes", "opt_propagation"], "LCP": ["opt_lifetimes", "opt_common_subs", "opt_propagation"], "C": ["opt_common_subs"], "CP": ["opt_common_subs", "opt_propagation"], "P": ["opt_propagation"], "N": []}
REPL = {}
for fk, fv in FORMS.items():
    for pk, ps in PR.items():
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        REPL[fk + "_" + pk] = [(A, fv), (P0, a + "void fn_803BA2C8(ADXB adxb) {\n"), (E0, E0.replace("#pragma opt_lifetimes reset\n", b))]
CALL = "            lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);\n"
DECL = "    s32 i;\n    s32 t;\n"
JV = {
 "j1": ("        j = 0;\n        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++, j++) {\n", CALL.replace("[i]", "[j]")),
 "j2": ("        pd = adxb->adxpd;\n        j = 0;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++, j++) {\n", CALL.replace("[i]", "[j]")),
 "j3": ("        pd = adxb->adxpd;\n        j = 0;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++) {\n", CALL.replace("[i]", "[j]") + "            j++;\n"),
 "j4": ("        pd = adxb->adxpd;\n        j = 0;\n        fn_803BC218();\n        for (i = j; i < pd->result * 32; i++) {\n", CALL),
}
for k, (head, call) in JV.items():
    for dk, dv in {"a": "    s32 i;\n    s32 j;\n    s32 t;\n", "b": "    s32 j;\n    s32 i;\n    s32 t;\n"}.items():
        REPL[k + dk] = [(A, head), (CALL, call), (DECL, dv)]
for k, (head, call) in list(JV.items()):
    for pk in ["LP", "LC", "LCP"]:
        ps = PR[pk]
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        REPL[k + "a_" + pk] = [(A, head), (CALL, call), (DECL, "    s32 i;\n    s32 j;\n    s32 t;\n"), (P0, a + "void fn_803BA2C8(ADXB adxb) {\n"), (E0, E0.replace("#pragma opt_lifetimes reset\n", b))]
