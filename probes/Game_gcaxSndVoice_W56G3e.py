"""Wave 56 (agent G3): fn_8043CA7C case 0 written as (address + offset) * 2 + field (nibble
addresses), every order; does the front end distribute the doubling?"""
import itertools
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
S = "((GcaxSample *)sample)->"
A1 = "lbl_805F1404->m_aramBanks[bank].m_address"
O1 = S + "m_offset"
def E(f): return "%sm_offset * 2 + %s%s + %s * 2" % (S, S, f, A1)
F = (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current"))
OLD = "".join("        u32 %s = %s;%s" % (v, E(f), NL) for v, f in F)
assert OLD in SRC
REPL = {"base": []}
for inner in ("ao", "oa"):
    sm = (A1 + " + " + O1) if inner == "ao" else (O1 + " + " + A1)
    for pos in ("pre", "post"):
        def e2(f):
            return ("(%s) * 2 + %s%s" if pos == "post" else "%s%s + (%s) * 2") % ((sm, S, f) if pos == "post" else (S, f, sm))
        REPL[inner + pos] = [(OLD, "".join("        u32 %s = %s;%s" % (v, e2(f), NL) for v, f in F))]
        REPL[inner + pos + "2"] = [(OLD, "".join("        u32 %s = %s;%s" % (v, e2(f).replace(") * 2", ") << 1"), NL) for v, f in F))]
REPL = {"base": []}
O2 = O1 + " * 2"
A2 = A1 + " * 2"
DECL = "        u32 start;" + NL + "        u32 end;" + NL + "        u32 current;" + NL
def asg(v, e): return "        %s = %s;%s" % (v, e, NL)
for nm, inner in (("oa", O2 + " + " + A2), ("ao", A2 + " + " + O2)):
    for onm, outer in (("fv", S + "m_loopStart + start"), ("vf", "start + " + S + "m_loopStart")):
        for rest in ("same", "split"):
            st = [asg("start", inner), asg("start", outer)]
            if rest == "same":
                st += [asg("end", E("m_end")), asg("current", E("m_current"))]
            else:
                st += [asg("end", inner), asg("end", outer.replace("start", "end").replace("m_loopStart", "m_end")),
                       asg("current", inner), asg("current", outer.replace("start", "current").replace("m_loopStart", "m_current"))]
            REPL[nm + onm + rest] = [(OLD, DECL + "".join(st))]
REPL = {"base": []}
for nm, inner in (("shsh", O1 + " << 1 + " + A1 + " << 1"), ("shsh2", "(" + O1 + " << 1) + (" + A1 + " << 1)"),
                  ("mush", O2 + " + (" + A1 + " << 1)"), ("shmu", "(" + O1 + " << 1) + " + A2),
                  ("addadd", O1 + " + " + O1 + " + (" + A1 + " + " + A1 + ")"), ("mu2", O2 + " + 2 * " + A1)):
    for onm, outer in (("fv", S + "m_loopStart + start"),):
        st = [asg("start", inner), asg("start", outer), asg("end", E("m_end")), asg("current", E("m_current"))]
        REPL[nm + onm] = [(OLD, DECL + "".join(st))]
