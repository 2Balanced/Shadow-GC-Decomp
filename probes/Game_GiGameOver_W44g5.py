"""Wave 44 (g5): GiGameOver's constructor (this r31, .rodata base r30 in retail). Calibration of
the degree rule: a value with 19 or more interference neighbours is coloured ahead of the rest;
the pool base is coloured first among the rest. Retail = this deferred, base not."""
SCORE = ["__ct__10GiGameOverFP4Task"]
REPL = {
    "base": [],
    # calibration: fewer / more neighbours for the base
    "rm_name": [('    m_name = "GiGameOver";\n', "")],
    "rm_yes": [("    m_yes = 0;\n", "")],
    "rm_waiting": [("    m_waiting = 1;\n", "")],
    "rm_decided_yes": [("    m_yes = 0;\n    m_decided = 0;\n", "")],
    "rm_state1": [("                m_state = 1;\n", "")],
    "rm_twoplayer": [("            if (lbl_8057D6A0.m_twoPlayer) {\n", "            if (parent) {\n")],
    "rm_first_call": [("        fn_8003F8D4();\n        fn_800422A8", "        fn_800422A8")],
    "rm_if": [("    if (m_project != 0) {\n        fn_8003F8D4();", "    {\n        fn_8003F8D4();")],
}

REPL.update({
    "rm_d598": [("        fn_8036D598(m_project, 0);\n", "")],
    "rm_e114": [("        fn_8036E114(m_project, fn_800423B8(fn_8003F8D4(), s_fileName, 0));\n", "")],
    "rm_22a8": [("        fn_800422A8(m_project, fn_800C02CC(s_fileName));\n", "")],
    "rm_loop": [("            fn_80367238(scene.Get(), \"Loop\");\n            fn_803659DC(scene.Get(), 1);\n", "")],
    "rm_59dc": [("            fn_803659DC(scene.Get(), 0);\n        }\n        scene =", "        }\n        scene =")],
    "rm_timer": [("    m_timer = 0.0f;\n", "")],
    "rm_inst": [("    s_instance = this;\n", "")],
    "rm_cont": [("                fn_80367238(scene.Get(), \"ContinueOpen\");\n", "")],
    "rm_gopen": [("                fn_80367238(scene.Get(), \"GameoverOpen\");\n", "")],
})

W = "(scene.m_object != 0 ? scene.m_object->m_object : 0)"
S1 = ('        RCPtr<CScene> scene(fn_8036D660(m_project, "GameOver"));\n        if (scene.Get() != 0) {',
      '        RCPtr<CScene> scene(fn_8036D660(m_project, "GameOver"));\n        if (' + W + ' != 0) {')
S2 = ('fn_80367238(scene.Get(), "ContinueOpen");', 'fn_80367238(' + W + ', "ContinueOpen");')
S3 = ('fn_80367238(scene.Get(), "GameoverOpen");', 'fn_80367238(' + W + ', "GameoverOpen");')
REPL.update({
    "w1": [S1], "w2": [S2], "w3": [S3], "w12": [S1, S2], "w13": [S1, S3], "w23": [S2, S3], "w123": [S1, S2, S3],
})
