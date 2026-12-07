"""Wave 56 (agent G3): fn_8043CA7C case 25: the 3-term forms, to read the emitted add tree and the
load colours (calibrating the front end's operand ordering)."""
import itertools
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
S = "((GcaxSample *)sample)->"
A = "lbl_805F1404->m_aramBanks[bank].m_address"
O_ = S + "m_offset"
def L(var, f, e): return "        u32 %s = %s;%s" % (var, e.format(f=S + f), NL)
OLD = "".join(L(v, f, A + " + ({f} + " + O_ + ")") for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current")))
assert OLD in SRC
REPL = {}
T = {"a": A, "o": O_, "f": "{f}"}
for p in itertools.permutations("aof"):
    for assoc in "LR":
        x, y, z = (T[c] for c in p)
        e = ("%s + %s + %s" if assoc == "L" else "%s + (%s + %s)") % (x, y, z)
        REPL["".join(p) + assoc] = [(OLD, "".join(L(v, f, e) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current"))))]
REPL = {}
CASTS = {"n": "%s", "i": "(int)%s", "s": "(s32)%s"}
for p in itertools.permutations("aof"):
    for assoc in "LR":
        for ca in "ni":
            for co in "ni":
                for cf in "ni":
                    if ca + co + cf == "nnn":
                        continue
                    T2 = {"a": CASTS[ca] % A, "o": CASTS[co] % O_, "f": CASTS[cf] % "{f}"}
                    x, y, z = (T2[c] for c in p)
                    e = ("%s + %s + %s" if assoc == "L" else "%s + (%s + %s)") % (x, y, z)
                    REPL["".join(p) + assoc + ca + co + cf] = [(OLD, "".join(L(v, f, e) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current"))))]
