"""Wave 53 (C3): fn_803B67C0 under opt_lifetimes off with the four loop counters as separate names
(groupings x declaration orders)."""
import itertools, os
SCORE = ["fn_803B67C0"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adxsjd.c"), encoding="utf-8").read()
A = "void fn_803B67C0(AdxsjdObj *sjd) {"
B = "void fn_803B6C6C(AdxsjdObj *sjd) {"
a = _s.index(A)
b = _s.index("\n}\n", a) + 3
FN = _s[a:b]
NL = "\r\n" if "\r\n" in FN else "\n"
parts = FN.split("for (i = 0; i < sjd->nch; i++) {")
assert len(parts) == 5
def build(names, decl):
    out = parts[0]
    for k in range(4):
        seg = parts[k + 1]
        key = NL + "        }" + NL if k in (0, 2) else NL + "            }" + NL
        e = seg.index(key)
        out += "for (%s = 0; %s < sjd->nch; %s++) {" % (names[k], names[k], names[k]) + seg[:e].replace("[i]", "[%s]" % names[k]) + seg[e:]
    old = "    ADXB adxb;" + NL + "    s32 i;" + NL + "    s32 n;" + NL + "    s32 m;" + NL + "    s32 len;" + NL
    assert old in out
    out = out.replace(old, "".join("    %s %s;%s" % ("ADXB" if d == "adxb" else "s32", d, NL) for d in decl))
    return out
LO = [(A, "#pragma opt_lifetimes off" + NL + A), (B, "#pragma opt_lifetimes reset" + NL + B)]
GROUPS = {"iiii": "iiii", "ijij": "ijij", "ijkl": "ijkl", "ijik": "ijik", "ijkj": "ijkj", "iijj": "iijj", "ijji": "ijji", "ijki": "ijki"}
REPL = {}
for g, names in GROUPS.items():
    cs = sorted(set(names), key=names.index)
    base = ["adxb"] + cs + ["n", "m", "len"]
    REPL[g] = [(FN, build(names, base))] + LO
    REPL[g + "_on"] = [(FN, build(names, base))]
