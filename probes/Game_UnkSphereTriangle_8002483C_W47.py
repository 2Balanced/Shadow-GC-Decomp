"""Wave 47 (g3): fn_80025E2C. Retail stores the three absolute values of std::max's arguments and
reloads two of them (the third is forwarded with frsp); GC/2.7 keeps two in registers."""
SCORE = ["fn_80025E2C"]
L = ["    float ma = std::max(std::max(Abs(a->x), Abs(a->y)), Abs(a->z));\n",
     "    float mb = std::max(std::max(Abs(b->x), Abs(b->y)), Abs(b->z));\n",
     "    float mc = std::max(std::max(Abs(c->x), Abs(c->y)), Abs(c->z));\n"]
ABS = "inline float Abs(float x) {\n    return x >= 0.0f ? x : -x;\n}\n"
VAR = {
    "absd": ABS + "inline double AbsD(double x) {\n    return x >= 0.0 ? x : -x;\n}\n",
    "absref": ABS + "inline float AbsR(const float &x) {\n    return x >= 0.0f ? x : -x;\n}\n",
    "absf_if": ABS + "inline float AbsI(float x) {\n    if (x < 0.0f) {\n        x = -x;\n    }\n    return x;\n}\n",
    "absf_lt": ABS + "inline float AbsL(float x) {\n    return x < 0.0f ? -x : x;\n}\n",
}
NAME = {"absd": "(float)AbsD", "absref": "AbsR", "absf_if": "AbsI", "absf_lt": "AbsL"}
REPL = {}
for k, v in VAR.items():
    REPL[k] = [(ABS, v)] + [(l, l.replace("Abs(", NAME[k] + "(")) for l in L]
# temporaries as named locals
for order in ["xyz", "zyx"]:
    r = []
    for l, p in zip(L, "abc"):
        decl = "".join("    float %s%s = Abs(%s->%s);\n" % (p, ax, p, ax) for ax in order)
        r.append((l, decl + l.split("=")[0] + "= std::max(std::max(%sx, %sy), %sz);\n" % (p, p, p)))
    REPL["locals_" + order] = r
