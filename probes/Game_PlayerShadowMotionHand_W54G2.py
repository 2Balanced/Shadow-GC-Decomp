# Wave 54 (agent G2): Load's first-loop body in an inline that is expanded (no inline calls inside:
# the player read through shared_ptr's public px), so the slot address is an expansion local
# (numbered above the back end's temporaries, research-notes wave 52 R2). Baseline: counter first (the committed 10-row form); lf_ = loader first.
NL = chr(10)
SCORE = ["Load__Q36Player6Shadow14MotionHandImplFv"]
LOAD = "void MotionHandImpl::Load() {"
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
def body(slot, selfp="self->"):
    b = BODY.replace("m_player->", selfp + "m_player.px->").replace("m_files", selfp + "m_files")
    if slot:
        b = b.replace("m_anims[i]", "s->m_anims[0]").replace("m_clumps[i]", "s->m_clumps[0]")
    else:
        b = b.replace("m_anims[i]", selfp + "m_anims[i]").replace("m_clumps[i]", selfp + "m_clumps[i]")
    return "".join(l[4:] + NL for l in b.rstrip(NL).split(NL))
def inl(name, params, pre, b):
    return "inline void " + name + "(" + params + ") {" + NL + pre + b + "}" + NL + NL
S = "    MotionHandImpl *s = (MotionHandImpl *)((u32 *)self + i);" + NL
REPL = {}
def add(name, fn, call, extra=None):
    r = [(LOAD, fn + LOAD), (BODY, call + NL)]
    if extra: r += extra
    REPL[name] = r
P = "MotionHandImpl *self, u32 i, void *loader, u32 *bones"
add("px_s", inl("LoadModel", P, S, body(True)), "        LoadModel(this, i, loader, bones);")
add("px_nos", inl("LoadModel", P, "", body(False)), "        LoadModel(this, i, loader, bones);")
PC = "MotionHandImpl *self, u32 i, void *loader, const u32 *bones"
add("px_s_cb", inl("LoadModel", PC, S, body(True)), "        LoadModel(this, i, loader, bones);")
SP = "    _stMtnPlayWork **anim = &self->m_anims[i];" + NL
bb = body(False).replace("self->m_anims[i]", "*anim")
add("px_anim", inl("LoadModel", P, SP, bb), "        LoadModel(this, i, loader, bones);")
SR = "    MotionHandImpl &s = *(MotionHandImpl *)((u32 *)self + i);" + NL
add("px_sref", inl("LoadModel", P, SR, body(True).replace("s->", "s.")), "        LoadModel(this, i, loader, bones);")
# no inline, player read through px in the loop (number control)
REPL["px_only"] = [(BODY, BODY.replace("m_player->", "m_player.px->"))]
CF = [("    u32 i;" + NL + "    void *loader = fn_800122D4();", "    void *loader = fn_800122D4();" + NL + "    u32 i;")]
for k in list(REPL):
    REPL["lf_" + k] = CF + REPL[k]
# wave 54 step 2: lf_px_s leaves s (v49) one off; colsim: s above 56, or the zero (v56), the player
# load (v60) or the hand-model address chain (v62..v68) numbered below 48.5, or one coalesced
# neighbour fewer.
B1 = body(True)
LFS = lambda fn: CF + [(LOAD, fn + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
def v(name, pre, b, params=P, call=None):
    r = CF + [(LOAD, inl("LoadModel", params, pre, b) + LOAD), (BODY, (call or "        LoadModel(this, i, loader, bones);") + NL)]
    REPL[name] = r
Z0 = "s->m_anims[0] = 0;"
v("z_param", S, B1.replace(Z0, "s->m_anims[0] = none;"), P + ", _stMtnPlayWork *none", "        LoadModel(this, i, loader, bones, 0);")
v("z_local1", "    _stMtnPlayWork *none = 0;" + NL + S, B1.replace(Z0, "s->m_anims[0] = none;"))
v("z_local2", S + "    _stMtnPlayWork *none = 0;" + NL, B1.replace(Z0, "s->m_anims[0] = none;"))
PL = "        if (self->m_player.px->m_motion != 0) {"
v("pl_local", S, B1.replace(PL, "        PlayerBase *player = self->m_player.px;" + NL + "        if (player->m_motion != 0) {").replace("fn_800AA584(self->m_player.px->m_motion)", "fn_800AA584(player->m_motion)"))
v("pl_motion", S, B1.replace(PL, "        Player::PlayerMotion *motion = self->m_player.px->m_motion;" + NL + "        if (motion != 0) {").replace("fn_800AA584(self->m_player.px->m_motion)", "fn_800AA584(motion)"))
HM = "        if (s_handModels[i].m_bone >= 0) {"
v("hm_ptr", S, B1.replace(HM, "        const UnkHandModel_804B36A0 *hm = &s_handModels[i];" + NL + "        if (hm->m_bone >= 0) {").replace("bones[s_handModels[i].m_bone]", "bones[hm->m_bone]"))
v("hm_ptr_top", S + "    const UnkHandModel_804B36A0 *hm = &s_handModels[i];" + NL, B1.replace(HM, "        if (hm->m_bone >= 0) {").replace("bones[s_handModels[i].m_bone]", "bones[hm->m_bone]"))
v("hm_bone", S, B1.replace(HM, "        s32 bone = s_handModels[i].m_bone;" + NL + "        if (bone >= 0) {").replace("bones[s_handModels[i].m_bone]", "bones[bone]"))
v("s_late", "    MotionHandImpl *s;" + NL, B1, P)  # placeholder fixed below
REPL["s_late"] = CF + [(LOAD, inl("LoadModel", P, "", "    MotionHandImpl *s = (MotionHandImpl *)((u32 *)self + i);" + NL + B1) + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
v("fi_local", S, B1.replace("        if (self->m_files.m_set1[i].m_index >= 0) {" + NL + "            s->m_clumps[0] = fn_8001277C(loader, self->m_files.m_set1[i].m_file, self->m_files.m_set1[i].m_index);",
    "        s32 index = self->m_files.m_set1[i].m_index;" + NL + "        if (index >= 0) {" + NL + "            s->m_clumps[0] = fn_8001277C(loader, self->m_files.m_set1[i].m_file, index);"))
# step 3: optimizer pragmas over Load on the expanded-inline forms (keep the zero / s as values)
UNL = "void MotionHandImpl::Unload() {"
PRAG = ["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction"]
for base in ["lf_px_s", "z_local1", "z_local2", "z_param", "pl_local"]:
    for pr in PRAG:
        r = list(REPL[base])
        r = r[:1] + [(r[1][0], r[1][1])] + r[2:]
        # put the pragma ahead of the inline (first replacement inserts the inline before LOAD)
        old, new = r[1]
        r[1] = (old, "#pragma " + pr + " off" + NL + new)
        r.append((UNL, "#pragma " + pr + " reset" + NL + UNL))
        REPL[base + "+" + pr] = r
# step 4: s as a parameter of the expansion, in each position
SA = "(MotionHandImpl *)((u32 *)this + i)"
PS = ["MotionHandImpl *self", "u32 i", "void *loader", "u32 *bones"]
AS = ["this", "i", "loader", "bones"]
for pos in range(5):
    ps = PS[:pos] + ["MotionHandImpl *s"] + PS[pos:]
    a = AS[:pos] + [SA] + AS[pos:]
    v("sp%d" % pos, "", B1, ", ".join(ps), "        LoadModel(" + ", ".join(a) + ");")
# s passed as a const pointer / reference
v("sp_ref", "", B1.replace("s->", "s."), "MotionHandImpl &s, MotionHandImpl *self, u32 i, void *loader, u32 *bones", "        LoadModel(*" + SA + ", this, i, loader, bones);")
# step 5: the whole first loop in an expanded inline (counter by reference/pointer, so each
# induction keeps its own li; wave 51 R5), s an expansion local
LOOPHEAD = "    for (i = 0; i < 5; i++) {" + NL
LOOPTAIL = "    }" + NL
def loopv(name, params, head, call, pre=S, bd=None, sdecl=True):
    b = bd if bd is not None else B1
    inner = "".join("    " + l + NL if l else NL for l in ((pre if sdecl else "") + b).rstrip(NL).split(NL))
    fn = "inline void LoadModels(" + params + ") {" + NL + head + inner + LOOPTAIL + "}" + NL + NL
    REPL[name] = CF + [(LOAD, fn + LOAD), (LOOPHEAD + BODY + LOOPTAIL, call + NL)]
loopv("loop_ref", "MotionHandImpl *self, u32 &i, void *loader, u32 *bones", LOOPHEAD, "    LoadModels(this, i, loader, bones);")
loopv("loop_ptr", "MotionHandImpl *self, u32 *pi, void *loader, u32 *bones", "    for (*pi = 0; *pi < 5; (*pi)++) {" + NL + "        u32 i = *pi;" + NL, "    LoadModels(this, &i, loader, bones);")
loopv("loop_own", "MotionHandImpl *self, void *loader, u32 *bones", "    for (u32 i = 0; i < 5; i++) {" + NL, "    LoadModels(this, loader, bones);")
loopv("loop_val", "MotionHandImpl *self, u32 i, void *loader, u32 *bones", LOOPHEAD, "    LoadModels(this, 0, loader, bones);")
loopv("loop_ref_nos", "MotionHandImpl *self, u32 &i, void *loader, u32 *bones", LOOPHEAD, "    LoadModels(this, i, loader, bones);", bd=body(False), sdecl=False)
# step 6: s from a nested inline inside the expanded body; extra params after s
SLOTF = ("inline MotionHandImpl *SlotOf(MotionHandImpl *self, u32 i) {" + NL +
         "    return (MotionHandImpl *)((u32 *)self + i);" + NL + "}" + NL + NL)
REPL["nest"] = CF + [(LOAD, SLOTF + inl("LoadModel", P, "    MotionHandImpl *s = SlotOf(self, i);" + NL, B1) + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
SLOTL = ("inline MotionHandImpl *SlotOf(MotionHandImpl *self, u32 i) {" + NL +
         "    MotionHandImpl *s = (MotionHandImpl *)((u32 *)self + i);" + NL + "    return s;" + NL + "}" + NL + NL)
REPL["nest_l"] = CF + [(LOAD, SLOTL + inl("LoadModel", P, "    MotionHandImpl *s = SlotOf(self, i);" + NL, B1) + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
REPL["nest_ret"] = CF + [(LOAD, SLOTF + inl("LoadModel", P, "", B1.replace("s->", "SlotOf(self, i)->")) + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
# step 7: inline locals are numbered upwards in declaration order (hm_ptr: s v48, hm v49), and
# colsim wants s above hm: declare the hand-model pointer ahead of s
HMD = "    const UnkHandModel_804B36A0 *hm = &s_handModels[i];" + NL
BHM = B1.replace(HM, "        if (hm->m_bone >= 0) {").replace("bones[s_handModels[i].m_bone]", "bones[hm->m_bone]")
v("hm_first", HMD + S, BHM)
v("hm_first_nc", HMD.replace("const UnkHandModel", "UnkHandModel").replace("= &s_handModels[i]", "= (UnkHandModel_804B36A0 *)&s_handModels[i]"), BHM)
REPL["hm_first_nc"] = CF + [(LOAD, inl("LoadModel", P, HMD.replace("const UnkHandModel", "UnkHandModel").replace("= &s_handModels[i]", "= (UnkHandModel_804B36A0 *)&s_handModels[i]") + S, BHM) + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
FE = "    const UnkMotionFile_800ADE78 *fe = &self->m_files.m_set1[i];" + NL
v("bone_first", "    s32 bone = s_handModels[i].m_bone;" + NL + S, B1.replace(HM, "        if (bone >= 0) {").replace("bones[s_handModels[i].m_bone]", "bones[bone]"))
v("pl_first", "    PlayerBase *player = self->m_player.px;" + NL + S, B1.replace("self->m_player.px->", "player->"))
v("hm_first_pl", HMD + "    PlayerBase *player = self->m_player.px;" + NL + S, BHM.replace("self->m_player.px->", "player->"))
# step 8: a local declared ahead of s but assigned where retail reads it (numbering only)
PLB = B1.replace(PL, "        player = self->m_player.px;" + NL + "        if (player->m_motion != 0) {").replace("fn_800AA584(self->m_player.px->m_motion)", "fn_800AA584(player->m_motion)")
v("pl_decl", "    PlayerBase *player;" + NL + S, PLB)
HMB = B1.replace(HM, "        hm = &s_handModels[i];" + NL + "        if (hm->m_bone >= 0) {").replace("bones[s_handModels[i].m_bone]", "bones[hm->m_bone]")
v("hm_decl", "    const UnkHandModel_804B36A0 *hm;" + NL + S, HMB)
BOB = B1.replace(HM, "        bone = s_handModels[i].m_bone;" + NL + "        if (bone >= 0) {").replace("bones[s_handModels[i].m_bone]", "bones[bone]")
v("bone_decl", "    s32 bone;" + NL + S, BOB)
MOB = B1.replace(PL, "        motion = self->m_player.px->m_motion;" + NL + "        if (motion != 0) {").replace("fn_800AA584(self->m_player.px->m_motion)", "fn_800AA584(motion)")
v("mo_decl", "    Player::PlayerMotion *motion;" + NL + S, MOB.replace("Player::Player", "Player"))
REPL["mo_decl"] = CF + [(LOAD, inl("LoadModel", P, "    PlayerMotion *motion;" + NL + S, MOB) + LOAD), (BODY, "        LoadModel(this, i, loader, bones);" + NL)]
