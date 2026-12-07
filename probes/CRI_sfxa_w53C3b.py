"""Wave 53 (C3): fn_803D1568 under opt_lifetimes/opt_propagation off, 100 and 255 one named
variable v; every subset of the other constants as named locals, in every declaration order."""
import itertools
SCORE = ["fn_803D1568"]
A = "/* Create. */\nSfxAHn *fn_803D1568(void) {"
B = "/* Finish. */"
D = "    SfxAHn *hn = sfxa_search_free();\n"
OLDB = ("    hn->param0 = 0;\n    hn->param1 = 0x1F;\n    hn->param2 = 100;\n    hn->busy = 1;\n"
        "    hn->alpha0 = 0;\n    hn->alpha1 = 0x7F;\n    hn->alpha2 = 0xFF;\n    sfxa_pool.count++;\n    hn->used = 1;\n")
LO2 = [(A, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + A), (B, "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n" + B)]
NAMES = {"z": "0", "t": "0x1F", "o": "1", "w": "0x7F"}
REPL = {}
for k in range(0, 5):
    for sub in itertools.combinations("ztow", k):
        for perm in itertools.permutations(list(sub) + ["v"]):
            for where in ("pre", "post"):
                decl = "".join("    int %s;\n" % n for n in perm)
                def val(n):
                    return n if n in sub else NAMES[n]
                body = ""
                for n in sub:
                    body += "    %s = %s;\n" % (n, NAMES[n])
                body2 = ("    hn->param0 = %s;\n    hn->param1 = %s;\n    v = 100;\n    hn->param2 = v;\n    hn->busy = %s;\n"
                         "    hn->alpha0 = %s;\n    hn->alpha1 = %s;\n    v = 0xFF;\n    hn->alpha2 = v;\n    sfxa_pool.count++;\n    hn->used = %s;\n") % (
                    val("z"), val("t"), val("o"), val("z"), val("w"), val("o"))
                d = (decl + D) if where == "pre" else (D + decl)
                REPL["".join(perm) + "_" + where] = [(D, d), (OLDB, body + body2)] + LO2
