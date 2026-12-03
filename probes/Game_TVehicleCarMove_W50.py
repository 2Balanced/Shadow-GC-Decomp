"""Wave 50: TVehicleCarMove::Move after the param/state/previous declaration order (100 rows):
the rear position's address (rearAddress, two webs) and rearEnd, which retail numbers above the
back end's address temporaries (tools/autowant + colsim).
The anchors are the source before wave 50's fix of Move (ends[2]); kept as a record."""
SCORE = ["Move__Q27Vehicle15TVehicleCarMoveFf"]
TOP = "    Vec3f *rearAddress;\n    const CarParam &param"
A1 = "        AssignVector(*(rearAddress = &rear), V(previous.m_wheels[1].m_offset));\n        MoveWheel(dt, state.m_wheels[1], rearAddress);\n    } else {"
A2 = "        AssignVector(*(rearAddress = &rear), V(previous.m_wheels[1].m_offset));\n        MoveWheel(dt, state.m_wheels[1], rearAddress);\n        UnkSphere_80021C04 rearSphere;\n        fn_80021C04(&rearSphere, rearAddress, radius);"
E1 = "    Vec3f *rearEnd = &rear;\n"
E2 = "fn_8040CD74)(&front, rearEnd));"
E3 = "fn_8040CDD0(&front, rearEnd), 0.5f));"
noA = [(TOP, "    const CarParam &param"),
       (A1, "        AssignVector(rear, V(previous.m_wheels[1].m_offset));\n        MoveWheel(dt, state.m_wheels[1], &rear);\n    } else {"),
       (A2, "        AssignVector(rear, V(previous.m_wheels[1].m_offset));\n        MoveWheel(dt, state.m_wheels[1], &rear);\n        UnkSphere_80021C04 rearSphere;\n        fn_80021C04(&rearSphere, &rear, radius);")]
blkA = [(TOP, "    const CarParam &param"),
        (A1, "        Vec3f *rearAddress = &rear;\n        AssignVector(*rearAddress, V(previous.m_wheels[1].m_offset));\n        MoveWheel(dt, state.m_wheels[1], rearAddress);\n    } else {"),
        (A2, "        Vec3f *rearAddress = &rear;\n        AssignVector(*rearAddress, V(previous.m_wheels[1].m_offset));\n        MoveWheel(dt, state.m_wheels[1], rearAddress);\n        UnkSphere_80021C04 rearSphere;\n        fn_80021C04(&rearSphere, rearAddress, radius);")]
noE = [(E1, ""), (E2, "fn_8040CD74)(&front, &rear));"), (E3, "fn_8040CDD0(&front, &rear), 0.5f));")]
topE = [(E1, ""), (TOP, "    Vec3f *rearAddress;\n    Vec3f *rearEnd;\n    const CarParam &param"),
        (E2, "fn_8040CD74)(&front, rearEnd = &rear));")]
topE2 = [(E1, ""), (TOP, "    Vec3f *rearEnd;\n    Vec3f *rearAddress;\n    const CarParam &param"),
        (E2, "fn_8040CD74)(&front, rearEnd = &rear));")]
exprE = [(E1, "    Vec3f *rearEnd;\n"), (E2, "fn_8040CD74)(&front, rearEnd = &rear));")]
REPL = {"base": [], "noA": noA, "blkA": blkA, "noE": noE, "noA_noE": noA + noE, "blkA_noE": blkA + noE,
        "topE": topE, "topE2": topE2, "exprE": exprE, "noA_exprE": noA + exprE, "blkA_exprE": blkA + exprE,
        "noA_topE": [(E1, ""), (TOP, "    Vec3f *rearEnd;\n    const CarParam &param")] + noA[1:] + [(E2, "fn_8040CD74)(&front, rearEnd = &rear));")]}
# the loop's wheel as a named local (colsim: index between rearEnd and i)
L0 = "    for (int i = 0; i <= 1; i++) {\n        if (fn_80014E34(&state.m_wheels[i].m_flags.m_bits, 0)) {\n            if (state.m_wheels[i].m_air >= s_bounceTime) {\n                m_drive.m_bounced = 1;\n                state.m_wheels[i].m_spring = previous.m_wheels[i].m_velocity.y * s_bounceScale;\n                if (state.m_wheels[i].m_spring < -s_bounceLimit) {\n                    state.m_wheels[i].m_spring = -s_bounceLimit;\n                }\n            }\n            state.m_wheels[i].m_air = 0.0f;\n        } else {\n            state.m_wheels[i].m_air += dt;\n        }\n    }\n"
BODY = "        if (fn_80014E34(&wheel->m_flags.m_bits, 0)) {\n            if (wheel->m_air >= s_bounceTime) {\n                m_drive.m_bounced = 1;\n                wheel->m_spring = previous.m_wheels[i].m_velocity.y * s_bounceScale;\n                if (wheel->m_spring < -s_bounceLimit) {\n                    wheel->m_spring = -s_bounceLimit;\n                }\n            }\n            wheel->m_air = 0.0f;\n        } else {\n            wheel->m_air += dt;\n        }\n    }\n"
REPL["wheelPtrBefore"] = [(L0, "    Wheel *wheel;\n    for (int i = 0; i <= 1; i++) {\n        wheel = &state.m_wheels[i];\n" + BODY)]
REPL["wheelRefIn"] = [(L0, "    for (int i = 0; i <= 1; i++) {\n        Wheel &w = state.m_wheels[i];\n        Wheel *wheel = &w;\n" + BODY)]
REPL["wheelPtrIn"] = [(L0, "    for (int i = 0; i <= 1; i++) {\n        Wheel *wheel = &state.m_wheels[i];\n" + BODY)]
REPL["wheelPtrTopI"] = [(L0, "    Wheel *wheel;\n    int i;\n    for (i = 0; i <= 1; i++) {\n        wheel = &state.m_wheels[i];\n" + BODY)]
