SCORE = ["fn_803EE000"]
L = "        for (q = p; q < end; q += 18) {\n"
O = "    for (p = buf; p < buf + 0x24; p += 2) {\n"
REPL = {"base": []}
REPL["l1"] = [(L, "        for (q = p; end > q; q += 18) {\n")]
REPL["l2"] = [(L, "        for (q = p; q < end; q = q + 18) {\n")]
REPL["l3"] = [(L, "        for (q = p; q < end; q = &q[18]) {\n")]
REPL["o1"] = [(O, "    for (p = buf; buf + 0x24 > p; p += 2) {\n")]
REPL["o2"] = [(O, "    for (p = buf; p < &buf[0x24]; p += 2) {\n")]
REPL["o3"] = [(O, "    for (p = buf; p < buf + 0x24; p = p + 2) {\n")]
REPL["e1"] = [("    end = buf + len;\n", "    end = &buf[len];\n")]
REPL["e2"] = [("    end = buf + len;\n", "    end = len + buf;\n")]
REPL["k1"] = [("            fn_803F1478(hn, 0xFF000C0A);\n", "            fn_803F1478(hn, (s32)0xFF000C0A);\n")]
