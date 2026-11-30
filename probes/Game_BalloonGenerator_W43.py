"""Wave 43: BalloonGenerator::Spawn, 360 / total before the shared pi / 180 (retail)."""
SCORE = ["Spawn__Q212ShootingGame16BalloonGeneratorFi"]
S = "    float step = 360.0f / total * (lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 180.0f);\n"
T = "    int total = count + 6;\n"
REPL = {
    "base": [],
    "assign_in_expr": [(S, "    float rad;\n    float step = 360.0f / total * (rad = lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * rad;\n")],
    "rad_after_unit": [(S, "    float unit = 360.0f / total;\n    float rad = lbl_805FAD38 / 180.0f;\n    float step = unit * rad;\n    float offset = 13.0f * m_spawnCount++ * rad;\n")],
    "rad_decl_first": [(T, T + "    float rad;\n"), (S, "    float step = 360.0f / total * (rad = lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * rad;\n")],
    "constpi": [(S, "    float step = 360.0f / total * (*(const float *)&lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * (*(const float *)&lbl_805FAD38 / 180.0f);\n")],
    "step_split": [(S, "    float step = 360.0f / total;\n    step *= lbl_805FAD38 / 180.0f;\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 180.0f);\n")],
    "offset_rad_first": [(S, "    float step = 360.0f / total * (lbl_805FAD38 / 180.0f);\n    float offset = (lbl_805FAD38 / 180.0f) * (13.0f * m_spawnCount++);\n")],
    "rad_first_step": [(S, "    float step = (lbl_805FAD38 / 180.0f) * (360.0f / total);\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 180.0f);\n")],
    "ftotal": [(S, "    float ftotal = total;\n    float step = 360.0f / ftotal * (lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 180.0f);\n")],
    "double_rad": [(S, "    float step = 360.0f / total * (float)(lbl_805FAD38 / 180.0);\n    float offset = 13.0f * m_spawnCount++ * (float)(lbl_805FAD38 / 180.0);\n")],
}
REPL["no_cse"] = [(S, "    float step = 360.0f / total * (lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++;\n")]
REPL["no_cse2"] = [(S, "    float step = 360.0f / total * (lbl_805FAD38 / 180.0f);\n    float offset = 13.0f * m_spawnCount++ * (lbl_805FAD38 / 181.0f);\n")]
