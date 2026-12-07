"""Wave 54 (G2): Tick's group-1 first as the optimizer's hoisted loop-invariant load (late
back-end temporary, research-notes 'Rank among the saved registers'): the loop reads the first type
through a pointer to const instead of a declared first."""
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
NL = chr(10)
F0 = "        first = s_groupTypes[0];" + NL
L1 = "first + (int)(s_groupTypes[1] * fn_8040EE90())"
S1 = "first2 = first + s_groupTypes[1];"
TICK = "int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {"
DECL = "        PsychoObjectNode *list = 0;" + NL
REPL = {
  "h1": [(DECL, DECL + "        const s32 *types = s_groupTypes;" + NL), (F0, ""), (L1, "types[0] + (int)(s_groupTypes[1] * fn_8040EE90())"), (S1, "first2 = types[0] + s_groupTypes[1];")],
  "h2": [(DECL, DECL + "        const s32 *types = s_groupTypes;" + NL), (F0, ""), (L1, "*types + (int)(types[1] * fn_8040EE90())"), (S1, "first2 = *types + types[1];")],
  "h3": [(F0, "        first = s_groupTypes[0];" + NL), (L1, "s_groupTypes[0] + (int)(s_groupTypes[1] * fn_8040EE90())")],
  "h4": [(DECL, DECL + "        const s32 *const types = s_groupTypes;" + NL), (F0, "        first = *types;" + NL), (L1, "*types + (int)(s_groupTypes[1] * fn_8040EE90())")],
}
INL = ("inline void SpawnGroup1(DevilDoomCtrlUnit_PsychoObjectControl *self, PsychoObjectNode **list, int count, const s32 *types) {" + NL +
       "    for (; count != 0; count--) {" + NL +
       "        fn_803358D0(self->m_owner, new DevilDoomCtrlUnit_PsychoObject(self->m_owner, list, types[0] + (int)(s_groupTypes[1] * fn_8040EE90())));" + NL +
       "    }" + NL + "}" + NL + NL)
LOOP1 = """        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(s_groupTypes[1] * fn_8040EE90())));
        }
"""
REPL["i1"] = [(TICK, INL + TICK), (LOOP1, "        SpawnGroup1(this, &list, count, s_groupTypes);" + NL)]
REPL["i2"] = [(TICK, INL + TICK), (LOOP1, "        SpawnGroup1(this, &list, count, &first);" + NL)]
