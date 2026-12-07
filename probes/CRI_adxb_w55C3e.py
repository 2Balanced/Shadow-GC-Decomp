"""Wave 55 (C3): fn_803BA2C8's last rows: i's li after the call without merging it with the offset's."""
SCORE = ["fn_803BA2C8"]
A = "        i = 0;\n        fn_803BC218();\n        pd = adxb->adxpd;\n        for (; i < pd->result * 32; i++) {\n            lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);\n        }\n"
V = {
 "j1": "        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0, j = 0; i < pd->result * 32; i++, j++) {\n            lbl_805A6F58(adxb, pd->p20[j], &pd->p20[j], &pd->p24[j]);\n        }\n",
 "j2": "        pd = adxb->adxpd;\n        fn_803BC218();\n        j = 0;\n        for (i = 0; i < pd->result * 32; i++) {\n            lbl_805A6F58(adxb, pd->p20[j], &pd->p20[j], &pd->p24[j]);\n            j++;\n        }\n",
 "u1": "        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++) {\n            lbl_805A6F58(adxb, pd->p20[(u32)i], &pd->p20[(u32)i], &pd->p24[(u32)i]);\n        }\n",
 "u2": "        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++) {\n            lbl_805A6F58(adxb, *(pd->p20 + i), &pd->p20[i], &pd->p24[i]);\n        }\n",
 "c1": "        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++) {\n            s16 *p = &pd->p20[i];\n            lbl_805A6F58(adxb, *p, p, &pd->p24[i]);\n        }\n",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(A, v), ("    s32 i;\n    s32 t;\n", "    s32 i;\n    s32 j;\n    s32 t;\n")]
    REPL[k + "b"] = [(A, v), ("    s32 i;\n    s32 t;\n", "    s32 j;\n    s32 i;\n    s32 t;\n")]
