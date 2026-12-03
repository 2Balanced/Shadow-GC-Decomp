"""Wave 51 (M1): fn_8041ED8C: own variables per loop (the init loop's counter and index, the
rotation loop's index, the blend loop's counter and index), each in every declaration slot."""
import re
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
s = SRC.index('extern "C" void fn_8041ED8C(void *data) {')
e = SRC.index(chr(10) + "}" + chr(10), s) + 3
FN = SRC[s:e]
def ren(text, pairs):
    for a, b in pairs:
        text = re.sub(r"\b%s\b" % a, b, text)
    return text
BS = FN.index("{\n") + 2
BE = FN.index("\n\n", BS) + 1
decls = FN[BS:BE].splitlines(True)
I0 = FN.index("    for (i = 0; i < list->m_count; i++) {"); I1 = FN.index("    fn_8040C204(lbl_805F13A8);", I0)
N0 = FN.index("    for (n = 0;"); N1 = FN.index("    do {", N0)
M0 = FN.index("        for (m = 0;"); M1 = FN.index("    } while (again);", M0)
REGIONS = {"c": ((I0, I1), [("i", "c")], "int c;"), "ii": ((I0, I1), [("index", "ii")], "int ii;"),
           "ni": ((N0, N1), [("index", "ni")], "int ni;"), "mi": ((M0, M1), [("index", "mi")], "int mi;")}
REPL = {}
for key, ((a, b), pairs, d) in REGIONS.items():
    for slot in range(len(decls) + 1):
        f = FN[:a] + ren(FN[a:b], pairs) + FN[b:]
        dd = list(decls); dd.insert(slot, "    %s\n" % d)
        REPL["%s%02d" % (key, slot)] = [(FN, f[:BS] + "".join(dd) + f[BE:])]
SCORE = ["fn_8041ED8C"]
