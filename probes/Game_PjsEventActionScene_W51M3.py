"""Wave 51 (M3): UnkEventModel::Update's second parts loop: alloctrace/colsim want the strength-
reduced part pointer (v49) numbered between the last two loop counters, or the second loop's
counter (v34) above it. The part through a declared local (ref/ptr) costs an instruction."""
import os
SCORE = ["Update__22UnkEventModel_80170A9CFff"]
F = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "upd.txt")).read()
FH = "void UnkEventModel_80170A9C::Update(float previous, float time) {\n"
L1 = "for (int i = 0; i < 32; i++)"
L2 = "    for (int i = 1; i < 20; i++) {\n        if (m_parts[i].m_clump != 0 && m_parts[i].m_motion != 0 && m_parts[i].m_currentMotion"
L3 = "    for (int i = 1; i < 20; i++) {\n        if (m_parts[i].m_clump != 0 && m_parts[i].m_motion != 0) {\n"
def f(*pairs):
    g = F
    for a, b in pairs:
        assert a in g, a
        g = g.replace(a, b)
    return [(F, g)]
TOP = (FH, FH + "    int i;\n")
def nl(x):
    return (x, x.replace("for (int i", "for (i"))
REPL = {
    "base": [],
    "i_top_all": f(TOP, nl(L1), nl(L2), nl(L3)),
    "i_top_23": f(TOP, nl(L2), nl(L3)),
    "i_top_2": f(TOP, nl(L2)),
    "i_top_3": f(TOP, nl(L3)),
    "i_top_12": f(TOP, nl(L1), nl(L2)),
}
# the second loop as an expanded inline member (its counter an inline local)
s = F.index(L2)
e = F.index("    if (m_morph != 0) {")
LOOP = F[s:e]
DECL = "    void Update(float previous, float time);\n"
INL = "inline void UnkEventModel_80170A9C::UpdatePartMotions_() {\n" + LOOP + "}\n\n"
REPL["inl_member"] = [(DECL, DECL + "    void UpdatePartMotions_();\n"), (F, INL + F.replace(LOOP, "    UpdatePartMotions_();\n"))]
INL2 = "inline void UpdatePartMotions2_(UnkEventModel_80170A9C *model) {\n" + LOOP.replace("m_parts[", "model->m_parts[") + "}\n\n"
REPL["inl_free"] = [(F, INL2 + F.replace(LOOP, "    UpdatePartMotions2_(this);\n"))]
# Show: colsim wants clump and partClump numbered above the offset temporary (v37): inline results
SH = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "show.txt")).read()
def sh(*pairs, pre=""):
    g = SH
    for a, b in pairs:
        assert a in g, a
        g = g.replace(a, b)
    return [(SH, pre + g)]
GC = "inline RpClump *ClumpOf_(RpClump *const &clump) { return clump; }\n"
REPL.update({
    "sh_res": sh(("RpClump *clump = m_clump;", "RpClump *clump = ClumpOf_(m_clump);"), ("RpClump *partClump = m_parts[i].m_clump;", "RpClump *partClump = ClumpOf_(m_parts[i].m_clump);"), pre=GC),
    "sh_res1": sh(("RpClump *clump = m_clump;", "RpClump *clump = ClumpOf_(m_clump);"), pre=GC),
    "sh_res2": sh(("RpClump *partClump = m_parts[i].m_clump;", "RpClump *partClump = ClumpOf_(m_parts[i].m_clump);"), pre=GC),
    "sh_top": sh(("    bool shown = false;\n", "    RpClump *clump;\n    RpClump *partClump;\n    bool shown = false;\n"), ("RpClump *clump = m_clump;", "clump = m_clump;"), ("RpClump *partClump = m_parts[i].m_clump;", "partClump = m_parts[i].m_clump;")),
})
SCORE = ["Update__22UnkEventModel_80170A9CFff", "Show__22UnkEventModel_80170A9CFv"]
PD = "struct UnkEventModelPart {\n"
MD = "    void Update(float previous, float time);\n"
REPL.update({
    "sh_get": sh(("RpClump *clump = m_clump;", "RpClump *clump = GetClump();"), ("RpClump *partClump = m_parts[i].m_clump;", "RpClump *partClump = m_parts[i].GetClump();")) + [(PD, PD + "    RpClump *GetClump() const { return m_clump; }\n"), (MD, MD + "    RpClump *GetClump() const { return m_clump; }\n")],
    "sh_getnc": sh(("RpClump *clump = m_clump;", "RpClump *clump = GetClump();"), ("RpClump *partClump = m_parts[i].m_clump;", "RpClump *partClump = m_parts[i].GetClump();")) + [(PD, PD + "    RpClump *GetClump() { return m_clump; }\n"), (MD, MD + "    RpClump *GetClump() { return m_clump; }\n")],
})
# ~UnkEventModel: retail copies the stored zero from the counter's zero (li r27,0; mr r28,r27) in
# the two 12-motion loops, and numbers the first loop's counter above the part offset.
DT = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "dt.txt")).read()
def dt(*pairs, pre=""):
    g = DT
    for a, b in pairs:
        assert a in g, a
        g = g.replace(a, b)
    return [(DT, pre + g)]
DL1 = "            void *world = fn_8046256C(m_parts[i].m_clump);\n            if (world != 0) {\n                fn_804623EC(world, m_parts[i].m_clump);"
DH = "UnkEventModel_80170A9C::~UnkEventModel_80170A9C() {\n"
L12a = "    if (m_motionState == 2) {\n        for (int i = 0; i < 12; i++) {"
L12b = "    for (int i = 0; i < 12; i++) {\n        if (m_motionStates[i] == 2"
REPL.update({
    "dt_get": dt(("m_parts[i].m_clump", "m_parts[i].GetClump()")),
    "dt_itop": dt((DH, DH + "    int i;\n"), (L12a, L12a.replace("int i", "i")), (L12b, L12b.replace("int i", "i")), ("    for (int i = 1; i < 20; i++) {\n        if (m_parts[i].m_clump != 0) {\n            void", "    for (i = 1; i < 20; i++) {\n        if (m_parts[i].m_clump != 0) {\n            void")),
    "dt_null": dt(("                m_motion = 0;\n", "                m_motion = (_stMtnPlayWork *)i;\n" if False else "                m_motion = NULL;\n"), ("            m_motions[i] = 0;\n", "            m_motions[i] = NULL;\n")),
})
SCORE = ["Update__22UnkEventModel_80170A9CFff", "Show__22UnkEventModel_80170A9CFv", "__dt__22UnkEventModel_80170A9CFv"]
DLOOP = "    for (int i = 1; i < 20; i++) {\n        if (m_parts[i].m_clump != 0) {\n            void *world = fn_8046256C(m_parts[i].m_clump);\n            if (world != 0) {\n                fn_804623EC(world, m_parts[i].m_clump);\n            }\n        }\n    }\n"
DBLK = "    if (field_0x2C != 0) {\n        void *world = fn_8046256C(field_0x2C);\n        if (world != 0) {\n            fn_804623EC(world, field_0x2C);\n        }\n    }\n"
def dtinl(body, call):
    return [(MD, MD + "    void RemovePartsZ_();\n")] + dt((body, call), pre="inline void UnkEventModel_80170A9C::RemovePartsZ_() {\n" + body + "}\n\n")
REPL.update({
    "dt_inl1": dtinl(DLOOP, "    RemovePartsZ_();\n"),
    "dt_inl2": dtinl(DBLK + DLOOP, "    RemovePartsZ_();\n"),
})
for pr in ["opt_common_subs", "opt_loop_invariants", "opt_propagation", "opt_lifetimes", "opt_dead_assignments", "opt_strength_reduction"]:
    r = dtinl(DLOOP, "    RemovePartsZ_();\n")
    a, b = r[-1]
    REPL["dt_inl1_" + pr] = r[:-1] + [(a, b.replace(DH, "#pragma %s off\n" % pr + DH) + "#pragma %s reset\n" % pr)]
REPL["dt_inl1_i0"] = dtinl(DLOOP, "    RemovePartsZ_();\n")
a, b = REPL["dt_inl1_i0"][-1]
REPL["dt_inl1_i0"][-1] = (a, b.replace("            m_motions[i] = 0;\n", "            m_motions[i] = (void *)0;\n").replace("                m_motion = 0;\n", "                m_motion = (_stMtnPlayWork *)0;\n"))
REPL["dt_inl1_intstore"] = dtinl(DLOOP, "    RemovePartsZ_();\n")
a, b = REPL["dt_inl1_intstore"][-1]
REPL["dt_inl1_intstore"][-1] = (a, b.replace("            m_motions[i] = 0;\n", "            *(int *)&m_motions[i] = 0;\n").replace("                m_motion = 0;\n", "                *(int *)&m_motion = 0;\n"))
LP2 = "        for (int i = 0; i < 12; i++) {\n            if (m_motion != 0) {\n                fn_8041B884(m_motion);\n                m_motion = 0;\n            }\n        }\n"
LP3 = "    for (int i = 0; i < 12; i++) {\n        if (m_motionStates[i] == 2 && m_motions[i] != 0) {\n            fn_80049B34(m_motions[i]);\n            m_motions[i] = 0;\n        }\n    }\n"
def dtinl3(which):
    r = [(MD, MD + "    void RemovePartsZ_();\n    void FreeA_();\n    void FreeB_();\n")]
    pre = "inline void UnkEventModel_80170A9C::RemovePartsZ_() {\n" + DLOOP + "}\n\n"
    pairs = [(DLOOP, "    RemovePartsZ_();\n")]
    if "a" in which:
        pre += "inline void UnkEventModel_80170A9C::FreeA_() {\n" + LP2.replace("\n        ", "\n    ")[4:] + "}\n\n"
        pairs.append((LP2, "        FreeA_();\n"))
    if "b" in which:
        pre += "inline void UnkEventModel_80170A9C::FreeB_() {\n" + LP3 + "}\n\n"
        pairs.append((LP3, "    FreeB_();\n"))
    return r + dt(*pairs, pre=pre)
REPL["dt_ia"] = dtinl3("a")
REPL["dt_ib"] = dtinl3("b")
REPL["dt_iab"] = dtinl3("ab")
G2 = "    if (m_motionState == 2) {\n" + LP2 + "    }\n"
CM = "    if (m_currentMotion >= 0) {\n        fn_804129D4(m_motionId);\n        m_currentMotion = -1;\n    }\n"
def dtinlx(blocks):
    r = [(MD, MD + "    void RemovePartsZ_();\n" + "".join("    void FreeX%d_();\n" % k for k in range(len(blocks))))]
    pre = "inline void UnkEventModel_80170A9C::RemovePartsZ_() {\n" + DLOOP + "}\n\n"
    pairs = [(DLOOP, "    RemovePartsZ_();\n")]
    for k, b in enumerate(blocks):
        pre += "inline void UnkEventModel_80170A9C::FreeX%d_() {\n" % k + b + "}\n\n"
        pairs.append((b, "    FreeX%d_();\n" % k))
    return r + dt(*pairs, pre=pre)
REPL["dt_g2_b"] = dtinlx([G2, LP3])
REPL["dt_g2cm3"] = dtinlx([G2 + CM + LP3])
REPL["dt_g2_cm3"] = dtinlx([G2, CM + LP3])
REPL["dt_g2cm_3"] = dtinlx([G2 + CM, LP3])
# fn_80170C58: retail colours start, name and scene first (19+ neighbours each), ours colours the
# counters first: the loop bodies as expanded inline functions (more values live across them).
C58 = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "c58.txt")).read()
B1 = """        UnkEventModel_80170A9C *model = scene->m_charas.m_models[i].m_model;
        if (model != 0) {
            RwFrame *const &frame = model->FindFrame(name);
            if (frame != 0 && start) {
                Mtx34f matrix;
                fn_8040C148(&matrix, &RefM(fn_800635A4(&frame->modelling)));
                fn_801D2B74(0, &matrix, id, 0);
            }
        }
"""
B2 = B1.replace("scene->m_charas.m_models[i].m_model", "scene->m_props.m_props[i].m_model")
assert B1 in C58 and B2 in C58
HA = """inline void StartEffectZ_(UnkEventModel_80170A9C *model, const char *name, bool start, int id) {
    if (model != 0) {
        RwFrame *const &frame = model->FindFrame(name);
        if (frame != 0 && start) {
            Mtx34f matrix;
            const Mtx34f &src = fn_800635A4(&frame->modelling);
            fn_8040C148(&matrix, &src);
            fn_801D2B74(0, &matrix, id, 0);
        }
    }
}
"""
REPL["c58_A"] = [(C58, HA + C58.replace(B1, "        StartEffectZ_(scene->m_charas.m_models[i].m_model, name, start, id);\n").replace(B2, "        StartEffectZ_(scene->m_props.m_props[i].m_model, name, start, id);\n"))]
REPL["c58_C"] = [(C58, C58.replace("fn_8040C148(&matrix, &RefM(fn_800635A4(&frame->modelling)));", "const Mtx34f &src = fn_800635A4(&frame->modelling);\n                fn_8040C148(&matrix, &src);"))]
SCORE = SCORE + ["fn_80170C58"]
L1H = "    for (u32 i = 0; i < 64; i++) {\n"
L2H = "    for (u32 i = 0; i < 32; i++) {\n"
LOOP1 = L1H + B1 + "    }\n"
LOOP2 = L2H + B2 + "    }\n"
assert LOOP1 in C58 and LOOP2 in C58
RW = ("fn_8040C148(&matrix, &RefM(fn_800635A4(&frame->modelling)));", "const Mtx34f &src = fn_800635A4(&frame->modelling);\n                fn_8040C148(&matrix, &src);")
def lf(nm, loop, mem, rw=True):
    body = loop.replace("scene->" + mem, "list->" + mem.split(".")[0][len(""):] if False else "list->" + mem)
    if rw:
        body = body.replace(*RW)
    return "inline void %s(TPjsEventActionScene *list, const char *name, bool start, int id) {\n" % nm + body + "}\n"
H1 = lf("StartCharaEffectsZ_", LOOP1, "m_charas.m_models[i].m_model")
H2 = lf("StartPropEffectsZ_", LOOP2, "m_props.m_props[i].m_model")
REPL["c58_L"] = [(C58, H1 + H2 + C58.replace(LOOP1, "    StartCharaEffectsZ_(scene, name, start, id);\n").replace(LOOP2, "    StartPropEffectsZ_(scene, name, start, id);\n"))]
REPL["c58_L1"] = [(C58, H1 + C58.replace(LOOP1, "    StartCharaEffectsZ_(scene, name, start, id);\n").replace(LOOP2, LOOP2.replace(*RW)))]
LP = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "lp.txt")).read()
LPI = """inline UnkEventModel_80170A9C *UnkEventCharaList_80172D4C::FindOwnerZ_(UnkEventCharaModel *model) {
    for (int j = 0; j < 64; j++) {
        UnkEventCharaModel *other = &m_models[j];
        if (other->m_name[0] != 0 && other != model && model->m_chara == other->m_chara &&
            other->m_part == 0) {
            return other->m_model;
        }
    }
    return 0;
}

void UnkEventCharaList_80172D4C::LinkParts() {
    for (int i = 0; i < 64; i++) {
        UnkEventCharaModel *model = &m_models[i];
        if (model->m_name[0] != 0 && model != 0) {
            UnkEventModel_80170A9C *target = FindOwnerZ_(model);
            if (target != 0) {
                model->m_model->Follow(target, 30);
            }
        }
    }
}
"""
REPL["lp_inl"] = [("    void LinkParts();\n", "    void LinkParts();\n    UnkEventModel_80170A9C *FindOwnerZ_(UnkEventCharaModel *model);\n"), (LP, LPI)]
SCORE = SCORE + ["LinkParts__26UnkEventCharaList_80172D4CFv"]
SA = "    SetAngles(m_mode.operator->(), Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));\n"
REPL["cam_named"] = [(SA, "    Vec2f angles(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n    SetAngles(m_mode.operator->(), angles);\n")]
REPL["cam_named_top"] = [(SA, "    angles = Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n    SetAngles(m_mode.operator->(), angles);\n"), ("void UnkEventCamera_80171F80::Update() {\n    Vec3f position;\n", "void UnkEventCamera_80171F80::Update() {\n    Vec3f position;\n    Vec2f angles;\n")]
SCORE = SCORE + ["Update__23UnkEventCamera_80171F80Fv"]
ST = "    if (!m_started) {\n        m_mode = fn_80009704(0, 0);\n        m_request = fn_801CED24(boost::shared_ptr<CameraMode>(m_mode), 0, 0, 0, 0, 0, 1);\n        m_started = 1;\n    }\n"
STI = "inline void UnkEventCamera_80171F80::StartZ_() {\n" + ST + "}\n\n"
CU = "void UnkEventCamera_80171F80::Update() {\n"
REPL["cam_start"] = [("    void Update();\n", "    void Update();\n    void StartZ_();\n"), (CU, STI + CU), (ST, "    StartZ_();\n")]
REPL["cam_copyinit"] = [(SA, "    Vec2f angles = Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n    SetAngles(m_mode.operator->(), angles);\n")]
REPL["cam_cref"] = [(SA, "    const Vec2f &angles = Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n    SetAngles(m_mode.operator->(), angles);\n")]
REPL["cam_direct"] = [(SA, "    fn_8000D968(m_mode.operator->(), &Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));\n")]
REPL["cam_byval"] = [("inline void SetAngles(CameraModeUser *mode, const Vec2f &angles) {", "inline void SetAngles(CameraModeUser *mode, Vec2f angles) {")]
LPC = "        if (other->m_name[0] != 0 && other != model && model->m_chara == other->m_chara &&\n                    other->m_part == 0) {"
LPC = "                if (other->m_name[0] != 0 && other != model && model->m_chara == other->m_chara &&\n                    other->m_part == 0) {"
assert LPC in LP
def lp(*pairs):
    g = LP
    for a, b in pairs:
        assert a in g, a
        g = g.replace(a, b)
    return [(LP, g)]
REPL["lp_mm"] = lp(("model != 0) {\n            UnkEventModel_80170A9C *target;\n", "model != 0) {\n            UnkEventModel_80170A9C *target;\n            int chara = model->m_chara;\n"), ("model->m_chara == other->m_chara", "chara == other->m_chara"))
REPL["lp_other_top"] = lp(("    for (int i = 0; i < 64; i++) {\n", "    UnkEventCharaModel *other;\n    for (int i = 0; i < 64; i++) {\n"), ("                UnkEventCharaModel *other = &m_models[j];", "                other = &m_models[j];"))
REPL["lp_ptr"] = lp(("                UnkEventCharaModel *other = &m_models[j];", "                UnkEventCharaModel *other = m_models + j;"))
REPL["lp_target_top"] = lp(("    for (int i = 0; i < 64; i++) {\n", "    UnkEventModel_80170A9C *target;\n    for (int i = 0; i < 64; i++) {\n"), ("            UnkEventModel_80170A9C *target;\n", ""))
