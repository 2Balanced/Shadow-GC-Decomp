# Wave 51 (agent M8): fn_8043CA7C's envelope-time indices.
SCORE = ["fn_8043CA7C"]
IF0 = """    if (index > 8) {
        index = -(0x10 - index);
    }
    fine = (int)(1024.0 * ((double)scaled - period) / period);
"""
IF1 = """    fine = (int)(1024.0 * ((double)scaled - period) / period);
    if (index > 8) {
        index = -(0x10 - index);
    }
"""
FORMS = {
 "f1": "index + bit + r[0x%X] * 2 + r[0x15]",
 "f2": "r[0x15] + (index + bit + r[0x%X] * 2)",
 "f3": "r[0x15] + (r[0x%X] * 2 + (index + bit))",
 "f4": "r[0x15] + ((index + bit) + r[0x%X] * 2)",
 "f5": "(index + bit) + r[0x%X] * 2 + r[0x15]",
}
CUR = "index + bit + r[0x%X] * 2 + r[0x15]"
FN = "void fn_8043CA7C(int bank,"
REPL = {"base": [(IF0, IF0)]}
for k, f in FORMS.items():
    for pk, pr in (("", None), ("_cs", "opt_common_subs off")):
        rl = [(IF0, IF1)]
        if f != CUR:
            for n in (0x10, 0x11, 0x12, 0x14):
                rl.append(("curveIndex = " + CUR % n + ";", "curveIndex = " + f % n + ";"))
        if pr:
            rl.append((FN, "#pragma " + pr + chr(10) + FN))
        REPL[k + pk] = rl
