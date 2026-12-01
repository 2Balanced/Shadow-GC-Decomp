O = "void ElecWakka::Spin(float dt) {\r\n    m_chara->m_rotation.y += dt * (2.0f * lbl_805FAD38 * 0.5f);\r\n}\r\n"
H = "inline float Turns(float n) {\r\n    return 2.0f * lbl_805FAD38 * n;\r\n}\r\n\r\n"
ALTS = {
    'spin': (O, [
        H + "void ElecWakka::Spin(float dt) {\r\n    m_chara->m_rotation.y += dt * Turns(0.5f);\r\n}\r\n",
        H + "void ElecWakka::Spin(float dt) {\r\n    m_chara->m_rotation.y += Turns(0.5f) * dt;\r\n}\r\n",
        "inline float Turns(float n) {\r\n    return n * (2.0f * lbl_805FAD38);\r\n}\r\n\r\nvoid ElecWakka::Spin(float dt) {\r\n    m_chara->m_rotation.y += dt * Turns(0.5f);\r\n}\r\n",
        "void ElecWakka::Spin(float dt) {\r\n    float speed = 0.5f;\r\n    m_chara->m_rotation.y += dt * (2.0f * lbl_805FAD38 * speed);\r\n}\r\n",
        "void ElecWakka::Spin(float dt) {\r\n    float turn = 2.0f * lbl_805FAD38;\r\n    float speed = turn * 0.5f;\r\n    m_chara->m_rotation.y += dt * speed;\r\n}\r\n",
        "void ElecWakka::Spin(float dt) {\r\n    float speed = 0.5f;\r\n    float turn = 2.0f * lbl_805FAD38;\r\n    m_chara->m_rotation.y += dt * (turn * speed);\r\n}\r\n",
        "void ElecWakka::Spin(float dt) {\r\n    GadgetCharInfo *chara = m_chara.get();\r\n    float speed = 2.0f * lbl_805FAD38 * 0.5f;\r\n    chara->m_rotation.y += dt * speed;\r\n}\r\n",
        "void ElecWakka::Spin(float dt) {\r\n    float speed = 2.0f * lbl_805FAD38 * 0.5f;\r\n    GadgetCharInfo *chara = m_chara.get();\r\n    chara->m_rotation.y = chara->m_rotation.y + dt * speed;\r\n}\r\n",
        "void ElecWakka::Spin(float dt) {\r\n    float y = m_chara->m_rotation.y;\r\n    m_chara->m_rotation.y = dt * (2.0f * lbl_805FAD38 * 0.5f) + y;\r\n}\r\n",
        "void ElecWakka::Spin(float dt) {\r\n    float speed = 2.0f * lbl_805FAD38;\r\n    speed *= 0.5f;\r\n    m_chara->m_rotation.y += dt * speed;\r\n}\r\n",
    ]),
}
