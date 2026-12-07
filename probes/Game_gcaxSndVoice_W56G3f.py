"""Wave 56 (agent G3): fn_8043CA7C case 25's inner add as offset + address (retail's operand
order) after the case 0 fix; variants that create the address before the offset."""
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
S = "((GcaxSample *)sample)->"
A1 = "lbl_805F1404->m_aramBanks[bank].m_address"
O1 = S + "m_offset"
OLD = "        start = %s + %s;%s        start = %sm_loopStart + start;%s" % (A1, O1, NL, S, NL)
assert OLD in SRC
REPL = {"base": []}
REPL["oa"] = [(OLD, OLD.replace(A1 + " + " + O1, O1 + " + " + A1))]
H25 = "    case 25: {" + NL + "        u16 format = " + S + "m_format;" + NL + "        u32 start;" + NL + "        u32 end;" + NL + "        u32 current;" + NL
assert H25 in SRC
B25 = OLD + "".join("        %s = %s + (%s%s + %s);%s" % (v, A1, S, f, O1, NL) for v, f in (("end", "m_end"), ("current", "m_current")))
assert H25 + B25 in SRC, B25
ZERO = "start = lbl_805F1404->m_aramZero;"
assert ZERO in SRC
REPL = {"base": []}
import itertools
DECLS = {"addr": "        u32 addr;" + NL, "g": "        GcaxGlobals *globals;" + NL, "fmt": "        u16 format;" + NL}
for order in itertools.permutations(("addr", "g", "fmt")):
    for zero in ("g", "lbl"):
        head = "    case 25: {" + NL + "".join(DECLS[d] for d in order) + "        u32 start;" + NL + "        u32 end;" + NL + "        u32 current;" + NL
        body = ("        format = %sm_format;%s        globals = lbl_805F1404;%s        addr = globals->m_aramBanks[bank].m_address;%s" % (S, NL, NL, NL) +
                "        start = %s + addr;%s        start = %sm_loopStart + start;%s" % (O1, NL, S, NL) +
                "".join("        %s = addr + (%s%s + %s);%s" % (v, S, f, O1, NL) for v, f in (("end", "m_end"), ("current", "m_current"))))
        r = [(H25 + B25, head + body)]
        if zero == "g":
            # only the case 25 occurrence (the last one in the file)
            r.append(("lbl_805F1404->m_aramZero;" + NL + "        }" + NL + "        mix[0x1C] = format;" + NL + "        mix[0x1D] = 25;",
                      "globals->m_aramZero;" + NL + "        }" + NL + "        mix[0x1C] = format;" + NL + "        mix[0x1D] = 25;"))
        REPL["_".join(order) + "_" + zero] = r
