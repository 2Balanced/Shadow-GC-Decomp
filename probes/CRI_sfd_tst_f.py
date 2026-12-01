SCORE = ["fn_803FEB30"]
B = """                if (ave > lim) {
                    adj = ave * 2 / lim - 1;
                    tst->f_194 += (s32)adj;
                } else {
                    adj = ave * 2 / lim + 1;
                    tst->f_198 += (s32)-adj;
                }
                tst->f_178 = ref->a;
                half = adj * lim / 2;"""
REPL = {}
for pos in ("    s64 adj;\n", "    s64 half;\n", "    s32 i;\n"):
    REPL["x_" + pos.split()[1][:-1]] = [(pos, pos + "    s64 step;\n"), (B, B.replace("adj", "step"))]
    REPL["y_" + pos.split()[1][:-1]] = [(pos, "    s64 step;\n" + pos), (B, B.replace("adj", "step"))]
