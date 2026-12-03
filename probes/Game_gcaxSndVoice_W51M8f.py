# Wave 51 (agent M8): fn_8043CA7C's ARAM address sums (opt_common_subs off).
import itertools
SCORE = ["fn_8043CA7C"]
S = "((GcaxSample *)sample)->"
B = "lbl_805F1404->m_aramBanks[bank].m_address"
FL = ("m_loopStart", "m_end", "m_current")
CASES = {
 "z": (S + "m_offset * 2 + (" + B + " * 2 + %s)", {"f": "%s", "o": S + "m_offset * 2", "b": B + " * 2"}),
 "t": ("%s * 2 + " + S + "m_offset + " + B, {"f": "%s * 2", "o": S + "m_offset", "b": B}),
 "q": (B + " + (%s + " + S + "m_offset)", {"f": "%s", "o": S + "m_offset", "b": B}),
}
REPL = {}
for ck, (cur, leaves) in CASES.items():
    for p in itertools.permutations("fob"):
        a, b, c = (leaves[x] for x in p)
        for sk, shape in (("L", "%s + %s + %s"), ("R", "%s + (%s + %s)")):
            f = shape % (a, b, c)
            REPL[ck + "".join(p) + sk] = [("= " + cur % (S + fl) + ";", "= " + f.replace("%s", S + fl) + ";") for fl in FL]
