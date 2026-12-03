"""Wave 51 (M4): Tick's group-1 table address must be numbered between first2 and first (colsim:
v91 -> 46.5), i.e. a declared local between them that propagation does not remove."""
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
NL = chr(10)
D = ("        int first;" + NL + "        int first2;" + NL)
DT = ("        int first;" + NL + "        const s32 *types;" + NL + "        int first2;" + NL)
F0 = "        first = s_groupTypes[0];" + NL
L1 = "first + (int)(s_groupTypes[1] * fn_8040EE90())"
S1 = "first2 = first + s_groupTypes[1];"
U = [(L1, "first + (int)(types[1] * fn_8040EE90())"), (S1, "first2 = first + types[1];")]
TICK = "int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {"
TY = ("inline const s32 *Types(const s32 *t) {" + NL + "    t = static_cast<const s32 *>(t);" + NL + "    return t;" + NL + "}" + NL + NL)
REPL = {
    "base": [],
    "self": [(D, DT), (F0, "        types = s_groupTypes;" + NL + "        types = static_cast<const s32 *>(types);" + NL + "        first = types[0];" + NL)] + U,
    "inlTypes": [(D, DT), (TICK, TY + TICK), (F0, "        types = Types(s_groupTypes);" + NL + "        first = types[0];" + NL)] + U,
    "inlTypes_s1": [(D, DT), (TICK, TY + TICK), (F0, "        types = Types(s_groupTypes);" + NL + "        first = types[0];" + NL), U[0]],
    "plus0": [(D, DT), (F0, "        types = s_groupTypes;" + NL + "        types += first - first;" + NL + "        first = types[0];" + NL)] + U,
}
D1 = "        int first;" + NL
REPL["cfirst"] = [(D1, ""), (F0, "        const int first = s_groupTypes[0];" + NL)]
REPL["cfirst_s32"] = [(D1, ""), (F0, "        const s32 first = s_groupTypes[0];" + NL)]
REPL["cfirst_ref"] = [(D1, ""), (F0, "        const s32 &first = s_groupTypes[0];" + NL)]
REPL["first_late"] = [(D1, ""), (F0, "        int first = s_groupTypes[0];" + NL)]
FEND = ("    return false;" + NL + "}" + NL + NL + "void DevilDoomCtrlUnit_PsychoObjectControl::UpdateAngles")
REPL["types_np"] = [(D, DT), (F0, "        types = s_groupTypes;" + NL + "        first = types[0];" + NL), (TICK, "#pragma opt_propagation off" + NL + TICK)] + U
REPL["types_np_cse"] = REPL["types_np"] + [(TICK, "#pragma opt_common_subs off" + NL + TICK)]
REPL["nofirst1"] = [(D1, ""), (F0, ""), (L1, "s_groupTypes[0] + (int)(s_groupTypes[1] * fn_8040EE90())"), (S1, "first2 = s_groupTypes[0] + s_groupTypes[1];")]
REPL["nofirst1_li"] = REPL["nofirst1"] + [(TICK, "#pragma opt_loop_invariants on" + NL + TICK)]
