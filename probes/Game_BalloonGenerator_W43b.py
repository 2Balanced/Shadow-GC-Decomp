"""Wave 43: BalloonGenerator::Spawn with pi read as a const float (MathConstants.h's declaration)."""
SCORE = ["Spawn__Q212ShootingGame16BalloonGeneratorFi"]
S = "    float step = 360.0f / total * (lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 180.0f);\n"
H = [("extern float lbl_805FAD38; /* pi */", "extern const float lbl_805FAD38; /* pi */")]
V = {
    "c_base": [],
    "c_d2r_both": [(S, "    float step = DegToRad(360.0f / total);\n    float offset = DegToRad(13.0f * m_spawnCount++);\n")],
    "c_d2r_step": [(S, "    float step = DegToRad(360.0f / total);\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 180.0f);\n")],
    "c_d2r_off": [(S, "    float step = 360.0f / total * (lbl_805FAD38 / 180.0f);\n    float offset = DegToRad(13.0f * m_spawnCount++);\n")],
    "c_rad_after_unit": [(S, "    float unit = 360.0f / total;\n    float rad = lbl_805FAD38 / 180.0f;\n    float step = unit * rad;\n    float offset = 13.0f * m_spawnCount++ * rad;\n")],
    "c_unit_first": [(S, "    float unit = 360.0f / total;\n    float step = unit * (lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 180.0f);\n")],
    "c_count_first_d2r": [(S, "    int spawn = m_spawnCount++;\n    float step = DegToRad(360.0f / total);\n    float offset = DegToRad(13.0f * spawn);\n")],
}
REPL = V
HDR = {k: {"Game/GadgetUtil.h": H} for k in V}
