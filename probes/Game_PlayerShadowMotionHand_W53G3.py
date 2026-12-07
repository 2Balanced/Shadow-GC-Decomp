# Wave 53 (agent G3): Load's first-loop address (this + i * 4) as a back-end value instead of the
# optimizer's common subexpression (colsim: numbered above 57): the two arrays indexed through
# differently typed index expressions so the front end does not unite them.
NL = chr(10)
SCORE = ["Load__Q36Player6Shadow14MotionHandImplFv"]
A = "m_anims[i]"
C = "m_clumps[i]"
REPL = {
  "h1": [(A, "m_anims[(int)i]")],
  "h2": [(C, "m_clumps[(int)i]")],
  "h3": [(A, "m_anims[(s32)i]"), (C, "m_clumps[(u32)i]")],
  "h4": [("m_anims[i] = 0;", "m_anims[(int)i] = 0;")],
  "h5": [("m_anims[i] = fn_8041B908", "m_anims[(int)i] = fn_8041B908")],
}
LF = [("    u32 i;" + NL + "    void *loader = fn_800122D4();", "    void *loader = fn_800122D4();" + NL + "    u32 i;")]
REPL["lf"] = LF
REPL["lf_h5"] = LF + REPL["h5"]
LOAD = "void MotionHandImpl::Load() {"
REPL["lf_h1"] = LF + REPL["h1"]
REPL["lf_h2"] = LF + REPL["h2"]
REPL["lf_h3"] = LF + REPL["h3"]
REPL["lf_h4"] = LF + REPL["h4"]
REPL["lf_cse"] = LF + [(LOAD, "#pragma opt_common_subs off" + NL + LOAD)]
REPL["lf_h5b"] = LF + [("m_anims[i] = fn_8041B908", "*(m_anims + i) = fn_8041B908")]
REPL["lf_h5c"] = LF + [("m_anims[i] = fn_8041B908", "m_anims[i + 0] = fn_8041B908")]
BONE = ("            if (s_handModels[i].m_bone >= 0) {" + NL +
        "                m_anims[i] = fn_8041B908(bones[s_handModels[i].m_bone], 1);" + NL + "            }")
REPL["lf_bone"] = LF + [(BONE, "            s32 bone = s_handModels[i].m_bone;" + NL + "            if (bone >= 0) {" + NL +
        "                m_anims[i] = fn_8041B908(bones[bone], 1);" + NL + "            }")]
REPL["lf_bonec"] = LF + [(BONE, "            const HandModel *hm = &s_handModels[i];" + NL + "            if (hm->m_bone >= 0) {" + NL +
        "                m_anims[i] = fn_8041B908(bones[hm->m_bone], 1);" + NL + "            }")]
REPL["lf_bonet"] = LF + [(BONE, "            if (s_handModels[i].m_bone >= 0) {" + NL +
        "                u32 bone = bones[s_handModels[i].m_bone];" + NL + "                m_anims[i] = fn_8041B908(bone, 1);" + NL + "            }")]
BODY = """        m_anims[i] = 0;
        if (m_files.m_set1[i].m_index >= 0) {
            m_clumps[i] = fn_8001277C(loader, m_files.m_set1[i].m_file, m_files.m_set1[i].m_index);
        }
        if (m_clumps[i] != 0) {
            m_clumps[i] = fn_80457090(m_clumps[i]);
            if (m_player->m_motion != 0) {
                fn_80038198(m_clumps[i], fn_800AA584(m_player->m_motion));
            }
            if (s_handModels[i].m_bone >= 0) {
                m_anims[i] = fn_8041B908(bones[s_handModels[i].m_bone], 1);
            }
        }
"""
SLOT = ("inline MotionHandImpl *SlotOf(MotionHandImpl *self, u32 i) {" + NL +
        "    MotionHandImpl *s = (MotionHandImpl *)((u32 *)self + i);" + NL + "    return s;" + NL + "}" + NL + NL)
B2 = BODY.replace("m_anims[i]", "s->m_anims[0]").replace("m_clumps[i]", "s->m_clumps[0]")
REPL["lf_slot"] = LF + [(LOAD, SLOT + LOAD), (BODY, "        MotionHandImpl *s = SlotOf(this, i);" + NL + B2)]
REPL["slot"] = [(LOAD, SLOT + LOAD), (BODY, "        MotionHandImpl *s = SlotOf(this, i);" + NL + B2)]
REPL["lf_slot_d"] = LF + [(BODY, "        MotionHandImpl *s = (MotionHandImpl *)((u32 *)this + i);" + NL + B2)]
B3 = B2.replace("m_files", "self->m_files").replace("m_player", "self->m_player").replace("        ", "    ", 1)
B3 = "".join(l[4:] + NL if l.startswith("        ") else l + NL for l in B2.rstrip(NL).split(NL)).replace("m_files", "self->m_files").replace("m_player", "self->m_player")
LM = ("inline void LoadModel(MotionHandImpl *self, u32 i, void *loader, u32 *bones) {" + NL +
      "    MotionHandImpl *s = (MotionHandImpl *)((u32 *)self + i);" + NL + B3 + "}" + NL + NL)
LMB = ("inline void LoadModelB(MotionHandImpl *self, u32 i, void *loader, u32 *bones) {" + NL +
      "    MotionHandImpl *s = SlotOf(self, i);" + NL + B3 + "}" + NL + NL)
REPL["lf_lm"] = LF + [(LOAD, LM + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
REPL["lf_lmb"] = LF + [(LOAD, SLOT + LMB + LOAD), (BODY, "        LoadModelB(this, i, loader, bones);" + NL)]
REPL["lm"] = [(LOAD, LM + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
REPL["lf_lm_big"] = LF + [(LOAD, "#pragma push" + NL + "#pragma inline_max_size(4096)" + NL + LM + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL),
                          ("void MotionHandImpl::Unload() {", "#pragma pop" + NL + "void MotionHandImpl::Unload() {")]
