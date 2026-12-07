"""Wave 53 (agent G4): fn_8043CA7C: colsim --greedy's two renumberings (case 0's doubled offset as a local declared before start; case 25's loop start numbered after the offset), on W53G4b 'three'."""
_h = {}
exec(open("probes/Game_gcaxSndVoice_W53G4b.py", encoding="utf-8").read(), _h)
SCORE = ["fn_8043CA7C"]
T = _h["REPL"]["three"]
G = "((GcaxSample *)sample)"
C0 = ("        u32 start = %s->m_offset * 2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + %s->m_loopStart);\n"
      "        u32 end = %s->m_offset * 2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + %s->m_end);\n"
      "        u32 current = %s->m_offset * 2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + %s->m_current);\n") % ((G,) * 6)
C0n = ("        u32 off2 = %s->m_offset * 2;\n"
       "        u32 start = off2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + %s->m_loopStart);\n"
       "        u32 end = off2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + %s->m_end);\n"
       "        u32 current = off2 + (lbl_805F1404->m_aramBanks[bank].m_address * 2 + %s->m_current);\n") % ((G,) * 4)
C25 = "        u32 start = lbl_805F1404->m_aramBanks[bank].m_address + (%s->m_loopStart + %s->m_offset);\n" % (G, G)
C25n = "        u32 start = lbl_805F1404->m_aramBanks[bank].m_address + (%s->m_offset + %s->m_loopStart);\n" % (G, G)
C25e = "        u32 end = lbl_805F1404->m_aramBanks[bank].m_address + (%s->m_end + %s->m_offset);\n" % (G, G)
C25en = "        u32 end = lbl_805F1404->m_aramBanks[bank].m_address + (%s->m_offset + %s->m_end);\n" % (G, G)
C25c = "        u32 current = lbl_805F1404->m_aramBanks[bank].m_address + (%s->m_current + %s->m_offset);\n" % (G, G)
C25cn = "        u32 current = lbl_805F1404->m_aramBanks[bank].m_address + (%s->m_offset + %s->m_current);\n" % (G, G)
REPL = {"three": T}
REPL["c0"] = T + [(C0, C0n)]
REPL["c25"] = T + [(C25, C25n)]
REPL["c25all"] = T + [(C25, C25n), (C25e, C25en), (C25c, C25cn)]
REPL["both"] = T + [(C0, C0n), (C25, C25n)]
REPL["bothall"] = T + [(C0, C0n), (C25, C25n), (C25e, C25en), (C25c, C25cn)]
REPL["c0_after"] = T + [(C0, C0n.replace("        u32 off2 = %s->m_offset * 2;\n" % G, "").replace("off2", "%s->m_offset * 2" % G, 0)), ]
P0 = "#pragma opt_common_subs off\nvoid fn_8043CA7C("
for pn, pr in (("prop", "#pragma opt_propagation off\n"), ("life", "#pragma opt_lifetimes off\n"), ("dead", "#pragma opt_dead_assignments off\n")):
    REPL["c0_" + pn] = REPL["c0"] + [(P0, pr + P0)]
    REPL["three_" + pn] = T + [(P0, pr + P0)]
    REPL["both_" + pn] = REPL["both"] + [(P0, pr + P0)]
