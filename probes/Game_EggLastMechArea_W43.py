"""Wave 43: fn_803349A0 (retail: player r5, boss r6, the 10 r4; 4 - bossRow in r7, formed before
the boss's column)."""
SCORE = ["fn_803349A0"]
A = """    int bossRow = boss / 10;
    int bossColumn = boss % 10;
    if (player == (4 - bossRow) * 10 + (4 - bossColumn)) {
        return 4;
    }
"""
REPL = {
    "base": [],
    "p1": [(A, """    int bossRow = boss / 10;
    int opposite = (4 - bossRow) * 10;
    int bossColumn = boss % 10;
    if (player == opposite + (4 - bossColumn)) {
        return 4;
    }
""")],
    "p2": [(A, """    int bossRow = boss / 10;
    int oppositeRow = 4 - bossRow;
    int bossColumn = boss % 10;
    if (player == oppositeRow * 10 + (4 - bossColumn)) {
        return 4;
    }
""")],
    "p3": [(A, """    int bossRow = boss / 10;
    if (player == (4 - bossRow) * 10 + (4 - boss % 10)) {
        return 4;
    }
    int bossColumn = boss % 10;
""")],
    "p4": [(A, """    if (player == (4 - boss / 10) * 10 + (4 - boss % 10)) {
        return 4;
    }
    int bossRow = boss / 10;
    int bossColumn = boss % 10;
""")],
    "p5": [(A, """    int bossRow = boss / 10;
    int oppositeRow = 4 - bossRow;
    int bossColumn = boss % 10;
    int oppositeColumn = 4 - bossColumn;
    if (player == oppositeRow * 10 + oppositeColumn) {
        return 4;
    }
""")],
    "p6": [(A, """    int bossRow = boss / 10;
    int oppositeRow = 4 - bossRow;
    int bossColumn = boss % 10;
    if (player == (4 - bossColumn) + oppositeRow * 10) {
        return 4;
    }
""")],
}
F = 'extern "C" int fn_803349A0(UnkPart_80334C78 *part) {\n'
E = '/* Whether the boss stands in a corner area (name inferred). */\n'
PR = [(F, "#pragma push\n#pragma opt_propagation off\n" + F), (E, "#pragma pop\n" + E)]
REPL["prop"] = list(PR)
REPL["prop_copy"] = PR + [("    int player = part->m_area[0];\n    int boss = part->m_area[1];\n", "    int player = part->m_area[0];\n    int boss = part->m_area[1];\n    int b = boss;\n"), ("    int bossRow = boss / 10;\n    int bossColumn = boss % 10;\n", "    int bossRow = b / 10;\n    int bossColumn = b % 10;\n")]
REPL["prop_copy_p"] = PR + [("    int player = part->m_area[0];\n    int boss = part->m_area[1];\n", "    int p = part->m_area[0];\n    int boss = part->m_area[1];\n    int player = p;\n")]
REPL["prop_ten"] = PR + [("    int bossRow = boss / 10;\n    int bossColumn = boss % 10;\n", "    int ten = 10;\n    int bossRow = boss / ten;\n    int bossColumn = boss % ten;\n"), ("    int playerRow = player / 10;\n    int playerColumn = player % 10;\n", "    int playerRow = player / ten;\n    int playerColumn = player % ten;\n")]
REPL["sched"] = [(F, "#pragma push\n#pragma scheduling off\n" + F), (E, "#pragma pop\n" + E)]
PB = "    int player = part->m_area[0];\n    int boss = part->m_area[1];\n"
RB = ("    int bossRow = boss / 10;\n    int bossColumn = boss % 10;\n", "    int bossRow = boss / ten;\n    int bossColumn = boss % ten;\n")
RP = ("    int playerRow = player / 10;\n    int playerColumn = player % 10;\n", "    int playerRow = player / ten;\n    int playerColumn = player % ten;\n")
for name, decl in (("t_first", "    int ten;\n    int player = part->m_area[0];\n    int boss = part->m_area[1];\n"),
                   ("t_mid", "    int player = part->m_area[0];\n    int ten;\n    int boss = part->m_area[1];\n"),
                   ("t_last", PB + "    int ten;\n")):
    for setp in ("top", "late"):
        R = PR + [(PB, decl), RB, RP]
        if setp == "top":
            R = R + [("    if (player == boss) {\n        return 0;\n    }\n", "    ten = 10;\n    if (player == boss) {\n        return 0;\n    }\n")]
        else:
            R = R + [("    int bossRow = boss / ten;\n", "    ten = 10;\n    int bossRow = boss / ten;\n")]
        REPL["prop_" + name + "_" + setp] = R
        REPL["noprop_" + name + "_" + setp] = R[2:]
CALL = "    if (fn_8033496C(part) && playerRow != bossRow && playerColumn != bossColumn) {\n        return 3;\n    }\n"
REPL["corner_local"] = [(CALL, "    bool corner = fn_8033496C(part);\n    if (corner && playerRow != bossRow && playerColumn != bossColumn) {\n        return 3;\n    }\n")]
REPL["corner_local_int"] = [(CALL, "    int corner = fn_8033496C(part);\n    if (corner && playerRow != bossRow && playerColumn != bossColumn) {\n        return 3;\n    }\n")]
REPL["corner_nested"] = [(CALL, "    if (fn_8033496C(part)) {\n        if (playerRow != bossRow && playerColumn != bossColumn) {\n            return 3;\n        }\n    }\n")]
RET = "    int rows = Gap(playerRow, bossRow);\n    return rows + Gap(playerColumn, bossColumn);\n"
REPL["ret_local"] = [(RET, "    int rows = Gap(playerRow, bossRow);\n    int columns = Gap(playerColumn, bossColumn);\n    int result = rows + columns;\n    return result;\n")]
REPL["ret_direct"] = [(RET, "    return Gap(playerRow, bossRow) + Gap(playerColumn, bossColumn);\n")]
RET2 = "    int rows = Gap(playerRow, bossRow);\n    return rows + Gap(playerColumn, bossColumn);\n"
REPL["gap_out"] = [(RET2, "    int rows = playerRow > bossRow ? playerRow - bossRow : bossRow - playerRow;\n    return rows + (playerColumn > bossColumn ? playerColumn - bossColumn : bossColumn - playerColumn);\n")]
REPL["gap_out2"] = [(RET2, "    int rows = playerRow > bossRow ? playerRow - bossRow : bossRow - playerRow;\n    int columns = playerColumn > bossColumn ? playerColumn - bossColumn : bossColumn - playerColumn;\n    return rows + columns;\n")]
REPL["gap_out3"] = [(RET2, "    int rows;\n    int columns;\n    if (playerRow > bossRow) {\n        rows = playerRow - bossRow;\n    } else {\n        rows = bossRow - playerRow;\n    }\n    if (playerColumn > bossColumn) {\n        columns = playerColumn - bossColumn;\n    } else {\n        columns = bossColumn - playerColumn;\n    }\n    return rows + columns;\n")]
REPL["param_topconst"] = [('extern "C" int fn_803349A0(UnkPart_80334C78 *part) {', 'extern "C" int fn_803349A0(UnkPart_80334C78 *const part) {')]
