"""Wave 44: BossCtrlUnit_StageObject::Tick after areaWorld's declaration moved up (8 rows to 4):
the clump of the first branch (retail r28, as the second's)."""
SCORE = ["Tick__24BossCtrlUnit_StageObjectFf"]
A = "                    RpClump *clump = m_clumps[i];\n                    SetClumpWorld(clump, fn_8003A840()->GetWorld(9));\n"
B = "                RpClump *clump = m_clumps[i];\n                SetClumpWorld(clump, areaWorld);\n"
L = "    for (int i = 0; i < 2; i++) {\n"
def v(decl_at, top=""):
    return [(A, "                    clump = m_clumps[i];\n                    SetClumpWorld(clump, fn_8003A840()->GetWorld(9));\n"),
            (B, "                clump = m_clumps[i];\n                SetClumpWorld(clump, areaWorld);\n"), decl_at]
REPL = {
    "base": [],
    "one_inloop": v((L, L + "        RpClump *clump;\n")),
    "one_before": v((L, "    RpClump *clump;\n" + L)),
    "one_top": v(("    bool hidden = false;\n", "    RpClump *clump;\n    bool hidden = false;\n")),
    "one_afterhidden": v(("    bool hidden = false;\n", "    bool hidden = false;\n    RpClump *clump;\n")),
    "world9": [(A, "                    void *world9 = fn_8003A840()->GetWorld(9);\n                    RpClump *clump = m_clumps[i];\n                    SetClumpWorld(clump, world9);\n")],
    "areaset": [(A, "                    RpClump *clump = m_clumps[i];\n                    areaWorld = fn_8003A840()->GetWorld(9);\n                    SetClumpWorld(clump, areaWorld);\n")],
}
