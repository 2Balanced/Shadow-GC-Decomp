"""Wave 53 (G2): UnkEventCamera::Update's stack slots (Vec2f above the pointer temporaries)."""
SCORE = ["Update__23UnkEventCamera_80171F80Fv"]
SA = "    SetAngles(m_mode.operator->(), Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));\n"
UH = "void UnkEventCamera_80171F80::Update() {\n"
UE = "        m_finished = 1;\n    }\n}\n"
NAMED = "    Vec2f angles(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n"
DI = ("#pragma dont_inline on\n" + UH, )
REPL = {
    "base": [],
    "di_named_direct": [(UH, "#pragma dont_inline on\n" + UH), (UE, UE + "#pragma dont_inline reset\n"),
                        (SA, NAMED + "    fn_8000D968(m_mode.operator->(), &angles);\n")],
    "di_named_set": [(UH, "#pragma dont_inline on\n" + UH), (UE, UE + "#pragma dont_inline reset\n"),
                     (SA, NAMED + "    SetAngles(m_mode.operator->(), angles);\n")],
    "di_base": [(UH, "#pragma dont_inline on\n" + UH), (UE, UE + "#pragma dont_inline reset\n"),
                (SA, "    fn_8000D968(m_mode.operator->(), &Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));\n")],
    "id0_named_set": [(UH, "#pragma inline_depth(0)\n" + UH), (UE, UE + "#pragma inline_depth(1)\n"),
                     (SA, NAMED + "    SetAngles(m_mode.operator->(), angles);\n")],
}
SI = "inline void SetAngles(CameraModeUser *mode, const Vec2f &angles) {"
MK = "inline Vec2f MakeVec2fZ(float x, float y) {\n    return Vec2f(x, y);\n}\n\ninline Vec2f AnglesOfZ(const float *deg) {\n    return Vec2f(DegToRad(deg[0]), DegToRad(deg[1]));\n}\n\n"
REPL.update({
    "mk_named": [(SI, MK + SI), (SA, "    Vec2f angles = MakeVec2fZ(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n    SetAngles(m_mode.operator->(), angles);\n")],
    "mk_named2": [(SI, MK + SI), (SA, "    Vec2f angles(MakeVec2fZ(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));\n    SetAngles(m_mode.operator->(), angles);\n")],
    "ao_named": [(SI, MK + SI), (SA, "    Vec2f angles = AnglesOfZ(lbl_805E6838);\n    SetAngles(m_mode.operator->(), angles);\n")],
    "ao_temp": [(SI, MK + SI), (SA, "    SetAngles(m_mode.operator->(), AnglesOfZ(lbl_805E6838));\n")],
    "mk_temp": [(SI, MK + SI), (SA, "    SetAngles(m_mode.operator->(), MakeVec2fZ(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));\n")],
})
REPL.update({
    "w51_cref": [(SA, "    const Vec2f &angles = Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n    SetAngles(m_mode.operator->(), angles);\n")],
    "w51_copyinit": [(SA, "    Vec2f angles = Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1]));\n    SetAngles(m_mode.operator->(), angles);\n")],
    "sa_sp": [(SI, "inline void SetAnglesZ(const boost::shared_ptr<CameraModeUser> &mode, const Vec2f &angles) {\n    fn_8000D968(mode.operator->(), &angles);\n}\n\n" + SI),
              (SA, "    SetAnglesZ(m_mode, Vec2f(DegToRad(lbl_805E6838[0]), DegToRad(lbl_805E6838[1])));\n")],
})
ST = "    if (!m_started) {\n        m_mode = fn_80009704(0, 0);\n        m_request = fn_801CED24(boost::shared_ptr<CameraMode>(m_mode), 0, 0, 0, 0, 0, 1);\n        m_started = 1;\n    }\n"
STB = "        m_mode = fn_80009704(0, 0);\n        m_request = fn_801CED24(boost::shared_ptr<CameraMode>(m_mode), 0, 0, 0, 0, 0, 1);\n"
FREE = "inline void StartZ_(UnkEventCamera_80171F80 *c) {\n" + STB.replace("m_mode", "c->m_mode").replace("m_request", "c->m_request") + "}\n\n"
REPL.update({
    "st_member": [("    void Update();\n", "    void Update();\n    void StartZ_();\n"), (UH, "inline void UnkEventCamera_80171F80::StartZ_() {\n" + ST + "}\n\n" + UH), (ST, "    StartZ_();\n")],
    "st_inclass": [("    void Update();\n", "    void Update();\n    void StartZ_() {\n" + ST.replace("\n    ", "\n        ") + "    }\n")] and [("    void Update();\n", "    void Update();\n    void StartZ_() {\n" + ST + "    }\n"), (ST, "    StartZ_();\n")],
    "st_free": [(UH, FREE + UH), (STB, "        StartZ_(this);\n")],
    "st_free2": [(UH, FREE.replace("UnkEventCamera_80171F80 *c", "UnkEventCamera_80171F80 &c").replace("c->", "c.") + UH), (STB, "        StartZ_(*this);\n")],
})
REPL.update({
    "e_first": [(SA, ""), (ST, SA + ST)],
    "e_block": [(SA, "    {\n    " + SA + "    }\n")],
    "e_stblock": [(ST, "    {\n" + ST + "    }\n")],
})
HDR = {
    "h_set_named": {"Game/MathTypes.h": [("    Vec2f(float x_, float y_) : x(x_), y(y_) {}\n", "    Vec2f(float x_, float y_) { Set(x_, y_); }\n    void Set(float x_, float y_) { x = x_; y = y_; }\n")]},
}
REPL["h_set_named"] = [(SA, NAMED + "    SetAngles(m_mode.operator->(), angles);\n")]
INC = '#include "Game/PjsEventActionScene.h"\n'
REPL["di_inc_named"] = [(INC, '#pragma dont_inline on\n#include "Game/MathTypes.h"\n#pragma dont_inline reset\n' + INC), (SA, NAMED + "    SetAngles(m_mode.operator->(), angles);\n")]
