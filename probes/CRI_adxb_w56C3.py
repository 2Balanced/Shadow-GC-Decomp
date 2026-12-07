"""Wave 56 (C3): fn_803BA2C8's last rows (pd read before fn_803BC218, i's li after it)."""
SCORE = ["fn_803BA2C8"]
A = "        i = 0;\n        fn_803BC218();\n        pd = adxb->adxpd;\n        for (; i < pd->result * 32; i++) {\n"
REPL = {
 "base": [],
 "pd1": [(A, "        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i < pd->result * 32; i++) {\n")],
 "pd2": [(A, "        pd = adxb->adxpd;\n        i = 0;\n        fn_803BC218();\n        for (; i < pd->result * 32; i++) {\n")],
 "pd3": [(A, "        pd = adxb->adxpd;\n        fn_803BC218();\n        i = 0;\n        for (; i < pd->result * 32; i++) {\n")],
}
