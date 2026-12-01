SYMBOLS = {}
BODIES = {}
SCORE = ["fn_8040A630"]
K1 = ("    k = 0x80;\n    w = k;\n    for (; k > 0x68; k -= 3) {", "    k = 0x80;\n    for (w = k; w > 0x78; w--) {")
K1e = ("        r2[k - 2] = w;\n        w--;\n    }", "        r2[k - 2] = w;\n        k -= 3;\n    }")
P1 = ("    P = 0x80;\n    Q = P;\n    for (; P < 0x98; P += 3) {", "    P = 0x80;\n    for (Q = P; Q < 0x88; Q++) {")
P1e = ("        r2[P + 2] = Q;\n        Q++;\n    }", "        r2[P + 2] = Q;\n        P += 3;\n    }")
REPL = {}
REPL["vk"] = [K1, K1e]
REPL["vp"] = [P1, P1e]
REPL["vkp"] = [K1, K1e, P1, P1e]
REPL["wfirst"] = [("    k = 0x80;\n    w = k;\n", "    w = 0x80;\n    k = w;\n"), ("    P = 0x80;\n    Q = P;\n", "    Q = 0x80;\n    P = Q;\n")]
D0 = "    Sint32 i, v, k, w, j, t;\n    Sint32 S, P, Q, R;\n"
REPL = {}
REPL["kw_t"] = [(D0, "    Sint32 i, v, j, t;\n    Sint32 k, w;\n    Sint32 S, P, Q, R;\n")]
REPL["while"] = [("    for (; k > 0x68; k -= 3) {", "    while (k > 0x68) {"), ("        r2[k - 2] = w;\n        w--;\n", "        r2[k - 2] = w;\n        w--;\n        k -= 3;\n"),
                 ("    for (; P < 0x98; P += 3) {", "    while (P < 0x98) {"), ("        r2[P + 2] = Q;\n        Q++;\n", "        r2[P + 2] = Q;\n        Q++;\n        P += 3;\n")]
REPL["while2"] = [("    for (; k > 0x68; k -= 3) {", "    while (k > 0x68) {"), ("        r2[k - 2] = w;\n        w--;\n", "        r2[k - 2] = w;\n        k -= 3;\n        w--;\n"),
                 ("    for (; P < 0x98; P += 3) {", "    while (P < 0x98) {"), ("        r2[P + 2] = Q;\n        Q++;\n", "        r2[P + 2] = Q;\n        P += 3;\n        Q++;\n")]
REPL["dowhile"] = [("    for (; k > 0x68; k -= 3) {", "    do {"), ("        r2[k - 2] = w;\n        w--;\n    }", "        r2[k - 2] = w;\n        w--;\n        k -= 3;\n    } while (k > 0x68);"),
                 ("    for (; P < 0x98; P += 3) {", "    do {"), ("        r2[P + 2] = Q;\n        Q++;\n    }", "        r2[P + 2] = Q;\n        Q++;\n        P += 3;\n    } while (P < 0x98);")]
REPL["uns"] = [(D0, "    Sint32 i, v, k, j, t;\n    Uint32 w, Q;\n    Sint32 S, P, R;\n")]
REPL["const"] = [("    k = 0x80;\n    w = k;\n", "    k = w = 0x80;\n"), ("    P = 0x80;\n    Q = P;\n", "    P = Q = 0x80;\n")]
