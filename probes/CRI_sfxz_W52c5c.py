L1 = "    for (i = 0; i <= 15; i++) {\n        ytbl[i] = 0;\n    }\n"
L3 = "    for (i = 236; i <= 255; i++) {\n        ytbl[i] = 0xFF;\n    }\n"
L4 = "    for (i = 0; i <= 255; i++) {\n        out[i] = ztbl[ytbl[i]];\n    }\n"
D = "    long i;\n    ztbl = out + 0x100;\n"
def sep(L, var="k", t="long"):
    return [(D, "    long i;\n    %s %s;\n    ztbl = out + 0x100;\n" % (t, var)), (L, L.replace("i", var).replace("ytbl[%s]" % var, "ytbl[%s]" % var))]
REPL = {
 "k1": [(D, "    long i;\n    long k;\n    ztbl = out + 0x100;\n"), (L1, L1.replace("(i ", "(k ").replace("i <=", "k <=").replace("i++", "k++").replace("[i]", "[k]"))],
 "k3": [(D, "    long i;\n    long k;\n    ztbl = out + 0x100;\n"), (L3, L3.replace("(i ", "(k ").replace("i <=", "k <=").replace("i++", "k++").replace("[i]", "[k]"))],
 "k4": [(D, "    long i;\n    long k;\n    ztbl = out + 0x100;\n"), (L4, L4.replace("(i ", "(k ").replace("i <=", "k <=").replace("i++", "k++").replace("[i]", "[k]"))],
 "k1b": [(D, "    long k;\n    long i;\n    ztbl = out + 0x100;\n"), (L1, L1.replace("(i ", "(k ").replace("i <=", "k <=").replace("i++", "k++").replace("[i]", "[k]"))],
 "y2": [("    ytbl = (unsigned char *)(ztbl + 0x100);\n", "    ytbl = (unsigned char *)(out + 0x200);\n")],
 "y3": [("    ytbl = (unsigned char *)(ztbl + 0x100);\n", "    ytbl = (unsigned char *)out + 0x800;\n")],
 "z2": [("    ztbl = out + 0x100;\n", "    ztbl = &out[0x100];\n")],
}
SCORE = ["fn_803D1C04"]
