"""Wave 55 (agent G3): fn_8043CA7C after W55G3j psch: case 25's sums in every order and association
(colsim wants the offset loaded before the loop start)."""
import itertools
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\n"
A25 = "lbl_805F1404->m_aramBanks[bank].m_address"
O25 = "((GcaxSample *)sample)->m_offset"
def S(f): return "((GcaxSample *)sample)->" + f
FIELDS = {"start": "m_loopStart", "end": "m_end", "current": "m_current"}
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
        REPL[sh] = [(OLD25, NL.join(line25(v, f, sh) for v, f in FIELDS.items()))]
REPL = {}
LINES = [line25(v, f, "afoR") for v, f in FIELDS.items()]
for perm in itertools.permutations(range(3)):
    REPL["ord" + "".join(map(str, perm))] = [(OLD25, NL.join(LINES[i] for i in perm))]
# start written with the offset first only
REPL["s_oa"] = [(LINES[0], line25("start", "m_loopStart", "oafL"))]
REPL["s_aof"] = [(LINES[0], line25("start", "m_loopStart", "aofR"))]
REPL = {"base": []}
def mk(fmt):
    return NL.join("        u32 %s = %s;" % (v, fmt.format(a=A25, o=O25, f=S(f))) for v, f in FIELDS.items())
FORMS = {
 "c1": "(u32)({a} + {o}) + {f}",
 "c2": "(int)({a} + {o}) + {f}",
 "c3": "(s32)({a} + {o}) + (s32){f}",
 "c4": "{a} + (int){o} + {f}",
 "c5": "(int){a} + {o} + {f}",
 "c6": "{a} + {o} + (int){f}",
 "c7": "(u32)((int){a} + (int){o}) + {f}",
 "c8": "{f} + ({a} + {o})",
 "c9": "{f} + (u32)({a} + {o})",
 "c10": "(int){f} + ({a} + {o})",
 "c11": "{a} + ((int){f} + {o})",
 "c12": "{a} + ({f} + (int){o})",
}
for k, fmt in FORMS.items():
    REPL[k] = [(OLD25, mk(fmt))]
