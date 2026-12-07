"""Wave 56 (agent G3): fn_8043CA7C case 25: colsim wants the loop start loaded after the offset."""
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
S = "((GcaxSample *)sample)->"
A = "lbl_805F1404->m_aramBanks[bank].m_address"
HEAD = "    case 25: {" + NL + "        u16 format = " + S + "m_format;" + NL
assert HEAD in SRC
def L(var, f, e): return "        u32 %s = %s;%s" % (var, e.format(f=S + f), NL)
OLD = "".join(L(v, f, A + " + ({f} + " + S + "m_offset)") for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current")))
assert OLD in SRC, OLD
REPL = {"base": []}
def body(e, pre=""):
    return [(HEAD + OLD, HEAD + pre + "".join(L(v, f, e) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current"))))]
# offset as a block local
REPL["offloc"] = body(A + " + ({f} + offset)", "        u32 offset = " + S + "m_offset;" + NL)
REPL["offloc2"] = body("{f} + (offset + " + A + ")", "        u32 offset = " + S + "m_offset;" + NL)
REPL["offloc3"] = body("{f} + (" + A + " + offset)", "        u32 offset = " + S + "m_offset;" + NL)
# address as a block local
REPL["adrloc"] = body("addr + ({f} + " + S + "m_offset)", "        u32 addr = " + A + ";" + NL)
REPL["adrloc2"] = body("{f} + (" + S + "m_offset + addr)", "        u32 addr = " + A + ";" + NL)
REPL["adrloc3"] = body("{f} + (addr + " + S + "m_offset)", "        u32 addr = " + A + ";" + NL)
# bank pointer
REPL["bankp"] = body("bk->m_address + ({f} + " + S + "m_offset)", "        GcaxAramBank *bk = &lbl_805F1404->m_aramBanks[bank];" + NL)
REPL = {"base": []}
def body2(lines, pre="", post=""):
    return [(HEAD + OLD, HEAD.replace("        u16 format", pre + "        u16 format") + post + "".join(lines))]
LS = "        u32 loopStart = " + S + "m_loopStart;" + NL
SL = L("start", "m_loopStart", A + " + (loopStart + " + S + "m_offset)")
EL = L("end", "m_end", A + " + ({f} + " + S + "m_offset)")
CL = L("current", "m_current", A + " + ({f} + " + S + "m_offset)")
REPL["ls_after"] = body2([SL, EL, CL], post=LS)
REPL["ls_before"] = body2([SL, EL, CL], pre=LS)
REPL["ls_decl"] = body2([SL, EL, CL], post="        u32 loopStart;" + NL + "        loopStart = " + S + "m_loopStart;" + NL)
SL2 = L("start", "m_loopStart", "loopStart + (" + S + "m_offset + " + A + ")")
REPL["ls_after2"] = body2([SL2, EL, CL], post=LS)
PO = ("#pragma opt_common_subs off" + NL + "void fn_8043CA7C(", "#pragma opt_common_subs off" + NL + "#pragma opt_propagation off" + NL + "void fn_8043CA7C(")
PR = ("#pragma opt_common_subs reset" + NL, "#pragma opt_common_subs reset" + NL + "#pragma opt_propagation reset" + NL)
REPL = {"base": [], "prop": [PO, PR]}
REPL["ls_after_prop"] = body2([SL, EL, CL], post=LS) + [PO, PR]
REPL["ls_before_prop"] = body2([SL, EL, CL], pre=LS) + [PO, PR]
REPL = {"base": []}
O_ = S + "m_offset"
def split(var, f, inner, outer):
    return "        u32 %s = %s;%s        %s = %s;%s" % (var, inner, NL, var, outer.format(v=var, f=S + f), NL)
for nm, inner in (("oa", O_ + " + " + A), ("ao", A + " + " + O_)):
    for onm, outer in (("fv", "{f} + {v}"), ("vf", "{v} + {f}")):
        REPL["s_" + nm + onm] = body2([split("start", "m_loopStart", inner, outer), EL, CL])
        REPL["all_" + nm + onm] = body2([split(v, f, inner, outer) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current"))])
    REPL["s_" + nm + "pe"] = body2(["        u32 start = %s;%s        start += %sm_loopStart;%s" % (inner, NL, S, NL), EL, CL])
REPL = {"base": []}
DECL = "        u32 start;" + NL + "        u32 end;" + NL + "        u32 current;" + NL
def asg(var, e): return "        %s = %s;%s" % (var, e, NL)
def body3(stmts):
    return [(HEAD + OLD, HEAD + DECL + "".join(stmts))]
E2 = asg("end", A + " + (" + S + "m_end + " + O_ + ")")
C2 = asg("current", A + " + (" + S + "m_current + " + O_ + ")")
REPL["decl"] = body3([asg("start", A + " + (" + S + "m_loopStart + " + O_ + ")"), E2, C2])
for nm, inner in (("oa", O_ + " + " + A), ("ao", A + " + " + O_)):
    for onm, outer in (("fv", "{f} + {v}"), ("vf", "{v} + {f}")):
        def sp(v, f): return asg(v, inner) + asg(v, outer.format(v=v, f=S + f))
        REPL["s_" + nm + onm] = body3([sp("start", "m_loopStart"), E2, C2])
        REPL["all_" + nm + onm] = body3([sp(v, f) for v, f in (("start", "m_loopStart"), ("end", "m_end"), ("current", "m_current"))])
    REPL["s_" + nm + "pe"] = body3([asg("start", inner), "        start += %sm_loopStart;%s" % (S, NL), E2, C2])
R2 = {}
for k, v in REPL.items():
    R2[k] = v
    R2[k + "_P"] = v + [PO, PR]
REPL = R2
PL = ("#pragma opt_common_subs off" + NL + "void fn_8043CA7C(", "#pragma opt_common_subs off" + NL + "#pragma opt_propagation off" + NL + "#pragma opt_lifetimes off" + NL + "void fn_8043CA7C(")
PLR = ("#pragma opt_common_subs reset" + NL, "#pragma opt_common_subs reset" + NL + "#pragma opt_propagation reset" + NL + "#pragma opt_lifetimes reset" + NL)
PL1 = ("#pragma opt_common_subs off" + NL + "void fn_8043CA7C(", "#pragma opt_common_subs off" + NL + "#pragma opt_lifetimes off" + NL + "void fn_8043CA7C(")
PLR1 = ("#pragma opt_common_subs reset" + NL, "#pragma opt_common_subs reset" + NL + "#pragma opt_lifetimes reset" + NL)
R3 = {}
for k, v in REPL.items():
    if k.endswith("_P"):
        continue
    R3[k + "_PL"] = v + [PL, PLR]
    R3[k + "_L"] = v + [PL1, PLR1]
REPL = R3
