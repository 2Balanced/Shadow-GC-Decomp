"""Wave 55 (agent G3): fn_8043CA7C on W55G3d's ofaL (sample split, case 0 as (o + f) + a); case 25's
sums in every order and association."""
import itertools
SCORE = ["fn_8043CA7C"]
exec(open("probes/Game_gcaxSndVoice_W55G3d.py", encoding="utf-8").read().split("REPL = {}")[0])
BASE = [(OLD, SPLIT), (OLDC0, NL.join(line(v, f, "ofaL") for v, f in FIELDS.items()))]
A25 = "lbl_805F1404->m_aramBanks[bank].m_address"
O25 = "((GcaxSample *)sample)->m_offset"
def line25(var, f, shape):
    t = {"o": O25, "a": A25, "f": S(f)}
    x, y, z = shape[:3]
    e = ("%s + %s + %s" if shape[3] == "L" else "%s + (%s + %s)") % (t[x], t[y], t[z])
    return "        u32 %s = %s;" % (var, e)
OLD25 = NL.join(line25(v, f, "afoR") for v, f in FIELDS.items())
assert OLD25 in SRC
REPL = {}
for p in itertools.permutations("oaf"):
    for assoc in "LR":
        sh = "".join(p) + assoc
        REPL[sh] = BASE + [(OLD25, NL.join(line25(v, f, sh) for v, f in FIELDS.items()))]
