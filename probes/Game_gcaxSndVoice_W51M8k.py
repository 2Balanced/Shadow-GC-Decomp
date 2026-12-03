# Wave 51 (agent M8): fn_8043CA7C case 0/25 with the bank's ARAM address in a local.
SCORE = ["fn_8043CA7C"]
S = "((GcaxSample *)sample)->"
B = "lbl_805F1404->m_aramBanks[bank].m_address"
FL = (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current"))
Z0 = "".join("        u32 %s = %sm_offset * 2 + (%s * 2 + %s%s);\n" % (v, S, B, S, f) for v, f in FL)
Q0 = "".join("        u32 %s = %s + (%s%s + %sm_offset);\n" % (v, B, S, f, S) for v, f in FL)
REPL = {}
forms_z = {
 "za": "%sm_offset * 2 + (aram * 2 + %s%s)",
 "zb": "%s%s + (%sm_offset * 2 + aram * 2)",
 "zc": "%s%s + (%sm_offset + aram) * 2",
}
for k, f in forms_z.items():
    body = "        u32 aram = %s;\n" % B
    for v, fl in FL:
        if k == "za":
            e = f % (S, S, fl)
        else:
            e = f % (S, fl, S)
        body += "        u32 %s = %s;\n" % (v, e)
    REPL[k] = [(Z0, body)]
    body2 = "        u32 offset = %sm_offset;\n        u32 aram = %s;\n" % (S, B) + body.split("\n", 1)[1].replace(S + "m_offset", "offset")
    REPL[k + "o"] = [(Z0, body2)]
forms_q = {"qa": "aram + (%s%s + %sm_offset)", "qb": "%s%s + (%sm_offset + aram)", "qc": "%s%s + (aram + %sm_offset)"}
for k, f in forms_q.items():
    body = "        u32 aram = %s;\n" % B + "".join("        u32 %s = %s;\n" % (v, f % (S, fl, S)) for v, fl in FL)
    REPL[k] = [(Q0, body)]
