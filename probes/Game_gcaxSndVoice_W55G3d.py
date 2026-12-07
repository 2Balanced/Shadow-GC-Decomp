"""Wave 55 (agent G3): fn_8043CA7C, sample address split (W55G3 'f'); case 0's three sums in every
order and association."""
import itertools
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
OLD = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);"
SPLIT = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);" + NL + "    sample += *(u32 *)region * sizeof(GcaxSample);"
O = "((GcaxSample *)sample)->m_offset * 2"
A = "lbl_805F1404->m_aramBanks[bank].m_address * 2"
def S(f):
    return "((GcaxSample *)sample)->" + f
FIELDS = {"start": "m_loopStart", "end": "m_end", "current": "m_current"}
def line(var, f, shape):
    t = {"o": O, "a": A, "f": S(f)}
    x, y, z = shape[0], shape[1], shape[2]
    if shape[3] == "L":
        e = "%s + %s + %s" % (t[x], t[y], t[z])
    else:
        e = "%s + (%s + %s)" % (t[x], t[y], t[z])
    return "        u32 %s = %s;" % (var, e)
OLDC0 = NL.join(line(v, f, "oafR") for v, f in FIELDS.items())
REPL = {}
for p in itertools.permutations("oaf"):
    for assoc in "LR":
        sh = "".join(p) + assoc
        REPL[sh] = [(OLD, SPLIT), (OLDC0, NL.join(line(v, f, sh) for v, f in FIELDS.items()))]
