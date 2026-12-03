"""Wave 52 (G4): Tick's group-1 `first` as a second web of another variable (the lever that closed
Game/MemoryCardCrypt: a reused variable's later web is numbered apart from the declared locals)."""
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
NL = chr(10)
G1 = "        first = s_groupTypes[0];"
U1 = "m_owner, &list, first + (int)(s_groupTypes[1] * fn_8040EE90())));"
U2 = "        first2 = first + s_groupTypes[1];"
REPL = {}
for v in ("first2", "first3", "left", "row", "count"):
    REPL["as_" + v] = [(G1, G1.replace("first", v, 1)), (U1, U1.replace("first", v)), (U2, "        first2 = " + v + " + s_groupTypes[1];")]
# first also used before (a dummy-free earlier web): as the timeRatio block's counter
U3 = "m_owner, &list, first2 + (int)(s_groupTypes[2] * fn_8040EE90())));"
U4 = "        first3 = first2 + s_groupTypes[2];"
U5 = "m_owner, &list, first3 + (int)(s_groupTypes[3] * fn_8040EE90())));"
REPL["web2"] = [(U2, "        first = s_groupTypes[1] + first;"), (U3, U3.replace("first2", "first"))]
REPL["web2i"] = [(U2, "        first = first + s_groupTypes[1];"), (U3, U3.replace("first2", "first"))]
REPL["web3"] = [(U4, "        first2 = s_groupTypes[2] + first2;"), (U5, U5.replace("first3", "first2"))]
REPL["web23"] = REPL["web2"] + [(U4, "        first = s_groupTypes[2] + first;"), (U5, U5.replace("first3", "first"))]
REPL["web23i"] = REPL["web2i"] + [(U4, "        first = first + s_groupTypes[2];"), (U5, U5.replace("first3", "first"))]
REPL["web2_3i"] = REPL["web2"] + [(U4, "        first = first + s_groupTypes[2];"), (U5, U5.replace("first3", "first"))]
REPL["web2i_3"] = REPL["web2i"] + [(U4, "        first = s_groupTypes[2] + first;"), (U5, U5.replace("first3", "first"))]
