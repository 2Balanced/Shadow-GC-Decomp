# Wave 51 (agent M8): fn_8043CA7C under the optimizer pragmas.
SCORE = ["fn_8043CA7C"]
FN = "void fn_8043CA7C(int bank,"
REPL = {}
for pr in ("opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_pointer_analysis on"):
    REPL[pr.split()[0][4:]] = [(FN, "#pragma " + pr + chr(10) + FN)]
REPL["prop_cs"] = [(FN, "#pragma opt_propagation off" + chr(10) + "#pragma opt_common_subs off" + chr(10) + FN)]
CUR = "index + bit + r[0x%X] * 2 + r[0x15]"
DECL = "    int curveIndex;\n"
for k, f, extra in (("cb1", "curveBase + r[0x%X] * 2 + r[0x15]", "    curveBase = index + bit;\n"),
                    ("cb2", "r[0x15] + (curveBase + r[0x%X] * 2)", "    curveBase = index + bit;\n"),
                    ("cb3", "curveBase + r[0x%X] * 2 + r[0x15]", "    curveBase = index + ((fine >> 9) & 1);\n"),
                    ("cb4", "r[0x%X] * 2 + curveBase + r[0x15]", "    curveBase = index + bit;\n")):
    for pk, pr in (("", None), ("p", "opt_propagation off"), ("d", "opt_dead_assignments off")):
        rl = [(DECL, DECL + "    int curveBase;\n"), ("    bit = (fine >> 9) & 1;\n", "    bit = (fine >> 9) & 1;\n" + extra)]
        for n in (0x10, 0x11, 0x12, 0x14):
            rl.append(("curveIndex = " + CUR % n + ";", "curveIndex = " + f % n + ";"))
        if pr:
            rl.append((FN, "#pragma " + pr + chr(10) + FN))
        REPL[k + pk] = rl
S = "((GcaxSample *)sample)->"
B = "lbl_805F1404->m_aramBanks[bank].m_address"
OLD0 = [S + f + " + (" + S + "m_offset * 2 + " + B + " * 2)" for f in ("m_loopStart", "m_end", "m_current")]
FORMS0 = {
 "c0a": "%s + (" + S + "m_offset + " + B + ") * 2",
 "c0b": "(" + S + "m_offset + " + B + ") * 2 + %s",
 "c0c": "%s + 2 * (" + S + "m_offset + " + B + ")",
 "c0d": "%s + ((" + S + "m_offset + " + B + ") << 1)",
}
for k, f in FORMS0.items():
    REPL[k] = [(o, f % (S + fld)) for o, fld in zip(OLD0, ("m_loopStart", "m_end", "m_current"))]
