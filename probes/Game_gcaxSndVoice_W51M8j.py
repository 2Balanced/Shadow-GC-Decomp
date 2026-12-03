# Wave 51 (agent M8): fn_8043CA7C's PCM cases: where the format is read, and case 25's sums.
SCORE = ["fn_8043CA7C"]
S = "((GcaxSample *)sample)->"
B = "lbl_805F1404->m_aramBanks[bank].m_address"
FMT = "        u16 format = " + S + "m_format;\n"
def sums(c):
    i = 0
    out = []
    return out
T10 = ["        u32 %s = " + S + "m_offset + " + S + "%s * 2 + " + B + ";\n"]
L10 = "".join("        u32 %s = %sm_offset + %s%s * 2 + %s;\n" % (v, S, S, f, B) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current")))
L25 = "".join("        u32 %s = %s + (%s%s + %sm_offset);\n" % (v, B, S, f, S) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current")))
REPL = {}
# format read after the sums (declared first, assigned later)
for ck, L in (("10", L10), ("25", L25)):
    REPL["fl" + ck] = [(FMT + L, "        u16 format;\n" + L + "        format = " + S + "m_format;\n")]
REPL["fl_both"] = REPL["fl10"] + REPL["fl25"]
X25 = ("        u32 start;\n        u32 end;\n        u32 current;\n"
       "        start = end = %s + %sm_offset;\n        current = %s + %sm_offset;\n" % (B, S, B, S))
ADD = ("        start = %sm_loopStart + start;\n        end = %sm_end + end;\n        current = %sm_current + current;\n" % (S, S, S))
ADD2 = ("        start += %sm_loopStart;\n        end += %sm_end;\n        current += %sm_current;\n" % (S, S, S))
X25b = X25.replace(B + " + " + S + "m_offset", S + "m_offset + " + B)
for k, x, a in (("c1", X25, ADD), ("c2", X25, ADD2), ("c3", X25b, ADD), ("c4", X25b, ADD2)):
    REPL[k] = REPL["fl10"] + [(FMT + L25, "        u16 format;\n" + x + a + "        format = " + S + "m_format;\n")]
    REPL[k + "f"] = REPL["fl10"] + [(FMT + L25, FMT + x + a)]
