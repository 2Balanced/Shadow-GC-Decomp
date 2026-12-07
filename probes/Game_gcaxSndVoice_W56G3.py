"""Wave 56 (agent G3): fn_8043CA7C case 0: colsim wants the end sum numbered among the end
statement's back-end temporaries (after the end field's load)."""
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
S = "((GcaxSample *)sample)->"
A = "lbl_805F1404->m_aramBanks[bank].m_address * 2"
def E(f): return "%sm_offset * 2 + %s%s + %s" % (S, S, f, A)
LEND = "        u32 end = " + E("m_end") + ";" + NL
assert LEND in SRC
HI = "        mix[0x20] = end >> 0x10;" + NL + "        mix[0x21] = end;" + NL
assert HI in SRC
REPL = {"base": []}
REPL["reg"] = [(LEND, LEND.replace("u32 end", "register u32 end"))]
REPL["asgexpr"] = [(LEND, "        u32 end;" + NL), (HI, "        mix[0x20] = (end = " + E("m_end") + ") >> 0x10;" + NL + "        mix[0x21] = end;" + NL)]
REPL["asgexpr2"] = [(LEND, "        u32 end;" + NL), (HI, "        mix[0x21] = end = " + E("m_end") + ";" + NL.join(["", "        mix[0x20] = end >> 0x10;", ""]))]
REPL["noend"] = [(LEND, ""), (HI, "        mix[0x20] = (" + E("m_end") + ") >> 0x10;" + NL + "        mix[0x21] = " + E("m_end") + ";" + NL)]
REPL["vol"] = [(LEND, LEND.replace("u32 end", "u32 end;" + NL + "        end").replace("        u32 end;", "        u32 end;"))]
REPL = {"base": []}
ANCH = "#pragma opt_common_subs off" + NL + "void fn_8043CA7C("
INL = ("static inline u32 Sum3(u32 x, u32 y, u32 z) {" + NL + "    return x + y + z;" + NL + "}" + NL +
       "static inline u32 Ret(u32 x) {" + NL + "    return x;" + NL + "}" + NL +
       "static inline u32 Adpcm(GcaxSample *s, u32 f, int bk) {" + NL + "    return s->m_offset * 2 + f + lbl_805F1404->m_aramBanks[bk].m_address * 2;" + NL + "}" + NL)
X = [(ANCH, INL + ANCH)]
REPL["sum3"] = X + [(LEND, "        u32 end = Sum3(%sm_offset * 2, %sm_end, %s);%s" % (S, S, A, NL))]
REPL["ret"] = X + [(LEND, "        u32 end = Ret(" + E("m_end") + ");" + NL)]
REPL["adpcm"] = X + [(LEND, "        u32 end = Adpcm((GcaxSample *)sample, %sm_end, bank);%s" % (S, NL))]
REPL["adpcm2"] = X + [(LEND, "        u32 end = Adpcm((GcaxSample *)sample, ((GcaxSample *)sample)->m_end, bank);" + NL)]
PL = (ANCH, "#pragma opt_common_subs off" + NL + "#pragma opt_propagation off" + NL + "#pragma opt_lifetimes off" + NL + "void fn_8043CA7C(")
PLR = ("#pragma opt_common_subs reset" + NL, "#pragma opt_common_subs reset" + NL + "#pragma opt_propagation reset" + NL + "#pragma opt_lifetimes reset" + NL)
P1 = (ANCH, "#pragma opt_common_subs off" + NL + "#pragma opt_propagation off" + NL + "void fn_8043CA7C(")
P1R = ("#pragma opt_common_subs reset" + NL, "#pragma opt_common_subs reset" + NL + "#pragma opt_propagation reset" + NL)
# case 25 fix found in W56G3b (s_aofv_PL)
H25 = "    case 25: {" + NL + "        u16 format = " + S + "m_format;" + NL
O25 = "".join("        u32 %s = %s + (%s%s + %sm_offset);%s" % (v, A.replace(" * 2", ""), S, f, S, NL) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current")))
assert H25 + O25 in SRC
A1 = A.replace(" * 2", "")
N25 = (H25 + "        u32 start;" + NL + "        u32 end;" + NL + "        u32 current;" + NL +
       "        start = %s + %sm_offset;%s        start = %sm_loopStart + start;%s" % (A1, S, NL, S, NL) +
       "        end = %s + (%sm_end + %sm_offset);%s" % (A1, S, S, NL) +
       "        current = %s + (%sm_current + %sm_offset);%s" % (A1, S, S, NL))
FIX25 = [(H25 + O25, N25)]
R = {}
for k, v in list(REPL.items()):
    R[k + "_PL"] = v + [PL, PLR] + FIX25
    R[k + "_P"] = v + [P1, P1R]
REPL = R
REPL = {"base": []}
for nm, ty in (("ui", "unsigned int"), ("ul", "unsigned long"), ("int", "int"), ("long", "long"), ("s32", "s32"), ("vptr", "u8 *")):
    if ty == "u8 *":
        REPL["t_" + nm] = [(LEND, "        u8 *end = (u8 *)(" + E("m_end") + ");" + NL), (HI, "        mix[0x20] = (u32)end >> 0x10;" + NL + "        mix[0x21] = (u32)end;" + NL)]
    else:
        REPL["t_" + nm] = [(LEND, LEND.replace("u32 end", ty + " end"))]
for nm, c in (("ci", "(int)"), ("cui", "(unsigned int)"), ("cl", "(long)"), ("cs", "(s32)"), ("cu16p", "(u32)(u16 *)"), ("cvp", "(u32)(void *)")):
    REPL["c_" + nm] = [(LEND, "        u32 end = " + c + "(" + E("m_end") + ");" + NL)]
R = {}
for k, v in list(REPL.items()):
    R[k + "_PL"] = v + [PL, PLR] + FIX25
    R[k] = v
REPL = R
