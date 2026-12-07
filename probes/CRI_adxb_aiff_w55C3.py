"""Wave 55 (C3): fn_803B90A4, the SSND size: a byte of the gather in a named local / second web."""
SCORE = ["fn_803B90A4"]
SS = "                size = AIFF_RD32(p);\n                size = AIFF_SWAP32(size);\n"
REPL = {"base": []}
for k in range(4):
    terms = ["p[0]", "(p[1] << 8)", "(p[2] << 16)", "(p[3] << 24)"]
    for var in ["hi", "size", "tag", "type"]:
        t = list(terms)
        t[k] = t[k].replace("p[%d]" % k, var)
        REPL["%s%d" % (var, k)] = [(SS, "                %s = p[%d];\n                size = %s;\n                size = AIFF_SWAP32(size);\n" % (var, k, " | ".join(t)))]
# the gather into a second web of an existing variable
for var in ["tag", "type", "hi"]:
    REPL["g_" + var] = [(SS, "                %s = AIFF_RD32(p);\n                size = AIFF_SWAP32(%s);\n" % (var, var))]
