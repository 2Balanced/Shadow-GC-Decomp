"""Wave 55 (agent G3): fn_8043CA7C: the cases' start/end/current (and format) as function-level
locals shared by the three cases (colsim wants case 0's end numbered as a later web)."""
import itertools, re
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\n"
L = {}
for ln in SRC.split(NL):
    m = re.match(r"        (u32|u16) (start|end|current|format)( = .*;|;)$", ln)
    if m: L.setdefault(m.group(2), []).append(ln)
def strip(ln):
    m = re.match(r"        (u32|u16) (\w+)( = (.*);|;)$", ln)
    return ("        %s = %s;" % (m.group(2), m.group(4))) if m.group(4) else ""
REPL = {"base": []}
TOP = "    int curveIndex;" + NL
for which in (("end",), ("start", "end", "current"), ("start",), ("current",), ("end", "current"), ("start", "end")):
    for casesel in ("all", "0only"):
        rep = []
        for v in which:
            lines = L[v] if casesel == "all" else L[v][:1]
            for ln in lines:
                s = strip(ln)
                rep.append((ln + NL, (s + NL) if s else ""))
        decl = "".join("    u32 %s;%s" % (v, NL) for v in which)
        for pos in ("after", "before"):
            r2 = list(rep) + [(TOP, TOP + decl) if pos == "after" else ("    u8 *r = (u8 *)region;" + NL, "    u8 *r = (u8 *)region;" + NL + decl)]
            REPL["%s_%s_%s" % ("".join(w[0] for w in which), casesel, pos)] = r2
